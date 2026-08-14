from collections import defaultdict, deque
from .models import Event, Alert
from .rules import RULES

class Store:
    def __init__(self):
        self.events=deque(maxlen=10000); self.alerts=[]; self.failed=defaultdict(int); self.next_alert_id=1

    def ingest(self,e:Event):
        self.events.append(e); new=[]
        if e.event_type=='login_failed' and e.src_ip:
            self.failed[e.src_ip]+=1
            if self.failed[e.src_ip] == 5:
                new.append(self._alert('AUTH-001','high','SSH brute-force pattern',e))
        if e.event_type=='account_disabled':
            new.append(self._alert('AUTH-002','medium','Account disabled',e))
        if e.event_type=='suspicious_process':
            new.append(self._alert('PROC-001','medium','Suspicious shell execution event',e))
        return new

    def _alert(self,rule_id,severity,title,e):
        a=Alert(id=self.next_alert_id, rule_id=rule_id, severity=severity, title=title, timestamp=e.timestamp, source_ip=e.src_ip, username=e.username, event_type=e.event_type)
        self.next_alert_id+=1; self.alerts.append(a); return a
