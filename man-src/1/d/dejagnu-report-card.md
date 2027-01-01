---
title: "dejagnu-report-card(1)"
name: "dejagnu-report-card"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dejagnu-report-card/"
description: "dejagnu report card – summarize results from testing multiple tools"
---

<p><code>dejagnu report card</code> – summarize results from testing multiple tools</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dejagnu report card</code></td> <td>[⟨<var>option</var>⟩ | ⟨<var>tool</var>⟩ | ⟨<var>file</var>⟩] ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>dejagnu report card</code> command displays results from testing multiple tools in a tabular format. The produced table lists, for each tool (and if multiple passes were run, each pass) the number of tests passed, failed, unsupported, unresolved, and untested. Tests that are expected to fail are counted in separate columns from tests expected to pass, but &quot;known&quot; failures and &quot;expected&quot; failures are summarized together. If a test generated warnings or errors, a tag ‘<code>!W!</code>’ or ‘<code>!E!</code>’ is appended at the end of the relevant line.</p>
<p>Aside from options, the argument list may include tool or file names. The <code>dejagnu report card</code> command prefers to read DejaGnu summary files and will translate names accordingly:</p>
<dl> 
<dt>*.sum</dt> 
<dd>Used as-is.</dd> 
<dt>*.log</dt> 
<dd>Rewritten to *.sum with the same stem.</dd> 
<dt>*.</dt> 
<dd>The string sum is appended to select a summary file. This processing is done for convenience when using Readline file name completion in a shell, which will complete to the dot.</dd> 
<dt>*</dt> 
<dd>Taken as a tool name; .sum is appended.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Emit additional output describing the operation of <code>dejagnu report card</code> itself.</dd>
</dl> <h2>FILES</h2>
<p>The <code>dejagnu report card</code> command produces its output by reading the summary files produced by DejaGnu and counting &quot;PASS&quot;, &quot;FAIL&quot;, etc.</p>
<p>If no names are given as arguments, all files matching *.sum in the current directory are read.</p> <h2>EXAMPLES</h2> <h3>A simple example from DejaGnu's own testsuite</h3> <pre>$ dejagnu report card
             __________________________________________________
            /    PASS   FAIL  ?PASS  ?FAIL  UNSUP  UNRES UNTEST
            |--------------------------------------------------
  launcher  |      52      0      0      0      0      0      0
libdejagnu  |       5      0      0      0      0      0      0
   runtest  |     135      0      0      0      0      0      0
            |--------------------------------------------------
            |     192      0      0      0      0      0      0
            \__________________________________________________</pre> <p>Three tools were tested, with a total of 192 tests, all expected to pass. In this example, all tests did pass, so all other columns are zero. The ‘<code>?PASS</code>’ and ‘<code>?FAIL</code>’ columns count tests known or expected to fail that either unexpectedly passed or failed as expected. The remaining three columns count the exceptional results for unsupported tests, unresolved tests and stub tests that simply declare themselves untested.</p> <h3>The same example after tests were added for dejagnu-report-card</h3> <pre>$ dejagnu report-card
                    __________________________________________________
                   /    PASS   FAIL  ?PASS  ?FAIL  UNSUP  UNRES UNTEST
                   |--------------------------------------------------
   launcher        |      52      0      0      0      0      0      0
 libdejagnu        |       5      0      0      0      0      0      0
report-card / awk  |      36      0      0      0      0      0      0
report-card / sh   |      36      0      0      0      0      0      0
report-card / tcl  |      36      0      0      0      0      0      0
    runtest        |     135      0      0      0      0      0      0
                   |--------------------------------------------------
              awk  |      36      0      0      0      0      0      0
              sh   |      36      0      0      0      0      0      0
              tcl  |      36      0      0      0      0      0      0
                   |--------------------------------------------------
                   |     300      0      0      0      0      0      0
                   \__________________________________________________</pre> <p>The ‘<code>report-card</code>’ tool has been added, with three passes, one for each implementation. (The shell and Tcl implementations were later dropped to reduce future maintenance burden.) As before, all tests passed as expected. The interesting difference from the previous example is the use of DejaGnu's multipass testing feature and the additional per-pass summary lines added. For this example, only the ‘<code>report-card</code>’ tool uses multipass testing, so each pass total is simply the count of tests for ‘<code>report-card</code>’ instead of a distinct total.</p>
<p>Also note that the command used to invoke <code>dejagnu report card</code> is slightly different here. The dejagnu(1) launcher will also accept multiple words joined with dashes into a single argument. This allows individual words in a command name to be separated with either dashes or spaces on the command line interchangeably.</p> <h2>SEE ALSO</h2>
<p>dejagnu(1) <a href="/docs/linux/man/1-runtest/">runtest</a>(1)</p>
<p>The full documentation for DejaGnu is maintained as a Texinfo manual. If the <code>info</code> program is properly installed at your site, the command <code>info dejagnu</code> should give you access to the complete manual.</p> <h2>AUTHORS</h2>
<p>Jacob Bachmeyer</p>
