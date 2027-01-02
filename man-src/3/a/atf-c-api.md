---
title: "atf-c-api(3)"
name: "atf-c-api"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atf-c-api/"
description: "atf-c-api – C API to write ATF-based test programs"
---

<p><code>atf-c</code>, <code>ATF_CHECK</code>, <code>ATF_CHECK_MSG</code>, <code>ATF_CHECK_EQ</code>, <code>ATF_CHECK_EQ_MSG</code>, <code>ATF_CHECK_MATCH</code>, <code>ATF_CHECK_MATCH_MSG</code>, <code>ATF_CHECK_STREQ</code>, <code>ATF_CHECK_STREQ_MSG</code>, <code>ATF_CHECK_INTEQ</code>, <code>ATF_CHECK_INTEQ_MSG</code>, <code>ATF_CHECK_ERRNO</code>, <code>ATF_REQUIRE</code>, <code>ATF_REQUIRE_MSG</code>, <code>ATF_REQUIRE_EQ</code>, <code>ATF_REQUIRE_EQ_MSG</code>, <code>ATF_REQUIRE_MATCH</code>, <code>ATF_REQUIRE_MATCH_MSG</code>, <code>ATF_REQUIRE_STREQ</code>, <code>ATF_REQUIRE_STREQ_MSG</code>, <code>ATF_REQUIRE_INTEQ</code>, <code>ATF_REQUIRE_INTEQ_MSG</code>, <code>ATF_REQUIRE_ERRNO</code>, <code>ATF_TC</code>, <code>ATF_TC_BODY</code>, <code>ATF_TC_BODY_NAME</code>, <code>ATF_TC_CLEANUP</code>, <code>ATF_TC_CLEANUP_NAME</code>, <code>ATF_TC_HEAD</code>, <code>ATF_TC_HEAD_NAME</code>, <code>ATF_TC_NAME</code>, <code>ATF_TC_WITH_CLEANUP</code>, <code>ATF_TC_WITHOUT_HEAD</code>, <code>ATF_TP_ADD_TC</code>, <code>ATF_TP_ADD_TCS</code>, <code>atf_tc_get_config_var</code>, <code>atf_tc_get_config_var_wd</code>, <code>atf_tc_get_config_var_as_bool</code>, <code>atf_tc_get_config_var_as_bool_wd</code>, <code>atf_tc_get_config_var_as_long</code>, <code>atf_tc_get_config_var_as_long_wd</code>, <code>atf_no_error</code>, <code>atf_tc_expect_death</code>, <code>atf_tc_expect_exit</code>, <code>atf_tc_expect_fail</code>, <code>atf_tc_expect_pass</code>, <code>atf_tc_expect_signal</code>, <code>atf_tc_expect_timeout</code>, <code>atf_tc_fail</code>, <code>atf_tc_fail_nonfatal</code>, <code>atf_tc_pass</code>, <code>atf_tc_skip</code>, <code>atf_utils_cat_file</code>, <code>atf_utils_compare_file</code>, <code>atf_utils_copy_file</code>, <code>atf_utils_create_file</code>, <code>atf_utils_file_exists</code>, <code>atf_utils_fork</code>, <code>atf_utils_free_charpp</code>, <code>atf_utils_grep_file</code>, <code>atf_utils_grep_string</code>, <code>atf_utils_readline</code>, <code>atf_utils_redirect</code>, <code>atf_utils_wait</code> – C API to write ATF-based test programs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atf-c.h&gt;
ATF_CHECK(expression);
ATF_CHECK_MSG(expression, fail_msg_fmt, ...);
ATF_CHECK_EQ(expected_expression, actual_expression);
ATF_CHECK_EQ_MSG(expected_expression, actual_expression, fail_msg_fmt, ...);
ATF_CHECK_MATCH(regexp, string);
ATF_CHECK_MATCH_MSG(regexp, string, fail_msg_fmt, ...);
ATF_CHECK_STREQ(expected_string, actual_string);
ATF_CHECK_STREQ_MSG(expected_string, actual_string, fail_msg_fmt, ...);
ATF_CHECK_INTEQ(expected_int, actual_int);
ATF_CHECK_INTEQ_MSG(expected_int, actual_int, fail_msg_fmt, ...);
ATF_CHECK_ERRNO(expected_errno, bool_expression);
ATF_REQUIRE(expression);
ATF_REQUIRE_MSG(expression, fail_msg_fmt, ...);
ATF_REQUIRE_EQ(expected_expression, actual_expression);
ATF_REQUIRE_EQ_MSG(expected_expression, actual_expression, fail_msg_fmt, ...);
ATF_REQUIRE_MATCH(regexp, string);
ATF_REQUIRE_MATCH_MSG(regexp, string, fail_msg_fmt, ...);
ATF_REQUIRE_STREQ(expected_string, actual_string);
ATF_REQUIRE_STREQ_MSG(expected_string, actual_string, fail_msg_fmt, ...);
ATF_REQUIRE_INTEQ(expected_int, actual_int);
ATF_REQUIRE_INTEQ_MSG(expected_int, actual_int, fail_msg_fmt, ...);
ATF_REQUIRE_ERRNO(expected_errno, bool_expression);
ATF_TC(name);
ATF_TC_BODY(name, tc);
ATF_TC_BODY_NAME(name);
ATF_TC_CLEANUP(name, tc);
ATF_TC_CLEANUP_NAME(name);
ATF_TC_HEAD(name, tc);
ATF_TC_HEAD_NAME(name);
ATF_TC_NAME(name);
ATF_TC_WITH_CLEANUP(name);
ATF_TC_WITHOUT_HEAD(name);
ATF_TP_ADD_TC(tp_name, tc_name);
ATF_TP_ADD_TCS(tp_name);
atf_tc_get_config_var(tc, varname);
atf_tc_get_config_var_wd(tc, variable_name, default_value);
atf_tc_get_config_var_as_bool(tc, variable_name);
atf_tc_get_config_var_as_bool_wd(tc, variable_name, default_value);
atf_tc_get_config_var_as_long(tc, variable_name);
atf_tc_get_config_var_as_long_wd(tc, variable_name, default_value);
atf_no_error();
atf_tc_expect_death(reason, ...);
atf_tc_expect_exit(exitcode, reason, ...);
atf_tc_expect_fail(reason, ...);
atf_tc_expect_pass();
atf_tc_expect_signal(signo, reason, ...);
atf_tc_expect_timeout(reason, ...);
atf_tc_fail(reason);
atf_tc_fail_nonfatal(reason);
atf_tc_pass();
atf_tc_skip(reason);
void
atf_utils_cat_file(const char *file, const char *prefix);
bool
atf_utils_compare_file(const char *file, const char *contents);
void
atf_utils_copy_file(const char *source, const char *destination);
void
atf_utils_create_file(const char *file, const char *contents, ...);
void
atf_utils_file_exists(const char *file);
pid_t
atf_utils_fork(void);
void
atf_utils_free_charpp(char **argv);
bool
atf_utils_grep_file(const char *regexp, const char *file, ...);
bool
atf_utils_grep_string(const char *regexp, const char *str, ...);
char *
atf_utils_readline(int fd);
void
atf_utils_redirect(const int fd, const char *file);
void
atf_utils_wait(const pid_t pid, const int expected_exit_status, const char *expected_stdout, const char *expected_stderr);</code></pre><h2>DESCRIPTION</h2>
<p>ATF provides a C programming interface to implement test programs. C-based test programs follow this template:</p> <pre>... C-specific includes go here ...

