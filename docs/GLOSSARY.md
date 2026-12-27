# Glossary

Plain meanings of the words used in this project. One or two sentences each, with a tiny example where it helps.

## The picture

![How the builder grows the list of allowed words: nine letters make words, three rules decide what is allowed, and the builder adds one letter at a time](img/how-the-builder-works.svg)

In words: nine letters make words. Three rules decide which combinations of words are allowed. The builder takes the allowed list for one word length, adds one letter on the end, keeps what passes the rules, and repeats. The counts it gets match the published table.

## The words

**Letter.** One of a small fixed set of building blocks. For six-particle scattering (the "hexagon") there are nine letters, written a, b, c, m_u, m_v, m_w, y_u, y_v, y_w. Each is a formula in the collision's measurements (its angles and energies), but for building spaces we mostly treat them as labels.

**Alphabet.** The full set of letters. Here: those nine.

**Symbol.** A weighted list of words made from the letters, such as `2 × (a, m_u) − 1 × (b, b)`. Physicists use it as a compact fingerprint of a complicated function. Two functions with the same symbol differ only by simpler pieces.

**Word.** One sequence of letters in a symbol, such as `(a, m_u, y_v)`.

**Weight.** The length of the words in a symbol. `(a, m_u)` has weight 2. Loops in the physics map to weights: an L-loop answer has weight 2L.

**Integrability.** The rule that a symbol must come from a real function. A real function's mixed second derivatives agree (the order you take them in does not matter), and that becomes a linear rule on every pair of neighbouring letters. Example: `(a, b)` alone is not allowed, but `(a, b) + (b, a)` is, because it is the symbol of log(a) × log(b).

**Integrability conditions, D matrix.** The 26 linear rules on neighbouring letter pairs that integrability gives for the hexagon. The paper ships them as a table of whole numbers (the "D matrix"); this project also works them out from the letter formulas.

**First entry (first-entry condition).** The first letter of every word must be a, b or c. Physically: the answer can only have branch points (places where it jumps) where these three measurements vanish.

**Adjacency, Steinmann and extended Steinmann.** Rules banning some neighbouring letter pairs. The Steinmann rule bans `(a, b)`, `(b, c)` and `(c, a)` in the first two places of a word. The extended Steinmann rule bans them in every pair of neighbouring places. ("Cluster adjacency" is a closely related way of stating the same kind of rule.)

**Function space (here: symbol space).** All the symbols of one weight that obey the rules. It is closed under adding and scaling, so it is described by a basis (a minimal list of members that every member is built from). Its size, the number of basis members, is called its dimension. Example: the extended Steinmann space has dimension 6 at weight 2.

**Last-entry decomposition.** Writing a weight-w symbol as (weight-(w−1) basis member) followed by one last letter. This is how the builder grows the space one weight at a time: it only has to check the last two places, because everything before is already allowed.

**Double coproduct.** The coefficient a symbol has in front of a given pair of letters at two neighbouring places, read at one fixed beginning. The rules above are written as linear equations on these numbers.

**Modulo a prime.** Doing arithmetic with remainders after dividing by one fixed prime number p, so every number stays a whole number below p and nothing rounds off. Example with p = 7: 5 + 4 = 2 and 3 × 5 = 1, so 5 is "one third". Repeating with a second prime guards against an unlucky prime.

**Rank.** The number of truly independent equations in a list. Example: x + y = 0, 2x + 2y = 0 and x − y = 0 have rank 2, because the second is just the first doubled.

**Null space.** All the solutions of a set of equations of the form "something = 0". Its size is (number of unknowns) − (rank). In this project the null space at each weight is the new symbol space.

**Gaussian elimination.** The school method for solving linear equations: use one equation to remove an unknown from all the others, and repeat. "Sparse" means we only store the non-zero numbers, because most are zero.

**Pass mark.** A published number our program must reproduce exactly, written into `tests/pass_marks.py` before the program is run.
