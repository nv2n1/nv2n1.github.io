---
title: "mysql-test-run.pl(1)"
name: "mysql-test-run-pl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mysql-test-run-pl/"
description: "mariadb-test-run.pl – run MariaDB test suite"
---

<p>mariadb-test-run.pl – run MariaDB test suite</p> <h2>SYNOPSIS</h2>
<pre><code>mariadb-test-run.pl [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mariadb-test-run.pl</b> Perl script is the main application used to run the MariaDB test suite. It invokes <b>mariadb-test</b> to run individual test cases.</p>
<p>Invoke <b>mariadb-test-run.pl</b> in the mariadb-test directory like this:</p>
 <pre>shell&gt; <b>mariadb-test-run.pl [</b><b></b><i>options</i><b>] [</b><b></b><i>test_name</i><b>] ...</b></pre> <p>Each <i>test_name</i> argument names a test case. The test case file that corresponds to the test name is t/<i>test_name</i>.test.</p>
<p>For each <i>test_name</i> argument, <b>mariadb-test-run.pl</b> runs the named test case. With no <i>test_name</i> arguments, <b>mariadb-test-run.pl</b> runs all .test files in the t subdirectory.</p>
<p>If no suffix is given for the test name, a suffix of .test is assumed. Any leading path name is ignored. These commands are equivalent:</p>
 <pre>shell&gt; <b>mariadb-test-run.pl mytest</b>
shell&gt; <b>mariadb-test-run.pl mytest.test</b>
shell&gt; <b>mariadb-test-run.pl t/mytest.test</b></pre> <p>A suite name can be given as part of the test name. That is, the syntax for naming a test is:</p>
 <pre>[<i>suite_name</i>.]<i>test_name</i>[.<i>suffix</i>]</pre> <p>If a suite name is given, <b>mariadb-test-run.pl</b> looks in that suite for the test. The test file corresponding to a test named <i>suite_name.test_name</i> is found in suite/<i>suite_name</i>/t/<i>test_name</i>.test. There is also an implicit suite name main for the tests in the top t directory. With no suite name, <b>mariadb-test-run.pl</b> looks in the default list of suites for a match and runs the test in any suites where it finds the test. Suppose that the default suite list is main, binlog, rpl, and that a test mytest.test exists in the main and rpl suites. With an argument of mytest or mytest.test, <b>mariadb-test-run.pl</b> will run mytest.test from the main and rpl suites.</p>
<p>To run a family of test cases for which the names share a common prefix, use the <b>--do-test=</b><b></b><i>prefix</i> option. For example, <b>--do-test=rpl</b> runs the replication tests (test cases that have names beginning with rpl). <b>--skip-test</b> has the opposite effect of skipping test cases for which the names share a common prefix.</p>
<p>The argument for the <b>--do-test</b> and <b>--skip-test</b> options also allows more flexible specification of which tests to perform or skip. If the argument contains a pattern metacharacter other than a lone period, it is interpreted as a Perl regular expression and applies to test names that match the pattern. If the argument contains a lone period or does not contain any pattern metacharacters, it is interpreted the same way as previously and matches test names that begin with the argument value. For example, <b>--do-test=testa</b> matches tests that begin with testa, <b>--do-test=main.testa</b> matches tests in the main test suite that begin with testa, and <b>--do-test=main.*testa</b> matches test names that contain main followed by testa with anything in between. In the latter case, the pattern match is not anchored to the beginning of the test name, so it also matches names such as xmainytesta.</p>
<p>To perform setup prior to running tests, <b>mariadb-test-run.pl</b> needs to invoke <b>mariadbd</b> with the <b>--bootstrap</b> and <b>--skip-grant-tables</b> options. If MariaDB was configured with the <b>--disable-grant-options</b> option, <b>--bootstrap</b>, <b>--skip-grant-tables</b>, and <b>--init-file</b> will be disabled. To handle this, set the MYSQLD_BOOTSTRAP environment variable to the full path name of a server that has all options enabled. <b>mariadb-test-run.pl</b> will use that server to perform setup; it is not used to run the tests.</p>
<p>The init_file test will fail if <b>--init-file</b> is disabled. This is an expected failure that can be handled as follows:</p>
 <pre>shell&gt; <b>export MYSQLD_BOOTSTRAP</b>
shell&gt; <b>MYSQLD_BOOTSTRAP=/full/path/to/mariadbd</b>
shell&gt; <b>make test force=&quot;--skip-test=init_file&quot;</b></pre> <p>To run <b>mariadb-test-run.pl</b> on Windows, you'll need either Cygwin or ActiveState Perl to run it. You may also need to install the modules required by the script. To run the test script, change location into the mariadb-test directory, set the MTR_VS_CONFIG environment variable to the configuration you selected earlier (or use the <b>--vs-config</b> option), and invoke <b>mariadb-test-run.pl</b>. For example (using Cygwin and the <b>bash</b> shell):</p>
 <pre>shell&gt; <b>cd mariadb-test</b>
shell&gt; <b>export MTR_VS_CONFIG=debug</b>
shell&gt; <b>./mariadb-test-run.pl --force --timer</b>
shell&gt; <b>./mariadb-test-run.pl --force --timer --ps-protocol</b></pre> <p><b>mariadb-test-run.pl</b> uses several environment variables. Some of them are listed in the following table. Some of these are set from the outside and used by <b>mariadb-test-run.pl</b>, others are set by <b>mariadb-test-run.pl</b> instead, and may be referred to in tests.</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Variable</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>MTR_VERSION</td> <td>If set to 1, will run the older version 1 of <b>mariadb-test-run.pl</b>. This will affect what functionailty is available and what command line options are supported.</td> </tr> <tr> <td>MTR_MEM</td> <td>If set to anything, will run tests with files in &quot;memory&quot; using tmpfs or ramdisk. Not available on Windows. Same as <b>--mem</b> option</td> </tr> <tr> <td>MTR_PARALLEL</td> <td>If set, defines number of parallel threads executing tests. Same as <b>--parallel</b> option</td> </tr> <tr> <td>MTR_BUILD_THREAD</td> <td>If set, defines which port number range is used for the server</td> </tr> <tr> <td>MTR_PORT_BASE</td> <td>If set, defines which port number range is used for the server</td> </tr> <tr> <td>MTR_<i>NAME</i>_TIMEOUT</td> <td>Setting of a timeout in minutes or seconds, corresponding to command line option <b>--</b><b></b><i>name</i><b>-timeout</b>. Available timeout names are TESTCASE, SUITE (both in minutes) and START, SHUTDOWN (both in seconds). These variables are supported from MySQL 5.1.44.</td> </tr> <tr> <td>MYSQL_TEST</td> <td>Path name to <b>mariadb-test</b> binary</td> </tr> <tr> <td>MYSQLD_BOOTSTRAP</td> <td>Full path name to <b>mariadbd</b> that has all options enabled</td> </tr> <tr> <td>MYSQLTEST_VARDIR</td> <td>Path name to the var directory that is used for logs, temporary files, and so forth</td> </tr> <tr> <td>MYSQL_TEST_DIR</td> <td>Full path to the mariadb-test directory where tests are being run from</td> </tr> <tr> <td>MYSQL_TMP_DIR</td> <td>Path to temp directory used for temporary files during tests</td> </tr>
</table>

<p>The variable MTR_PORT_BASE was added in MySQL 5.1.45 as a more logical replacement for MTR_BUILD_THREAD. It gives the actual port number directly (will be rounded down to a multiple of 10). If you use MTR_BUILD_THREAD, the port number is found by multiplying this by 10 and adding 10000.</p>
<p>Tests sometimes rely on certain environment variables being defined. For example, certain tests assume that MARIADB-TEST is defined so that <b>mariadb-test</b> can invoke itself with exec $MYSQL_TEST.</p>
<p>Other tests may refer to the last three variables listed in the preceding table, to locate files to read or write. For example, tests that need to create files will typically put them in $MYSQL_TMP_DIR/<i>file_name</i>.</p>
<p>If you are running <b>mariadb-test-run.pl</b> version 1 by setting MTR_VERSION, note that this only affects the test driver, not the test client (and its language) or the tests themselves.</p>
<p>A few tests might not run with version 1 because they depend on some feature of version 2. You may have those tests skipped by adding the test name to the file lib/v1/incompatible.tests. This feature is available from MySQL 5.1.40.</p>
<p><b>mariadb-test-run.pl</b> supports the options in the following list. An argument of <b>--</b> tells <b>mariadb-test-run.pl</b> not to process any following arguments as options.</p>

<p>•<b>--help</b>, <b>-h</b></p><p>Display a help message and exit.</p> 
<p>•<b>--big-test</b></p><p>Allow tests marked as &quot;big&quot; to run. Tests can be thus marked by including the line <b>--source include/big_test.inc</b>, and they will only be run if this option is given, or if the environment variable BIG_TEST is set to 1. Repeat this option twice to run only &quot;big&quot; tests.</p>
<p>This is typically used for tests that take a very long to run, or that use many resources, so that they are not suitable for running as part of a normal test suite run.</p> 
<p>•<b>--boot-dbx</b></p><p>Run the mariadbd server used for bootstrapping the database through the dbx debugger.</p> 
<p>•<b>--boot-ddd</b></p><p>Run the mariadbd server used for bootstrapping the database through the ddd debugger.</p> 
<p>•<b>--boot-gdb</b></p><p>Run the mariadbd server used for bootstrapping the database through the gdb debugger.</p> 
<p>•<b>--[mtr-]build-thread=</b><b></b><i>number</i></p><p>Specify a number to calculate port numbers from. The formula is 10 * <i>build_thread</i> + 10000. Instead of a number, it can be set to auto, which is also the default value, in which case <b>mariadb-test-run.pl</b> will allocate a number unique to this host.</p>
<p>The value (number or auto) can also be set with the MTR_BUILD_THREAD environment variable.</p>
<p>The more logical <b>--port-base</b> is supported as an alternative.</p> 
<p>•<b>--callgrind</b></p><p>Instructs <b>valgrind</b> to use <b>callgrind</b>.</p> 
<p>•<b>--check-testcases</b></p><p>Check test cases for side effects. This is done by checking system state before and after each test case; if there is any difference, a warning to that effect will be written, but the test case will not be marked as failed because of it. This check is enabled by default.</p> 
<p>•<b>--client-bindir=</b><b></b><i>path</i></p><p>The path to the directory where client binaries are located.</p> 
<p>•<b>--client-dbx</b></p><p>Start <b>mariadb-test</b> in the <b>dbx</b> debugger.</p> 
<p>•<b>--client-ddd</b></p><p>Start <b>mariadb-test</b> in the <b>ddd</b> debugger.</p> 
<p>•<b>--client-debugger=</b><b></b><i>debugger</i></p><p>Start <b>mariadb-test</b> in the named debugger.</p> 
<p>•<b>--client-gdb</b></p><p>Start <b>mariadb-test</b> in the <b>gdb</b> debugger.</p> 
<p>•<b>--client-libdir=</b><b></b><i>path</i></p><p>The path to the directory where client libraries are located.</p> 
<p>•<b>--combination=</b><b></b><i>value</i></p><p>Extra options to pass to <b>mariadbd</b>. The value should consist of one or more comma-separated <b>mariadbd</b> options. This option is similar to <b>--mariadbd</b> but should be given two or more times. <b>mariadb-test-run.pl</b> executes multiple test runs, using the options for each instance of <b>--combination</b> in successive runs. If <b>--combination</b> is given only once, it has no effect. For test runs specific to a given test suite, an alternative to the use of <b>--combination</b> is to create a combinations file in the suite directory. The file should contain a section of options for each test run.</p> 
<p>•<b>--comment=</b><b></b><i>str</i></p><p>Write <i>str</i> to the output within lines filled with #, as a form of banner.</p> 
<p>•<b>--compress</b></p><p>Compress all information sent between the client and the server if both support compression.</p> 
<p>•<b>--cursor-protocol</b></p><p>Use the cursor protocol between client and server (implies <b>--ps-protocol</b>).</p> 
<p>•<b>--dbx</b></p><p>Start the <b>mariadbd(s)</b> in the <b>dbx</b> debugger.</p> 
<p>•<b>--ddd</b></p><p>Start the <b>mariadbd(s)</b> in the <b>ddd</b> debugger.</p> 
<p>•<b>--debug</b></p><p>Dump trace output for all clients and servers.</p> 
<p>•<b>--debug-common</b></p><p>Same as <b>--debug</b>, but sets the 'd' debug flags to &quot;query,info,error,enter,exit&quot;.</p> 
<p>•<b>--debug-server</b></p><p>Use debug version of server, but without turning on tracing.</p> 
<p>•<b>--debugger=</b><b></b><i>debugger</i></p><p>Start <b>mariadbd</b> using the named debugger.</p> 
<p>•<b>--debug-sync-timeout=</b><b></b><i>N</i></p><p>Controls whether the Debug Sync facility for testing and debugging is enabled. The option value is a timeout in seconds. The default value is 300. A value of 0 disables Debug Sync. The value of this option also becomes the default timeout for individual synchronization points.</p>
<p><b>mariadb-test-run.pl</b> passes <b>--loose-debug-sync-timeout=</b><b></b><i>N</i> to <b>mariadbd</b>. The <b>--loose</b> prefix is used so that <b>mariadbd</b> does not fail if Debug Sync is not compiled in.</p> 
<p>•<b>--defaults-file=</b><b></b><i>file_name</i></p><p>Use the named file as fixed config file template for all tests.</p> 
<p>•<b>--defaults_extra_file=</b><b></b><i>file_name</i></p><p>Add setting from the named file to all generated configs.</p> 
<p>•<b>--do-test=</b><b></b><i>prefix</i>|<b></b><i>regex</i></p><p>Run all test cases having a name that begins with the given <i>prefix</i> value, or fulfils the <i>regex</i>. This option provides a convenient way to run a family of similarly named tests.</p>
<p>The argument for the <b>--do-test</b> option also allows more flexible specification of which tests to perform. If the argument contains a pattern metacharacter other than a lone period, it is interpreted as a Perl regular expression and applies to test names that match the pattern. If the argument contains a lone period or does not contain any pattern metacharacters, it is interpreted the same way as previously and matches test names that begin with the argument value. For example, <b>--do-test=testa</b> matches tests that begin with testa, <b>--do-test=main.testa</b> matches tests in the main test suite that begin with testa, and <b>--do-test=main.*testa</b> matches test names that contain main followed by testa with anything in between. In the latter case, the pattern match is not anchored to the beginning of the test name, so it also matches names such as xmainytestz.</p> 
<p>•<b>--dry-run</b></p><p>Don't run any tests, print the list of tests that were selected for execution.</p> 
<p>•<b>--embedded-server</b></p><p>Use a version of <b>mariadb-test</b> built with the embedded server.</p> 
<p>•<b>--enable-disabled</b></p><p>Ignore any disabled.def file, and also run tests marked as disabled. Success or failure of those tests will be reported the same way as other tests.</p> 
<p>•<b>--experimental=</b><b></b><i>file_name</i></p><p>Specify a file that contains a list of test cases that should be displayed with the [ exp-fail ] code rather than [ fail ] if they fail.</p>
<p>For an example of a file that might be specified via this option, see mariadb-test/collections/default.experimental.</p> 
<p>•<b>--extern</b> <i>option</i>=<i>value</i></p><p>Use an already running server. The option/value pair is what is needed by the <b>mariadb</b> client to connect to the server. Each <b>--extern</b> option can only take one option/value pair as an argument, so you need to repeat <b>--extern</b> for each pair needed. Example:</p>
 <pre>      ./mariadb-test-run.pl --extern socket=var/tmp/mariadbd.1.sock alias</pre> <p>Note: If a test case has an .opt file that requires the server to be restarted with specific options, the file will not be used. The test case likely will fail as a result.</p> 
<p>•<b>--fast</b></p><p>Do not perform controlled shutdown when servers need to be restarted or at the end of the test run. This is equivalent to using --shutdown-timeout=0.</p> 
<p>•<b>--force-restart</b></p><p>Always restart servers between tests.</p> 
<p>•<b>--force</b></p><p>Normally, <b>mariadb-test-run.pl</b> exits if a test case fails. <b>--force</b> causes execution to continue regardless of test case failure.</p> 
<p>•<b>--gcov</b></p><p>Collect coverage information after the test. The result is a <b>gcov</b> file per source and header file.</p> 
<p>•<b>--gcov-src-dir</b></p><p>Colllect coverage only within the given subdirectory. For example, if you're only developing the SQL layer, it makes sense to use <b>--gcov-src-dir=sql</b>.</p> 
<p>•<b>--gdb</b></p><p>Start the <b>mariadbd(s)</b> in the <b>gdb</b> debugger.</p> 
<p>•<b>--gprof</b></p><p>Collect profiling information using the <b>gprof</b> profiling tool.</p> 
<p>•<b>--manual-dbx</b></p><p>Use a server that has already been started by the user in the <b>dbx</b> debugger.</p> 
<p>•<b>--manual-ddd</b></p><p>Use a server that has already been started by the user in the <b>ddd</b> debugger.</p> 
<p>•<b>--manual-debug</b></p><p>Use a server that has already been started by the user in a debugger.</p> 
<p>•<b>--manual-gdb</b></p><p>Use a server that has already been started by the user in the <b>gdb</b> debugger.</p> 
<p>•<b>--manual-lldb</b></p><p>Use a server that has already been started by the user in the <b>lldb</b> debugger.</p> 
<p>•<b>--mark-progress</b></p><p>Marks progress with timing (in milliseconds) and line number in var/log/<i>testname</i>.progress.</p> 
<p>•<b>--max-connections=</b><b></b><i>num</i></p><p>The maximum number of simultaneous server connections that may be used per test. If not set, the maximum is 128. Minimum allowed limit is 8, maximum is 5120. Corresponds to the same option for <b>mariadb-test</b>.</p> 
<p>•<b>--max-save-core=</b><b></b><i>N</i></p><p>Limit the number of core files saved, to avoid filling up disks in case of a frequently crashing server. Defaults to 5, set to 0 for no limit. May also be set with the environment variable MTR_MAX_SAVE_CORE</p> 
<p>•<b>--max-save-datadir=</b><b></b><i>N</i></p><p>Limit the number of data directories saved after failed tests, to avoid filling up disks in case of frequent failures. Defaults to 20, set to 0 for no limit. May also be set with the environment variable MTR_MAX_SAVE_DATADIR</p> 
<p>•<b>--max-test-fail=</b><b></b><i>N</i></p><p>Stop execution after the specified number of tests have failed, to avoid using up resources (and time) in case of massive failures. retries are not counted, nor are failures of tests marked experimental. Defaults to 10, set to 0 for no limit. May also be set with the environment variable MTR_MAX_TEST_FAIL</p> 
<p>•<b>--mem</b></p><p>This option is not supported on Windows.</p>
<p>Run the test suite in memory, using tmpfs or ramdisk. This can decrease test times significantly, in particular if you would otherwise be running over a remote file system. <b>mariadb-test-run.pl</b> attempts to find a suitable location using a built-in list of standard locations for tmpfs and puts the var directory there. This option also affects placement of temporary files, which are created in var/tmp.</p>
<p>The default list includes /dev/shm. You can also enable this option by setting the environment variable MTR_MEM[=<i>dir_name</i>]. If <i>dir_name</i> is given, it is added to the beginning of the list of locations to search, so it takes precedence over any built-in locations.</p>
<p>Once you have run tests with <b>--mem</b> within a mariadb-testdirectory, a soflink var will have been set up to the temporary directory, and this will be re-used the next time, until the soflink is deleted. Thus, you do not have to repeat the <b>--mem</b> option next time.</p> 
<p>•<b>--mariadbd=</b><b></b><i>value</i></p><p>Extra options to pass to <b>mariadbd</b>. The value should consist of one or more comma-separated <b>mariadbd</b> options.</p> 
<p>•<b>--mariadbd-env=</b><b></b><i>VAR=VAL</i></p><p>Specify additional environment settings for &quot;mariadbd&quot;. Use additional <b>--mariadbd-env</b> options to set more than one variable.</p> 
<p>•<b>--nocheck-testcases</b></p><p>Disable the check for test case side effects; see <b>--check-testcases</b> for a description.</p> 
<p>•<b>--noreorder</b></p><p>Do not reorder tests to reduce number of restarts, but run them in exactly the order given. If a whole suite is to be run, the tests are run in alphabetical order, though similar combinations will be grouped together. If more than one suite is listed, the tests are run one suite at a time, in the order listed.</p> 
<p>•<b>--notimer</b></p><p>Cause <b>mariadb-test</b> not to generate a timing file. The effect of this is that the report from each test case does not include the timing in milliseconds as it normally does.</p> 
<p>•<b>--nowarnings</b></p><p>Do not look for and report errors and warning in the server logs.</p> 
<p>•<b>--parallel={</b><b></b><i>N</i><b>|auto}</b></p><p>Run tests using <i>N</i> parallel threads. By default, 1 thread is used. Use <b>--parallel=auto</b> for auto-setting of <i>N</i>.</p> 
<p>•<b>--[mtr-]port-base=</b><b></b><i>P</i></p><p>Specify base of port numbers to be used; a block of 10 will be allocated. <i>P</i> should be divisible by 10; if it is not, it will be rounded down. If running with more than one parallel test thread, thread 2 will use the next block of 10 and so on.</p>
<p>If the port number is given as auto, which is also the default, <b>mariadb-test-run.pl</b> will allocate a number unique to this host. The value may also be given with the environment variable MTR_PORT_BASE.</p>
<p>If both <b>--build-thread</b> and <b>--port-base</b> are used, <b>--port-base</b> takes precedence.</p> 
<p>•<b>--print-testcases</b></p><p>Do not run any tests, but print details about all tests, in the order they would have been run.</p> 
<p>•<b>--ps-protocol</b></p><p>Use the binary protocol between client and server.</p> 
<p>•<b>--record</b></p><p>Pass the <b>--record</b> option to <b>mariadb-test</b>. This option requires a specific test case to be named on the command line.</p> 
<p>•<b>--reorder</b></p><p>Reorder tests to minimize the number of server restarts needed. This is the default behavior. There is no guarantee that a particular set of tests will always end up in the same order.</p> 
<p>•<b>--repeat=</b><b></b><i>N</i></p><p>Run each test <i>N</i> number of times.</p> 
<p>•<b>--report-features</b></p><p>First run a &quot;test&quot; that reports MariaDB features, displaying the output of SHOW ENGINES and SHOW VARIABLES. This can be used to verify that binaries are built with all required features.</p> 
<p>•<b>--report-times</b></p><p>Report how much time has been spent on different phases of test execution.</p> 
<p>•<b>--retry=</b><b></b><i>N</i></p><p>If a test fails, it is retried up to a maximum of <i>N</i> runs (default 1). Retries are also limited by the maximum number of failures before stopping, set with the <b>--retry-failure</b> option. This option has no effect unless <b>--force</b> is also used; without it, test execution will terminate after the first failure.</p>
<p>The <b>--retry</b> and <b>--retry-failure</b> options do not affect how many times a test repeated with <b>--repeat</b> may fail in total, as each repetition is considered a new test case, which may in turn be retried if it fails.</p> 
<p>•<b>--retry-failure=</b><b></b><i>N</i></p><p>When using the <b>--retry</b> option to retry failed tests, stop when N failures have occurred (default 2). Setting it to 0 or 1 effectively turns off retries.</p> 
<p>•<b>--shutdown-timeout=</b><b></b><i>SECONDS</i></p><p>Max number of seconds to wait for servers to do controlled shutdown before killing them. Default is 10.</p> 
<p>•<b>--skip-combinations</b></p><p>Do not apply combinations; ignore combinations file or option.</p> 
<p>•<b>--skip-rpl</b></p><p>Skip replication test cases.</p> 
<p>•<b>--skip-ssl</b></p><p>Do not start <b>mariadbd</b> with support for SSL connections.</p> 
<p>•<b>--skip-test=</b><b></b><i>regex</i>|<b></b><i>regex</i></p><p>Specify a regular expression to be applied to test case names. Cases with names that match the expression are skipped. tests to skip.</p>
<p>The argument for the <b>--skip-test</b> option allows more flexible specification of which tests to skip. If the argument contains a pattern metacharacter other than a lone period, it is interpreted as a Perl regular expression and applies to test names that match the pattern. See the description of the <b>--do-test</b> option for details.</p> 
<p>•<b>--skip-test-list=</b><b></b><i>FILE</i></p><p>Skip the tests listed in FILE. Each line in the file is an entry and should be formatted as: &lt;TESTNAME&gt; : &lt;COMMENT&gt;</p> 
<p>•<b>--skip-*</b></p><p><b>--skip-*</b> options not otherwise recognized by <b>mariadb-test-run.pl</b> are passed to the master server.</p> 
<p>•<b>--sleep=</b><b></b><i>N</i></p><p>Pass <b>--sleep=</b><b></b><i>N</i> to <b>mariadb-test</b>.</p> 
<p>•<b>--sp-protocol</b></p><p>Create a stored procedure to execute all queries.</p> 
<p>•<b>--ssl</b></p><p>If <b>mariadb-test-run.pl</b> is started with the <b>--ssl</b> option, it sets up a secure connection for all test cases. In this case, if <b>mariadbd</b> does not support SSL, <b>mariadb-test-run.pl</b> exits with an error message: Couldn't find support for SSL</p> 
<p>•<b>--staging-run</b></p><p>Run a limited number of tests (no slow tests). Used for running staging trees with valgrind.</p> 
<p>•<b>--start</b></p><p>Initialize and start servers with the startup settings for the specified test case. You can use this option to start a server to which you can connect later. For example, after building a source distribution you can start a server and connect to it with the <b>mariadb</b> client like this:</p>
 <pre>shell&gt; <b>cd mariadb-test</b>
shell&gt; <b>./mariadb-test-run.pl --start alias &amp;</b>
shell&gt; <b>../mariadb -S ./var/tmp/master.sock -h localhost -u root</b></pre> <p>If no tests are named on the command line, the server(s) will be started with settings for the first test that would have been run without the <b>--start</b> option.</p>
<p><b>mariadb-test-run.pl</b> will stop once the server has been started, but will terminate if the server dies. If killed, it will also shut down the server.</p> 
<p>•<b>--start-and-exit</b></p><p>Same <b>--start</b>, but mariadb-test-run terminates and leaves just the server running.</p> 
<p>•<b>--start-dirty</b></p><p>This is similar to <b>--start</b>, but will skip the database initialization phase and assume that database files are already available. Usually this means you must have run another test first.</p> 
<p>•<b>--start-from=</b><b></b><i>test_name</i></p><p><b>mariadb-test-run.pl</b> sorts the list of names of the test cases to be run, and then begins with <i>test_name</i>.</p> 
<p>•<b>--strace</b></p><p>Run the &quot;mariadbd&quot; executables using strace. Default options are <b>-f -o var/log/'mariadbd-name'.strace</b>.</p> 
<p>•<b>--strace-client</b></p><p>Create <b>strace</b> output for <b>mariadb-test</b>, optionally specifying name and path to the trace program to use.</p>
<p>Example: ./mariadb-test-run.pl --strace-client=ktrace</p> 
<p>•<b>--strace-option</b>=<b></b><i>ARGS</i></p><p>Option to give <b>strace</b>, replaces default option(s).</p> 
<p>•<b>--stress=</b><b></b><i>ARGS</i></p><p>Run stress test, providing options to mariadb-stress-test.pl. Options are separated by comma.</p> 
<p>•<b>--suite[s]=</b><b></b><i>suite_name...</i></p><p>Comma separated list of suite names to run. The default is: &quot;main-,archive-,binlog-,csv-,federated-,funcs_1-,funcs_2-, handler-,heap-,innodb-,innodb_fts-,innodb_zip-,maria-, multi_source-,optimizer_unfixed_bugs-,parts-,perfschema-, plugins-,roles-,rpl-,sys_vars-,unit-,vcol-&quot;.</p> 
<p>•<b>--stop-file=</b><b></b><i>file</i></p><p>If this file is detected, mariadb-test will not start new tests until the file is removed (also MTR_STOP_FILE environment variable).</p> 
<p>•<b>--stop-keep-alive=</b><b></b><i>sec</i></p><p>Works with <b>--stop-file</b>, print messages every <i>sec</i> seconds when mariadb-test is waiting to remove the file (for buildbot) (also MTR_STOP_KEEP_ALIVE environment variable).</p> 
<p>•<b>--suite-timeout=</b><b></b><i>minutes</i></p><p>Specify the maximum test suite runtime in minutes. The default is 360.</p> 
<p>•<b>--testcase-timeout</b></p><p>Specify the maximum test case runtime in minutes. The default is 15.</p> 
<p>•<b>--timediff</b></p><p>Used with <b>--timestamp</b>, also print time passed since the previous test started.</p> 
<p>•<b>--timer</b></p><p>Cause <b>mariadb-test</b> to generate a timing file. The default file is named ./var/log/timer.</p> 
<p>•<b>--timestamp</b></p><p>Prints a timestamp before the test case name in each test report line, showing when the test ended.</p> 
<p>•<b>--tmpdir=</b><b></b><i>path</i></p><p>The directory where temporary file are stored. The default location is ./var/tmp. The environment variable MYSQL_TMP_DIR will be set to the path for this directory, whether it has the default value or has been set explicitly. This may be referred to in tests.</p> 
<p>•<b>--user=</b><b></b><i>user_name</i></p><p>The MariaDB user name to use when connecting to the server (default root).</p> 
<p>•<b>--user-args</b></p><p>In combination with <b>start*</b> and no test name, drops arguments to mariadbd except those specified with <b>--mariadbd</b> (if any).</p> 
<p>•<b>--valgrind[-all]</b></p><p>Run <b>mariadb-test</b> and <b>mariadbd</b> with <b>valgrind</b>. This and the following <b>--valgrind</b> options require that the executables have been built with <b>valgrind</b> support.</p> 
<p>•<b>--valgrind-mariadbd</b></p><p>Run the <b>mariadbd</b> server with <b>valgrind</b>.</p> 
<p>•<b>--valgrind-mariadb-test</b></p><p>Run the <b>mariadb-test</b> and <b>mariadb-client-test</b> executables with <b>valgrind</b>.</p> 
<p>•<b>--valgrind-option=</b><b></b><i>str</i></p><p>Option to give <b>valgrind</b>. Replaces default option(s). Can be specified more then once&amp;.</p> 
<p>•<b>--valgrind-path=</b><b></b><i>path</i></p><p>Path to the <b>valgrind</b> executable.</p> 
<p>•<b>--vardir=</b><b></b><i>path</i></p><p>Specify the path where files generated during the test run are stored. The default location is ./var. The environment variable MYSQLTEST_VARDIR will be set to the path for this directory, whether it has the default value or has been set explicitly. This may be referred to in tests.</p> 
<p>•<b>--verbose</b></p><p>Give more verbose output regarding test execution. Use the option twice to get even more output. Note that the output generated within each test case is not affected.</p> 
<p>•<b>--verbose-restart</b></p><p>Write when and why servers are restarted between test cases.</p> 
<p>•<b>--view-protocol</b></p><p>Create a view to execute all non updating queries.</p> 
<p>•<b>--vs-config=</b><b></b><i>config_val</i></p><p>Visual Studio configuration used to create executables (default: MTR_VS_CONFIG environment variable) This option is for Windows only.</p> 
<p>•<b>--wait-all</b></p><p>If <b>--start</b> or <b>--start-dirty</b> is used, wait for all servers to exit before termination. Otherwise, it will terminate if one (of several) servers is restarted.</p> 
<p>•<b>--warnings</b></p><p>Search the server log for errors or warning after each test and report any suspicious ones; if any are found, the test will be marked as failed. This is the default behavior, it may be turned off with <b>--nowarnings</b>.</p> 
 <h2>COPYRIGHT</h2>
<p>Copyright © 2007, 2010, Oracle and/or its affiliates, 2010-2025 MariaDB Foundation</p>
<p>This documentation is free software; you can redistribute it and/or modify it only under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p>
<p>This documentation is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with the program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1335 USA or see http://www.gnu.org/licenses/.</p>
 <h2>SEE ALSO</h2>
<p>For more information, please refer to the MariaDB Documentation, available online at https://mariadb.com/docs/</p> <h2>AUTHOR</h2>
<p>MariaDB Foundation (http://www.mariadb.org/).</p>
