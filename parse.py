import requests
from bs4 import BeautifulSoup

def get_flights():
    res = requests.get('https://new.aer.aero/flights/online-schedule/', verify=False)
    soup = BeautifulSoup(res.text, 'html.parser')
    items = soup.select('.main-widget__content__item-block')
    flights = []
    for el in items:
        status = el.get('data-status', '').strip()
        true_time = el.get('data-true-time', '')
        # Ищем запланированное время
        scheduled_tag = el.select_one('.main-widget__discount')
        scheduled_time = scheduled_tag.text.strip() if scheduled_tag else ''
        if not scheduled_time:
            hour = el.get('data-time', '')
            minute = el.get('data-time-minute', '')
            if hour and minute:
                scheduled_time = f'{hour}:{minute}'
        flight = el.select_one('.main-widget-td1__flight span')
        flight_name = flight.text.strip() if flight else ''
        # Если в scheduled_time есть дата, выводим её
        if scheduled_time:
            st = scheduled_time
        else:
            st = ''
        tt = true_time if true_time else ''
        status_text = status if status else '—'
        flights.append({
            'flight': flight_name,
            'status': status_text,
            'scheduled': st,
            'actual': tt
        })
    # Формат вывода
    result = []
    for f in flights:
        s = ''
        if f['actual']:
            s = "ФАКТ"
        result.append(f"{f['flight']} | {f['status']} | план {f['scheduled']} | {s} {f['actual']}")
    return result
