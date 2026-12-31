---

title: "psselect(1)"
name: "psselect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psselect/"
description: "psselect"
---

<p>psselect</p> <h2>SYNOPSIS</h2>
<pre><code>psselect [OPTION...] [PAGES] [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>psselect</b> calls <b>pstops</b> to do the rearrangement. Select pages from a PDF or PostScript document.</p>

<dl> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-R</b> <i>PAGES</i>, <b>-p</b> <i>PAGES</i>, <b>--pages</b> <i>PAGES</i></dt> 
<dd>select the given page ranges  </dd> 
<dt><b>-e</b>, <b>--even</b></dt> 
<dd>select even-numbered output pages  </dd> 
<dt><b>-o</b>, <b>--odd</b></dt> 
<dd>select odd-numbered output pages  </dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>reverse the order of the output pages  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl> <h2>COMMENTS</h2>
<p>PAGES is a comma-separated list of pages and page ranges; see <a href="/docs/linux/man/1-pstops/">pstops</a>(1) for more details.</p>
 <h2>AUTHOR</h2>
<pre>Reuben Thomas &lt;rrt@sc3d.org&gt;</pre>
