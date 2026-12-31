---

title: "cxxtestgen(1)"
name: "cxxtestgen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxxtestgen/"
description: "cxxtestgen – performs test discovery to create a CxxTest test runner"
---

<p>cxxtestgen – performs test discovery to create a CxxTest test runner</p> <h2>SYNOPSIS</h2>
<pre><code>cxxtestgen [options] [&lt;filename&gt; ...]</code></pre><h2>DESCRIPTION</h2>
<p>The cxxtestgen command processes C++ header files to perform test discovery, and then it creates files for the CxxTest test runner.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>show this help message and exit</p>
<p><b>--version</b></p>
<p>Write the CxxTest version.</p>
<p><b>-o, --output</b>=<i>NAME</i></p>
<p>Write output to file NAME.</p>
<p><b>-w, --world</b></p>
<p>The label of the tests, used to name the XML results.</p>
<p><b>--include</b>=<i>HEADER</i></p>
<p>Include file HEADER in the test runner before other headers.</p>
<p><b>--abort-on-fail</b></p>
<p>Abort tests on failed asserts (like xUnit).</p>
<p><b>--main</b></p>
<p>Specify an alternative name for the main() function.</p>
<p><b>--headers</b></p>
<p>Specify a filename that contains a list of header files that are processed to generate a test runner.</p>
<p><b>--runner</b>=<i>CLASS</i></p>
<p>Create a test runner that processes test events using the class CxxTest::CLASS.</p>
<p><b>--gui</b>=<i>CLASS</i></p>
<p>Create a GUI test runner that processes test events using the class CxxTest::CLASS. (deprecated)</p>
<p><b>--error-printer</b></p>
<p>Create a test runner using the ErrorPrinter class, and allow the use of the standard library.</p>
<p><b>--xunit-printer</b></p>
<p>Create a test runner using the XUnitPrinter class.</p>
<p><b>--xunit-file</b></p>
<p>The file to which the XML summary is written for test runners using the XUnitPrinter class. The default XML filename is TEST-&lt;world&gt;.xml, where &lt;world&gt; is the value of the --world option. (default: cxxtest)</p>
<p><b>--have-std</b></p>
<p>Use the standard library (even if not found in tests).</p>
<p><b>--no-std</b></p>
<p>Do not use standard library (even if found in tests).</p>
<p><b>--have-eh</b></p>
<p>Use exception handling (even if not found in tests).</p>
<p><b>--no-eh</b></p>
<p>Do not use exception handling (even if found in tests).</p>
<p><b>--longlong</b>=<i>TYPE</i></p>
<p>Use TYPE as for long long integers. (default: not supported)</p>
<p><b>--no-static-init</b></p>
<p>Do not rely on static initialization in the test runner.</p>
<p><b>--template</b>=<i>TEMPLATE</i></p>
<p>Generate the test runner using file TEMPLATE to define a template.</p>
<p><b>--root</b></p>
<p>Write the main() function and global data for a test runner.</p>
<p><b>--part</b></p>
<p>Write the tester classes for a test runner.</p>
<p><b>-f, --fog-parser</b></p>
<p>Use new FOG C++ parser (disabled)</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Failure (syntax or usage error; configuration error; document processing failure; unexpected error).</p> <h2>BUGS</h2>
<p>See the CxxTest Home Page for the link to the CxxTest ticket repository.</p> <h2>AUTHOR</h2>
<p>CxxTest was originally written by Erez Volk. Many people have contributed to it.</p> <h2>RESOURCES</h2>
<p>Home page: http://cxxtest.com/</p>
<p>CxxTest User Guide: http://cxxtest.com/cxxtest/doc/guide.html</p> <h2>COPYING</h2>
<p>Copyright (c) 2008 Sandia Corporation. This software is distributed under the Lesser GNU General Public License (LGPL) v3</p>
