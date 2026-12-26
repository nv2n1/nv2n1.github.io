---

title: "hp2ps(1)"
name: "hp2ps"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hp2ps/"
description: "hp2ps – convert a heap profile to a POSTSCRIPT graph"
---

<p>hp2ps – convert a heap profile to a POSTSCRIPT graph</p> <h2>SYNOPSIS</h2>
<pre><code>hp2ps [flags] [file][.hp]</code></pre><h2>DESCRIPTION</h2>
<p>The program <b>hp2ps</b> converts a heap profile stored in <i>file</i> into a POSTSCRIPT graph, sending the result to <i>file.ps.</i> By convention, files to be processed by <b>hp2ps</b> have a <i>.hp</i> extension. However, for compatibility with older versions of <b>hp2ps,</b> this extension can be omitted. If <i>file</i> is omitted entirely, then the program behaves as a filter.</p> <h2>OPTIONS</h2>
<p>The flags are:</p>
<dl> 
<dt><b>-d</b></dt> 
<dd>In order to make graphs more readable, <b>hp2ps</b> sorts the shaded bands for each identifier. The default sort ordering is for the bands with the largest area to be stacked on top of the smaller ones. The <b>-d</b> option causes rougher bands (those representing series of values with the largest standard deviations) to be stacked on top of smoother ones.</dd> 
<dt><b>-b</b></dt> 
<dd>Normally, <b>hp2ps</b> puts the title of the graph in a small box at the top of the page. However, if the JOB string is too long to fit in a small box (more than 35 characters), then <b>hp2ps</b> will choose to use a big box instead. The <b>-b</b> option forces <b>hp2ps</b> to use a big box.</dd> 
<dt><b>-e</b> <i>float</i>[in|mm|pt]</dt> 
<dd>Generate encapsulated POSTSCRIPT suitable for inclusion in LaTeX documents. Usually, the POSTSCRIPT graph is drawn in landscape mode in an area 9 inches wide by 6 inches high, and <b>hp2ps</b> arranges for this area to be approximately centered on a sheet of a4 paper. This format is convenient of studying the graph in detail, but it is unsuitable for inclusion in LaTeX documents. The <b>-e</b> option causes the graph to be drawn in portrait mode, with <i>float</i> specifying the width in inches, millimetres or points (the default). The resulting POSTSCRIPT file conforms to the <i>Encapsulated Post Script</i> (EPS) convention, and it can be included in a LaTeX document using Rokicki's dvi-to-POSTSCRIPT converter <b>dvips.</b> <b>hp2ps</b> requires the width to exceed 2 inches.</dd> 
<dt><b>-g</b></dt> 
<dd>Create output suitable for the <b>gs</b> POSTSCRIPT previewer (or similar). In this case the graph is printed in portrait mode without scaling. The output is unsuitable for a laser printer.</dd> 
<dt><b>-p</b></dt> 
<dd>Use previous parameters. By default, the POSTSCRIPT graph is automatically scaled both horizontally and vertically so that it fills the page. However, when preparing a series of graphs for use in a presentation, it is often useful to draw a new graph using the same scale, shading and ordering as a previous one. The <b>-p</b> flag causes the graph to be drawn using the parameters determined by a previous run of <b>hp2ps</b> on <i>file.</i></dd> 
<dt><b>-s</b></dt> 
<dd>Use a small box for the title.</dd> 
<dt><b>-y</b></dt> 
<dd>Draw the graph in the traditional York style, ignoring marks.</dd> 
<dt><b>-c</b></dt> 
<dd>Use colours in the rendering of the graphs.</dd> 
<dt><b>-?</b></dt> 
<dd>Print out usage information.</dd>
</dl> <h2>INPUT FORMAT</h2>
<p>The format of a heap profile is best described by example:</p>
 <pre>JOB &quot;a.out -p&quot;
DATE &quot;Fri Apr 17 11:43:45 1992&quot;
SAMPLE_UNIT &quot;seconds&quot;
VALUE_UNIT &quot;bytes&quot;
BEGIN_SAMPLE 0.00
  SYSTEM 24
END_SAMPLE 0.00
BEGIN_SAMPLE 1.00
  elim 180
  insert 24
  intersect 12
  disin 60
  main 12
  reduce 20
  SYSTEM 12
END_SAMPLE 1.00
MARK 1.50
MARK 1.75
MARK 1.80
BEGIN_SAMPLE 2.00
  elim 192
  insert 24
  intersect 12
  disin 84
  main 12
  SYSTEM 24
END_SAMPLE 2.00
BEGIN_SAMPLE 2.82 
END_SAMPLE 2.82 
</pre>  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-dvips/">dvips</a>(1), <a href="/docs/linux/man/1-latex/">latex</a>(1), hbchp (1), lmlchp(1) <br/> C. Runciman and D. Wakeling, <i>Heap Profiling for Lazy Functional Languages, YCS-172, University of York, 1992</i></p> <h2>NOTES</h2>
<p>POSTSCRIPT is a registered trademark of Adobe Systems Incorporated.</p> <h2>AUTHOR</h2>
<p>David Wakeling of the University of York.</p>
