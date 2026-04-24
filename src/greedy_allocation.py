from .dbms import get_pending_tasks, get_resources, allocate_resource, update_task_status

def greedy_allocation():
    tasks = get_pending_tasks()
    resources = get_resources()
    
    # Create resource dict
    res_dict = {r.type: r for r in resources}
    
    # Sort tasks by priority descending
    tasks.sort(key=lambda t: t.priority, reverse=True)
    
    allocations = []
    for task in tasks:
        can_allocate = True
        task_alloc = {}
        for res_type in ['CPU', 'Memory', 'Disk']:
            req = getattr(task, f'required_{res_type.lower()}')
            if req > 0:
                res = res_dict.get(res_type)
                if res and res.available >= req:
                    task_alloc[res.id] = req
                else:
                    can_allocate = False
                    break
        if can_allocate:
            for res_id, amt in task_alloc.items():
                allocate_resource(task.id, res_id, amt)
            update_task_status(task.id, 'ready')
            allocations.append(task.name)
        else:
            # Cannot allocate, skip or partial? For now, skip
            pass
    return allocations

# Alternative: allocate to tasks with least remaining time or something, but simple greedy above.