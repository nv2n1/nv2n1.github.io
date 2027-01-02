---
title: "kyua-test(1)"
name: "kyua-test"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-test/"
description: "kyua test – Runs tests"
---

<p><code>kyua test</code> – Runs tests</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua test</code></td> <td>[<code>--build-root</code> <var>path</var>] [<code>--kyuafile</code> <var>file</var>] [<code>--results-file</code> <var>file</var>] [<var>test_filter1 .. test_filterN</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua test</code> command loads a test suite definition from a kyuafile(5), runs the tests defined in it, and records the results into a new results file. By default, all tests in the test suite are executed but the optional arguments to <code>kyua test</code> can be used to select which test programs or test cases to run. These are filters and are described below in Test filters.</p>
<p>Every test executed by <code>kyua test</code> is run under a controlled environment as described in Test isolation.</p>
<p>The following subcommand options are recognized:</p>
<dl> 
<dt><code>--build-root</code> <var>path</var></dt> 
<dd>Specifies the build root in which to find the test programs referenced by the Kyuafile, if different from the Kyuafile's directory. See Build directories below for more information.</dd> 
<dt><code>--kyuafile</code> <var>path</var>, <code>-k</code> <var>path</var></dt> 
<dd>Specifies the Kyuafile to process. Defaults to a Kyuafile file in the current directory.</dd> 
<dt><code>--results-file</code> <var>path</var>, <code>-s</code> <var>path</var></dt> 
<dd>Specifies the results file to create. Defaults to ‘LATEST’, which causes <code>kyua test</code> to automatically generate a new results file for the test run. <p>The following values are accepted:</p> <dl> 
<dt>‘NEW’</dt> 
<dd>Requests the automatic generation of a new results filename based on the test suite being run and the current time.</dd> 
<dt>Explicit filename (aka everything else)</dt> 
<dd>Store the results file where indicated.</dd> </dl> <p>See Results files for more details.</p> </dd>
</dl>
<p>You can later inspect the results of the test run in more detail by using kyua-report(1) or you can execute a single test case with debugging functionality by using kyua-debug(1).</p> <h3>Build directories</h3>
<p><i>Build directories</i> (or object directories, target directories, product directories, etc.) is the concept that allows a developer to keep the source tree clean from build products by asking the build system to place such build products under a separate subtree.</p>
<p>Most build systems today support build directories. For example, the GNU Automake/Autoconf build system exposes such concept when invoked as follows:</p> <pre>$ cd my-project-1.0
$ mkdir build
$ cd build
$ ../configure
$ make</pre> <p>Under such invocation, all the results of the build are left in the my-project-1.0/build/ subdirectory while maintaining the contents of my-project-1.0/ intact.</p>
<p>Because build directories are an integral part of most build systems, and because they are a tool that developers use frequently, <code>kyua test</code> supports build directories too. This manifests in the form of <code>kyua test</code> being able to run tests from build directories while reading the (often immutable) test suite definition from the source tree.</p>
<p>One important property of build directories is that they follow (or need to follow) the exact same layout as the source tree. For example, consider the following directory listings:</p> <pre>src/Kyuafile
src/bin/ls/
src/bin/ls/Kyuafile
src/bin/ls/ls.c
src/bin/ls/ls_test.c
src/sbin/su/
src/sbin/su/Kyuafile
src/sbin/su/su.c
src/sbin/su/su_test.c

obj/bin/ls/
obj/bin/ls/ls*
obj/bin/ls/ls_test*
obj/sbin/su/
obj/sbin/su/su*
obj/sbin/su/su_test*</pre> <p>Note how the directory layout within src/ matches that of obj/. The src/ directory contains only source files and the definition of the test suite (the Kyuafiles), while the obj/ directory contains only the binaries generated during a build.</p>
<p>All commands that deal with the workspace support the <code>--build-root</code> <var>path</var> option. When this option is provided, the directory specified by the option is considered to be the root of the build directory. For example, considering our previous fake tree layout, we could invoke <code>kyua test</code> as any of the following:</p> <pre>$ kyua test --kyuafile=src/Kyuafile --build-root=obj
$ cd src &amp;&amp; kyua test --build-root=../obj</pre> <h3>Results files</h3>
<p>Results files contain, as their name implies, the results of the execution of a test suite. Each test suite executed by kyua-test(1) generates a new results file, and such results files can be loaded later on by inspection commands such as kyua-report(1) to analyze their contents.</p>
<p>Results files support identifier-based lookups and also path name lookups. The differences between the two are described below.</p>
<p>The default naming scheme for the results files provides simple support for identifier-based lookups and historical recording of test suite runs. Each results file is given an identifier derived from the test suite that generated it and the time the test suite was run. Kyua can later look up results files by these fields.</p>
<p>The identifier follows this pattern:</p> <pre>&lt;test_suite&gt;.&lt;YYYYMMDD&gt;-&lt;HHMMSS&gt;-&lt;uuuuuu&gt;</pre> <p>where ‘test_suite’ is the path to the root of the test suite that was run with all slashes replaced by underscores and ‘YYYYMMDD-HHMMSS-uuuuuu’ is a timestamp with microsecond resolution.</p>
<p>When using the default naming scheme, results files are stored in the ~/.kyua/store/ subdirectory and each file holds a name of the form:</p> <pre>~/.kyua/store/results.&lt;identifier&gt;.db</pre> <p>Results files are simple SQLite databases with the schema described in the /usr/share/kyua/store/schema_v?.sql files. For details on the schema, please refer to the heavily commented SQL file.</p> <h3>Test filters</h3>
<p>A <i>test filter</i> is a string that is used to match test cases or test programs in a test suite. Filters have the following form:</p> <pre>test_program_name[:test_case_name]</pre> <p>Where ‘test_program_name’ is the name of a test program or a subdirectory in the test suite, and ‘test_case_name’ is the name of a test case.</p> <h3>Test isolation</h3>
<p>The test programs and test cases run by <code>kyua test</code> are all executed in a deterministic environment. This known, clean environment serves to make the test execution as reproducible as possible and also to prevent clashes between tests that may, for example, create auxiliary files with overlapping names.</p>
<p>For plain test programs and for TAP test programs, the whole test program is run under a single instance of the environment described in this page. For ATF test programs (see atf(7)), each individual test case <i>and</i> test cleanup routine are executed in separate environments.</p>
<dl> 
<dt>Process space</dt> 
<dd>Each test is executed in an independent processes. Corollary: the test can do whatever it wants to the current process (such as modify global variables) without having to undo such changes.</dd> 
<dt>Session and process group</dt> 
<dd>The test is executed in its own session and its own process group. There is no controlling terminal attached to the session. <p>Should the test spawn any children, the children should maintain the same session and process group. Modifying any of these settings prevents <code>kyua test</code> from being able to kill any stray subprocess as part of the cleanup phase. If modifying these settings is necessary, or if any subprocess started by the test decides to use a different process group or session, it is the responsibility of the test to ensure those subprocesses are forcibly terminated during cleanup.</p> </dd> 
<dt>Work directory</dt> 
<dd>The test is executed in a temporary directory automatically created by the runtime engine. Corollary: the test can write to its current directory without needing to clean any files and/or directories it creates. The runtime engine takes care to recursively delete the temporary directories after the execution of a test case. Any file systems mounted within the temporary directory are also unmounted.</dd> 
<dt>Home directory</dt> 
<dd>The <var>HOME</var> environment variable is set to the absolute path of the work directory.</dd> 
<dt>Umask</dt> 
<dd>The value of the umask is set to 0022.</dd> 
<dt>Environment</dt> 
<dd>The <var>LANG</var>, <var>LC_ALL</var>, <var>LC_COLLATE</var>, <var>LC_CTYPE</var>, <var>LC_MESSAGES</var>, <var>LC_MONETARY</var>, <var>LC_NUMERIC</var> and <var>LC_TIME</var> variables are unset. <p>The <var>TZ</var> variable is set to ‘UTC’.</p> <p>The <var>TMPDIR</var> variable is set to the absolute path of the work directory. This is to prevent the test from mistakenly using a temporary directory outside of the automatically-managed work directory, should the test use the <a href="/docs/linux/man/3-mktemp/">mktemp</a>(3) familiy of functions.</p> </dd> 
<dt>Process limits</dt> 
<dd>The maximum soft core size limit is raised to its corresponding hard limit. This is a simple, best-effort attempt at allowing tests to dump core for further diagnostic purposes.</dd> 
<dt>Configuration varibles</dt> 
<dd>The test engine may pass run-time configuration variables to the test program via the environment. The name of the configuration variable is prefixed with ‘TEST_ENV_’ so that a configuration variable of the form ‘foo=bar’ becomes accessible in the environment as ‘TEST_ENV_foo=bar’.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>kyua test</code> command returns 0 if all executed test cases pass or 1 if any of the executed test cases fails or if any of the given test case filters does not match any test case.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>EXAMPLES</h2> <h3>Workflow with results files</h3>
<p>If one runs the following command twice in a row:</p> <pre>kyua test -k /usr/tests/Kyuafile</pre> <p>the two executions will generate two different files with names like:</p> <pre>~/.kyua/store/results.usr_tests.20140731-150500-196784.db
~/.kyua/store/results.usr_tests.20140731-151730-997451.db</pre> <p>Taking advantage of the default naming scheme, the following commands would all generate a report for the results of the <i>latest</i> execution of the test suite:</p> <pre>cd /usr/tests &amp;&amp; kyua report
cd /usr/tests &amp;&amp; kyua report --results-file=LATEST
kyua report --results-file=/usr/tests
kyua report --results-file=usr_tests
kyua report --results-file=usr_tests.20140731-151730-997451</pre> <p>But it is also possible to explicitly load data for older runs or from explicitly-named files:</p> <pre>kyua report \
    --results-file=usr_tests.20140731-150500-196784
kyua report \
    --results-file=~/.kyua/store/results.usr_tests.20140731-150500-196784.db</pre> <h2>SEE ALSO</h2>
<p>kyua(1), kyua-report(1), kyuafile(5)</p>
