---

title: "testsolv(1)"
name: "testsolv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-testsolv/"
description: "testsolv – run a libsolv testcase through the solver"
---

<p>testsolv – run a libsolv testcase through the solver</p> <h2>SYNOPSIS</h2>
<pre><code>testsolv [OPTIONS] TESTCASE</code></pre><h2>DESCRIPTION</h2>
<p>The testsolv tools can be used to run a testcase. Testcases can either be manually created to test specific features, or they can be written by libsolv’s testcase_write function. This is useful to evaluate bug reports about the solver.</p>
<p><b>-v</b></p>
<p>Increase the debug level of the solver. This option can be specified multiple times to further increase the amount of debug data.</p>
<p><b>-r</b></p>
<p>Write the output in testcase format instead of human readable text. The output can then be used in the result section of the test case. If the <b>-r</b> option is given twice, the output is formatted for verbatim inclusion.</p>
<p><b>-l</b> <i>PKGSPEC</i></p>
<p>Instead of running the solver, list packages in the repositories.</p>
<p><b>-s</b> <i>SOLUTIONSPEC</i></p>
<p>This is used in the solver test suite to test the calculated solutions to encountered problems.</p> <h2>AUTHOR</h2>
<p>Michael Schroeder &lt;mls@suse.de&gt;</p>
