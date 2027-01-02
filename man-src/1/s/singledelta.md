---
title: "singledelta(1)"
name: "singledelta"
section: "1"
letter: "s"
url: "/docs/linux/man/1-singledelta/"
description: "singledelta – heuristic minimizer of interesting files"
---

<p>singledelta – heuristic minimizer of interesting files</p> <h2>SYNOPSIS</h2>
<pre><code>singledelta -test=test-script [options] [initial-file]</code></pre><h2>DESCRIPTION</h2>
<p>Delta assists you in minimizing &quot;interesting&quot; files subject to a test of their interestingness. A common such situation is when attempting to isolate a small failure-inducing substring of a large input that causes your program to exhibit a bug.</p>
<p>You supply <b>singledelta</b> with</p>
<ul> <li>a test shell script which decides if its input file is &quot;interesting&quot; (<i>test-script</i>) and</li> <li>an initial interesting input file (<i>initial-file</i> or standard input).</li>
</ul>
<p>Delta uses heuristics to find a sub-file of your input file that is still &quot;interesting&quot; according to your test.</p>
<p>Delta has a notion of the granularity of the file: the smallest atomic elements of which the file is seen as a sequence. The default is the line granularity: in this mode, delta will attempt to delete entire lines, but will never try deleting a smaller element than that. You can filter a program through <b>topformflat</b>(1) to produce a file where the line-granularity only goes to a specified nesting depth (if your file is in a nested language). <b>multidelta</b>(1) does this for you.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-test</b>=<i>test-script</i></dt> 
<dd>Use <i>test-script</i> as the test program. This option is mandatory. <p>The test program accepts a single argument, the name of the candidate file to test. It is run within a directory containing only that file, and it can make temporary files/directories in that directory. It should return zero for a candidate that exhibits the desired property, and nonzero for one that does not.</p> </dd> 
<dt><b>-suffix</b>=<i>suffix</i></dt> 
<dd>Set filename suffix to <i>suffix</i>. The default is &quot;.c&quot;.</dd> 
<dt><b>-dump_input</b></dt> 
<dd>Dump the contents of the initial file after reading it.</dd> 
<dt><b>-cp_minimal</b>=<i>file</i></dt> 
<dd>Copy the minimal successful test to <i>file</i>.</dd> 
<dt><b>-granularity</b>=<b>line</b></dt> 
<dd>Use lines as the granularity. This is the default.</dd> 
<dt><b>-granularity</b>=<b>top_form</b></dt> 
<dd>Use C top-level forms as the granularity. This currently only works with CIL output.</dd> 
<dt><b>-log</b>=<i>file</i></dt> 
<dd>Log main events to <i>file</i>.</dd> 
<dt><b>-quiet</b></dt> 
<dd>Do not produce any output.</dd> 
<dt><b>-verbose</b></dt> 
<dd>Produce more verbose output.</dd> 
<dt><b>-in_place</b></dt> 
<dd>Overwrite <i>initial-file</i> with inputs.</dd> 
<dt><b>-help</b></dt> 
<dd>Print out usage information.</dd>
</dl> <h2>NOTES</h2>
<p>The name <b>singledelta</b> is Debian-specific. The upstream name of this program is simply <b>delta</b>.</p> <h2>SEE ALSO</h2>
<p><b>multidelta</b>(1), <b>topformflat</b>(1)</p>
<p>Delta Debugging project &lt;http://www.st.cs.uni-sb.de/dd/&gt;</p>
