---
title: "multidelta(1)"
name: "multidelta"
section: "1"
letter: "m"
url: "/docs/linux/man/1-multidelta/"
description: "multidelta – heuristic minimizer of interesting files"
---

<p>multidelta – heuristic minimizer of interesting files</p> <h2>SYNOPSIS</h2>
<pre><code>multidelta [options] test-script initial-file [initial-file...]</code></pre><h2>DESCRIPTION</h2>
<p>Delta assists you in minimizing &quot;interesting&quot; files subject to a test of their interestingness. A common such situation is when attempting to isolate a small failure-inducing substring of a large input that causes your program to exhibit a bug.</p>
<p>You supply <b>multidelta</b> with</p>
<ul> <li>a test shell script which decides if the input files are &quot;interesting&quot; (<i>test-script</i>) and</li> <li>an initial set of input files.</li>
</ul>
<p>When the script is run with a source file as an argument, it should do any single-file integrity checks on that file. Then, it should proceed to check the entire build, on the assumption that all other files have already passed their integrity checks.</p>
<p>When the script is run with no arguments, it should check integrity of all files and then check the build.</p>
<p>So that the script does not need to have the list of input files hard-coded in, the environment variable &quot;multidelta_all_files&quot; is always set to a space-separated list of the filenames no matter how the script is run.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-level</b>=<i>n</i></dt> 
<dd>When <b>topformflatten</b>(1)ing, flatten to level <i>n</i>. The default is 0.</dd> 
<dt><b>-u</b></dt> 
<dd>Undo the last invocation, by copying the <i>*.bak</i> files onto the original copies.</dd> 
<dt><b>-cpp</b></dt> 
<dd>Before flattening run the source through the <b><a href="/docs/linux/man/1-cpp/">cpp</a></b>(1) preprocessor.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>singledelta</b>(1), <b>topformflat</b>(1)</p>
<p>Delta Debugging project &lt;http://www.st.cs.uni-sb.de/dd/&gt;</p>
