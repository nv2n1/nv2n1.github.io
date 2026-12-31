---

title: "psbook(1)"
name: "psbook"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psbook/"
description: "psbook"
---

<p>psbook</p> <h2>SYNOPSIS</h2>
<pre><code>psbook [OPTION...] [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>psbook</b> uses <b>pstops</b> to rearrange pages from a PDF or PostScript document into ‘signatures’ for printing books or booklets, creating a new file. A ‘signature’, often called a ‘section’ in bookbinding, is a series of sheets that are folded together to be stitched into the book's binding. Each sheet has two pages per side; the number of pages in a signature must therefore be a multiple of four. Extra blank sides will be added if the file does not contain a multiple of four pages.</p>
<p>The output should be printed 2-up (this can be achieved with <b><a href="/docs/linux/man/1-psnup/">psnup</a></b>(1)) and duplex, as for short-edge binding. Alternatively, the output of <b>psnup</b> can be passed through the following command:</p>
<p>pstops '2:0(0,0),1U(1w,1h)'</p>
<p>to rotate the verso page upside-down, and the result can be printed duplex as for long-edge binding. Rearrange pages in a PDF or PostScript document into signatures.</p>

<dl> 
<dt><b>INFILE</b></dt> 
<dd>`-' or no INFILE argument means standard input  </dd> 
<dt><b>OUTFILE</b></dt> 
<dd>`-' or no OUTFILE argument means standard output  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b> <i>SIGNATURE</i>, <b>--signature</b> <i>SIGNATURE</i></dt> 
<dd>number of pages per signature; 0 = all pages in one signature [default]; 1 = do not rearrange the pages; otherwise, a multiple of 4  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl> <h2>COMMENTS</h2>
<p>PAGES is a comma-separated list of pages and page ranges; see <a href="/docs/linux/man/1-pstops/">pstops</a>(1) for more details.</p>
 <h2>AUTHOR</h2>
<pre>Reuben Thomas &lt;rrt@sc3d.org&gt;</pre>
