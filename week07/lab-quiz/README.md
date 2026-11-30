### **Test:** 

Called `desk.sell("p101", 2)` with a lowercase code and ran `desk.report()` to check stock and sales totals.

### **Change after testing:** 

Replaced short loop/variable names (`k`, `v`, `p`) with `code` and `product` and added `.upper()` lookup so product codes are easier to read and match regardless of casing.
