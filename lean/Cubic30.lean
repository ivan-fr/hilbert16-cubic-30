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

-- Euclidean coefficient bounds, maximum arc length and integral margin.
theorem barrierConstants :
    2*6*2048^3 < (10^12 : Nat) ∧
    2*6*101^3 < (10^8 : Nat) ∧ 2*18*101^2 < (10^8 : Nat) ∧
    6*101^2 < (10^6 : Nat) ∧
    2*(12*29*101^2+6*6*101+4) < (10^10 : Nat) ∧
    500*5*202 < (10^6 : Nat) ∧
    10^8*(10^11+10^32) < (10^41 : Nat) := by decide

-- Maximum absolute flow time is shift / epsilonDen. Clear denominators
-- in the nonvanishing, immersion, energy drift and crossing estimates.
def shift : Nat := 2*10^14

theorem explicitEpsilon :
    epsilonDen = 10^90 ∧
    10^12 * 10^11 < epsilonDen ∧ 2*10^19 < epsilonDen ∧
    2*10^32*epsilonDen + 4*10^52 < 10^33*epsilonDen ∧
    2*shift*10^10 < epsilonDen ∧ 4*10^11*shift < epsilonDen ∧
    2*10^33*shift < epsilonDen ∧ 4*10^17*shift*10^51 < epsilonDen := by decide

-- Heights are stored in units of 10^(-18). Far uses w^4 = 10^(-72).
theorem collarSpacing : Separation.bands.all (fun a =>
    decide (2 * (10 : Int)^8 * (if a.family = 4 then 10^72 else 1) <
      a.hi - a.lo)) = true := by decide +kernel

-- Each scaled h ± 2r lies strictly inside its own original bracket.
def containsStrip (b : Separation.Band) (strip : Nat × Int × Int) : Bool :=
  let (family, h, r) := strip
  let scale : Int := if family = 4 then 1 else 10^72
  decide (family = b.family ∧ 10^66 < r ∧ r < 11*10^70 ∧
          b.lo * scale < h - 2*r ∧ h + 2*r < b.hi * scale)

theorem localStrips : strips.length = 30 ∧
    (List.zipWith containsStrip Separation.bands strips).all id = true := by
  decide +kernel

-- The sign at the upper endpoint prescribes the derivative sign.
def upperSigns := levels.flatMap fun xs => xs.tail.map Prod.snd
theorem stabilityCounts :
    upperSigns.count (-1) = 15 ∧ upperSigns.count 1 = 15 := by decide

def hessianBound (a : Nat) := 2*(12*29*a^2+6*6*a+4)
theorem normalBounds :
    hessianBound 10 * 10^12 < 10^17 ∧ hessianBound 101 * 10^8 < 10^17 ∧
    6*101^3 < (10^7 : Nat) ∧ 6*101^2 < (10^5 : Nat) ∧
    24*101 < (10^4 : Nat) ∧
    (10^4*10^6 + 2*10^17*10^5)*2*10^6 < (10^29 : Nat) ∧
    2*22*10^17 < (10^20 : Nat) := by decide

-- Drift over the entire arc list is at most 4*10^13 / epsilonDen.
theorem hyperbolicityBudgets :
    2*10^13 < epsilonDen ∧ 4*10^13*10^24 < epsilonDen ∧
    2*10^11*4*10^13*10^6*10^58 < epsilonDen ∧
    (2*10^29*4*10^13 + 4*10^24)*10^6*10^39 < epsilonDen := by decide
