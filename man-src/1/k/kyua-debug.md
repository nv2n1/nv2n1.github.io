---
title: "kyua-debug(1)"
name: "kyua-debug"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kyua-debug/"
description: "kyua debug – Executes a single test case with facilities for debugging"
---

<p><code>kyua debug</code> – Executes a single test case with facilities for debugging</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>kyua debug</code></td> <td>[<code>--build-root</code> <var>path</var>] [<code>--kyuafile</code> <var>file</var>] [<code>--stdout</code> <var>path</var>] [<code>--stderr</code> <var>path</var>] <var>test_case</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>kyua debug</code> command provides a mechanism to execute a single test case bypassing some of the Kyua infrastructure and allowing the user to poke into the execution behavior of the test.</p>
<p>The test case to run is selected by providing a test filter, described below in Test filters, that matches a single test case. The test case is executed and its result is printed as the last line of the output of the tool.</p>
<p>The test executed by <code>kyua debug</code> is run under a controlled environment as described in Test isolation.</p>
<p>At the moment, the <code>kyua debug</code> command allows the following aspects of a test case execution to be tweaked:</p>
<ul> <li>Redirection of the test case's stdout and stderr to the console (the default) or to arbitrary files. See the <code>--stdout</code> and <code>--stderr</code> options below.</li>
</ul>
<p>The following subcommand options are recognized:</p>
<dl> 
<dt><code>--build-root</code> <var>path</var></dt> 
<dd>Specifies the build root in which to find the test programs referenced by the Kyuafile, if different from the Kyuafile's directory. See Build directories below for more information.</dd> 
<dt><code>--kyuafile</code> <var>file</var>, <code>-k</code> <var>file</var></dt> 
<dd>Specifies the Kyuafile to process. Defaults to Kyuafile file in the current directory.</dd> 
<dt><code>--stderr</code> <var>path</var></dt> 
<dd>Specifies the file to which to send the standard error of the test program's body. The default is /dev/stderr, which is a special character device that redirects the output to standard error on the console.</dd> 
<dt><code>--stdout</code> <var>path</var></dt> 
<dd>Specifies the file to which to send the standard output of the test program's body. The default is /dev/stdout, which is a special character device that redirects the output to standard output on the console.</dd>
</dl>
<p>For example, consider the following Kyua session:</p> <pre>$ kyua test
kernel/fs:mkdir  -&gt;  passed
kernel/fs:rmdir  -&gt;  failed: Invalid argument

1/2 passed (1 failed)</pre> <p>At this point, we do not have a lot of information regarding the failure of the ‘kernel/fs:rmdir’ test. We can run this test through the <code>kyua debug</code> command to inspect its output a bit closer, hoping that the test case is kind enough to log its progress:</p> <pre>$ kyua debug kernel/fs:rmdir
Trying rmdir('foo')
Trying rmdir(NULL)
kernel/fs:rmdir  -&gt;  failed: Invalid argument</pre> <p>Luckily, the offending test case was printing status lines as it progressed, so we could see the last attempted call and we can know match the failure message to the problem.</p> <h3>Build directories</h3>
<p><i>Build directories</i> (or object directories, target directories, product directories, etc.) is the concept that allows a developer to keep the source tree clean from build products by asking the build system to place such build products under a separate subtree.</p>
<p>Most build systems today support build directories. For example, the GNU Automake/Autoconf build system exposes such concept when invoked as follows:</p> <pre>$ cd my-project-1.0
$ mkdir build
$ cd build
$ ../configure
$ make</pre> <p>Under such invocation, all the results of the build are left in the my-project-1.0/build/ subdirectory while maintaining the contents of my-project-1.0/ intact.</p>
<p>Because build directories are an integral part of most build systems, and because they are a tool that developers use frequently, <code>kyua debug</code> supports build directories too. This manifests in the form of <code>kyua debug</code> being able to run tests from build directories while reading the (often immutable) test suite definition from the source tree.</p>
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
<p>All commands that deal with the workspace support the <code>--build-root</code> <var>path</var> option. When this option is provided, the directory specified by the option is considered to be the root of the build directory. For example, considering our previous fake tree layout, we could invoke <code>kyua debug</code> as any of the following:</p> <pre>$ kyua debug --kyuafile=src/Kyuafile --build-root=obj
$ cd src &amp;&amp; kyua debug --build-root=../obj</pre> <h3>Test filters</h3>
<p>A <i>test filter</i> is a string that is used to match test cases or test programs in a test suite. Filters have the following form:</p> <pre>test_program_name[:test_case_name]</pre> <p>Where ‘test_program_name’ is the name of a test program or a subdirectory in the test suite, and ‘test_case_name’ is the name of a test case.</p> <h3>Test isolation</h3>
<p>The test programs and test cases run by <code>kyua debug</code> are all executed in a deterministic environment. This known, clean environment serves to make the test execution as reproducible as possible and also to prevent clashes between tests that may, for example, create auxiliary files with overlapping names.</p>
<p>For plain test programs and for TAP test programs, the whole test program is run under a single instance of the environment described in this page. For ATF test programs (see atf(7)), each individual test case <i>and</i> test cleanup routine are executed in separate environments.</p>
<dl> 
<dt>Process space</dt> 
<dd>Each test is executed in an independent processes. Corollary: the test can do whatever it wants to the current process (such as modify global variables) without having to undo such changes.</dd> 
<dt>Session and process group</dt> 
<dd>The test is executed in its own session and its own process group. There is no controlling terminal attached to the session. <p>Should the test spawn any children, the children should maintain the same session and process group. Modifying any of these settings prevents <code>kyua debug</code> from being able to kill any stray subprocess as part of the cleanup phase. If modifying these settings is necessary, or if any subprocess started by the test decides to use a different process group or session, it is the responsibility of the test to ensure those subprocesses are forcibly terminated during cleanup.</p> </dd> 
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
<p>The <code>kyua debug</code> command returns 0 if the test case passes or 1 if the test case fails.</p>
<p>Additional exit codes may be returned as described in kyua(1).</p> <h2>SEE ALSO</h2>
<p>kyua(1), kyuafile(5)</p>
