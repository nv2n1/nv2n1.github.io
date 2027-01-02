---
title: "atf-c++-api(3)"
name: "atf-c--api"
section: "3"
letter: "a"
url: "/docs/linux/man/3-atf-c--api/"
description: "atf-c++-api – C++ API to write ATF-based test programs"
---

<p><code>atf-c++</code>, <code>ATF_ADD_TEST_CASE</code>, <code>ATF_CHECK_ERRNO</code>, <code>ATF_FAIL</code>, <code>ATF_INIT_TEST_CASES</code>, <code>ATF_PASS</code>, <code>ATF_REQUIRE</code>, <code>ATF_REQUIRE_EQ</code>, <code>ATF_REQUIRE_ERRNO</code>, <code>ATF_REQUIRE_IN</code>, <code>ATF_REQUIRE_MATCH</code>, <code>ATF_REQUIRE_NOT_IN</code>, <code>ATF_REQUIRE_THROW</code>, <code>ATF_REQUIRE_THROW_RE</code>, <code>ATF_SKIP</code>, <code>ATF_TEST_CASE</code>, <code>ATF_TEST_CASE_BODY</code>, <code>ATF_TEST_CASE_CLEANUP</code>, <code>ATF_TEST_CASE_HEAD</code>, <code>ATF_TEST_CASE_NAME</code>, <code>ATF_TEST_CASE_USE</code>, <code>ATF_TEST_CASE_WITH_CLEANUP</code>, <code>ATF_TEST_CASE_WITHOUT_HEAD</code>, <code>atf::utils::cat_file</code>, <code>atf::utils::compare_file</code>, <code>atf::utils::copy_file</code>, <code>atf::utils::create_file</code>, <code>atf::utils::file_exists</code>, <code>atf::utils::fork</code>, <code>atf::utils::grep_collection</code>, <code>atf::utils::grep_file</code>, <code>atf::utils::grep_string</code>, <code>atf::utils::redirect</code>, <code>atf::utils::wait</code> – C++ API to write ATF-based test programs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atf-c++.hpp&gt;
ATF_ADD_TEST_CASE(tcs, name);
ATF_CHECK_ERRNO(expected_errno, bool_expression);
ATF_FAIL(reason);
ATF_INIT_TEST_CASES(tcs);
ATF_PASS();
ATF_REQUIRE(expression);
ATF_REQUIRE_EQ(expected_expression, actual_expression);
ATF_REQUIRE_ERRNO(expected_errno, bool_expression);
ATF_REQUIRE_IN(element, collection);
ATF_REQUIRE_MATCH(regexp, string_expression);
ATF_REQUIRE_NOT_IN(element, collection);
ATF_REQUIRE_THROW(expected_exception, statement);
ATF_REQUIRE_THROW_RE(expected_exception, regexp, statement);
ATF_SKIP(reason);
ATF_TEST_CASE(name);
ATF_TEST_CASE_BODY(name);
ATF_TEST_CASE_CLEANUP(name);
ATF_TEST_CASE_HEAD(name);
ATF_TEST_CASE_NAME(name);
ATF_TEST_CASE_USE(name);
ATF_TEST_CASE_WITH_CLEANUP(name);
ATF_TEST_CASE_WITHOUT_HEAD(name);
void
atf::utils::cat_file(const std::string&amp; path, const std::string&amp; prefix);
bool
atf::utils::compare_file(const std::string&amp; path, const std::string&amp; contents);
void
atf::utils::copy_file(const std::string&amp; source, const std::string&amp; destination);
void
atf::utils::create_file(const std::string&amp; path, const std::string&amp; contents);
void
atf::utils::file_exists(const std::string&amp; path);
pid_t
atf::utils::fork(void);
bool
atf::utils::grep_collection(const std::string&amp; regexp, const Collection&amp; collection);
bool
atf::utils::grep_file(const std::string&amp; regexp, const std::string&amp; path);
bool
atf::utils::grep_string(const std::string&amp; regexp, const std::string&amp; path);
void
atf::utils::redirect(const int fd, const std::string&amp; path);
void
atf::utils::wait(const pid_t pid, const int expected_exit_status, const std::string&amp; expected_stdout, const std::string&amp; expected_stderr);</code></pre><h2>DESCRIPTION</h2>
<p>ATF provides a C++ programming interface to implement test programs. C++-based test programs follow this template:</p> <pre>extern &quot;C&quot; {
... C-specific includes go here ...
}

