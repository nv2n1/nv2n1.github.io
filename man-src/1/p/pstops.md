---

title: "pstops(1)"
name: "pstops"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pstops/"
description: "pstops"
---

<p>pstops</p> <h2>SYNOPSIS</h2>
<pre><code>pstops [OPTION...] [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p>Rearrange pages of a PDF or PostScript document. PostScript files should follow the Adobe Document Structuring Conventions.</p>
<p><i>Pstops</i> can be used to perform arbitrary re-arrangements of documents. For many tasks, it is simpler to use the other utilities in the PSUtils suite: see <b>psutils</b>(1).</p>

<dl> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b> <i>SPECS</i>, <b>--specs</b> <i>SPECS</i></dt> 
<dd>page specifications (see below)  </dd> 
<dt><b>-R</b> <i>PAGERANGE</i>, <b>--pages</b> <i>PAGERANGE</i></dt> 
<dd>select the given page ranges  </dd> 
<dt><b>-e</b>, <b>--even</b></dt> 
<dd>select even-numbered output pages  </dd> 
<dt><b>-o</b>, <b>--odd</b></dt> 
<dd>select odd-numbered output pages  </dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>reverse the order of the output pages  </dd> 
<dt><b>-p</b> <i>PAPER</i>, <b>--paper</b> <i>PAPER</i></dt> 
<dd>output paper name or dimensions (WIDTHxHEIGHT)  </dd> 
<dt><b>-P</b> <i>INPAPER</i>, <b>--inpaper</b> <i>INPAPER</i></dt> 
<dd>input paper name or dimensions (WIDTHxHEIGHT)  </dd> 
<dt><b>-d</b> <i>[DIMENSION]</i>, <b>--draw</b> <i>[DIMENSION]</i></dt> 
<dd>draw a line of given width (relative to original page) around each page [argument defaults to 1pt; default is no line; width is fixed for PDF]  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl> <h2>COMMENTS</h2>
<p>PAGES is a comma-separated list of pages and page ranges.</p>
<p>SPECS is a list of page specifications [default is &quot;0&quot;, which selects each page in its normal order].</p>
<p>Pagespecs have the following syntax:</p> <dl> 
<dt><i>pagespecs</i></dt> 
<dd>= [<i>modulo<b>:</b></i>]<i>specs</i></dd> 
<dt><i>specs</i></dt> 
<dd>= <i>spec</i>[<i><b>+</b>specs</i>|<i><b>,</b>specs</i>]</dd> 
<dt><i>spec</i></dt> 
<dd>= [<b>-</b>]<b><i>pageno</i></b>[<i>transform...</i>][<b>@<i>scale</i></b>][<b>(</b><i>xoff</i><b>,</b><i>yoff</i><b>)</b>]</dd> 
<dt><i>transform</i></dt> 
<dd>= <b>L</b>|<b>R</b>|<b>U</b>|<b>H</b>|<b>V</b></dd>
</dl> <p><i>modulo</i> is the number of pages in each block. The value of <i>modulo</i> should be greater than 0; the default value is 1.</p>
<p><i>specs</i> are the page specifications for the pages in each block. The value of the <i>pageno</i> in each <i>spec</i> should be between 0 (for the first page in the block) and <i>modulo</i>-1 (for the last page in each block) inclusive. If there is only one page specification, the <i>pageno</i> (0) may be omitted.</p>
<p>The optional dimensions <i>xoff</i> and <i>yoff</i> shift the page by the specified amount. <i>xoff</i> and <i>yoff</i> may either be lengths (see <b>psutils</b>(1)) or followed by <b>w</b> or <b>h</b> to indicate a multiple of the output page width or height.</p>
<p>The optional transformations <b>L</b>, <b>R</b>, <b>U</b>, <b>H</b>, and <b>V</b> rotate the page left, right, or upside-down around its lower left corner, and flip (mirror) the page horizontally or vertically respectively. The optional <i>scale</i> parameter scales the page by the factor specified. If the optional minus sign is specified, the page number is relative to the end of the document, instead of the start.</p>
<p>Pages whose <i>spec</i>s are separated by <b>+</b> will be merged into a single page; otherwise, they will remain as separate pages.</p>
<p>The shift, rotation, and scaling are applied to the PostScript transformation matrix in that order, regardless of the order in which they appear on the command line.</p>
<p>Paper size names are converted to dimensions using <b><a href="/docs/linux/man/1-paper/">paper</a></b>(1). The output page size, if set, is used (after scaling) to set the clipping path for each page.</p> <h2>EXAMPLES</h2>
<p>To put two A or B series pages (e.g. A4 or B5) on one sheet of paper, the pagespec to use is:</p>
<p> <br/> 2:0L@.7(1w,0)+1L@.7(1w,0.5h)</p>
<p> <br/> To select all of the odd pages in reverse order, use:</p>
<p> <br/> 2:-0</p>
<p> <br/> To re-arrange pages for printing 2-up booklets, use</p>
<p> <br/> 4:-3L@.7(1w,0h)+0L@.7(1w,0.5h)</p>
<p> <br/> for the front sides, and</p>
<p> <br/> 4:1L@.7(1w,0h)+-2L@.7(1w,0.5h)</p>
<p> <br/> for the reverse sides, or, for long-edge duplex printing, join the two specs thus:</p>
<p> <br/> 4:-3L@.7(1w,0h)+0L@.7(1w,0.5h),1L@.7(1w,0h)+-2L@.7(1w,0.5h)</p>
<p> <br/> For short-edge duplex, the incantation is:</p>
<p> <br/> 4:-3L@.7(1w,0h)+0L@.7(1w,0.5h),1R@.7(0w,0.5h)+-2R@.7(0w,1h)</p>

  <h2>BUGS</h2>
<p><b>pstops</b> does not accept all DSC comments. <br/>
</p>
