---
title: "lrcalc(1)"
name: "lrcalc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lrcalc/"
description: "lrcalc – Calculate with Littlewood-Richardson coefficients"
---

<p>lrcalc – Calculate with Littlewood-Richardson coefficients</p> <h2>SYNOPSIS</h2>
<pre><code>lrcalc coprod [-a] part
lrcalc lrcoef outer - inner1 - inner2
lrcalc lrtab [-r rows] outer / inner
lrcalc mult [-mz] [-r rows] [-q rows,cols] [-f rows,level] part1 - part2
lrcalc skew [-m] [-r rows] outer / inner</code></pre><h2>coprod - Calculate coproducts in the ring of symmetric functions</h2>
<p><b>DESCRIPTION</b></p>
<p>The command &quot;<b>lrcalc</b> <i>coprod</i> <i>z</i>&quot; lists all pairs of partitions x and y for which the Littlewood-Richardson coefficient c^z_{x,y} is non-zero, with that coefficient in front.</p><p><b>OPTIONS</b></p><dl> 
<dt><b>-a</b></dt> 
<dd>not documented</dd>
</dl><p><b>EXAMPLE</b></p><p>% lrcalc coprod 3 2 1
<br/>
1 (3, 1) (2)
<br/>
1 (2, 2) (1, 1)
<br/>
1 (3, 1) (1, 1)
<br/>
1 (2, 1) (3)
<br/>
2 (2, 1) (2, 1)
<br/>
1 (2, 2, 1) (1)
<br/>
1 (3, 2, 1) ()
<br/>
1 (3, 2) (1)
<br/>
1 (2, 1, 1) (2)
<br/>
1 (3, 1, 1) (1)
<br/>
1 (1, 1, 1) (2, 1)
<br/>
1 (2, 1, 1) (1, 1)
<br/>
1 (2, 2) (2)</p> <h2>lrcoef - Compute a single Littlewood-Richardson coefficient</h2>
<p><b>DESCRIPTION</b></p>
<p>The command &quot;<b>lrcalc</b> <i>lrcoef</i> <i>z</i> <b>-</b> <i>x</i> <b>-</b> <i>y</i>&quot; computes the Littlewood-Richardson coefficient c^z_{x,y} which is the coefficient of the Schur function s_z in the product s_x * s_y.</p><p><b>EXAMPLE</b></p><p>% lrcalc lrcoef 3 2 1 - 2 1 - 2 1
<br/>
2</p> <h2>lrtab</h2>
<p>not documented</p> <h2>mult - Expand a product of two Schur functions in the basis of Schur functions</h2>
<p><b>DESCRIPTION</b></p>
<p>The command &quot;<b>lrcalc</b> <i>mult</i> <i>x</i> <b>-</b> <i>y</i>&quot; lists all partitions z for which the Littlewood-Richardson coefficient c^z_{x,y} is non-zero, with that coefficient in front.</p><p><b>OPTIONS</b></p><dl> 
<dt><b>-mz</b></dt> 
<dd>not documented</dd> 
<dt><b>-r</b> <i>rows</i></dt> 
<dd>not documented</dd> 
<dt><b>-q</b> <i>rows</i>,<i>cols</i></dt> 
<dd>Calculates quantum coefficients. Experimental feature.</dd> 
<dt><b>-f</b> <i>rows</i>,<i>level</i></dt> 
<dd>Calculates fusion coefficients. Experimental feature.</dd>
</dl><p><b>EXAMPLES</b></p><p>% lrcalc mult 2 1 - 2 1
<br/>
1 (3, 3)
<br/>
1 (4, 2)
<br/>
1 (2, 2, 1, 1)
<br/>
1 (2, 2, 2)
<br/>
2 (3, 2, 1)
<br/>
1 (4, 1, 1)
<br/>
1 (3, 1, 1, 1)</p><p>% lrcalc mult -f 3,2 3 2 1 - 3 2 1 <br/> 1 (4, 4, 4) <br/> 1 (5, 4, 3)</p>
<p>% lrcalc mult -q 3,2 3 2 1 - 3 2 1 <br/> 1 (2) <br/> 1 (1, 1)</p> <h2>skew - Expand a skew Schur function in the basis of Schur functions</h2>
<p><b>DESCRIPTION</b></p>
<p>The command &quot;<b>lrcalc</b> <i>skew</i> <i>z</i> <b>/</b> <i>x</i>&quot; lists all partitions y for which the Littlewood-Richardson coefficient c^z_{x,y} is non-zero, with that coefficient in front.</p><p><b>OPTIONS</b></p><dl> 
<dt><b>-m</b></dt> 
<dd>not documented</dd> 
<dt><b>-r</b> <i>rows</i></dt> 
<dd>not documented</dd>
</dl><p><b>EXAMPLE</b></p><p>% lrcalc skew 3 2 1 / 2 1
<br/>
1 (3)
<br/>
2 (2, 1)
<br/>
1 (1, 1, 1)</p> <h2>AUTHOR</h2>
<p>Anders S. Buch &lt;asbuch at math rutgers edu&gt;</p> <h2>MANPAGE AUTHOR</h2>
<p>Tobias Hansen &lt;thansen at debian dot org&gt;</p>