#include &lt;atf-c.h&gt;

ATF_TC(tc1);
ATF_TC_HEAD(tc1, tc)
{
    ... first test case's header ...
}
ATF_TC_BODY(tc1, tc)
{
    ... first test case's body ...
}

ATF_TC_WITH_CLEANUP(tc2);
ATF_TC_HEAD(tc2, tc)
{
    ... second test case's header ...
}
ATF_TC_BODY(tc2, tc)
{
    ... second test case's body ...
}
ATF_TC_CLEANUP(tc2, tc)
{
    ... second test case's cleanup ...
}

ATF_TC_WITHOUT_HEAD(tc3);
ATF_TC_BODY(tc3, tc)
{
    ... third test case's body ...
}

... additional test cases ...

ATF_TP_ADD_TCS(tp)
{
    ATF_TP_ADD_TC(tcs, tc1);
    ATF_TP_ADD_TC(tcs, tc2);
    ATF_TP_ADD_TC(tcs, tc3);
    ... add additional test cases ...

    return atf_no_error();
}</pre> <h3>Definition of test cases</h3>
<p>Test cases have an identifier and are composed of three different parts: the header, the body and an optional cleanup routine, all of which are described in <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4). To define test cases, one can use the <code>ATF_TC</code>(), <code>ATF_TC_WITH_CLEANUP</code>() or the <code>ATF_TC_WITHOUT_HEAD</code>() macros, which take a single parameter specifying the test case's name. <code>ATF_TC</code>(), requires to define a head and a body for the test case, <code>ATF_TC_WITH_CLEANUP</code>() requires to define a head, a body and a cleanup for the test case and <code>ATF_TC_WITHOUT_HEAD</code>() requires only a body for the test case. It is important to note that these <i>do not</i> set the test case up for execution when the program is run. In order to do so, a later registration is needed with the <code>ATF_TP_ADD_TC</code>() macro detailed in Program initialization.</p>
<p>Later on, one must define the three parts of the body by means of three functions. Their headers are given by the <code>ATF_TC_HEAD</code>(), <code>ATF_TC_BODY</code>() and <code>ATF_TC_CLEANUP</code>() macros, all of which take the test case name provided to the <code>ATF_TC</code>() <code>ATF_TC_WITH_CLEANUP</code>(), or <code>ATF_TC_WITHOUT_HEAD</code>() macros and the name of the variable that will hold a pointer to the test case data. Following each of these, a block of code is expected, surrounded by the opening and closing brackets.</p> <h3>Program initialization</h3>
<p>The library provides a way to easily define the test program's <code>main</code>() function. You should never define one on your own, but rely on the library to do it for you. This is done by using the <code>ATF_TP_ADD_TCS</code>() macro, which is passed the name of the object that will hold the test cases, i.e., the test program instance. This name can be whatever you want as long as it is a valid variable identifier.</p>
<p>After the macro, you are supposed to provide the body of a function, which should only use the <code>ATF_TP_ADD_TC</code>() macro to register the test cases the test program will execute and return a success error code. The first parameter of this macro matches the name you provided in the former call. The success status can be returned using the <code>atf_no_error</code>() function.</p> <h3>Header definitions</h3>
<p>The test case's header can define the meta-data by using the <code>atf_tc_set_md_var</code>() method, which takes three parameters: the first one points to the test case data, the second one specifies the meta-data variable to be set and the third one specifies its value. Both of them are strings.</p> <h3>Configuration variables</h3>
<p>The test case has read-only access to the current configuration variables by means of the <var>bool</var> <code>atf_tc_has_config_var</code>(), <var>const char *</var> <code>atf_tc_get_config_var</code>(), <var>const char *</var> <code>atf_tc_get_config_var_wd</code>(), <var>bool</var> <code>atf_tc_get_config_var_as_bool</code>(), <var>bool</var> <code>atf_tc_get_config_var_as_bool_wd</code>(), <var>long</var> <code>atf_tc_get_config_var_as_long</code>(), and the <var>long</var> <code>atf_tc_get_config_var_as_long_wd</code>() functions, which can be called in any of the three parts of a test case.</p>
<p>The ‘_wd’ variants take a default value for the variable which is returned if the variable is not defined. The other functions without the ‘_wd’ suffix <i>require</i> the variable to be defined.</p> <h3>Access to the source directory</h3>
<p>It is possible to get the path to the test case's source directory from any of its three components by querying the ‘srcdir’ configuration variable.</p> <h3>Requiring programs</h3>
<p>Aside from the <var>require.progs</var> meta-data variable available in the header only, one can also check for additional programs in the test case's body by using the <code>atf_tc_require_prog</code>() function, which takes the base name or full path of a single binary. Relative paths are forbidden. If it is not found, the test case will be automatically skipped.</p> <h3>Test case finalization</h3>
<p>The test case finalizes either when the body reaches its end, at which point the test is assumed to have <i>passed</i>, unless any non-fatal errors were raised using <code>atf_tc_fail_nonfatal</code>(), or at any explicit call to <code>atf_tc_pass</code>(), <code>atf_tc_fail</code>() or <code>atf_tc_skip</code>(). These three functions terminate the execution of the test case immediately. The cleanup routine will be processed afterwards in a completely automated way, regardless of the test case's termination reason.</p>
<p><code>atf_tc_pass</code>() does not take any parameters. <code>atf_tc_fail</code>(), <code>atf_tc_fail_nonfatal</code>() and <code>atf_tc_skip</code>() take a format string and a variable list of parameters, which describe, in a user-friendly manner, why the test case failed or was skipped, respectively. It is very important to provide a clear error message in both cases so that the user can quickly know why the test did not pass.</p> <h3>Expectations</h3>
<p>Everything explained in the previous section changes when the test case expectations are redefined by the programmer.</p>
<p>Each test case has an internal state called ‘expect’ that describes what the test case expectations are at any point in time. The value of this property can change during execution by any of:</p>
<dl> 
<dt><code>atf_tc_expect_death</code>(<var>reason</var>, <var>...</var>)</dt> 
<dd>Expects the test case to exit prematurely regardless of the nature of the exit.</dd> 
<dt><code>atf_tc_expect_exit</code>(<var>exitcode</var>, <var>reason</var>, <var>...</var>)</dt> 
<dd>Expects the test case to exit cleanly. If <var>exitcode</var> is not ‘-1’, the runtime engine will validate that the exit code of the test case matches the one provided in this call. Otherwise, the exact value will be ignored.</dd> 
<dt><code>atf_tc_expect_fail</code>(<var>reason</var>, <var>...</var>)</dt> 
<dd>Any failure (be it fatal or non-fatal) raised in this mode is recorded. However, such failures do not report the test case as failed; instead, the test case finalizes cleanly and is reported as ‘expected failure’; this report includes the provided <var>reason</var> as part of it. If no error is raised while running in this mode, then the test case is reported as ‘failed’. <p>This mode is useful to reproduce actual known bugs in tests. Whenever the developer fixes the bug later on, the test case will start reporting a failure, signaling the developer that the test case must be adjusted to the new conditions. In this situation, it is useful, for example, to set <var>reason</var> as the bug number for tracking purposes.</p> </dd> 
<dt><code>atf_tc_expect_pass</code>()</dt> 
<dd>This is the normal mode of execution. In this mode, any failure is reported as such to the user and the test case is marked as ‘failed’.</dd> 
<dt><code>atf_tc_expect_signal</code>(<var>signo</var>, <var>reason</var>, <var>...</var>)</dt> 
<dd>Expects the test case to terminate due to the reception of a signal. If <var>signo</var> is not ‘-1’, the runtime engine will validate that the signal that terminated the test case matches the one provided in this call. Otherwise, the exact value will be ignored.</dd> 
<dt><code>atf_tc_expect_timeout</code>(<var>reason</var>, <var>...</var>)</dt> 
<dd>Expects the test case to execute for longer than its timeout.</dd>
</dl> <h3>Helper macros for common checks</h3>
<p>The library provides several macros that are very handy in multiple situations. These basically check some condition after executing a given statement or processing a given expression and, if the condition is not met, they report the test case as failed.</p>
<p>The ‘REQUIRE’ variant of the macros immediately abort the test case as soon as an error condition is detected by calling the <code>atf_tc_fail</code>() function. Use this variant whenever it makes no sense to continue the execution of a test case when the checked condition is not met. The ‘CHECK’ variant, on the other hand, reports a failure as soon as it is encountered using the <code>atf_tc_fail_nonfatal</code>() function, but the execution of the test case continues as if nothing had happened. Use this variant whenever the checked condition is important as a result of the test case, but there are other conditions that can be subsequently checked on the same run without aborting.</p>
<p>Additionally, the ‘MSG’ variants take an extra set of parameters to explicitly specify the failure message. This failure message is formatted according to the <a href="/docs/linux/man/3-printf/">printf</a>(3) formatters.</p>
<p><code>ATF_CHECK</code>(), <code>ATF_CHECK_MSG</code>(), <code>ATF_REQUIRE</code>() and <code>ATF_REQUIRE_MSG</code>() take an expression and fail if the expression evaluates to false.</p>
<p><code>ATF_CHECK_EQ</code>(), <code>ATF_CHECK_EQ_MSG</code>(), <code>ATF_REQUIRE_EQ</code>() and <code>ATF_REQUIRE_EQ_MSG</code>() take two expressions and fail if the two evaluated values are not equal. The common style is to put the expected value in the first parameter and the observed value in the second parameter.</p>
<p><code>ATF_CHECK_MATCH</code>(), <code>ATF_CHECK_MATCH_MSG</code>(), <code>ATF_REQUIRE_MATCH</code>() and <code>ATF_REQUIRE_MATCH_MSG</code>() take a regular expression and a string and fail if the regular expression does not match the given string. Note that the regular expression is not anchored, so it will match anywhere in the string.</p>
<p><code>ATF_CHECK_STREQ</code>(), <code>ATF_CHECK_STREQ_MSG</code>(), <code>ATF_REQUIRE_STREQ</code>() and <code>ATF_REQUIRE_STREQ_MSG</code>() take two strings and fail if the two are not equal character by character. The common style is to put the expected string in the first parameter and the observed string in the second parameter.</p>
<p><code>ATF_CHECK_INTEQ</code>(), <code>ATF_CHECK_INTEQ_MSG</code>(), <code>ATF_REQUIRE_INTEQ</code>() and <code>ATF_REQUIRE_INTQ_MSG</code>() take two integers and fail if the two are not equal. The common style is to put the expected integer in the first parameter and the observed integer in the second parameter.</p>
<p><code>ATF_CHECK_ERRNO</code>() and <code>ATF_REQUIRE_ERRNO</code>() take, first, the error code that the check is expecting to find in the <var>errno</var> variable and, second, a boolean expression that, if evaluates to true, means that a call failed and <var>errno</var> has to be checked against the first value.</p> <h3>Utility functions</h3>
<p>The following functions are provided as part of the <code>atf-c</code> API to simplify the creation of a variety of tests. In particular, these are useful to write tests for command-line interfaces.</p>
<p><var>void</var> <code>atf_utils_cat_file</code>(<var>const char *file</var>, <var>const char *prefix</var>);</p>
<p>Prints the contents of <var>file</var> to the standard output, prefixing every line with the string in <var>prefix</var>.</p>
<p><var>bool</var> <code>atf_utils_compare_file</code>(<var>const char *file</var>, <var>const char *contents</var>);</p>
<p>Returns true if the given <var>file</var> matches exactly the expected inlined <var>contents</var>.</p>
<p><var>void</var> <code>atf_utils_copy_file</code>(<var>const char *source</var>, <var>const char *destination</var>);</p>
<p>Copies the file <var>source</var> to <var>destination</var>. The permissions of the file are preserved during the code.</p>
<p><var>void</var> <code>atf_utils_create_file</code>(<var>const char *file</var>, <var>const char *contents</var>, <var>...</var>);</p>
<p>Creates <var>file</var> with the text given in <var>contents</var>, which is a formatting string that uses the rest of the variable arguments.</p>
<p><var>void</var> <code>atf_utils_file_exists</code>(<var>const char *file</var>);</p>
<p>Checks if <var>file</var> exists.</p>
<p><var>pid_t</var> <code>atf_utils_fork</code>(<var>void</var>);</p>
<p>Forks a process and redirects the standard output and standard error of the child to files for later validation with <code>atf_utils_wait</code>(). Fails the test case if the fork fails, so this does not return an error.</p>
<p><var>void</var> <code>atf_utils_free_charpp</code>(<var>char **argv</var>);</p>
<p>Frees a dynamically-allocated array of dynamically-allocated strings.</p>
<p><var>bool</var> <code>atf_utils_grep_file</code>(<var>const char *regexp</var>, <var>const char *file</var>, <var>...</var>);</p>
<p>Searches for the <var>regexp</var>, which is a formatting string representing the regular expression, in the <var>file</var>. The variable arguments are used to construct the regular expression.</p>
<p><var>bool</var> <code>atf_utils_grep_string</code>(<var>const char *regexp</var>, <var>const char *str</var>, <var>...</var>);</p>
<p>Searches for the <var>regexp</var>, which is a formatting string representing the regular expression, in the literal string <var>str</var>. The variable arguments are used to construct the regular expression.</p>
<p><var>char *</var> <code>atf_utils_readline</code>(<var>int fd</var>);</p>
<p>Reads a line from the file descriptor <var>fd</var>. The line, if any, is returned as a dynamically-allocated buffer that must be released with <a href="/docs/linux/man/3-free/">free</a>(3). If there was nothing to read, returns ‘NULL’.</p>
<p><var>void</var> <code>atf_utils_redirect</code>(<var>const int fd</var>, <var>const char *file</var>);</p>
<p>Redirects the given file descriptor <var>fd</var> to <var>file</var>. This function exits the process in case of an error and does not properly mark the test case as failed. As a result, it should only be used in subprocesses of the test case; specially those spawned by <code>atf_utils_fork</code>().</p>
<p><var>void</var> <code>atf_utils_wait</code>(<var>const pid_t pid</var>, <var>const int expected_exit_status</var>, <var>const char *expected_stdout</var>, <var>const char *expected_stderr</var>);</p>
<p>Waits and validates the result of a subprocess spawned with <code>atf_utils_wait</code>(). The validation involves checking that the subprocess exited cleanly and returned the code specified in <var>expected_exit_status</var> and that its standard output and standard error match the strings given in <var>expected_stdout</var> and <var>expected_stderr</var>.</p><p>If any of the <var>expected_stdout</var> or <var>expected_stderr</var> strings are prefixed with ‘save:’, then they specify the name of the file into which to store the stdout or stderr of the subprocess, and no comparison is performed.</p> <h2>ENVIRONMENT</h2>
<p>The following variables are recognized by <code>atf-c</code> but should not be overridden other than for testing purposes:</p>

