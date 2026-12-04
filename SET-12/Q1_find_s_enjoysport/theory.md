# FIND-S Algorithm

## Aim
Find the most specific hypothesis consistent with the positive examples of the EnjoySport dataset.

## Dataset (`enjoysport.csv`)
| sky | airtemp | humidity | wind | water | forecast | enjoysport |
|---|---|---|---|---|---|---|
| sunny | warm | normal | strong | warm | same | yes |
| sunny | warm | high | strong | warm | same | yes |
| rainy | cold | high | strong | warm | change | no |
| sunny | warm | high | strong | cool | change | yes |

## Theory
- `0` (Ø) = no value is acceptable (most specific)
- `?` = any value is acceptable (most general)
- FIND-S starts from the most specific hypothesis and **generalises only as much as needed** to cover each positive example
- Negative examples are **ignored**

## Algorithm
1. h = ⟨0, 0, 0, 0, 0, 0⟩
2. For each positive example, for each attribute:
   - if h[i] is 0, set h[i] = value
   - else if h[i] ≠ value, set h[i] = ?
3. Output h

## How to run
```
pip install pandas
python find_s.py
```

## Output
```
Example 1 (positive): ['sunny', 'warm', 'normal', 'strong', 'warm', 'same']
Example 2 (positive): ['sunny', 'warm', '?', 'strong', 'warm', 'same']
Example 3 (negative): ignored
Example 4 (positive): ['sunny', 'warm', '?', 'strong', '?', '?']

Most specific hypothesis: ['sunny', 'warm', '?', 'strong', '?', '?']
```
