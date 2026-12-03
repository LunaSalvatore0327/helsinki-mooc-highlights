-- | QuickCheck property tests for character-frequency counting.
--
-- Lecture 16 (University of Helsinki Haskell MOOC): property-based testing
-- with Test.QuickCheck. Verifies invariants of a character-frequency function
-- across randomly generated strings.
--
-- Run in GHCi:
--   ghci haskell/char_freq_quickcheck.hs
--   > quickCheck prop_totalCountPreserved
--   > quickCheck prop_frequenciesNonNegative
--   > quickCheck prop_countSumEqualsLength
--   > main

module Main where

import Test.QuickCheck
import Data.Char (isAlpha)
import Data.List (sort, group)

-- | Count frequency of each character in a string.
--   Returns a sorted list of (char, count) pairs.
charFreqs :: String -> [(Char, Int)]
charFreqs = map (\g -> (head g, length g)) . group . sort

-- | Property 1: The total of all character frequencies equals the input length.
prop_countSumEqualsLength :: String -> Bool
prop_countSumEqualsLength s =
  sum (map snd (charFreqs s)) == length s

-- | Property 2: Every frequency value is non-negative (>= 0).
--   Since counts are derived from group/sort, they are always positive,
--   but this property documents the invariant explicitly.
prop_frequenciesNonNegative :: String -> Bool
prop_frequenciesNonNegative s =
  all (\(_, c) -> c >= 0) (charFreqs s)

-- | Property 3: Every frequency value is positive (> 0).
--   Each entry in charFreqs comes from a non-empty group, so count > 0.
prop_frequenciesPositive :: String -> Bool
prop_frequenciesPositive s =
  all (\(_, c) -> c > 0) (charFreqs s)

-- | Property 4: Filtering preserves correctness — the frequency sum of
--   alphabetic characters only should equal the count of alphabetic chars.
prop_alphaCountConsistent :: String -> Bool
prop_alphaCountConsistent s =
  sum (map snd alphaFreqs) == length (filter isAlpha s)
  where
    alphaFreqs = filter (isAlpha . fst) (charFreqs s)

-- | Property 5: charFreqs produces sorted output (by character).
prop_outputSorted :: String -> Bool
prop_outputSorted s =
  chars == sort chars
  where
    chars = map fst (charFreqs s)

-- | Run all properties.
main :: IO ()
main = do
  putStrLn "prop_countSumEqualsLength"
  quickCheck prop_countSumEqualsLength
  putStrLn "\nprop_frequenciesNonNegative"
  quickCheck prop_frequenciesNonNegative
  putStrLn "\nprop_frequenciesPositive"
  quickCheck prop_frequenciesPositive
  putStrLn "\nprop_alphaCountConsistent"
  quickCheck prop_alphaCountConsistent
  putStrLn "\nprop_outputSorted"
  quickCheck prop_outputSorted
