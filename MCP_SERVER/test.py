from mcpserver import health_check
from mcpserver import maintenance_advice

status = health_check(110, 220, 10)

print("Status:", status)
print("Advice:", maintenance_advice(status))