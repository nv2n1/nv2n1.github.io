---

title: "psnup(1)"
name: "psnup"
section: "1"
letter: "p"
url: "/docs/linux/man/1-psnup/"
description: "psnup"
---

<p>psnup</p> <h2>SYNOPSIS</h2>
<pre><code>psnup [OPTION...] -NUMBER [INFILE [OUTFILE]]</code></pre><h2>DESCRIPTION</h2>
<p><b>psnup</b> uses <b>pstops</b> to impose multiple logical pages on to each physical sheet of paper.</p>
<p>Paper sizes can be given either as a name (see <b><a href="/docs/linux/man/1-paper/">paper</a>(1)</b>) or as <b>width</b>x<b>height</b> (see <b>psutils</b>(1) for the available units). Put multiple pages of a PostScript document on to one page.</p>

<dl> 
<dt><b>-NUMBER</b></dt> 
<dd>number of pages to impose on each output page  </dd> 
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
<dt><b>-m</b> <i>DIMENSION</i>, <b>--margin</b> <i>DIMENSION</i></dt> 
<dd>width of margin around each output page [default 0pt]; useful for thumbnail sheets, as the original page margins will be shrunk  </dd> 
<dt><b>-b</b> <i>DIMENSION</i>, <b>--border</b> <i>DIMENSION</i></dt> 
<dd>width of border around each input page  </dd> 
<dt><b>-d</b> <i>[DIMENSION]</i>, <b>--draw</b> <i>[DIMENSION]</i></dt> 
<dd>draw a line of given width (relative to original page) around each page [argument defaults to 1pt; default is no line; width is fixed for PDF]  </dd> 
<dt><b>-l</b>, <b>--rotatedleft</b></dt> 
<dd>input pages are rotated left 90 degrees  </dd> 
<dt><b>-r</b>, <b>--rotatedright</b></dt> 
<dd>input pages are rotated right 90 degrees  </dd> 
<dt><b>-f</b>, <b>--flip</b></dt> 
<dd>swap output pages' width and height  </dd> 
<dt><b>-c</b>, <b>--transpose</b></dt> 
<dd>swap columns and rows (column-major order)  </dd> 
<dt><b>-t</b> <i>NUMBER</i>, <b>--tolerance</b> <i>NUMBER</i></dt> 
<dd>maximum wasted area in square pt [default: 100000]  </dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>show program's version number and exit  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>don't show progress  </dd>
</dl> <h2>COMMENTS</h2>
<p>psnup aborts with an error if it cannot arrange the input pages so as to waste less than the given tolerance.</p>
<p>The output page size defaults to the input page size; if none is specified in the document or on the command line, the default given by the `paper' command is used.</p>
<p>The input page size defaults to the output page size.</p>
<p>In row-major order (the default), adjacent pages are placed in rows across the paper; in column-major order, they are placed in columns down the page.</p> <h2>EXAMPLES</h2>
<p>The potential use of this utility is varied but one particular use is in conjunction with <b><a href="/docs/linux/man/1-psbook/">psbook</a></b>(1). For example, using groff to create a PostScript document and lpr as the <small>UNIX</small> print spooler a typical command line might look like this:</p>
<p>groff -Tps -ms <i>file</i> | psbook | psnup -2 | lpr</p>
<p>where file is a 4 page document this command will result in a two page document printing two pages of <i>file</i> per page and rearranges the page order to match the input pages 4 and 1 on the first output page and pages 2 then 3 of the input document on the second output page.</p>
 <h2>AUTHOR</h2>
<pre>Reuben Thomas &lt;rrt@sc3d.org&gt;</pre>
