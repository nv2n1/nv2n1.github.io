---

title: "lit(1)"
name: "lit"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lit/"
description: "lit – LLVM Integrated Tester"
---

<p>lit – LLVM Integrated Tester</p> <h2>SYNOPSIS</h2>
<pre><code>lit [options] [tests]</code></pre><h2>DESCRIPTION</h2>
<p><b>lit</b> is a portable tool for executing LLVM and Clang style test suites, summarizing their results, and providing indication of failures. <b>lit</b> is designed to be a lightweight testing tool with as simple a user interface as possible.</p>
<p><b>lit</b> should be run with one or more <i>tests</i> to run specified on the command line. Tests can be either individual test files or directories to search for tests (see TEST DISCOVERY).</p>
<p>Each specified test will be executed (potentially concurrently) and once all tests have been run <b>lit</b> will print summary information on the number of tests which passed or failed (see TEST STATUS RESULTS). The <b>lit</b> program will execute with a non-zero exit code if any tests fail.</p>
<p>By default <b>lit</b> will use a succinct progress display and will only print summary information for test failures. See OUTPUT OPTIONS for options controlling the <b>lit</b> progress display and output.</p>
<p><b>lit</b> also includes a number of options for controlling how tests are executed (specific features may depend on the particular test format). See EXECUTION OPTIONS for more information.</p>
<p>Finally, <b>lit</b> also supports additional options for only running a subset of the options specified on the command line, see SELECTION OPTIONS for more information.</p>
<p><b>lit</b> parses options from the environment variable <b>LIT_OPTS</b> after parsing options from the command line. <b>LIT_OPTS</b> is primarily useful for supplementing or overriding the command-line options supplied to <b>lit</b> by <b>check</b> targets defined by a project’s build system.</p>
<p><b>lit</b> can also read options from response files which are specified as inputs using the <b>@path/to/file.rsp</b> syntax. Arguments read from a file must be one per line and are treated as if they were in the same place as the original file referencing argument on the command line. A response file can reference other response files.</p>
<p>Users interested in the <b>lit</b> architecture or designing a <b>lit</b> testing implementation should see LIT INFRASTRUCTURE.</p> <h2>GENERAL OPTIONS</h2> <dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show the <b>lit</b> help message and exit.</dd>
</dl><dl> 
<dt><b>--version</b></dt> 
<dd>Show <b>lit</b>’s version number and exit.</dd>
</dl><dl> 
<dt><b>-j N, --workers N</b></dt> 
<dd>Run <b>N</b> tests in parallel. By default, this is automatically chosen to match the number of detected available CPUs.</dd>
</dl><dl> 
<dt><b>--config-prefix NAME</b></dt> 
<dd>Search for <i>NAME</i><b>.cfg</b> and <i>NAME</i><b>.site.cfg</b> when searching for test suites, instead of <b>lit.cfg</b> and <b>lit.site.cfg</b>.</dd>
</dl><dl> 
<dt><b>-D NAME[=VALUE], --param NAME[=VALUE]</b></dt> 
<dd>Add a user defined parameter <b>NAME</b> with the given <b>VALUE</b> (or the empty string if not given). The meaning and use of these parameters is test suite dependent.</dd>
</dl><h2>OUTPUT OPTIONS</h2> <dl> 
<dt><b>-q, --quiet</b></dt> 
<dd>Suppress any output except for test failures.</dd>
</dl><dl> 
<dt><b>-s, --succinct</b></dt> 
<dd>Show less output, for example don’t show information on tests that pass. Also show a progress bar, unless <b>--no-progress-bar</b> is specified.</dd>
</dl><dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Show more information on test failures, for example the entire test output instead of just the test result. <p>Each command is printed before it is executed. This can be valuable for debugging test failures, as the last printed command is the one that failed. Moreover, <b>lit</b> inserts <b>'RUN: at line N'</b> after each command pipeline in the output to help you locate the source line of the failed command.</p> </dd>
</dl><dl> 
<dt><b>-vv, --echo-all-commands</b></dt> 
<dd>Deprecated alias for -v.</dd>
</dl><dl> 
<dt><b>-a, --show-all</b></dt> 
<dd>Enable -v, but for all tests not just failed tests.</dd>
</dl><dl> 
<dt><b>-o PATH, --output PATH</b></dt> 
<dd>Write test results to the provided path.</dd>
</dl><dl> 
<dt><b>--no-progress-bar</b></dt> 
<dd>Do not use curses based progress bar.</dd>
</dl><dl> 
<dt><b>--show-excluded</b></dt> 
<dd>Show excluded tests.</dd>
</dl><dl> 
<dt><b>--show-skipped</b></dt> 
<dd>Show skipped tests.</dd>
</dl><dl> 
<dt><b>--show-unsupported</b></dt> 
<dd>Show unsupported tests.</dd>
</dl><dl> 
<dt><b>--show-pass</b></dt> 
<dd>Show passed tests.</dd>
</dl><dl> 
<dt><b>--show-flakypass</b></dt> 
<dd>Show passed with retry tests.</dd>
</dl><dl> 
<dt><b>--show-xfail</b></dt> 
<dd>Show expectedly failed tests.</dd>
</dl><h2>EXECUTION OPTIONS</h2> <dl> 
<dt><b>--gtest-sharding</b></dt> 
<dd>Enable sharding for GoogleTest format.</dd>
</dl><dl> 
<dt><b>--no-gtest-sharding</b></dt> 
<dd>Disable sharding for GoogleTest format.</dd>
</dl><dl> 
<dt><b>--path PATH</b></dt> 
<dd>Specify an additional <b>PATH</b> to use when searching for executables in tests.</dd>
</dl><dl> 
<dt><b>--vg</b></dt> 
<dd>Run individual tests under valgrind (using the memcheck tool). The <b>--error-exitcode</b> argument for valgrind is used so that valgrind failures will cause the program to exit with a non-zero status. <p>When this option is enabled, <b>lit</b> will also automatically provide a “<b>valgrind</b>” feature that can be used to conditionally disable (or expect failure in) certain tests.</p> </dd>
</dl><dl> 
<dt><b>--vg-leak</b></dt> 
<dd>When <b>--vg</b> is used, enable memory leak checks. When this option is enabled, <b>lit</b> will also automatically provide a “<b>vg_leak</b>” feature that can be used to conditionally disable (or expect failure in) certain tests.</dd>
</dl><dl> 
<dt><b>--vg-arg ARG</b></dt> 
<dd>When <b>--vg</b> is used, specify an additional argument to pass to <b>valgrind</b> itself.</dd>
</dl><dl> 
<dt><b>--no-execute</b></dt> 
<dd>Don’t execute any tests (assume that they pass).</dd>
</dl><dl> 
<dt><b>--xunit-xml-output XUNIT_XML_OUTPUT</b></dt> 
<dd>Write XUnit-compatible XML test reports to the specified file.</dd>
</dl><dl> 
<dt><b>--report-failures-only</b></dt> 
<dd>Only include failures (see TEST STATUS RESULTS) in the report.</dd>
</dl><dl> 
<dt><b>--resultdb-output RESULTDB_OUTPUT</b></dt> 
<dd>Write LuCI ResultDB compatible JSON to the specified file.</dd>
</dl><dl> 
<dt><b>--time-trace-output TIME_TRACE_OUTPUT</b></dt> 
<dd>Write Chrome tracing compatible JSON to the specified file</dd>
</dl><dl> 
<dt><b>--timeout MAXINDIVIDUALTESTTIME</b></dt> 
<dd>Maximum time to spend running a single test (in seconds). 0 means no time limit. [Default: 0]</dd>
</dl><dl> 
<dt><b>--timeout N</b></dt> 
<dd>Spend at most <b>N</b> seconds (approximately) running each individual test. <b>0</b> means no time limit, and <b>0</b> is the default. Note that this is not an alias for <b>--max-time</b>; the two are different kinds of maximums.</dd>
</dl><dl> 
<dt><b>--max-failures MAX_FAILURES</b></dt> 
<dd>Stop execution after the given number of failures.</dd>
</dl><dl> 
<dt><b>--max-retries-per-test N</b></dt> 
<dd>Retry running failed tests at most <b>N</b> times. Out of the following options to rerun failed tests the <b>--max-retries-per-test</b> is the only one that doesn’t require a change in the test scripts or the test config:</dd>
</dl> <ul> <li><b>--max-retries-per-test</b> lit option</li> <li><b>config.test_retry_attempts</b> test suite option</li> <li><b>ALLOW_RETRIES:</b> annotation in test script</li>
</ul>
<p>Any option in the list above overrules its predecessor.</p><dl> 
<dt><b>--allow-empty-runs</b></dt> 
<dd>Do not fail the run if all tests are filtered out.</dd>
</dl><dl> 
<dt><b>--per-test-coverage</b></dt> 
<dd>Emit the necessary test coverage data, divided per test case (involves setting a unique value to LLVM_PROFILE_FILE for each RUN). The coverage data files will be emitted in the directory specified by <b>config.test_exec_root</b>.</dd>
</dl><dl> 
<dt><b>--ignore-fail</b></dt> 
<dd>Exit with status zero even if some tests fail.</dd>
</dl><dl> 
<dt><b>--skip-test-time-recording</b></dt> 
<dd>Do not track elapsed wall time for each test.</dd>
</dl><dl> 
<dt><b>--time-tests</b></dt> 
<dd>Track the wall time individual tests take to execute and includes the results in the summary output. This is useful for determining which tests in a test suite take the most time to execute.</dd>
</dl><h2>SELECTION OPTIONS</h2>
<p>By default, <i>lit</i> will run failing tests first, then run tests in descending execution time order to optimize concurrency. The execution order can be changed using the <b>--order</b> option.</p>
<p>The timing data is stored in the <i>test_exec_root</i> in a file named <i>.lit_test_times.txt</i>. If this file does not exist, then <i>lit</i> checks the <i>test_source_root</i> for the file to optionally accelerate clean builds.</p> <dl> 
<dt><b>--max-tests N</b></dt> 
<dd>Run at most <b>N</b> tests and then terminate.</dd>
</dl><dl> 
<dt><b>--max-time N</b></dt> 
<dd>Spend at most <b>N</b> seconds (approximately) running tests and then terminate. Note that this is not an alias for <b>--timeout</b>; the two are different kinds of maximums.</dd>
</dl><dl> 
<dt><b>--order {lexical,random,smart}</b></dt> 
<dd>Define the order in which tests are run. The supported values are:</dd>
</dl> <ul> <li>lexical - tests will be run in lexical order according to the test file path. This option is useful when predictable test order is desired.</li> <li>random - tests will be run in random order.</li> <li>smart - tests that failed previously will be run first, then the remaining tests, all in descending execution time order. This is the default as it optimizes concurrency.</li>
</ul>
<dl> 
<dt><b>--shuffle</b></dt> 
<dd>Run the tests in a random order, not failing/slowest first. Deprecated, use <b>--order</b> instead.</dd>
</dl><dl> 
<dt><b>-i, --incremental</b></dt> 
<dd>Run failed tests first (DEPRECATED: use <b>--order=smart</b>).</dd>
</dl><dl> 
<dt><b>--filter REGEXP</b></dt> 
<dd>Run only those tests whose name matches the regular expression specified in <b>REGEXP</b>. The environment variable <b>LIT_FILTER</b> can be also used in place of this option, which is especially useful in environments where the call to <b>lit</b> is issued indirectly.</dd>
</dl><dl> 
<dt><b>--filter-out REGEXP</b></dt> 
<dd>Filter out those tests whose name matches the regular expression specified in <b>REGEXP</b>. The environment variable <b>LIT_FILTER_OUT</b> can be also used in place of this option, which is especially useful in environments where the call to <b>lit</b> is issued indirectly.</dd>
</dl><dl> 
<dt><b>--filter-failed</b></dt> 
<dd>Run only those tests that previously failed. Tests that have been newly added but not yet run are not included.</dd>
</dl><dl> 
<dt><b>--xfail LIST</b></dt> 
<dd>Treat those tests whose name is in the semicolon separated list <b>LIST</b> as <b>XFAIL</b>. This can be helpful when one does not want to modify the test suite. The environment variable <b>LIT_XFAIL</b> can be also used in place of this option, which is especially useful in environments where the call to <b>lit</b> is issued indirectly. <p>A test name can specified as a file name relative to the test suite directory. For example:</p> </dd>
</dl> 
<pre>LIT_XFAIL=&quot;affinity/kmp-hw-subset.c;offloading/memory_manager.cpp&quot;
</pre>
<p>In this case, all of the following tests are treated as <b>XFAIL</b>:</p> 
<pre>libomp :: affinity/kmp-hw-subset.c
libomptarget :: nvptx64-nvidia-cuda :: offloading/memory_manager.cpp
libomptarget :: x86_64-pc-linux-gnu :: offloading/memory_manager.cpp
</pre>
<p>Alternatively, a test name can be specified as the full test name reported in LIT output. For example, we can adjust the previous example not to treat the <b>nvptx64-nvidia-cuda</b> version of <b>offloading/memory_manager.cpp</b> as XFAIL:</p> 
<pre>LIT_XFAIL=&quot;affinity/kmp-hw-subset.c;libomptarget :: x86_64-pc-linux-gnu :: offloading/memory_manager.cpp&quot;
</pre>
<dl> 
<dt><b>--xfail-not LIST</b></dt> 
<dd>Do not treat the specified tests as <b>XFAIL</b>. The environment variable <b>LIT_XFAIL_NOT</b> can also be used in place of this option. The syntax is the same as for <b>--xfail</b> and <b>LIT_XFAIL</b>. <b>--xfail-not</b> and <b>LIT_XFAIL_NOT</b> always override all other <b>XFAIL</b> specifications, including an <b>--xfail</b> appearing later on the command line. The primary purpose is to suppress an <b>XPASS</b> result without modifying a test case that uses the <b>XFAIL</b> directive.</dd>
</dl><dl> 
<dt><b>--exclude-xfail</b></dt> 
<dd><b>XFAIL</b> tests won’t be run, unless they are listed in the <b>--xfail-not</b> (or <b>LIT_XFAIL_NOT</b>) lists.</dd>
</dl><dl> 
<dt><b>--num-shards M</b></dt> 
<dd>Divide the set of selected tests into <b>M</b> equal-sized subsets or “shards”, and run only one of them. Must be used with the <b>--run-shard=N</b> option, which selects the shard to run. The environment variable <b>LIT_NUM_SHARDS</b> can also be used in place of this option. These two options provide a coarse mechanism for partitioning large testsuites, for parallel execution on separate machines (say in a large testing farm).</dd>
</dl><dl> 
<dt><b>--run-shard N</b></dt> 
<dd>Select which shard to run, assuming the <b>--num-shards=M</b> option was provided. The two options must be used together, and the value of <b>N</b> must be in the range <b>1..M</b>. The environment variable <b>LIT_RUN_SHARD</b> can also be used in place of this option.</dd>
</dl><h2>ADDITIONAL OPTIONS</h2> <dl> 
<dt><b>--debug</b></dt> 
<dd>Run <b>lit</b> in debug mode, for debugging configuration issues and <b>lit</b> itself.</dd>
</dl><dl> 
<dt><b>--show-suites</b></dt> 
<dd>List the discovered test suites and exit.</dd>
</dl><dl> 
<dt><b>--show-tests</b></dt> 
<dd>List all of the discovered tests and exit.</dd>
</dl><dl> 
<dt><b>--show-used-features</b></dt> 
<dd>Show all features used in the test suite (in <b>XFAIL</b>, <b>UNSUPPORTED</b> and <b>REQUIRES</b>) and exit.</dd>
</dl><dl> 
<dt><b>--update-tests</b></dt> 
<dd>Pass failing tests to functions in the <b>lit_config.test_updaters</b> list to check whether any of them know how to update the test to make it pass.</dd>
</dl><h2>EXIT STATUS</h2>
<p><b>lit</b> will exit with an exit code of 1 if there are any failures (see TEST STATUS RESULTS) and <b>--ignore-fail</b> has not been passed. Otherwise, it will exit with the status 0. Other exit codes are used for non-test related failures (for example a user error or an internal program error).</p> <h2>TEST DISCOVERY</h2>
<p>The inputs passed to <b>lit</b> can be either individual tests, or entire directories or hierarchies of tests to run. When <b>lit</b> starts up, the first thing it does is convert the inputs into a complete list of tests to run as part of <i>test discovery</i>.</p>
<p>In the <b>lit</b> model, every test must exist inside some <i>test suite</i>. <b>lit</b> resolves the inputs specified on the command line to test suites by searching upwards from the input path until it finds a <b>lit.cfg</b> or <b>lit.site.cfg</b> file. These files serve as both a marker of test suites and as configuration files which <b>lit</b> loads in order to understand how to find and run the tests inside the test suite.</p>
<p>Once <b>lit</b> has mapped the inputs into test suites it traverses the list of inputs adding tests for individual files and recursively searching for tests in directories.</p>
<p>This behavior makes it easy to specify a subset of tests to run, while still allowing the test suite configuration to control exactly how tests are interpreted. In addition, <b>lit</b> always identifies tests by the test suite they are in, and their relative path inside the test suite. For appropriately configured projects, this allows <b>lit</b> to provide convenient and flexible support for out-of-tree builds.</p> <h2>TEST STATUS RESULTS</h2>
<p>Each test ultimately produces one of the following eight results:</p>
<p><b>PASS</b></p> <p>The test succeeded.</p><p><b>FLAKYPASS</b></p> <p>The test succeeded after being re-run more than once. This only applies to tests containing an <b>ALLOW_RETRIES:</b> annotation.</p><p><b>XFAIL</b></p> <p>The test failed, but that is expected. This is used for test formats which allow specifying that a test does not currently work, but wish to leave it in the test suite.</p><p><b>XPASS</b></p> <p>The test succeeded, but it was expected to fail. This is used for tests which were specified as expected to fail, but are now succeeding (generally because the feature they test was broken and has been fixed).</p><p><b>FAIL</b></p> <p>The test failed.</p><p><b>UNRESOLVED</b></p> <p>The test result could not be determined. For example, this occurs when the test could not be run, the test itself is invalid, or the test was interrupted.</p><p><b>UNSUPPORTED</b></p> <p>The test is not supported in this environment. This is used by test formats which can report unsupported tests.</p><p><b>TIMEOUT</b></p> <p>The test was run, but it timed out before it was able to complete.</p><p>Unresolved (<b>UNRESOLVED</b>), timed out (<b>TIMEOUT</b>), failed (<b>FAIL</b>) and unexpectedly passed (<b>XPASS</b>) tests are considered failures.</p>
<p>Depending on the test format tests may produce additional information about their status (generally only for failures). See the OUTPUT OPTIONS section for more information.</p> <h2>LIT INFRASTRUCTURE</h2>
<p>This section describes the <b>lit</b> testing architecture for users interested in creating a new <b>lit</b> testing implementation, or extending an existing one.</p>
<p><b>lit</b> proper is primarily an infrastructure for discovering and running arbitrary tests, and to expose a single convenient interface to these tests. <b>lit</b> itself doesn’t know how to run tests, rather this logic is defined by <i>test suites</i>.</p> <h3>TEST SUITES</h3>
<p>As described in TEST DISCOVERY, tests are always located inside a <i>test</i> <i>suite</i>. Test suites serve to define the format of the tests they contain, the logic for finding those tests, and any additional information to run the tests.</p>
<p><b>lit</b> identifies test suites as directories containing <b>lit.cfg</b> or <b>lit.site.cfg</b> files (see also <b>--config-prefix</b>). Test suites are initially discovered by recursively searching up the directory hierarchy for all the input files passed on the command line. You can use <b>--show-suites</b> to display the discovered test suites at startup.</p>
<p>Once a test suite is discovered, its config file is loaded. Config files themselves are Python modules which will be executed. When the config file is executed, two important global variables are predefined:</p>
<p><b>lit_config</b></p> <p>The global <b>lit</b> configuration object (a <i>LitConfig</i> instance), which defines the builtin test formats, global configuration parameters, and other helper routines for implementing test configurations.</p><p><b>config</b></p> <p>This is the config object (a <i>TestingConfig</i> instance) for the test suite, which the config file is expected to populate. The following variables are also available on the <i>config</i> object, some of which must be set by the config and others are optional or predefined:</p><p><b>name</b> <i>[required]</i> The name of the test suite, for use in reports and diagnostics.</p>
<p><b>test_format</b> <i>[required]</i> The test format object which will be used to discover and run tests in the test suite. Generally this will be a builtin test format available from the <i>lit.formats</i> module.</p>
<p><b>test_source_root</b> The filesystem path to the test suite root. For out-of-dir builds this is the directory that will be scanned for tests.</p>
<p><b>test_exec_root</b> For out-of-dir builds, the path to the test suite root inside the object directory. This is where tests will be run and temporary output files placed.</p>
<p><b>environment</b> A dictionary representing the environment to use when executing tests in the suite.</p>
<p><b>standalone_tests</b> When true, mark a directory with tests expected to be run standalone. Test discovery is disabled for that directory. <i>lit.suffixes</i> and <i>lit.excludes</i> must be empty when this variable is true.</p>
<p><b>suffixes</b> For <b>lit</b> test formats which scan directories for tests, this variable is a list of suffixes to identify test files. Used by: <i>ShTest</i>.</p>
<p><b>substitutions</b> For <b>lit</b> test formats which substitute variables into a test script, the list of substitutions to perform. Used by: <i>ShTest</i>.</p>
<p><b>unsupported</b> Mark an unsupported directory, all tests within it will be reported as unsupported. Used by: <i>ShTest</i>.</p>
<p><b>parent</b> The parent configuration, this is the config object for the directory containing the test suite, or None.</p>
<p><b>root</b> The root configuration. This is the top-most <b>lit</b> configuration in the project.</p>
<p><b>pipefail</b> Normally a test using a shell pipe fails if any of the commands on the pipe fail. If this is not desired, setting this variable to false makes the test fail only if the last command in the pipe fails.</p>
<p><b>available_features</b> A set of features that can be used in <i>XFAIL</i>, <i>REQUIRES</i>, and <i>UNSUPPORTED</i> directives.</p>
<h3>TEST DISCOVERY</h3>
<p>Once test suites are located, <b>lit</b> recursively traverses the source directory (following <i>test_source_root</i>) looking for tests. When <b>lit</b> enters a sub-directory, it first checks to see if a nested test suite is defined in that directory. If so, it loads that test suite recursively, otherwise it instantiates a local test config for the directory (see LOCAL CONFIGURATION FILES).</p>
<p>Tests are identified by the test suite they are contained within, and the relative path inside that suite. Note that the relative path may not refer to an actual file on disk; some test formats (such as <i>GoogleTest</i>) define “virtual tests” which have a path that contains both the path to the actual test file and a subpath to identify the virtual test.</p> <h3>LOCAL CONFIGURATION FILES</h3>
<p>When <b>lit</b> loads a subdirectory in a test suite, it instantiates a local test configuration by cloning the configuration for the parent directory — the root of this configuration chain will always be a test suite. Once the test configuration is cloned <b>lit</b> checks for a <i>lit.local.cfg</i> file in the subdirectory. If present, this file will be loaded and can be used to specialize the configuration for each individual directory. This facility can be used to define subdirectories of optional tests, or to change other configuration parameters — for example, to change the test format, or the suffixes which identify test files.</p> <h3>SUBSTITUTIONS</h3>
<p><b>lit</b> allows patterns to be substituted inside RUN commands. It also provides the following base set of substitutions, which are defined in TestRunner.py:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Macro</td> <td>Substitution</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%s</td> <td>source path (path to the file currently being run)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%S</td> <td>source dir (directory of the file currently being run)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%p</td> <td>same as %S</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{pathsep}</td> <td>path separator</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{fs-src-root}</td> <td>root component of file system paths pointing to the LLVM checkout</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{fs-tmp-root}</td> <td>root component of file system paths pointing to the test’s temporary directory</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{fs-sep}</td> <td>file system path separator</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%t</td> <td>a path unique to the test (which may be used to make files or directories)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%basename_t</td> <td>The last path component of %t but without the <b>.tmp</b> extension (deprecated, use <b>%{t:stem}</b> instead)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%%</td> <td>%</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%/s</td> <td>%s but <b>\</b> is replaced by <b>/</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%/S</td> <td>%S but <b>\</b> is replaced by <b>/</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%/p</td> <td>%p but <b>\</b> is replaced by <b>/</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%/t</td> <td>%t but <b>\</b> is replaced by <b>/</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{s:basename}</td> <td>The last path component of %s</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{t:stem}</td> <td>The last path component of %t but without the <b>.tmp</b> extension (alias for %basename_t)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{s:real}</td> <td>%s after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{S:real}</td> <td>%S after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{p:real}</td> <td>%p after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{t:real}</td> <td>%t after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/s:real}</td> <td>%/s after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/S:real}</td> <td>%/S after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/p:real}</td> <td>%/p after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/t:real}</td> <td>%/t after expanding all symbolic links and substitute drives</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/s:regex_replacement}</td> <td>%/s but escaped for use in the replacement of a <b>s@@@</b> command in sed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/S:regex_replacement}</td> <td>%/S but escaped for use in the replacement of a <b>s@@@</b> command in sed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/p:regex_replacement}</td> <td>%/p but escaped for use in the replacement of a <b>s@@@</b> command in sed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%{/t:regex_replacement}</td> <td>%/t but escaped for use in the replacement of a <b>s@@@</b> command in sed</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%:s</td> <td>On Windows, %/s but a <b>:</b> is removed if its the second character. Otherwise, %s but with a single leading <b>/</b> removed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%:S</td> <td>On Windows, %/S but a <b>:</b> is removed if its the second character. Otherwise, %S but with a single leading <b>/</b> removed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%:p</td> <td>On Windows, %/p but a <b>:</b> is removed if its the second character. Otherwise, %p but with a single leading <b>/</b> removed.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%:t</td> <td>On Windows, %/t but a <b>:</b> is removed if its the second character. Otherwise, %t but with a single leading <b>/</b> removed.</td> </tr> <tr> <td style="border-right-style: solid;">%{readfile:&lt;filename&gt;}</td> <td>Reads the file specified.</td> </tr>
</table>
<p>Other substitutions are provided that are variations on this base set and further substitution patterns can be defined by each test module. See the modules LOCAL CONFIGURATION FILES.</p>
<p>More detailed information on substitutions can be found in the LLVM Testing Infrastructure Guide &lt;&gt;.</p> <h3>TEST RUN OUTPUT FORMAT</h3>
<p>The <b>lit</b> output for a test run conforms to the following schema, in both short and verbose modes (although in short mode no PASS lines will be shown). This schema has been chosen to be relatively easy to reliably parse by a machine (for example in buildbot log scraping), and for other tools to generate.</p>
<p>Each test result is expected to appear on a line that matches:</p> 
<pre>&lt;result code&gt;: &lt;test name&gt; (&lt;progress info&gt;)
</pre>
<p>where <b>&lt;result-code&gt;</b> is a standard test result such as PASS, FAIL, XFAIL, XPASS, UNRESOLVED, or UNSUPPORTED. The performance result codes of IMPROVED and REGRESSED are also allowed.</p>
<p>The <b>&lt;test name&gt;</b> field can consist of an arbitrary string containing no newline.</p>
<p>The <b>&lt;progress info&gt;</b> field can be used to report progress information such as (1/300) or can be empty, but even when empty the parentheses are required.</p>
<p>Should a test be allowed retries (see <b>ALLOW_RETRIES:</b> annotation) and it needed more than one attempt to succeed, then <b>&lt;progress info&gt;</b> is extended by this information:</p> 
<pre>, &lt;num_attempts_made&gt; of &lt;max_allowed_attempts&gt; attempts
</pre>
<p>Each test result may include additional (multiline) log information in the following format:</p> 
<pre>&lt;log delineator&gt; TEST '(&lt;test name&gt;)' &lt;trailing delineator&gt;
... log message ...
&lt;log delineator&gt;
</pre>
<p>where <b>&lt;test name&gt;</b> should be the name of a preceding reported test, <b>&lt;log</b> <b>delineator&gt;</b> is a string of “*” characters <i>at least</i> four characters long (the recommended length is 20), and <b>&lt;trailing delineator&gt;</b> is an arbitrary (unparsed) string.</p>
<p>The following is an example of a test run output which consists of four tests A, B, C, and D, and a log message for the failing test C:</p> 
<pre>PASS: A (1 of 4)
PASS: B (2 of 4)
FAIL: C (3 of 4)
******************** TEST 'C' FAILED ********************
Test 'C' failed as a result of exit code 1.
********************
PASS: D (4 of 4)
</pre>
<h3>DEFAULT FEATURES</h3>
<p>For convenience <b>lit</b> automatically adds <b>available_features</b> for some common use cases.</p>
<p><b>lit</b> adds a feature based on the operating system being built on, for example: <i>system-darwin</i>, <i>system-linux</i>, etc. <b>lit</b> also automatically adds a feature based on the current architecture, for example <i>target-x86_64</i>, <i>target-aarch64</i>, etc.</p>
<p>When building with sanitizers enabled, <b>lit</b> automatically adds the short name of the sanitizer, for example: <i>asan</i>, <i>tsan</i>, etc.</p>
<p>To see the full list of features that can be added, see <i>llvm/utils/lit/lit/llvm/config.py</i>.</p> <h3>LIT EXAMPLE TESTS</h3>
<p>The <b>lit</b> distribution contains several example implementations of test suites in the <i>ExampleTests</i> directory.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-valgrind/">valgrind</a>(1)</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
