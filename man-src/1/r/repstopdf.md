---

title: "repstopdf(1)"
name: "repstopdf"
section: "1"
letter: "r"
url: "/docs/linux/man/1-repstopdf/"
description: "epstopdf, repstopdf – convert an EPS file to PDF"
---

<p>epstopdf, repstopdf – convert an EPS file to PDF</p> <h2>SYNOPSIS</h2>
<pre><code>epstopdf [options] [epsfile [pdffile.pdf]]</code></pre><h2>DESCRIPTION</h2>
<p><b>epstopdf</b> converts the input PostScript file to PDF, by default using Ghostscript.</p>
<p>In more detail: <b>epstopdf</b> transforms the Encapsulated PostScript file <i>epsfile</i> (or standard input) so that it is guaranteed to start at the 0,0 coordinate, and it sets a page size exactly corresponding to the BoundingBox. Thus, the result needs no cropping, and the PDF MediaBox is correct.</p>
<p>By default, the output name is the input name with any extension replaced by <b>.pdf</b>. An output name ending with .pdf can also be given as a second argument on the command line, or the <b>--outfile</b> (<b>-o</b>) option can be used with any name.</p>
<p>The output is PDF 1.5 by default. To change this, use, for example</p>
<pre>--gsopt=-dCompatibilityLevel=1.7</pre><p>(Until epstopdf 2.28 (released September 2018), the PDF version was whatever the underlying Ghostscript or other interpreter produced by default.)</p><p>PJL commands at the start of a file are removed. DOS EPS binary files (TN 5002) are supported. Seeking from a pipe is not supported.</p>
<p>If the bounding box in the input is incorrect, inevitably there will be resulting problems.</p> <h2>OPTIONS</h2>
<p>Options may start with either &quot;<b>-</b>&quot; or &quot;<b>--</b>&quot;, and may be unambiguously abbreviated. It is best to use the full option name in scripts to avoid possible collisions with new options in the future.</p>
<p>General script options:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>display version information and exit</dd> 
<dt><b>--outfile</b>=<i>file</i></dt> 
<dd>write result to <i>file</i>. If this option is not given, and <b>--nogs</b> or <b>--filter</b> is specified, write to standard output; otherwise, the default is to construct the output file name by replacing any extension in the input file with `.pdf'.</dd> 
<dt><b>--</b>[<b>no</b>]<b>debug</b></dt> 
<dd>write debugging info (default: false). For maximum output, use <b>--debug</b> as the first option.</dd> 
<dt><b>--</b>[<b>no</b>]<b>exact</b></dt> 
<dd>scan ExactBoundingBox (default: false).</dd> 
<dt><b>--</b>[<b>no</b>]<b>filter</b></dt> 
<dd>read standard input and (unless <b>--outfile</b> is given) write standard output (default: false).</dd> 
<dt><b>--</b>[<b>no</b>]<b>gs</b></dt> 
<dd>run Ghostscript (default: true). With <b>--nogs</b>, output (to standard output by default) the PostScript that would normally be converted; that is, the input PostScript as modified by <b>epstopdf</b>.</dd> 
<dt><b>--</b>[<b>no</b>]<b>hires</b></dt> 
<dd>scan HiresBoundingBox (default: false).</dd> 
<dt><b>--restricted</b>=<i>val</i></dt> 
<dd>turn on restricted mode (default: [true for repstopdf, else false]); this forbids the use of <b>--gscmd</b>, among other options, and imposes restrictions on the input and output file names according to the values of openin_any and openout_any (see the Web2c manual, https://tug.org/web2c). On Windows, the Ghostscript command is forced to be the TeX Live builtin gs, installed under <b>.../tlpkg/tlgs/bin/</b>.</dd>
</dl>
<p>Options for Ghostscript (more info below):</p>
<dl> 
<dt><b>--gscmd</b>=<i>val</i></dt> 
<dd>pipe output to <i>val</i> (default: [<b>gswin64c.exe</b> on 64-bit Windows, <b>gswin32c.exe</b> on 32-bit Windows, else <b>gs</b>])</dd> 
<dt><b>--gsopt</b>=<i>val</i></dt> 
<dd>include <i>val</i> as one argument in the gs command (can be repeated).</dd> 
<dt><b>--gsopts</b>=<i>val</i></dt> 
<dd>split <i>val</i> at whitespace and include each resulting word as an argument in the gs command (can be repeated).</dd> 
<dt><b>--autorotate</b>=<i>val</i></dt> 
<dd>set AutoRotatePages (default: None); recognized <i>val</i> choices: None, All, PageByPage. For EPS files, PageByPage is equivalent to All.</dd> 
<dt><b>--</b>[<b>no</b>]<b>compress</b></dt> 
<dd>use compression in the output (default: true); if turned off, passes <b>-dUseFlateCompression=false</b>.</dd> 
<dt><b>--device</b>=<i>dev</i></dt> 
<dd>use <b>-sDEVICE=</b><i>dev</i> (default: pdfwrite); not allowed in restricted mode.</dd> 
<dt><b>--</b>[<b>no</b>]<b>embed</b></dt> 
<dd>embed fonts (default: true); passes <b>-dMaxSubsetPct=100 -dSubsetFonts=true -dEmbedAllFonts=true.</b></dd> 
<dt><b>--</b>[<b>no</b>]<b>gray</b></dt> 
<dd>grayscale output (default: false); passes <b>-sColorConversionStrategy=Gray -dProcessColorModel=/DeviceGray.</b></dd> 
<dt><b>--pdfsettings</b>=<i>val</i></dt> 
<dd>use -dPDFSETTINGS=/<i>val</i> (default is `prepress' if <b>--embed</b>, else empty); recognized <i>val</i> choices: screen, ebook, printer, prepress, default.</dd> 
<dt><b>--</b>[<b>no</b>]<b>quiet</b></dt> 
<dd>use -q, a.k.a. -dQUIET (default: false).</dd> 
<dt><b>--res</b>=<i>dpi, dpi</i>x<i>dpi</i></dt> 
<dd>set image resolution (default: [use gs default]).</dd> 
<dt><b>--</b>[<b>no</b>]<b>safer</b></dt> 
<dd>use -d(NO)SAFER (default: true).</dd>
</dl>
<p>In addition to the specific options above, additional options to be used with gs can be specified with either or both of the two cumulative options <b>--gsopts</b> and <b>--gsopt.</b></p>
<p><b>--gsopts</b> takes a single string of options, which is split at whitespace; each resulting word then added to the gs command line individually.</p>
<p><b>--gsopt</b> adds its argument as a single option to the gs command line. It can be used multiple times to specify options separately. This form must be used if a gs option or its value contains whitespace.</p>
<p>In restricted mode, options are limited to those with names and values known to be safe. Some options taking booleans, integers or fixed names are allowed, those taking general strings are not.</p>
<p>In order to give a comprehensible error message, epstopdf checks whether kpsewhich and (the specified) gs are found in the current PATH, or executable if they are specified as absolute names.</p>
 <h2>EXAMPLES</h2>
