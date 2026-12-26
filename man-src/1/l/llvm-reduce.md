---
title: "llvm-reduce(1)"
name: "llvm-reduce"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-reduce/"
description: "llvm-reduce – LLVM automatic testcase reducer."
---

<p>llvm-reduce – LLVM automatic testcase reducer.</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-reduce [options] [input…]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-reduce</b> tool project that can be used for reducing the size of LLVM test cases. It works by removing redundant or unnecessary code from LLVM test cases while still preserving their ability to detect bugs.</p>
<p>If <b>input</b> is “<b>-</b>”, <b>llvm-reduce</b> reads from standard input. Otherwise, it will read from the specified <b>filenames</b>.</p>
<p>LLVM-Reduce is a useful tool for reducing the size and complexity of LLVM test cases, making it easier to identify and debug issues in the LLVM compiler infrastructure.</p> <h2>GENERIC OPTIONS</h2> <dl> 
<dt><b>--help</b></dt> 
<dd>Display available options (–help-hidden for more).</dd>
</dl><dl> 
<dt><b>--abort-on-invalid-reduction</b></dt> 
<dd>Abort if any reduction results in invalid IR</dd>
</dl><dl> 
<dt><b>--in-place</b></dt> 
<dd>WARNING: This option will replace your input file with the reduced version!</dd>
</dl><dl> 
<dt><b>--ir-passes=&lt;string&gt;</b></dt> 
<dd>A textual description of the pass pipeline, same as what’s passed to <i>opt -passes</i>.</dd>
</dl><dl> 
<dt><b>-j &lt;uint&gt;</b></dt> 
<dd>Maximum number of threads to use to process chunks. Set to 1 to disable parallelism.</dd>
</dl><dl> 
<dt><b>--max-pass-iterations=&lt;int&gt;</b></dt> 
<dd>Maximum number of times to run the full set of delta passes (default=5).</dd>
</dl><dl> 
<dt><b>--mtriple=&lt;string&gt;</b></dt> 
<dd>Set the target triple.</dd>
</dl><dl> 
<dt><b>--preserve-debug-environment</b></dt> 
<dd>Don’t disable features used for crash debugging (crash reports, llvm-symbolizer and core dumps)</dd>
</dl><dl> 
<dt><b>--print-delta-passes</b></dt> 
<dd>Print list of delta passes, passable to –delta-passes as a comma separated liste.</dd>
</dl><dl> 
<dt><b>--skip-delta-passes=&lt;string&gt;</b></dt> 
<dd>Delta passes to not run, separated by commas. By default, run all delta passes.</dd>
</dl><dl> 
<dt><b>--starting-granularity-level=&lt;uint&gt;</b></dt> 
<dd>Number of times to divide chunks prior to first test. <p>Note : Granularity refers to the level of detail at which the reduction process operates. A lower granularity means that the reduction process operates at a more coarse-grained level, while a higher granularity means that it operates at a more fine-grained level.</p> </dd>
</dl><dl> 
<dt><b>--test=&lt;string&gt;</b></dt> 
<dd>Name of the interesting-ness test to be run.</dd>
</dl><dl> 
<dt><b>--test-arg=&lt;string&gt;</b></dt> 
<dd>Arguments passed onto the interesting-ness test.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Print extra debugging information.</dd>
</dl><dl> 
<dt><b>--write-tmp-files-as-bitcode</b></dt> 
<dd>Always write temporary files as bitcode instead of textual IR.</dd>
</dl><dl> 
<dt><b>-x={ir|mir}</b></dt> 
<dd>Input language as ir or mir.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>llvm-reduce</b> returns 0 under normal operation. It returns a non-zero exit code if there were any errors. Returns 2 if the interestingness test reported the initial input was not interesting.</p> <h2>EXAMPLE</h2>
<p><b>llvm-reduce</b> can be used to simplify a test that causes a compiler crash.</p>
<p>For example, let’s assume that <i>opt</i> is crashing on the IR file <i>test.ll</i> with error message <i>Assertion failed at line 1234 of</i> <i>WhateverFile.cpp</i>, when running at <i>-O2</i>.</p>
<p>The test case of <i>test.ll</i> can be reduced by invoking the following command:</p> 
<pre>$(LLVM_BUILD_FOLDER)/bin/llvm-reduce --test=script.sh &lt;path to&gt;/test.ll
</pre>
<p>The shell script passed to the option <i>test</i> consists of the following:</p> 
<pre>$(LLVM_BUILD_FOLDER)/bin/opt -O2 -disable-output $1 \
  |&amp; grep &quot;Assertion failed at line 1234 of WhateverFile.cpp&quot;
</pre>
<p>(In this script, <i>grep</i> exits with 0 if it finds the string and that becomes the whole script’s status.)</p>
<p>This example can be generalized to other tools that process IR files, for example <i>llc</i>.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
