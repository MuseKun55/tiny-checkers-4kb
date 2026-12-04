# tiny-checkers-4kb — hybrid

A 4 KB Python checkers engine (English draughts).

Hybrid build: the bitboard / PVS search / node-bank base of the from-scratch
redesign, with the evaluation function ported faithfully from the tuned
list-based engine (man 100 with rank/centre/back-rank terms, king 300 minus
centre distance, endgame king hunt over all king–piece pairs, material-lead
term, and the (22−Z)/24 shrink on capture-free lines, using the engine's own
tracked piece-count/no-capture counters exactly as the original did).

The committed main.py is a packed form (zlib raw deflate + base85,
self-extracting); the readable source it was packed from is kept with the
build notes outside this repository snapshot.
