# ecosystem

Kernel tối thiểu cho một hệ sinh thái agent ↔ environment có thể tiến hóa.

## Ý tưởng

Một agent tác động lên environment, environment thay đổi trạng thái của
chính nó, agent phải thích nghi. Từ đó mở rộng dần thành:

```
V0.1  Single Agent
V0.2  Population
V0.3  Resource Competition
V0.4  Dynamic Environment
V0.5  Evolution
V0.6  Agent <-> Environment Co-Evolution
V0.7  Environment modifies agents
V0.8  Agents modify environment
V0.9  Rules can change
V1.0  Evolutionary Ecosystem
```

## Cấu trúc V0.1

```
ecosystem/
├── main.py
├── ecosystem/          # core: state, action, environment, agent, simulation
├── environments/        # grid_world.py
├── agents/               # basic_agent.py (random policy)
└── tests/
```

`core/` (thư mục `ecosystem/ecosystem/`) được giữ nhỏ và ổn định.
`agents/`, `environments/`, `experiments/`, `benchmarks/` được phép
mọc rộng ra xung quanh.

## Chạy

```bash
python -m venv venv
source venv/bin/activate
python main.py
```

## Test

```bash
python tests/test_basic.py
```

## Vòng lặp cốt lõi

```
s_t -> o_t -> a_t -> (r_t, s_{t+1})
```

`Environment.step(action)` thực hiện `(s_{t+1}, r_t) = E(s_t, a_t)`.
`Agent.decide(observation)` thực hiện `a_t = π_θ(o_t)`.
