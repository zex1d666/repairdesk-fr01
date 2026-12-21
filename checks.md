# Перевірки FR-01

У всіх кейсах старт: `status = "new"`, `technician_id = None`. Перевіряв вручну по функції `assign_technician`.

| AC | Вхід | Очікую | Факт | Статус |
| :--- | :--- | :--- | :--- | :--- |
| AC-01 | `active=True`, зміна `9..17`, `visit_hour=9` | `(True, None)`, `technician_id=10`, `status="in_progress"` | `(True, None)`, `technician_id=10`, `status="in_progress"` | PASS |
| AC-02 | `active=True`, зміна `9..17`, `visit_hour=17` | `(False, "outside shift hours")`, `technician_id=None`, `status="new"` | `(False, "outside shift hours")`, `technician_id=None`, `status="new"` | PASS |
| AC-03 | `active=False`, зміна `9..17`, `visit_hour=12` | `(False, "technician is inactive")`, `technician_id=None`, `status="new"` | `(False, "technician is inactive")`, `technician_id=None`, `status="new"` | PASS |