... C++-specific includes go here ...

#include &lt;atf-c++.hpp&gt;

ATF_TEST_CASE(tc1);
ATF_TEST_CASE_HEAD(tc1)
{
    ... first test case's header ...
}
ATF_TEST_CASE_BODY(tc1)
{
    ... first test case's body ...
}

ATF_TEST_CASE_WITH_CLEANUP(tc2);
ATF_TEST_CASE_HEAD(tc2)
{
    ... second test case's header ...
}
ATF_TEST_CASE_BODY(tc2)
{
    ... second test case's body ...
}
ATF_TEST_CASE_CLEANUP(tc2)
{
    ... second test case's cleanup ...
}

ATF_TEST_CASE(tc3);
ATF_TEST_CASE_BODY(tc3)
{
    ... third test case's body ...
}

... additional test cases ...

ATF_INIT_TEST_CASES(tcs)
{
    ATF_ADD_TEST_CASE(tcs, tc1);
    ATF_ADD_TEST_CASE(tcs, tc2);
    ATF_ADD_TEST_CASE(tcs, tc3);
    ... add additional test cases ...
}</pre> <h3>Definition of test cases</h3>
<p>Test cases have an identifier and are composed of three different parts: the header, the body and an optional cleanup routine, all of which are described in <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4). To define test cases, one can use the <code>ATF_TEST_CASE</code>(), <code>ATF_TEST_CASE_WITH_CLEANUP</code>() or the <code>ATF_TEST_CASE_WITHOUT_HEAD</code>() macros, which take a single parameter specifying the test case's name. <code>ATF_TEST_CASE</code>(), requires to define a head and a body for the test case, <code>ATF_TEST_CASE_WITH_CLEANUP</code>() requires to define a head, a body and a cleanup for the test case and <code>ATF_TEST_CASE_WITHOUT_HEAD</code>() requires only a body for the test case. It is important to note that these <i>do not</i> set the test case up for execution when the program is run. In order to do so, a later registration is needed through the <code>ATF_ADD_TEST_CASE</code>() macro detailed in Program initialization.</p>
<p>Later on, one must define the three parts of the body by means of three functions. Their headers are given by the <code>ATF_TEST_CASE_HEAD</code>(), <code>ATF_TEST_CASE_BODY</code>() and <code>ATF_TEST_CASE_CLEANUP</code>() macros, all of which take the test case's name. Following each of these, a block of code is expected, surrounded by the opening and closing brackets.</p>
<p>Additionally, the <code>ATF_TEST_CASE_NAME</code>() macro can be used to obtain the name of the class corresponding to a particular test case, as the name is internally managed by the library to prevent clashes with other user identifiers. Similarly, the <code>ATF_TEST_CASE_USE</code>() macro can be executed on a particular test case to mark it as &quot;used&quot; and thus prevent compiler warnings regarding unused symbols. Note that <i>you should never have to use these macros during regular operation.</i></p> <h3>Program initialization</h3>
<p>The library provides a way to easily define the test program's <code>main</code>() function. You should never define one on your own, but rely on the library to do it for you. This is done by using the <code>ATF_INIT_TEST_CASES</code>() macro, which is passed the name of the list that will hold the test cases. This name can be whatever you want as long as it is a valid variable value.</p>
<p>After the macro, you are supposed to provide the body of a function, which should only use the <code>ATF_ADD_TEST_CASE</code>() macro to register the test cases the test program will execute. The first parameter of this macro matches the name you provided in the former call.</p> <h3>Header definitions</h3>
<p>The test case's header can define the meta-data by using the <code>set_md_var</code>() method, which takes two parameters: the first one specifies the meta-data variable to be set and the second one specifies its value. Both of them are strings.</p> <h3>Configuration variables</h3>
<p>The test case has read-only access to the current configuration variables by means of the <var>bool</var> <code>has_config_var</code>() and the <var>std::string</var> <code>get_config_var</code>() methods, which can be called in any of the three parts of a test case.</p> <h3>Access to the source directory</h3>
<p>It is possible to get the path to the test case's source directory from any of its three components by querying the ‘srcdir’ configuration variable.</p> <h3>Requiring programs</h3>
<p>Aside from the <var>require.progs</var> meta-data variable available in the header only, one can also check for additional programs in the test case's body by using the <code>require_prog</code>() function, which takes the base name or full path of a single binary. Relative paths are forbidden. If it is not found, the test case will be automatically skipped.</p> <h3>Test case finalization</h3>
<p>The test case finalizes either when the body reaches its end, at which point the test is assumed to have <i>passed</i>, or at any explicit call to <code>ATF_PASS</code>(), <code>ATF_FAIL</code>() or <code>ATF_SKIP</code>(). These three macros terminate the execution of the test case immediately. The cleanup routine will be processed afterwards in a completely automated way, regardless of the test case's termination reason.</p>
<p><code>ATF_PASS</code>() does not take any parameters. <code>ATF_FAIL</code>() and <code>ATF_SKIP</code>() take a single string that describes why the test case failed or was skipped, respectively. It is very important to provide a clear error message in both cases so that the user can quickly know why the test did not pass.</p> <h3>Expectations</h3>
<p>Everything explained in the previous section changes when the test case expectations are redefined by the programmer.</p>
<p>Each test case has an internal state called ‘expect’ that describes what the test case expectations are at any point in time. The value of this property can change during execution by any of:</p>
<dl> 
<dt><code>expect_death</code>(<var>reason</var>)</dt> 
<dd>Expects the test case to exit prematurely regardless of the nature of the exit.</dd> 
<dt><code>expect_exit</code>(<var>exitcode</var>, <var>reason</var>)</dt> 
<dd>Expects the test case to exit cleanly. If <var>exitcode</var> is not ‘-1’, the runtime engine will validate that the exit code of the test case matches the one provided in this call. Otherwise, the exact value will be ignored.</dd> 
<dt><code>expect_fail</code>(<var>reason</var>)</dt> 
<dd>Any failure (be it fatal or non-fatal) raised in this mode is recorded. However, such failures do not report the test case as failed; instead, the test case finalizes cleanly and is reported as ‘expected failure’; this report includes the provided <var>reason</var> as part of it. If no error is raised while running in this mode, then the test case is reported as ‘failed’. <p>This mode is useful to reproduce actual known bugs in tests. Whenever the developer fixes the bug later on, the test case will start reporting a failure, signaling the developer that the test case must be adjusted to the new conditions. In this situation, it is useful, for example, to set <var>reason</var> as the bug number for tracking purposes.</p> </dd> 
<dt><code>expect_pass</code>()</dt> 
<dd>This is the normal mode of execution. In this mode, any failure is reported as such to the user and the test case is marked as ‘failed’.</dd> 
<dt><code>expect_race</code>(<var>reason</var>)</dt> 
<dd>Any failure or timeout during the execution of the test case will be considered as if a race condition has been triggered and reported as such. If no problems arise, the test will continue execution as usual.</dd> 
<dt><code>expect_signal</code>(<var>signo</var>, <var>reason</var>)</dt> 
<dd>Expects the test case to terminate due to the reception of a signal. If <var>signo</var> is not ‘-1’, the runtime engine will validate that the signal that terminated the test case matches the one provided in this call. Otherwise, the exact value will be ignored.</dd> 
<dt><code>expect_timeout</code>(<var>reason</var>)</dt> 
<dd>Expects the test case to execute for longer than its timeout.</dd>
</dl> <h3>Helper macros for common checks</h3>
<p>The library provides several macros that are very handy in multiple situations. These basically check some condition after executing a given statement or processing a given expression and, if the condition is not met, they automatically call <code>ATF_FAIL</code>() with an appropriate error message.</p>
<p><code>ATF_REQUIRE</code>() takes an expression and raises a failure if it evaluates to false.</p>
<p><code>ATF_REQUIRE_EQ</code>() takes two expressions and raises a failure if the two do not evaluate to the same exact value. The common style is to put the expected value in the first parameter and the actual value in the second parameter.</p>
<p><code>ATF_REQUIRE_IN</code>() takes an element and a collection and validates that the element is present in the collection.</p>
<p><code>ATF_REQUIRE_MATCH</code>() takes a regular expression and a string and raises a failure if the regular expression does not match the string.</p>
<p><code>ATF_REQUIRE_NOT_IN</code>() takes an element and a collection and validates that the element is not present in the collection.</p>
<p><code>ATF_REQUIRE_THROW</code>() takes the name of an exception and a statement and raises a failure if the statement does not throw the specified exception. <code>ATF_REQUIRE_THROW_RE</code>() takes the name of an exception, a regular expression and a statement, and raises a failure if the statement does not throw the specified exception and if the message of the exception does not match the regular expression.</p>
<p><code>ATF_CHECK_ERRNO</code>() and <code>ATF_REQUIRE_ERRNO</code>() take, first, the error code that the check is expecting to find in the <var>errno</var> variable and, second, a boolean expression that, if evaluates to true, means that a call failed and <var>errno</var> has to be checked against the first value.</p> <h3>Utility functions</h3>
<p>The following functions are provided as part of the <code>atf-c++</code> API to simplify the creation of a variety of tests. In particular, these are useful to write tests for command-line interfaces.</p>
<p><var>void</var> <code>atf::utils::cat_file</code>(<var>const std::string&amp; path</var>, <var>const std::string&amp; prefix</var>);</p>
<p>Prints the contents of <var>path</var> to the standard output, prefixing every line with the string in <var>prefix</var>.</p>
<p><var>bool</var> <code>atf::utils::compare_file</code>(<var>const std::string&amp; path</var>, <var>const std::string&amp; contents</var>);</p>
<p>Returns true if the given <var>path</var> matches exactly the expected inlined <var>contents</var>.</p>
<p><var>void</var> <code>atf::utils::copy_file</code>(<var>const std::string&amp; source</var>, <var>const std::string&amp; destination</var>);</p>
<p>Copies the file <var>source</var> to <var>destination</var>. The permissions of the file are preserved during the code.</p>
<p><var>void</var> <code>atf::utils::create_file</code>(<var>const std::string&amp; path</var>, <var>const std::string&amp; contents</var>);</p>
<p>Creates <var>file</var> with the text given in <var>contents</var>.</p>
<p><var>void</var> <code>atf::utils::file_exists</code>(<var>const std::string&amp; path</var>);</p>
<p>Checks if <var>path</var> exists.</p>
<p><var>pid_t</var> <code>atf::utils::fork</code>(<var>void</var>);</p>
<p>Forks a process and redirects the standard output and standard error of the child to files for later validation with <code>atf::utils::wait</code>(). Fails the test case if the fork fails, so this does not return an error.</p>
<p><var>bool</var> <code>atf::utils::grep_collection</code>(<var>const std::string&amp; regexp</var>, <var>const Collection&amp; collection</var>);</p>
<p>Searches for the regular expression <var>regexp</var> in any of the strings contained in the <var>collection</var>. This is a template that accepts any one-dimensional container of strings.</p>
<p><var>bool</var> <code>atf::utils::grep_file</code>(<var>const std::string&amp; regexp</var>, <var>const std::string&amp; path</var>);</p>
<p>Searches for the regular expression <var>regexp</var> in the file <var>path</var>. The variable arguments are used to construct the regular expression.</p>
<p><var>bool</var> <code>atf::utils::grep_string</code>(<var>const std::string&amp; regexp</var>, <var>const std::string&amp; str</var>);</p>
<p>Searches for the regular expression <var>regexp</var> in the string <var>str</var>.</p><p><var>void</var> <code>atf::utils::redirect</code>(<var>const int fd</var>, <var>const std::string&amp; path</var>);</p><p>Redirects the given file descriptor <var>fd</var> to the file <var>path</var>. This function exits the process in case of an error and does not properly mark the test case as failed. As a result, it should only be used in subprocesses of the test case; specially those spawned by <code>atf::utils::fork</code>().</p>
<p><var>void</var> <code>atf::utils::wait</code>(<var>const pid_t pid</var>, <var>const int expected_exit_status</var>, <var>const std::string&amp; expected_stdout</var>, <var>const std::string&amp; expected_stderr</var>);</p>
<p>Waits and validates the result of a subprocess spawned with <code>atf::utils::wait</code>(). The validation involves checking that the subprocess exited cleanly and returned the code specified in <var>expected_exit_status</var> and that its standard output and standard error match the strings given in <var>expected_stdout</var> and <var>expected_stderr</var>.</p><p>If any of the <var>expected_stdout</var> or <var>expected_stderr</var> strings are prefixed with ‘save:’, then they specify the name of the file into which to store the stdout or stderr of the subprocess, and no comparison is performed.</p> <h2>ENVIRONMENT</h2>
<p>The following variables are recognized by <code>atf-c++</code> but should not be overridden other than for testing purposes:</p>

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
<p>The following shows a complete test program with a single test case that validates the addition operator:</p> <pre>#include &lt;atf-c++.hpp&gt;

