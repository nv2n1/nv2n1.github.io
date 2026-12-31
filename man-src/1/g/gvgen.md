---

title: "gvgen(1)"
name: "gvgen"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gvgen/"
description: "gvgen – generate graphs"
---

<p>gvgen – generate graphs</p> <h2>SYNOPSIS</h2>
<pre><code>gvgen [ -dv? ] [ -in ] [ -cn ] [ -Cx,y ] [ -g[f]x,y ] [ -G[f]x,y ] [ -hn ] [ -kn ] [ -bx,y ] [ -Bx,y ] [ -mn ] [ -Mx,y ] [ -pn ] [ -rx,y ] [ -Rx ] [ -sn ] [ -Sn ] [ -Sn,d ] [ -tn ] [ -td,n ] [ -Tx,y ] [ -Tx,y,u,v ] [ -useed ] [ -wn ] [ -nprefix ] [ -Nname ] [ -ooutfile ]</code></pre><h2>DESCRIPTION</h2>
<p><b>gvgen</b> generates a variety of simple, regularly-structured abstract graphs.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-c</b><i> n</i></dt> 
<dd>Generate a cycle with <i>n</i> vertices and edges.</dd> 
<dt><b>-C</b><i> x,y</i></dt> 
<dd>Generate an <i>x</i> by <i>y</i> cylinder. This will have <i>x*y</i> vertices and <i>2*x*y - y</i> edges.</dd> 
<dt><b>-g</b><i> [<b>f</b>]x,y</i></dt> 
<dd>Generate an <i>x</i> by <i>y</i> grid. If <b>f</b> is given, the grid is folded, with an edge attaching each pair of opposing corner vertices. This will have <i>x*y</i> vertices and <i>2*x*y - y - x</i> edges if unfolded and <i>2*x*y - y - x + 2</i> edges if folded.</dd> 
<dt><b>-G</b><i> [<b>f</b>]x,y</i></dt> 
<dd>Generate an <i>x</i> by <i>y</i> partial grid. If <b>f</b> is given, the grid is folded, with an edge attaching each pair of opposing corner vertices. This will have <i>x*y</i> vertices.</dd> 
<dt><b>-h</b><i> n</i></dt> 
<dd>Generate a hypercube of degree <i>n</i>. This will have <i>2^n</i> vertices and <i>n*2^(n-1)</i> edges.</dd> 
<dt><b>-k</b><i> n</i></dt> 
<dd>Generate a complete graph on <i>n</i> vertices with <i>n*(n-1)/2</i> edges.</dd> 
<dt><b>-b</b><i> x,y</i></dt> 
<dd>Generate a complete <i>x</i> by <i>y</i> bipartite graph. This will have <i>x+y</i> vertices and <i>x*y</i> edges.</dd> 
<dt><b>-B</b><i> x,y</i></dt> 
<dd>Generate an <i>x</i> by <i>y</i> ball, i.e., an <i>x</i> by <i>y</i> cylinder with two &quot;cap&quot; nodes closing the ends. This will have <i>x*y + 2</i> vertices and <i>2*x*y + y</i> edges.</dd> 
<dt><b>-m</b><i> n</i></dt> 
<dd>Generate a triangular mesh with <i>n</i> vertices on a side. This will have <i>(n+1)*n/2</i> vertices and <i>3*(n-1)*n/2</i> edges.</dd> 
<dt><b>-M</b><i> x,y</i></dt> 
<dd>Generate an x by y Moebius strip. This will have <i>x*y</i> vertices and <i>2*x*y - y</i> edges.</dd> 
<dt><b>-p</b><i> n</i></dt> 
<dd>Generate a path on <i>n</i> vertices. This will have <i>n-1</i> edges.</dd> 
<dt><b>-r</b><i> x,y</i></dt> 
<dd>Generate a random graph. The number of vertices will be the largest value of the form <i>2^n-1</i> less than or equal to <i>x</i>. Larger values of <i>y</i> increase the density of the graph.</dd> 
<dt><b>-R</b><i> x</i></dt> 
<dd>Generate a random rooted tree on <i>x</i> vertices.</dd> 
<dt><b>-s</b><i> n</i></dt> 
<dd>Generate a star on <i>n</i> vertices. This will have <i>n-1</i> edges.</dd> 
<dt><b>-S</b><i> n</i></dt> 
<dd>Generate a Sierpinski graph of order <i>n</i>. This will have <i>3*(3^(n-1) + 1)/2</i> vertices and <i>3^n</i> edges.</dd> 
<dt><b>-S</b><i> n,d</i></dt> 
<dd>Generate a <i>d</i>-dimensional Sierpinski graph of order <i>n</i>. At present, <i>d</i> must be 2 or 3. For d equal to 3, there will be <i>4*(4^(n-1) + 1)/2</i> vertices and <i>6 * 4^(n-1)</i> edges.</dd> 
<dt><b>-t</b><i> n</i></dt> 
<dd>Generate a binary tree of height <i>n</i>. This will have <i>2^n-1</i> vertices and <i>2^n-2</i> edges.</dd> 
<dt><b>-t</b><i> h,n</i></dt> 
<dd>Generate a n-ary tree of height <i>h</i>.</dd> 
<dt><b>-T</b><i> x,y</i></dt> 
 
<dt><b>-T</b><i> x,y,u,v</i></dt> 
<dd>Generate an <i>x</i> by <i>y</i> torus. This will have <i>x*y</i> vertices and <i>2*x*y</i> edges. If <i>u</i> and <i>v</i> are given, they specify twists of that amount in the horizontal and vertical directions, respectively.</dd> 
<dt><b>-u</b><i> seed</i></dt> 
<dd>Specify the initial state for the random number generator. If this option is not given, the current time is used to derive a seed.</dd> 
<dt><b>-w</b><i> n</i></dt> 
<dd>Generate a path on <i>n</i> vertices. This will have <i>n-1</i> edges.</dd> 
<dt><b>-i</b><i> n</i></dt> 
<dd>Generate <i>n</i> graphs of the requested type. At present, only available if the <b>-R</b> flag is used.</dd> 
<dt><b>-n</b><i> prefix</i></dt> 
<dd>Normally, integers are used as node names. If <i>prefix</i> is specified, this will be prepended to the integer to create the name.</dd> 
<dt><b>-N</b><i> name</i></dt> 
<dd>Use <i>name</i> as the name of the graph. By default, the graph is anonymous.</dd> 
<dt><b>-o</b><i> outfile</i></dt> 
<dd>If specified, the generated graph is written into the file <i>outfile.</i> Otherwise, the graph is written to standard out.</dd> 
<dt><b>-d</b></dt> 
<dd>Make the generated graph directed.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose output.</dd> 
<dt><b>-?</b></dt> 
<dd>Print usage information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><b>gvgen</b> exits with 0 on successful completion, and exits with 1 if given an ill-formed or incorrect flag, or if the specified output file could not be opened.</p> <h2>AUTHOR</h2>
<p>Emden R. Gansner &lt;erg@research.att.com&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gc/">gc</a>(1), <a href="/docs/linux/man/1-acyclic/">acyclic</a>(1), <a href="/docs/linux/man/1-gvpr/">gvpr</a>(1), <a href="/docs/linux/man/1-gvcolor/">gvcolor</a>(1), <a href="/docs/linux/man/1-ccomps/">ccomps</a>(1), <a href="/docs/linux/man/1-sccmap/">sccmap</a>(1), <a href="/docs/linux/man/1-tred/">tred</a>(1), libgraph(3)</p>
