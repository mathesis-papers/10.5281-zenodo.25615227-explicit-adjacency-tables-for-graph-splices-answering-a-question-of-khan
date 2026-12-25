Explicit adjacency tables for graph splices: answering a question of Khan, Hayat and Haidar
Haobo Ma and Wenlin Zhang · Revision 1 · CC BY 4.0

Build the article
-----------------
Run the following command from the unpacked directory with Tectonic 0.17.0.

    SOURCE_DATE_EPOCH=1797984000 tectonic note.tex

The output is note.pdf. The bibliography is in note.tex. With a TeX Live
installation, running pdflatex note.tex twice also resolves the references.
The file metadata.json contains the citation information and licence.

Check the finite examples
-------------------------
Run the following command with Python 3.12 and assertions enabled.
The script uses only the standard library.

    python3 check.py

For k from 1 through 4 the script compares direct enumeration with both
binary merges. It covers every ordered list of up to three rooted labelled
graphs of orders 1 to 3, and all ordered pairs of order 4, with root 0.
Expect 49,752 merges and 300,240 entries (68,735 finite, 231,505 infinite).
The two pairs of three-vertex paths give 2 and 3. Each cross inequality
alone misses 9,599 failures among the pairs with matching root bits.

The common-boundary comparison covers 13,544 cases with two or three
shared labels and factors of order at most four. The locating-domination
numbers for one through four pendant triangles are 2, 3, 4 and 5.

Scope of the proofs
-------------------
Section 3 gives the simultaneous formula for every positive k. In
SpliceAdjacencyTable.lean, budget_iff proves the budget equivalence and
adjacencyEntry_eq_tableEntry proves equality of the minima including infinity.
https://github.com/the-omega-institute/trureturing/blob/ce712dbc81ea7a736bd72788ef6d9a3521a900d6/D5/S3/Combinatorics/Graph/Distances/SpliceAdjacencyTable.lean

Sections 2 and 4 prove the recurrence and operation bounds for supplied
tables. Constructing initial tables by subset enumeration can require
exponential time. Sections 5–7 give written proofs for the fixed boundary
extension, the locating-domination example and the two necessary tests.