ATF_TEST_CASE(addition);
ATF_TEST_CASE_HEAD(addition)
{
    set_md_var(&quot;descr&quot;, &quot;Sample tests for the addition operator&quot;);
}
ATF_TEST_CASE_BODY(addition)
{
    ATF_REQUIRE_EQ(0, 0 + 0);
    ATF_REQUIRE_EQ(1, 0 + 1);
    ATF_REQUIRE_EQ(1, 1 + 0);

    ATF_REQUIRE_EQ(2, 1 + 1);

    ATF_REQUIRE_EQ(300, 100 + 200);
}

ATF_TEST_CASE(open_failure);
ATF_TEST_CASE_HEAD(open_failure)
{
    set_md_var(&quot;descr&quot;, &quot;Sample tests for the open function&quot;);
}
ATF_TEST_CASE_BODY(open_failure)
{
    ATF_REQUIRE_ERRNO(ENOENT, open(&quot;non-existent&quot;, O_RDONLY) == -1);
}

ATF_TEST_CASE(known_bug);
ATF_TEST_CASE_HEAD(known_bug)
{
    set_md_var(&quot;descr&quot;, &quot;Reproduces a known bug&quot;);
}
ATF_TEST_CASE_BODY(known_bug)
{
    expect_fail(&quot;See bug number foo/bar&quot;);
    ATF_REQUIRE_EQ(3, 1 + 1);
    expect_pass();
    ATF_REQUIRE_EQ(3, 1 + 2);
}

ATF_INIT_TEST_CASES(tcs)
{
    ATF_ADD_TEST_CASE(tcs, addition);
    ATF_ADD_TEST_CASE(tcs, open_failure);
    ATF_ADD_TEST_CASE(tcs, known_bug);
}</pre> <h2>SEE ALSO</h2>
<p>atf-test-program(1), <a href="/docs/linux/man/4-atf-test-case/">atf-test-case</a>(4)</p>
