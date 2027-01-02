---
title: "atf-check(1)"
name: "atf-check"
section: "1"
letter: "a"
url: "/docs/linux/man/1-atf-check/"
description: "atf-check – executes a command and analyzes its results"
---

<p><code>atf-check</code> – executes a command and analyzes its results</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>atf-check</code></td> <td>[<code>-s</code> <var>qual:value</var>] [<code>-o</code> <var>action:arg ...</var>] [<code>-e</code> <var>action:arg ...</var>] [<code>-x</code>] <var>command</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>atf-check</code> executes a given command and analyzes its results, including exit code, stdout and stderr.</p>

<p>Test cases must use atf-sh(3)'s <code>atf_check</code> builtin function instead of calling this utility directly.</p>
<p>In the first synopsis form, <code>atf-check</code> will execute the provided command and apply checks specified by arguments. By default it will act as if it was run with <code>-s</code> <var>exit:0</var> <code>-o</code> <var>empty</var> <code>-e</code> <var>empty</var>. Multiple checks for the same output channel are allowed and, if specified, their results will be combined as a logical and (meaning that the output must match all the provided checks).</p>
<p>In the second synopsis form, <code>atf-check</code> will print information about all supported options and their purpose.</p>
<p>The following options are available:</p>
<dl> 
<dt><code>-s</code> <var>qual:value</var></dt> 
<dd>Analyzes termination status. Must be one of: <dl> 
<dt><var>exit:&lt;value&gt;</var></dt> 
<dd>checks that the program exited cleanly and that its exit status is equal to <var>value</var>. The exit code can be omitted altogether, in which case any clean exit is accepted.</dd> 
<dt><var>ignore</var></dt> 
<dd>ignores the exit check.</dd> 
<dt><var>signal:&lt;value&gt;</var></dt> 
<dd>checks that the program exited due to a signal and that the signal that terminated it is <var>value</var>. The signal can be specified both as a number or as a name, or it can also be omitted altogether, in which case any signal is accepted.</dd> </dl> <p>Most of these checkers can be prefixed by the ‘not-’ string, which effectively reverses the check.</p> </dd> 
<dt><code>-o</code> <var>action:arg</var></dt> 
<dd>Analyzes standard output. Must be one of: <dl> 
<dt><var>empty</var></dt> 
<dd>checks that stdout is empty</dd> 
<dt><var>ignore</var></dt> 
<dd>ignores stdout</dd> 
<dt><var>file:&lt;path&gt;</var></dt> 
<dd>compares stdout with given file</dd> 
<dt><var>inline:&lt;value&gt;</var></dt> 
<dd>compares stdout with inline value</dd> 
<dt><var>match:&lt;regexp&gt;</var></dt> 
<dd>looks for a regular expression in stdout</dd> 
<dt><var>save:&lt;path&gt;</var></dt> 
<dd>saves stdout to given file</dd> </dl> <p>Most of these checkers can be prefixed by the ‘not-’ string, which effectively reverses the check.</p> </dd> 
<dt><code>-e</code> <var>action:arg</var></dt> 
<dd>Analyzes standard error (syntax identical to above)</dd> 
<dt><code>-x</code></dt> 
<dd>Executes <var>command</var> as a shell command line, executing it with the system shell defined by <var>ATF_SHELL</var>. You should avoid using this flag if at all possible to prevent shell quoting issues.</dd> 
<dt><code>-r</code> <var>timeout[:interval]</var></dt> 
<dd>Repeats failed checks until the <var>timeout</var> (in seconds) expires. If unspecified, the default <var>interval</var> (in milliseconds) is 50 ms. This can be used to wait for an expected update to the contents of a file.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><var>ATF_SHELL</var></dt> 
<dd>Path to the system shell to be used when the <code>-x</code> is given to run commands.</dd>
</dl> <h2>EXIT STATUS</h2>
<p><code>atf-check</code> exits 0 on success, and other (unspecified) value on failure.</p> <h2>EXAMPLES</h2>
<p>The following are sample invocations from within a test case. Note that we use the <code>atf_check</code> function provided by atf-sh(3) instead of executing <code>atf-check</code> directly:</p> <pre># Exit code 0, nothing on stdout/stderr
atf_check true

# Typical usage if failure is expected
atf_check -s not-exit:0 false

# Checking stdout/stderr
echo foobar &gt;expout
atf_check -o file:expout -e inline:&quot;xx\tyy\n&quot; \
    -x 'echo foobar ; printf &quot;xx\tyy\n&quot; &gt;&amp;2'

# Checking for a crash
atf_check -s signal:sigsegv my_program

# Combined checks
atf_check -o match:foo -o not-match:bar echo foo baz

# Wait 5 seconds for a line to show up in a file
( sleep 2 ; echo &quot;testing 123&quot; &gt; $test_path ) &amp;
atf-check -o ignore -e ignore -s exit:0 -r 5 \
    grep &quot;testing 123&quot; $test_path</pre> <h2>SEE ALSO</h2>
<p>atf-sh(1)</p>
