---

title: "gendesc(1)"
name: "gendesc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gendesc/"
description: "gendesc – gendesc documentation"
---

<p>gendesc – gendesc documentation</p> <dl> 
<dt><b>Manual section</b></dt> 
<dd>1</dd> 
<dt><b>Manual group</b></dt> 
<dd>LCOV 2.5</dd>
</dl><h2>NAME</h2> <dl> 
<dt><b>gendesc</b></dt> 
<dd>Generate a test case description file (internal application)</dd>
</dl><h2>SYNOPSIS</h2>
<dl> 
<dt><b>gendesc</b> [ <b>-h</b> | <b>--help</b> ] [ <b>-v</b> | <b>--version</b> ]</dt> 
<dd>[ <b>-o</b> | <b>--output-filename</b> <i>filename</i> ] <i>inputfile</i></dd>
</dl><h2>DESCRIPTION</h2>
<p>Convert plain text test case descriptions into a format as understood by <b>genhtml</b>. <i>inputfile</i> needs to observe the following format:</p>
<p>For each test case:</p> <ul> <li>one line containing the test case name beginning at the start of the line</li> <li>one or more lines containing the test case description indented with at least one whitespace character (tab or space)</li>
</ul><p><b>Example input file:</b></p> 
<pre>test01
    An example test case description.
    Description continued
test42
    Supposedly the answer to most of your questions
</pre>
<p>Note: valid test names can consist of letters, decimal digits and the underscore character ('_').</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a short help text, then exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print version number, then exit.</dd> 
<dt><b>-o</b> <i>filename</i>, <b>--output-filename</b> <i>filename</i></dt> 
<dd>Write description data to <i>filename</i>. <p>By default, output is written to STDOUT.</p> </dd>
</dl><h2>AUTHOR</h2>
<p>Peter Oberparleiter &lt;&lt;Peter.Oberparleiter@de.ibm.com&gt;&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-lcov/">lcov</a>(1) &lt;file://../man/lcov.1.html&gt;</b>, <b><a href="/docs/linux/man/1-genhtml/">genhtml</a>(1) &lt;file://../man/genhtml.1.html&gt;</b>, <b><a href="/docs/linux/man/1-geninfo/">geninfo</a>(1) &lt;file://../man/geninfo.1.html&gt;</b>, <b><a href="/docs/linux/man/1-genpng/">genpng</a>(1) &lt;file://../man/genpng.1.html&gt;</b>, <b><a href="/docs/linux/man/1-gcov/">gcov</a>(1) &lt;file://../man/gcov.1.html&gt;</b></p>
<p>&lt;https://github.com/linux-test-project/lcov&gt;</p> <h2>Copyright</h2>
<p>2024-2026, LCOV Project</p>
