---
title: "transpose-freecell-board(6)"
name: "transpose-freecell-board"
section: "6"
letter: "t"
url: "/docs/linux/man/6-transpose-freecell-board/"
description: "transpose-freecell-board.py – transpose a Freecell/etc. layout from play-stacks in text-columns to play-stacks in text lines."
---

<p>transpose-freecell-board.py – transpose a Freecell/etc. layout from play-stacks in text-columns to play-stacks in text lines.</p> <h2>SYNOPSIS</h2>
<pre><code>transpose-freecell-board.py -o output_fn input_fn | -</code></pre><h2>DESCRIPTION</h2>
<p>This programs transposes a Freecell/etc. layout.</p>
<p>Sample input:</p>

<pre>    4C 5H QC 5D 2D 7H AH 7S
    2H QH 9S 2S KD JS 5S 6C
    9C 3C 6H JC TH KH 6S 7D
    8C AC 9H 5C TC TS AD 4D
    QS 3H 3S JH TD    8H 8S
       4H KS 6D 8D    JD
       QD 3D AS       KC
          2C          9D
          4S
          7C
</pre>
<p>Sample output:</p>

<pre>    : 4C 2H 9C 8C QS
    : 5H QH 3C AC 3H 4H QD
    : QC 9S 6H 9H 3S KS 3D 2C 4S 7C
    : 5D 2S JC 5C JH 6D AS
    : 2D KD TH TC TD 8D
    : 7H JS KH TS
    : AH 5S 6S AD 8H JD KC 9D
    : 7S 6C 7D 4D 8S
</pre>
<p>The columns are prefixed with a single optional &quot;Foundations:&quot; line followed by a single optional &quot;Freecells:&quot; line in fc-solve format.</p> <h2>OPTIONS</h2>
<p><b>-o</b> Specify an output filename.</p> <h2>SEE ALSO</h2>
<p><b>fc-solve</b> (6)</p>
<p>/usr/share/doc/freecell-solver-FCS_VERSION/board_gen/README</p> <h2>AUTHOR</h2>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p>
<p>Thanks to Manish Jain for inspiring this program.</p>