<dl> 
<dt><var>ATF_BUILD_CC</var></dt> 
<dd>Path to the C compiler.</dd> 
<dt><var>ATF_BUILD_CFLAGS</var></dt> 
<dd>C compiler flags.</dd> 
<dt><var>ATF_BUILD_CPP</var></dt> 
<dd>Path to the C/C++ preprocessor.</dd> 
<dt><var>ATF_BUILD_CPPFLAGS</var></dt> 
<dd>C/C++ preprocessor flags.</dd> 
<dt><var>ATF_BUILD_CXX</var></dt> 
<dd>Path to the C++ compiler.</dd> 
<dt><var>ATF_BUILD_CXXFLAGS</var></dt> 
<dd>C++ compiler flags.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following shows a complete test program with a single test case that validates the addition operator:</p> <pre>#include &lt;atf-c.h&gt;

ATF_TC(addition);
ATF_TC_HEAD(addition, tc)
{
    atf_tc_set_md_var(tc, &quot;descr&quot;,
                      &quot;Sample tests for the addition operator&quot;);
}
ATF_TC_BODY(addition, tc)
{
    ATF_CHECK_EQ(0, 0 + 0);
    ATF_CHECK_EQ(1, 0 + 1);
    ATF_CHECK_EQ(1, 1 + 0);

    ATF_CHECK_EQ(2, 1 + 1);

    ATF_CHECK_EQ(300, 100 + 200);
}

