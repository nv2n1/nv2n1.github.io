---
title: "gen-multiple-pysol-layouts(6)"
name: "gen-multiple-pysol-layouts"
section: "6"
letter: "g"
url: "/docs/linux/man/6-gen-multiple-pysol-layouts/"
description: "gen-multiple-pysol-layouts. – generate multiple PySol / MS initial solitaire deals."
---

<p>gen-multiple-pysol-layouts. – generate multiple PySol / MS initial solitaire deals.</p> <h2>SYNOPSIS</h2>
<pre><code>gen-multiple-pysol-layouts --dir=[dir] --prefix=[prefix] --suffix=[suf] [idxs...]</code></pre><h2>DESCRIPTION</h2>
<p>This program emits some starting PySol / Freecell Pro deals in separate files inside the target directory.</p>
<p>Some examples:</p>

<pre>    gen-multiple-pysol-layouts --dir foo/ --prefix &quot;&quot; --suffix .board --ms 24 42 100
    gen-multiple-pysol-layouts --dir foo/ --prefix &quot;&quot; --suffix .board --ms seq 1 32000
    gen-multiple-pysol-layouts --dir foo/ --prefix &quot;&quot; --suffix .board --ms read /path/to/indexes-file.txt
</pre>
<p>Generate Black Hole solitaire &lt;https://en.wikipedia.org/wiki/Black_Hole_%28solitaire%29&gt; PySol FC deals:</p>

<pre>    gen-multiple-pysol-layouts --game black_hole --dir foo/ --prefix &quot;&quot; --suffix .board seq 100000 200000
</pre> <h2>OPTIONS</h2>
<p>To be discussed.</p> <h2>SEE ALSO</h2>
<p><b>pi-make-microsoft-freecell-board</b> (6), <b>make_pysol_freecell_board.py</b> (6).</p>
<p>/usr/share/doc/freecell-solver-FCS_VERSION/board_gen/README</p> <h2>AUTHOR</h2>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p>
