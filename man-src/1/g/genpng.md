---

title: "genpng(1)"
name: "genpng"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genpng/"
description: "genpng – genpng documentation"
---

<p>genpng – genpng documentation</p> <h2>NAME</h2> <dl> 
<dt><b>genpng</b></dt> 
<dd>Generate an overview image from a source file (internal tool)</dd>
</dl><dl> 
<dt><b>Manual section</b></dt> 
<dd>1</dd> 
<dt><b>Manual group</b></dt> 
<dd>LCOV 2.0</dd> 
<dt><b>Date</b></dt> 
<dd>2026-08-03</dd>
</dl><h2>SYNOPSIS</h2>
<pre><code>genpng [ -h | --help ]
 [ -v | --version ]
 [ -t | --tab-size *tabsize* ]
 [ -w | --width *width* ]
 [ -d | --dark-mode ]
 [ -o | --output-filename *output-filename* ]
 source-file</code></pre><h2>DESCRIPTION</h2>
<p><b>genpng</b> creates an overview image for a given source code file of either plain text or .gcov file format.</p>
<p>Note that the <i>GD.pm</i> Perl module has to be installed for this script to work (it may be obtained from &lt;http://www.cpan.org&gt;).</p>
<p>Note also that <b>genpng</b> is called from within <b>genhtml</b> so that there is usually no need to call it directly.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short help text, then exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version number, then exit.</dd> 
<dt><b>-t</b> <i>tab-size</i>, <b>--tab-size</b> <i>tab-size</i></dt> 
<dd>Use <i>tab-size</i> spaces in place of tab. <p>All occurrences of tabulator signs in the source code file will be replaced by the number of spaces defined by <i>tab-size</i> (default is 4).</p> </dd> 
<dt><b>-w</b> <i>width</i>, <b>--width</b> <i>width</i></dt> 
<dd>Set width of output image to <i>width</i> pixel. <p>The resulting image will be exactly <i>width</i> pixel wide (default is 80).</p> <p>Note that source code lines which are longer than <i>width</i> will be truncated.</p> </dd> 
<dt><b>-d</b>, <b>--dark-mode</b></dt> 
<dd>Use a light-display-on-dark-background color scheme rather than the default dark-display-on-light-background.</dd> 
<dt><b>-o</b> <i>filename</i>, <b>--output-filename</b> <i>filename</i></dt> 
<dd>Write image to <i>filename</i>. <p>Specify a name for the resulting image file (default is <i>source-file</i>.png).</p> </dd>
</dl><h2>AUTHOR</h2>
<p>Peter Oberparleiter &lt;&lt;Peter.Oberparleiter@de.ibm.com&gt;&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b>, <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>, <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gendesc/">gendesc</a>(1) &lt;file://../man/gendesc.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b></p>
<p>&lt;https://github.com/linux-test-project/lcov&gt;</p> <h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