ATF_TC(string_formatting);
ATF_TC_HEAD(string_formatting, tc)
{
    atf_tc_set_md_var(tc, &quot;descr&quot;,
                      &quot;Sample tests for the snprintf&quot;);
}
ATF_TC_BODY(string_formatting, tc)
{
    char buf[1024];
    snprintf(buf, sizeof(buf), &quot;a %s&quot;, &quot;string&quot;);
    ATF_CHECK_STREQ_MSG(&quot;a string&quot;, buf, &quot;%s is not working&quot;);
}

ATF_TC(open_failure);
ATF_TC_HEAD(open_failure, tc)
{
    atf_tc_set_md_var(tc, &quot;descr&quot;,
                      &quot;Sample tests for the open function&quot;);
}
ATF_TC_BODY(open_failure, tc)
{
    ATF_CHECK_ERRNO(ENOENT, open(&quot;non-existent&quot;, O_RDONLY) == -1);
}

ATF_TC(known_bug);
ATF_TC_HEAD(known_bug, tc)
{
    atf_tc_set_md_var(tc, &quot;descr&quot;,
                      &quot;Reproduces a known bug&quot;);
}
ATF_TC_BODY(known_bug, tc)
{
    atf_tc_expect_fail(&quot;See bug number foo/bar&quot;);
    ATF_CHECK_EQ(3, 1 + 1);
    atf_tc_expect_pass();
    ATF_CHECK_EQ(3, 1 + 2);
}

ATF_TP_ADD_TCS(tp)
{
    ATF_TP_ADD_TC(tp, addition);
    ATF_TP_ADD_TC(tp, string_formatting);
    ATF_TP_ADD_TC(tp, open_failure);
    ATF_TP_ADD_TC(tp, known_bug);

    return atf_no_error();
}</pre> <h2>SEE ALSO</h2>
<p>atf-test-program(1), <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4)</p>
