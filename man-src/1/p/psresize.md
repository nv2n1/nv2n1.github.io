---

title: "psresize(1)"
name: "psresize"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psresize/"
description: "psresize"
---

<p>psresize</p> <h2>SYNOPSIS</h2>
<pre><code>psresize [OPTION...] [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>psresize</b> uses <b>psnup</b> to change the page size of a document, scaling and centering it appropriately. See <b>psutils</b>(1) for the available units. Change the page size of a PDF or PostScript document.</p>

<dl> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p</b> <i>PAPER</i>, <b>--paper</b> <i>PAPER</i></dt> 
<dd>output paper name or dimensions (WIDTHxHEIGHT)  </dd> 
<dt><b>-P</b> <i>INPAPER</i>, <b>--inpaper</b> <i>INPAPER</i></dt> 
<dd>input paper name or dimensions (WIDTHxHEIGHT)  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl> <h2>COMMENTS</h2>
<p>PAGES is a comma-separated list of pages and page ranges; see <a href="/docs/linux/man/1-pstops/">pstops</a>(1) for more details.</p>
 <h2>EXAMPLES</h2>
<p>The following command converts a document from A4 size to US Letter paper:</p>
<p>psresize -PA4 -pletter in.pdf out.pdf</p>
 <h2>AUTHOR</h2>
<pre>Reuben Thomas &lt;rrt@sc3d.org&gt;</pre>