<p>These examples all equivalently convert `test.eps' to `test.pdf':</p>
<pre>epstopdf test.eps
epstopdf test.eps test.pdf
cat test.eps | epstopdf --filter &gt;test.pdf
cat test.eps | epstopdf -f -o=test.pdf</pre>
<p>Example for using HiResBoundingBox instead of BoundingBox:</p>
<pre>epstopdf --hires test.eps</pre>
<p>Example for <b>epstopdf</b>'s attempt at correcting PostScript:</p>
<pre>epstopdf --nogs test.ps &gt;testcorr.ps</pre>
<p>In all cases, you can add <b>--debug</b> to see more about what <b>epstopdf</b> is doing. Use <b>--debug</b> as the first option for maximum output.</p> <h2>BUGS</h2>
<p>The case of &quot;%%BoundingBox: (atend)&quot; when input is not seekable (e.g., from a pipe) is not supported.</p>
<p>Report bugs in the program or this man page to tex-k@tug.org (https://lists.tug.org/tex-k). When reporting bugs, please include an input file and the command line options specified, so the problem can be reproduced.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gs/">gs</a></b>(1), <b>pdfcrop</b>(1).</p>
<p>The epstopdf LaTeX package, which automates running this script on the fly under LaTeX: https://ctan.org/pkg/epstopdf-pkg.</p> <h2>AUTHOR</h2>
<p>Originally written by Sebastian Rahtz, for Elsevier Science, with subsequent contributions from Thomas Esser, Gerben Wierda, Heiko Oberdiek, and many others. Currently maintained by Karl Berry.</p>
<p>Man page originally written by Jim Van Zandt.</p>
<p>epstopdf package page on CTAN: https://ctan.org/pkg/epstopdf.</p>
<p>epstopdf home page: https://tug.org/epstopdf.</p>
<p>You may freely use, modify and/or distribute this man page. The epstopdf script is released under the modified BSD license.</p>
<p>$Id: epstopdf.1 71121 2024-04-29 17:27:25Z karl $</p>
