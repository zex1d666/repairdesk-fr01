def assign_technician(ticket, technician):
    # Перевіряємо, що заявка нова і ще не призначена
    if ticket["status"] != "new" or ticket["technician_id"] is not None:
        return False, "ticket is not new"

    # Майстер має бути активним
    if not technician["active"]:
        return False, "technician is inactive"

    # Зміна: від shift_start включно до shift_end не включно
    hour = ticket["visit_hour"]
    if hour < technician["shift_start"] or hour >= technician["shift_end"]:
        return False, "outside shift hours"

    ticket["technician_id"] = technician["id"]
    ticket["status"] = "in_progress"
    return True, None


if __name__ == "__main__":
    ticket = {"id": 1, "status": "new", "technician_id": None, "visit_hour": 9}
    tech = {"id": 10, "active": True, "shift_start": 9, "shift_end": 17}
    print(assign_technician(ticket, tech), ticket)
