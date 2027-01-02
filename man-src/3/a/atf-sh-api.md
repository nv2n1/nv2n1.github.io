---
title: "atf-sh-api(3)"
name: "atf-sh-api"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atf-sh-api/"
description: "atf-sh-api – POSIX shell API to write ATF-based test programs"
---

<p><code>atf_add_test_case</code>, <code>atf_check</code>, <code>atf_check_equal</code>, <code>atf_check_not_equal</code>, <code>atf_config_get</code>, <code>atf_config_has</code>, <code>atf_expect_death</code>, <code>atf_expect_exit</code>, <code>atf_expect_fail</code>, <code>atf_expect_pass</code>, <code>atf_expect_signal</code>, <code>atf_expect_timeout</code>, <code>atf_fail</code>, <code>atf_get</code>, <code>atf_get_srcdir</code>, <code>atf_pass</code>, <code>atf_require_prog</code>, <code>atf_set</code>, <code>atf_skip</code>, <code>atf_test_case</code> – POSIX shell API to write ATF-based test programs</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>atf_add_test_case</code></td> <td>&quot;name&quot;</td> </tr>
</table><table> <tr> <td><code>atf_check</code></td> <td>&quot;command&quot;</td> </tr>
</table><table> <tr> <td><code>atf_check_equal</code></td> <td>&quot;expected_expression&quot; &quot;actual_expression&quot;</td> </tr>
</table><table> <tr> <td><code>atf_check_not_equal</code></td> <td>&quot;expected_expression&quot; &quot;actual_expression&quot;</td> </tr>
</table><table> <tr> <td><code>atf_config_get</code></td> <td>&quot;var_name&quot;</td> </tr>
</table><table> <tr> <td><code>atf_config_has</code></td> <td>&quot;var_name&quot;</td> </tr>
</table><table> <tr> <td><code>atf_expect_death</code></td> <td>&quot;reason&quot; &quot;...&quot;</td> </tr>
</table><table> <tr> <td><code>atf_expect_exit</code></td> <td>&quot;exitcode&quot; &quot;reason&quot; &quot;...&quot;</td> </tr>
</table><table> <tr> <td><code>atf_expect_fail</code></td> <td>&quot;reason&quot; &quot;...&quot;</td> </tr>
</table><table> <tr> <td><code>atf_expect_pass</code></td> <td>&quot;&quot;</td> </tr>
</table><table> <tr> <td><code>atf_expect_signal</code></td> <td>&quot;signo&quot; &quot;reason&quot; &quot;...&quot;</td> </tr>
</table><table> <tr> <td><code>atf_expect_timeout</code></td> <td>&quot;reason&quot; &quot;...&quot;</td> </tr>
</table><table> <tr> <td><code>atf_fail</code></td> <td>&quot;reason&quot;</td> </tr>
</table><table> <tr> <td><code>atf_get</code></td> <td>&quot;var_name&quot;</td> </tr>
</table><table> <tr> <td><code>atf_get_srcdir</code></td> <td></td> </tr>
</table><table> <tr> <td><code>atf_pass</code></td> <td></td> </tr>
</table><table> <tr> <td><code>atf_require_prog</code></td> <td>&quot;prog_name&quot;</td> </tr>
</table><table> <tr> <td><code>atf_set</code></td> <td>&quot;var_name&quot; &quot;value&quot;</td> </tr>
</table><table> <tr> <td><code>atf_skip</code></td> <td>&quot;reason&quot;</td> </tr>
</table><table> <tr> <td><code>atf_test_case</code></td> <td>&quot;name&quot; &quot;cleanup&quot;</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>ATF provides a simple but powerful interface to easily write test programs in the POSIX shell language. These are extremely helpful given that they are trivial to write due to the language simplicity and the great deal of available external tools, so they are often ideal to test other applications at the user level.</p>
<p>Test programs written using this library must be run using the atf-sh(1) interpreter by putting the following on their very first line:</p> <pre>#! /usr/bin/env atf-sh</pre> <p>Shell-based test programs always follow this template:</p> <pre>atf_test_case tc1
tc1_head() {
    ... first test case's header ...
}
tc1_body() {
    ... first test case's body ...
}

