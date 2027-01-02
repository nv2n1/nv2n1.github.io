---
title: "freecell-solver-range-parallel-solve(6)"
name: "freecell-solver-range-parallel-solve"
section: "6"
letter: "f"
url: "/docs/linux/man/6-freecell-solver-range-parallel-solve/"
description: "freecell-solver-range-parallel-solve – The Freecell Solver utility for solving a range of Microsoft Freecell/Freecell Pro Boards"
---

<p>freecell-solver-range-parallel-solve – The Freecell Solver utility for solving a range of Microsoft Freecell/Freecell Pro Boards</p> <h2>SYNOPSIS</h2>
<pre><code>freecell-solver-range-parallel-solve start end print_step [--binary-output-to filename] [fc-solve Arguments...]</code></pre><h2>DESCRIPTION</h2>
<p><b>freecell-solver-range-parallel-solve</b> is a command line application that solves a range of Freecell deals of Microsoft Freecell and Freecell Pro.</p>
<p><i>start</i> is the first board to solve; <i>end</i> is the last (inclusive) and <i>print_step</i> is the division of board numbers in which to print a status message.</p>
<p>Following this three mandatory parameters are several flags specific to the range solve. (refer to the <b>OPTIONS</b> section for more information)</p>
<p>Afterwards one can give it a <b>fc-solve</b> command line that it will use to solve each board. Refer to the <b>fc-solve</b>(6) man page for information about its options.</p> <h2>OPTIONS</h2>
<p><b>--binary-output-to</b> sets the filename into which to output the number of iterations it took to solve each board. This file can later be used with statistical preset optimizers such as those found in the Freecell Solver version control repository.</p> <h2>SEE ALSO</h2>
<p><b>fc-solve</b>(6)</p> <h2>AUTHOR</h2>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p>
