from main import *

assert analyze({"assets":[{"id":"a","severity":7,"criticality":3,"exposed":True},{"id":"b","severity":9,"criticality":2,"exposed":False}]})[0]["id"]=="a"
assert analyze({"assets":[]})==[]
assert analyze({"assets":[{"id":"a","severity":0,"criticality":1,"exposed":False}]})[0]["score"]==0

print("PASS: cyber-asset-patch-priority")
