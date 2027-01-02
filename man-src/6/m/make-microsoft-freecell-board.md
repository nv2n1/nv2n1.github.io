---
title: "make-microsoft-freecell-board(6)"
name: "make-microsoft-freecell-board"
section: "6"
letter: "m"
url: "/docs/linux/man/6-make-microsoft-freecell-board/"
description: "pi-make-microsoft-freecell-board, make_pysol_freecell_board.py – Programs to generate boards to be used as input to Freecell Solver."
---

<p>pi-make-microsoft-freecell-board, make_pysol_freecell_board.py – Programs to generate boards to be used as input to Freecell Solver.</p> <h2>SYNOPSIS</h2>
<p>pi-make-microsoft-freecell-board [-t] board-number</p><p>or for make_pysol_freecell_board.py:</p><p>make_pysol_freecell_board.py [-t] [-F] [--ms] board-number [game-string]</p><h2>DESCRIPTION</h2>
<p>These programs are command-line programs that can generate the <i>initial</i> board of the games of several popular Solitaire implementations. Those boards can be in turn be input to <b>fc-solve</b> by means of a pipeline, or placed inside a file for safe-keeping.</p>
<p><b>make_pysol_freecell_board.py</b> also accepts an optional third argument which indicates the game variants. This type defaults to Freecell, but is useful for generating the boards of other games. Note that using this flag still requires one to use the &quot;--game&quot; flag of <b>fc-solve</b>, if necessary.</p>
<p><b>make_pysol_freecell_board.py</b> also accepts a flag called <i>-F</i> or <i>--pysolfc</i> that deals the PySolFC boards instead of the classic PySol ones, and one called <i>--ms</i> or <i>-M</i> that deals Microsoft Freecell/Freecell Pro deals even for higher seeds.</p>
<p>A common paradigm for using those programs is something like:</p>

<pre>    bash:~$ pi-make-microsoft-freecell-board -t 11982 | fc-solve -l gi
</pre>
<p>If the &quot;-t&quot; option is specified, then the 10 cards are printed with &quot;T&quot;'s, instead of &quot;10&quot;'s. While <b>fc-solve</b> can accept either as input, it may prove useful for other solvers or solitaire implementations which do not accept &quot;10&quot;'s.</p>
<p>Here is a short description of each program:</p>
<p><b>make_pysol_freecell_board.py</b></p>
<p>A Python script that generates the boards of the various games of PySol.</p>
<p><b>pi-make-microsoft-freecell-board</b></p>
<p>A program that generates the boards of Microsoft Freecell and of the Freecell Pro implementation of Freecell.</p> <h2>OPTIONS</h2>
<p><i>board-number</i> is the board number as a decimal number.</p>
<p><i>game-string</i> is a string describing the game. Valid strings and their respective games are:</p>
<p>bakers_game - Baker's Game</p>
<p>bakers_dozen - Baker's Dozen</p>
<p>beleaguered_castle - Beleaguered Castle</p>
<p>citadel - Citadel</p>
<p>cruel - Cruel</p>
<p>der_katz - Der Katzenschwantz</p>
<p>die_schlange - Die Schlange</p>
<p>eight_off - Eight Off</p>
<p>fan - Fan</p>
<p>forecell - Forecell</p>
<p>freecell - Freecell (the default)</p>
<p>good_measure - Good Measure</p>
<p>ko_bakers_game - Kings' Only Baker's Game</p>
<p>relaxed_freecell - Relaxed Freecell</p>
<p>relaxed_seahaven - Relaxed Seahaven Towers</p>
<p>seahaven - Seahaven Towers</p>
<p>simple_simon - Simple Simon</p>
<p>streets_and_alleys - Streets and Alleys</p> <h2>SEE ALSO</h2>
<p><b>fc-solve</b> (6)</p>
<p>gen-multiple-pysol-layouts (6)</p>
<p>/usr/share/doc/freecell-solver-FCS_VERSION/board_gen/README</p> <h2>AUTHOR</h2>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p>
