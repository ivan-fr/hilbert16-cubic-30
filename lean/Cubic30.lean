import Input
import Pairs

def alternating : List (Int × Int) → Bool
  | [] => false
  | [a] => a.2 == 1 || a.2 == -1
  | a :: b :: xs => decide (a.1 < b.1) && a.2 == -b.2 && alternating (b :: xs)

def counts := levels.map fun xs => xs.length - 1

theorem orderedSigns : levels.all alternating = true := by decide
theorem splitCount : counts = [10,12,5,2,1] := by decide
theorem totalCount : counts.sum = 30 := by decide

def small (n : Int) := decide (n.natAbs < 10^90)
theorem coefficientBounds :
    params.length = 13 ∧
    (params.take 4).all small = true ∧
    (params.drop 6).all small = true ∧
    (params[5]!).natAbs < 3*10^90 ∧
    (params[4]!).natAbs < 2*10^90 ∧
    0 < params[2]! ∧ 0 < params[3]! := by decide

-- Coefficient of x^i y^j in div((x,y) x^i y^j).
theorem radialWeight (i j : Nat) : (i+1)+(j+1) = i+j+2 := by omega

-- Uniform graph and integration budgets in units of 10^(-95).
theorem budgets :
    4 * 10^9 < (10^27 : Nat) / 10^10 ∧
    2 * 10^9 * (1 + 10^27) < (10^95 : Nat) / 10^10 ∧
    200 * (10^6 * 10^27 + 10^8) + 2 * 10^8 + 4 * 10^8 < (10^38 : Nat) := by decide