atf_test_case tc2 cleanup
tc2_head() {
    ... second test case's header ...
}
tc2_body() {
    ... second test case's body ...
}
tc2_cleanup() {
    ... second test case's cleanup ...
}

... additional test cases ...

atf_init_test_cases() {
    atf_add_test_case tc1
    atf_add_test_case tc2
    ... add additional test cases ...
}</pre> <h3>Definition of test cases</h3>
<p>Test cases have an identifier and are composed of three different parts: the header, the body and an optional cleanup routine, all of which are described in <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4). To define test cases, one can use the <code>atf_test_case</code> function, which takes a first parameter specifying the test case's name and instructs the library to set things up to accept it as a valid test case. The second parameter is optional and, if provided, must be ‘cleanup’; providing this parameter allows defining a cleanup routine for the test case. It is important to note that this function <i>does not</i> set the test case up for execution when the program is run. In order to do so, a later registration is needed through the <code>atf_add_test_case</code> function detailed in Program initialization.</p>
<p>Later on, one must define the three parts of the body by providing two or three functions (remember that the cleanup routine is optional). These functions are named after the test case's identifier, and are <code>&lt;id&gt;_head</code>, <code>&lt;id&gt;_body</code> and <code>&lt;id&gt;_cleanup</code>. None of these take parameters when executed.</p> <h3>Program initialization</h3>
<p>The test program must define an <code>atf_init_test_cases</code> function, which is in charge of registering the test cases that will be executed at run time by using the <code>atf_add_test_case</code> function, which takes the name of a test case as its single parameter. This main function should not do anything else, except maybe sourcing auxiliary source files that define extra variables and functions.</p> <h3>Configuration variables</h3>
<p>The test case has read-only access to the current configuration variables through the <code>atf_config_has</code> and <code>atf_config_get</code> methods. The former takes a single parameter specifying a variable name and returns a boolean indicating whether the variable is defined or not. The latter can take one or two parameters. If it takes only one, it specifies the variable from which to get the value, and this variable must be defined. If it takes two, the second one specifies a default value to be returned if the variable is not available.</p> <h3>Access to the source directory</h3>
<p>It is possible to get the path to the test case's source directory from anywhere in the test program by using the <code>atf_get_srcdir</code> function. It is interesting to note that this can be used inside <code>atf_init_test_cases</code> to silently include additional helper files from the source directory.</p> <h3>Requiring programs</h3>
<p>Aside from the <var>require.progs</var> meta-data variable available in the header only, one can also check for additional programs in the test case's body by using the <code>atf_require_prog</code> function, which takes the base name or full path of a single binary. Relative paths are forbidden. If it is not found, the test case will be automatically skipped.</p> <h3>Test case finalization</h3>
<p>The test case finalizes either when the body reaches its end, at which point the test is assumed to have <i>passed</i>, or at any explicit call to <code>atf_pass</code>, <code>atf_fail</code> or <code>atf_skip</code>. These three functions terminate the execution of the test case immediately. The cleanup routine will be processed afterwards in a completely automated way, regardless of the test case's termination reason.</p>
<p><code>atf_pass</code> does not take any parameters. <code>atf_fail</code> and <code>atf_skip</code> take a single string parameter that describes why the test case failed or was skipped, respectively. It is very important to provide a clear error message in both cases so that the user can quickly know why the test did not pass.</p> <h3>Expectations</h3>
<p>Everything explained in the previous section changes when the test case expectations are redefined by the programmer.</p>
<p>Each test case has an internal state called ‘expect’ that describes what the test case expectations are at any point in time. The value of this property can change during execution by any of:</p>
<dl> 
<dt><code>atf_expect_death</code> &quot;reason&quot; &quot;...&quot;</dt> 
<dd>Expects the test case to exit prematurely regardless of the nature of the exit.</dd> 
<dt><code>atf_expect_exit</code> &quot;exitcode&quot; &quot;reason&quot; &quot;...&quot;</dt> 
<dd>Expects the test case to exit cleanly. If <var>exitcode</var> is not ‘-1’, the runtime engine will validate that the exit code of the test case matches the one provided in this call. Otherwise, the exact value will be ignored.</dd> 
<dt><code>atf_expect_fail</code> &quot;reason&quot;</dt> 
<dd>Any failure raised in this mode is recorded, but such failures do not report the test case as failed; instead, the test case finalizes cleanly and is reported as ‘expected failure’; this report includes the provided <var>reason</var> as part of it. If no error is raised while running in this mode, then the test case is reported as ‘failed’. <p>This mode is useful to reproduce actual known bugs in tests. Whenever the developer fixes the bug later on, the test case will start reporting a failure, signaling the developer that the test case must be adjusted to the new conditions. In this situation, it is useful, for example, to set <var>reason</var> as the bug number for tracking purposes.</p> </dd> 
<dt><code>atf_expect_pass</code></dt> 
<dd>This is the normal mode of execution. In this mode, any failure is reported as such to the user and the test case is marked as ‘failed’.</dd> 
<dt><code>atf_expect_signal</code> &quot;signo&quot; &quot;reason&quot; &quot;...&quot;</dt> 
<dd>Expects the test case to terminate due to the reception of a signal. If <var>signo</var> is not ‘-1’, the runtime engine will validate that the signal that terminated the test case matches the one provided in this call. Otherwise, the exact value will be ignored.</dd> 
<dt><code>atf_expect_timeout</code> &quot;reason&quot; &quot;...&quot;</dt> 
<dd>Expects the test case to execute for longer than its timeout.</dd>
</dl> <h3>Helper functions for common checks</h3>
<dl> 
<dt><code>atf_check</code> &quot;[options]&quot; &quot;command&quot; &quot;[args]&quot;</dt> 
<dd>Executes a command, performs checks on its exit code and its output, and fails the test case if any of the checks is not successful. This function is particularly useful in integration tests that verify the correct functioning of a binary. <p>Internally, this function is just a wrapper over the atf-check(1) tool (whose manual page provides all details on the calling syntax). You should always use the <code>atf_check</code> function instead of the atf-check(1) tool in your scripts; the latter is not even in the path.</p> </dd> 
<dt><code>atf_check_equal</code> &quot;expected_expression&quot; &quot;actual_expression&quot;</dt> 
<dd>This function takes two expressions, evaluates them and, if their results differ, aborts the test case with an appropriate failure message. The common style is to put the expected value in the first parameter and the actual value in the second parameter.</dd> 
<dt><code>atf_check_not_equal</code> &quot;expected_expression&quot; &quot;actual_expression&quot;</dt> 
<dd>This function takes two expressions, evaluates them and, if their results are equal, aborts the test case with an appropriate failure message. The common style is to put the expected value in the first parameter and the actual value in the second parameter.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following shows a complete test program with a single test case that validates the addition operator:</p> <pre>atf_test_case addition
addition_head() {
    atf_set &quot;descr&quot; &quot;Sample tests for the addition operator&quot;
}
addition_body() {
    atf_check_equal 0 $((0 + 0))
    atf_check_equal 1 $((0 + 1))
    atf_check_equal 1 $((1 + 0))

    atf_check_equal 2 $((1 + 1))

    atf_check_equal 300 $((100 + 200))
}

atf_init_test_cases() {
    atf_add_test_case addition
}</pre> <p>This other example shows how to include a file with extra helper functions in the test program:</p> <pre>... definition of test cases ...

atf_init_test_cases() {
    . $(atf_get_srcdir)/helper_functions.sh

    atf_add_test_case foo1
    atf_add_test_case foo2
}</pre> <p>This example demonstrates the use of the very useful <code>atf_check</code> function:</p> <pre># Check for silent output
atf_check -s exit:0 -o empty -e empty true

# Check for silent output and failure
atf_check -s exit:1 -o empty -e empty false

# Check for known stdout and silent stderr
echo foo &gt;expout
atf_check -s exit:0 -o file:expout -e empty echo foo

# Generate a file for later inspection
atf_check -s exit:0 -o save:stdout -e empty ls
grep foo stdout || atf_fail &quot;foo file not found in listing&quot;

# Or just do the match along the way
atf_check -s exit:0 -o match:&quot;^foo$&quot; -e empty ls</pre> <h2>SEE ALSO</h2>
<p>atf-check(1), atf-sh(1), atf-test-program(1), <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4)</p>
