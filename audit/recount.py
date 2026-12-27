"""Recount paired PushT outcomes. Python 3.9+, standard library, offline."""
import csv, json, sys
from pathlib import Path
from collections import Counter, defaultdict

if not __debug__:
    raise SystemExit("Run without -O so all consistency checks are active.")

root=Path(__file__).resolve().parent
ref='18275b66b26899ea451ecdfacf4710a7c3062e5c'
src='https://github.com/DavidSunok/CLEAR-LeWM/blob/'+ref+'/results/v1.0.0/runs/'
records=json.loads((root/'extracts.json').read_text())
assert len(records)==36

def load(filename):
    extract=records[filename]
    if len(sys.argv)>1: # Optional cross-check against the original JSON files
        r=json.loads((Path(sys.argv[1])/filename).read_text())
        assert r['task']=='pusht'
        assert r['episode_successes']==[e['success'] for e in r['episodes']]
        original=dict(runtime=r['checkpoint']['runtime_sha256'],
                      manifest=r['manifest_sha256'],mode=r['inference']['mode'],
                      count=r['metrics']['success_rate_percent'],seed=r['policy_seed'],
                      examples=[[e['pair_index'],e['episode'],e['start_step'],int(e['success'])]
                                for e in r['episodes']])
        assert extract==original,filename
    assert len(extract['examples'])==100
    assert sorted(x[0] for x in extract['examples'])==list(range(100))
    assert abs(sum(x[-1] for x in extract['examples'])-extract['count'])<1e-8
    return extract

def save(name,rows):
    with (root/name).open('w',newline='',encoding='utf-8') as out:
        csv.writer(out).writerows(rows)

pairs=[['protocol','train_seed','eval_seed','pair_index','episode','start_step','direct','guarded_a']]
files=[['filename','source','runtime_sha256','manifest_sha256','mode']]
summary=[['protocol','train_seed','N','both','direct_only','guarded_only','neither','direct_pct','guarded_pct','guarded_minus_direct_pp','disagree_pct']]
training_seeds = (3072, 3073, 3074)
manifests = {}
checkpoints = {}
for protocol in ['moderate','strict']:
    total=Counter()
    for train in [*training_seeds, 'all']:
        results=Counter()
        if train=='all':
            results=total
        else:
            for seed in [0,1,42]:
                name=f'intact-four_task-{train}-direct-pusht-{protocol}-{seed}.json'
                rec=[]
                for mode in ['direct','guarded_a']:
                    filename=name.replace('-direct-',f'-{mode}-')
                    r=load(filename)
                    rec.append(r)
                    files.append([filename,src+filename,r['runtime'],r['manifest'],r['mode']])
                d,g=rec
                assert d['mode']=='direct' and g['mode']=='prior-initialized-cem'
                assert d['runtime']==g['runtime'] and d['manifest']==g['manifest']
                assert d['seed']==g['seed']==seed
                # All training seeds must use the same manifest for this test.
                manifest = manifests.setdefault((protocol, seed), d['manifest'])
                assert d['manifest'] == manifest, (protocol, seed, train)
                checkpoint = checkpoints.setdefault(train, d['runtime'])
                assert d['runtime'] == checkpoint, (protocol, seed, train)
                for x,y in zip(sorted(d['examples']),sorted(g['examples'])):
                    assert x[:3]==y[:3] and {x[3],y[3]}<={0,1}
                    pairs.append([protocol,train,seed,*x,y[3]])
                    results[x[3],y[3]]+=1
            total.update(results)
        both,do,go,neither=[results[k] for k in [(1,1),(1,0),(0,1),(0,0)]]
        n=sum(results.values())
        summary.append([protocol,train,n,both,do,go,neither,
                        *[round(100*v/n,2) for v in (both+do,both+go,go-do,do+go)]])
        print(*summary[-1])
assert len(pairs)==1801
assert len(set(checkpoints.values())) == len(training_seeds)

# Count starts rather than pooled checkpoint/start pairs. Check both the
# manifest entry (seed, index) and its source episode and step across seeds.
labels = {(1, 0): 'direct_only', (0, 1): 'guarded_only',
          (1, 1): 'both', (0, 0): 'neither'}
cross_seed = [['protocol', 'eval_seed', 'pair_index', 'episode', 'start_step',
               *[f'outcome_{t}' for t in training_seeds],
               'disagreements', 'winner_reverses']]
for protocol in ['moderate', 'strict']:
    starts = defaultdict(dict)
    for name, train, seed, index, episode, step, direct, guarded in pairs[1:]:
        if name == protocol:
            outcomes = starts[seed, index, episode, step]
            assert train not in outcomes
            outcomes[train] = labels[direct, guarded]
    assert len(starts) == 300
    assert len({(episode, step) for _, _, episode, step in starts}) == 300
    any_disagreement = reversals = guarded_all = direct_all = 0
    for start, by_seed in sorted(starts.items()):
        assert set(by_seed) == set(training_seeds), (protocol, start)
        outcomes = [by_seed[t] for t in training_seeds]
        d = outcomes.count('direct_only')
        g = outcomes.count('guarded_only')
        reverse = int(d > 0 and g > 0)
        cross_seed.append([protocol, *start, *outcomes, d + g, reverse])
        any_disagreement += d + g > 0
        reversals += reverse
        guarded_all += g == len(training_seeds)
        direct_all += d == len(training_seeds)
    print(f'{protocol} | {len(starts)} starts | any disagreement {any_disagreement}'
          f' | reversals {reversals} | Guarded alone on all seeds {guarded_all}'
          f' | Direct alone on all seeds {direct_all}')
    if protocol == 'strict':
        pair_98 = starts[0, 98, 18284, 16]
        assert pair_98 == {3072: 'guarded_only', 3073: 'guarded_only',
                           3074: 'direct_only'}
        print('Strict | eval seed 0, index 98, episode 18284, step 16', pair_98)

save('pairs.csv',pairs)
save('summary.csv',summary)
save('sources.csv',files)
save('cross_seed.csv', cross_seed)
