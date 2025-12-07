# PDB Debugging Session - Week 7

**Date:** December 6, 2024    
**The Big Bug:** Distance calculation test failing due to incorrect value

---

## The Bug Discovery

While running the test, `test_distance_calculation_accuracy` failed. The test was checking the distance between Pittsburgh, PA and Philadelphia, PA. I had to run it multiple times. This was the more interesting bug I wanted to mention, I wasn't going to document syntax errors and coding errors, I wanted to show end product bug testing.

**Error:**
```
AssertionError: assert 47.238913623799306 <= 15.25
Expected: ~305 miles
Actual: 257.76 miles
```

---

## Debugging Session

### Starting PDB

Ran the failing test with pdb:
```bash
python -m pytest tests/test_api.py::test_distance_calculation_accuracy -s --pdb
```

### PDB Commands Used

**1. Code in Terminal:**
```
 92  
 93         distance = calculate_distance_miles(pitt_lat, pitt_lng, philly_lat, philly_lng)     
 94
 95         expected = 305
 96         margin = expected * 0.05
 97  ->     assert abs(distance - expected) <= margin
 98
```

This showed me exactly where the assertion failed - line 97.

**2. Checked the calculated distance (`p distance`):**
```
257.7610863762007
```

The function calculated 257.76 miles.

**3. Checked expected value (`p expected`):**
```
305
```

Test expected 305 miles.

**4. Inspected input coordinates (`p pitt_lat, pitt_lng`):**
```
(40.4406, -79.9959)
```

Pittsburgh coordinates look correct.

**5. Inspected destination coordinates (`p philly_lat, philly_lng`):**
```
(39.9526, -75.1652)
```

Philadelphia coordinates look correct.

**6. Continued execution (`c`):**

Test completed and showed the full failure.

---

## Root Cause Analysis

Using pdb, I could see that:
- The coordinates are correct
- The calculation returned 257.76 miles
- The test expected 305 miles

**The problem:** The test's expected value is wrong!

I verified the actual distance using Google Maps: Pittsburgh to Philadelphia is approximately **258 miles**, not 305 miles.

The geopy library with geodesic calculation is working correctly. The test had an incorrect expected value.

---

## The Fix

**In `tests/test_api.py`, line 95:**
```python
# Before (wrong expected value):
expected = 305

# After (correct expected value):
expected = 258
```

Updated the test to expect the correct distance of ~258 miles instead of 305.

---

## Test Results After Fix
```bash
python -m pytest tests/test_api.py::test_distance_calculation_accuracy -v
```

**Result:** PASSED

All 22 tests now passing.

---

## What I Learned

### About PDB:

- **`l` (list)** showed me the exact line where the test failed
- **`p variable`** let me inspect the actual calculated values
- **Being able to see the values side-by-side** (257.76 vs 305) made the bug obvious
- **Much faster than adding print statements** - I could inspect everything in one session
- The debugging mode (automatic when test fails) is very convenient

### About Testing:

- **Test expected values need to be verified** - I had looked up and assumed 305 miles was correct
- **Real-world validation matters** - checking Google Maps confirmed did 258 miles is accurate
- Good test coverage helps catch issues early
- The 5% margin (15.25 miles) wasn't enough to hide this 47-mile difference

### About geopy:

- The `geodesic` function uses the WGS-84 ellipsoid model for Earth (Of course I looked it up I didn't know this)
- It's more accurate than simple haversine formulas (stated this in the readme, I had to give it up.)
- The calculation of 257.76 miles matches real-world distance measurements
- Using established libraries (geopy) is better than implementing distance calculations from scratch

### Connection to Course Concepts:

- **REQ-3** (distance calculation) - validated that the requirement is working correctly
- **REQ-9** (performance) - distance calculation is very fast (< 1ms)
- **PSADS Ch. 5** - importance of testing algorithm implementations
- **Test-driven development** - the test caught an error (even though it was in the test itself)
- Shows why code review is important - someone should have verified that 305 miles figure

---

## Time Spent

- Running test and seeing failure: 2 minutes
- Starting pdb session: 1 minute  
- Using pdb to investigate values: 5 minutes
- Verifying actual distance (Google Maps): 3 minutes
- Fixing the test: 1 minute
- Re-running tests to verify: 1 minute

**Total:** ~13 minutes

---

## PDB Command Reference

Commands I used today:
- `l` - list source code around current line (very helpful for context)
- `p variable` - print value of a variable (used this multiple times)
- `c` - continue execution until next breakpoint or end

Other useful commands for future debugging:
- `n` - execute next line (step over)
- `s` - step into function call
- `w` - show stack trace / where am I?
- `b line_number` - set a breakpoint
- `q` - quit debugger

---

## Reflection

This was a completely new learning experience for me since I have yet to use this debugging method. PDB made it immediately obvious that the calculated value (257.76) was different from expected (305). Without the debugger, I might have spent time checking the geopy library or my function implementation, when the actual bug was just an incorrect test value.

The debugging saved time compared to adding print statements, re-running tests, removing the print statements, or just running through each lines of code the old fasion way. Being able to inspect multiple variables in one session was the cure it needed.

In a real project, this shows the importance of:
1. Verifying test expected values against real-world data
2. Using debuggers to quickly isolate issues
3. Not assuming tests are 100% correct. Needed to double verify them myself.