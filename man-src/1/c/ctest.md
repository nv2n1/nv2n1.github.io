---

title: "ctest(1)"
name: "ctest"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctest/"
description: "ctest – CTest Command-Line Reference"
---

<p>ctest – CTest Command-Line Reference</p> <h3>Contents</h3> <dl> 
<dt>•</dt> 
<dd>ctest(1)</dd>
</dl> <ul> <li>Synopsis</li> <li>Description</li> <li>Run Tests</li> <li>View Help</li> <li>Label Matching</li> <li>Label and Subproject Summary</li> <li>Build and Test Mode</li> <li>Dashboard Client</li>
</ul> <ul> <li>Dashboard Client Steps</li> <li>Dashboard Client Modes</li> <li>Dashboard Client via CTest Command-Line</li> <li>Dashboard Client via CTest Script</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>Dashboard Client Configuration</dd>
</dl> <ul> <li>CTest Start Step</li> <li>CTest Update Step</li> <li>CTest Configure Step</li> <li>CTest Build Step</li> <li>CTest Test Step</li> <li>CTest Coverage Step</li> <li>CTest MemCheck Step</li> <li>CTest Submit Step</li>
</ul>
<ul> <li>Show as JSON Object Model</li> <li>Resource Allocation</li>
</ul> <ul> <li>Resource Specification File</li> <li><b>RESOURCE_GROUPS</b> Property</li> <li>Environment Variables</li> <li>Dynamically-Generated Resource Specification File</li>
</ul>
<ul> <li>Job Server Integration</li> <li>See Also</li>
</ul>
<h2>SYNOPSIS</h2>
<pre><code>Run Tests
 ctest [&lt;options&gt;] [--test-dir &lt;path-to-build&gt;]
Build and Test Mode
 ctest --build-and-test &lt;path-to-source&gt; &lt;path-to-build&gt;
       --build-generator &lt;generator&gt; [&lt;options&gt;...]
      [--build-options &lt;opts&gt;...]
      [--test-command &lt;command&gt; [&lt;args&gt;...]]
Dashboard Client
 ctest -D &lt;dashboard&gt;         [-- &lt;dashboard-options&gt;...]
 ctest -M &lt;model&gt; -T &lt;action&gt; [-- &lt;dashboard-options&gt;...]
 ctest -S &lt;script&gt;            [-- &lt;dashboard-options&gt;...]
 ctest -SP &lt;script&gt;           [-- &lt;dashboard-options&gt;...]
View Help
 ctest --help[-&lt;topic&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ctest</b> executable is the CMake test driver program. CMake-generated build trees created for projects that use the <b>enable_testing()</b> &lt;#command:enable_testing&gt; and <b>add_test()</b> &lt;#command:add_test&gt; commands have testing support. This program will run the tests and report results.</p> <h2>RUN TESTS</h2> <dl> 
<dt><b>--preset &lt;preset&gt;, --preset=&lt;preset&gt;</b></dt> 
<dd>Use a test preset to specify test options. The project binary directory is inferred from the <b>configurePreset</b> key. The current working directory must contain CMake preset files. See <b>preset</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-presets/">cmake-presets</a>(7)&gt; for more details. <p>Added in version 3.30: The <b>--test-dir</b> option may optionally be specified with a different binary directory than the one specified by the <b>configurePreset</b> key of the test preset.</p>  </dd>
</dl><dl> 
<dt><b>--list-presets</b></dt> 
<dd>Lists the available test presets. The current working directory must contain CMake preset files.</dd>
</dl><dl> 
<dt><b>-C &lt;cfg&gt;, --build-config &lt;cfg&gt;</b></dt> 
<dd>Choose configuration to test. <p>Some CMake-generated build trees can have multiple build configurations in the same tree. This option can be used to specify which one should be tested. Example configurations are <b>Debug</b> and <b>Release</b>.</p> </dd>
</dl><dl> 
<dt><b>--progress</b></dt> 
<dd>Enable short progress output from tests. <p>When the output of <b>ctest</b> is being sent directly to a terminal, the progress through the set of tests is reported by updating the same line rather than printing start and end messages for each test on new lines. This can significantly reduce the verbosity of the test output. Test completion messages are still output on their own line for failed tests and the final test summary will also still be logged.</p> <p>This option can also be enabled by setting the environment variable <b>CTEST_PROGRESS_OUTPUT</b> &lt;#envvar:CTEST_PROGRESS_OUTPUT&gt;.</p> </dd>
</dl><dl> 
<dt><b>-V, --verbose</b></dt> 
<dd>Enable verbose output from tests. <p>Test output is normally suppressed and only summary information is displayed. This option will show all test output.</p> </dd>
</dl><dl> 
<dt><b>-VV, --extra-verbose</b></dt> 
<dd>Enable more verbose output from tests. <p>Test output is normally suppressed and only summary information is displayed. This option will show even more test output.</p> </dd>
</dl><dl> 
<dt><b>--debug</b></dt> 
<dd>Displaying more verbose internals of CTest. <p>This feature will result in a large number of output that is mostly useful for debugging dashboard problems.</p> </dd>
</dl><dl> 
<dt><b>--output-on-failure</b></dt> 
<dd>Output anything outputted by the test program if the test should fail. This option can also be enabled by setting the <b>CTEST_OUTPUT_ON_FAILURE</b> &lt;#envvar:CTEST_OUTPUT_ON_FAILURE&gt; environment variable</dd>
</dl><dl> 
<dt><b>--stop-on-failure</b></dt> 
<dd>Stop running the tests when the first failure happens.</dd>
</dl><dl> 
<dt><b>-F</b></dt> 
<dd>Enable failover. <p>This option allows CTest to resume a test set execution that was previously interrupted. If no interruption occurred, the <b>-F</b> option will have no effect.</p> </dd>
</dl><dl> 
<dt><b>-j [&lt;level&gt;], --parallel [&lt;level&gt;]</b></dt> 
<dd>Run tests in parallel, optionally limited to a given level of parallelism. <p>Added in version 3.29: The <b>&lt;level&gt;</b> may be omitted, or <b>0</b>, in which case:</p> </dd>
</dl> <ul> <li>Under Job Server Integration, parallelism is limited by available job tokens.</li> <li>Otherwise, if the value is omitted, parallelism is limited by the number of processors, or 2, whichever is larger.</li> <li>Otherwise, if the value is <b>0</b>, parallelism is unbounded.</li>
</ul>

<p>This option may instead be specified by the <b>CTEST_PARALLEL_LEVEL</b> &lt;#envvar:CTEST_PARALLEL_LEVEL&gt; environment variable.</p>
<p>This option can be used with the <b>PROCESSORS</b> &lt;#prop_test:PROCESSORS&gt; test property. See the Label and Subproject Summary.</p><dl> 
<dt><b>--resource-spec-file &lt;file&gt;</b></dt> 
<dd>Run CTest with resource allocation enabled, using the resource specification file specified in <b>&lt;file&gt;</b>. <p>When <b>ctest</b> is run as a Dashboard Client this sets the <b>ResourceSpecFile</b> option of the CTest Test Step.</p> </dd>
</dl><dl> 
<dt><b>--test-load &lt;level&gt;</b></dt> 
<dd>While running tests in parallel (e.g. with <b>-j</b>), try not to start tests when they may cause the CPU load to pass above a given threshold. <p>When <b>ctest</b> is run as a Dashboard Client this sets the <b>TestLoad</b> option of the CTest Test Step.</p> </dd>
</dl><dl> 
<dt><b>-Q, --quiet</b></dt> 
<dd>Make CTest quiet. <p>This option will suppress all the output. The output log file will still be generated if the <b>--output-log</b> is specified. Options such as <b>--verbose</b>, <b>--extra-verbose</b>, and <b>--debug</b> are ignored if <b>--quiet</b> is specified.</p> </dd>
</dl><dl> 
<dt><b>-O &lt;file&gt;, --output-log &lt;file&gt;</b></dt> 
<dd>Output to log file. <p>This option tells CTest to write all its output to a <b>&lt;file&gt;</b> log file.</p> </dd>
</dl><dl> 
<dt><b>--output-junit &lt;file&gt;</b></dt> 
<dd>Added in version 3.21.  <p>Write test results in JUnit format.</p> <p>This option tells CTest to write test results to <b>&lt;file&gt;</b> in JUnit XML format. If <b>&lt;file&gt;</b> already exists, it will be overwritten. If using the <b>-S</b> option to run a dashboard script, use the <b>OUTPUT_JUNIT</b> keyword with the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command instead.</p> </dd>
</dl><dl> 
<dt><b>-N, --show-only[=&lt;format&gt;]</b></dt> 
<dd>Disable actual execution of tests. <p>This option tells CTest to list the tests that would be run but not actually run them. Useful in conjunction with the <b>-R</b> and <b>-E</b> options.</p> <p>Added in version 3.14: The <b>--show-only</b> option accepts a <b>&lt;format&gt;</b> value.</p>  <p><b>&lt;format&gt;</b> can be one of the following values.</p> </dd>
</dl> <dl> 
<dt><b><b>human</b></b></dt> 
<dd>Human-friendly output. This is not guaranteed to be stable. This is the default.</dd> 
<dt><b><b>json-v1</b></b></dt> 
<dd>Dump the test information in JSON format. See Show as JSON Object Model.</dd>
</dl>
<dl> 
<dt><b>-L &lt;regex&gt;, --label-regex &lt;regex&gt;</b></dt> 
<dd>Run tests with labels matching regular expression as described under string(REGEX) &lt;#regex-specification&gt;. <p>This option tells CTest to run only the tests whose labels match the given regular expression. When more than one <b>-L</b> option is given, a test will only be run if each regular expression matches at least one of the test's labels (i.e. the multiple <b>-L</b> labels form an <b>AND</b> relationship). See Label Matching.</p> </dd>
</dl><dl> 
<dt><b>-R &lt;regex&gt;, --tests-regex &lt;regex&gt;</b></dt> 
<dd>Run tests matching regular expression. <p>This option tells CTest to run only the tests whose names match the given regular expression.</p> </dd>
</dl><dl> 
<dt><b>-E &lt;regex&gt;, --exclude-regex &lt;regex&gt;</b></dt> 
<dd>Exclude tests matching regular expression. <p>This option tells CTest to NOT run the tests whose names match the given regular expression.</p> </dd>
</dl><dl> 
<dt><b>-LE &lt;regex&gt;, --label-exclude &lt;regex&gt;</b></dt> 
<dd>Exclude tests with labels matching regular expression. <p>This option tells CTest to NOT run the tests whose labels match the given regular expression. When more than one <b>-LE</b> option is given, a test will only be excluded if each regular expression matches at least one of the test's labels (i.e. the multiple <b>-LE</b> labels form an <b>AND</b> relationship). See Label Matching.</p> </dd>
</dl><dl> 
<dt><b>--tests-from-file &lt;filename&gt;</b></dt> 
<dd>Added in version 3.29.  <p>Run tests listed in the given file.</p> <p>This option tells CTest to run tests that are listed in the given file. The file must contain one exact test name per line. Lines that do not exactly match any test names are ignored. This option can be combined with the other options like <b>-R</b>, <b>-E</b>, <b>-L</b> or <b>-LE</b>.</p> </dd>
</dl><dl> 
<dt><b>--exclude-from-file &lt;filename&gt;</b></dt> 
<dd>Added in version 3.29.  <p>Exclude tests listed in the given file.</p> <p>This option tells CTest to NOT run tests that are listed in the given file. The file must contain one exact test name per line. Lines that do not exactly match any test names are ignored. This option can be combined with the other options like <b>-R</b>, <b>-E</b>, <b>-L</b> or <b>-LE</b>.</p> </dd>
</dl><dl> 
<dt><b>-FA &lt;regex&gt;, --fixture-exclude-any &lt;regex&gt;</b></dt> 
<dd>Exclude fixtures matching <b>&lt;regex&gt;</b> from automatically adding any tests to the test set. <p>If a test in the set of tests to be executed requires a particular fixture, that fixture's setup and cleanup tests would normally be added to the test set automatically. This option prevents adding setup or cleanup tests for fixtures matching the <b>&lt;regex&gt;</b>. Note that all other fixture behavior is retained, including test dependencies and skipping tests that have fixture setup tests that fail.</p> </dd>
</dl><dl> 
<dt><b>-FS &lt;regex&gt;, --fixture-exclude-setup &lt;regex&gt;</b></dt> 
<dd>Same as <b>-FA</b> except only matching setup tests are excluded.</dd>
</dl><dl> 
<dt><b>-FC &lt;regex&gt;, --fixture-exclude-cleanup &lt;regex&gt;</b></dt> 
<dd>Same as <b>-FA</b> except only matching cleanup tests are excluded.</dd>
</dl><dl> 
<dt><b>-I [Start,End,Stride,test#,test#|Test file], --tests-information</b></dt> 
<dd>Run a specific number of tests by number. <p>This option causes CTest to run tests starting at number <b>Start</b>, ending at number <b>End</b>, and incrementing by <b>Stride</b>. Any additional numbers after <b>Stride</b> are considered individual test numbers. <b>Start</b>, <b>End</b>, or <b>Stride</b> can be empty. Optionally a file can be given that contains the same syntax as the command line.</p> </dd>
</dl><dl> 
<dt><b>-U, --union</b></dt> 
<dd>Take the Union of <b>-I</b> and <b>-R</b>. <p>When both <b>-R</b> and <b>-I</b> are specified by default the intersection of tests are run. By specifying <b>-U</b> the union of tests is run instead.</p> </dd>
</dl><dl> 
<dt><b>--rerun-failed</b></dt> 
<dd>Run only the tests that failed previously. <p>This option tells CTest to perform only the tests that failed during its previous run. When this option is specified, CTest ignores all other options intended to modify the list of tests to run ( <b>-L</b>, <b>-R</b>, <b>-E</b>, <b>-LE</b>, <b>-I</b>, etc). In the event that CTest runs and no tests fail, subsequent calls to CTest with the <b>--rerun-failed</b> option will run the set of tests that most recently failed (if any).</p> </dd>
</dl><dl> 
<dt><b>--repeat &lt;mode&gt;:&lt;n&gt;</b></dt> 
<dd>Run tests repeatedly based on the given <b>&lt;mode&gt;</b> up to <b>&lt;n&gt;</b> times. The modes are:</dd>
</dl> <dl> 
<dt><b><b>until-fail</b></b></dt> 
<dd>Require each test to run <b>&lt;n&gt;</b> times without failing in order to pass. This is useful in finding sporadic failures in test cases.</dd> 
<dt><b><b>until-pass</b></b></dt> 
<dd>Allow each test to run up to <b>&lt;n&gt;</b> times in order to pass. Repeats tests if they fail for any reason. This is useful in tolerating sporadic failures in test cases.</dd> 
<dt><b><b>after-timeout</b></b></dt> 
<dd>Allow each test to run up to <b>&lt;n&gt;</b> times in order to pass. Repeats tests only if they timeout. This is useful in tolerating sporadic timeouts in test cases on busy machines.</dd>
</dl>
<dl> 
<dt><b>--repeat-until-fail &lt;n&gt;</b></dt> 
<dd>Equivalent to <b>--repeat until-fail:&lt;n&gt;</b>.</dd>
</dl><dl> 
<dt><b>--max-width &lt;width&gt;</b></dt> 
<dd>Set the max width for a test name to output. <p>Set the maximum width for each test name to show in the output. This allows the user to widen the output to avoid clipping the test name which can be very annoying.</p> </dd>
</dl><dl> 
<dt><b>--interactive-debug-mode &lt;0|1&gt;</b></dt> 
<dd>Disable (<b>0</b>) or enable (<b>1</b>) interactive debug mode. <p>This option causes CTest to run tests in either an interactive mode or a non-interactive mode. In dashboard mode (<b>Experimental</b>, <b>Nightly</b>, <b>Continuous</b>), the default is non-interactive. In non-interactive mode, the environment variable <b>DASHBOARD_TEST_FROM_CTEST</b> &lt;#envvar:DASHBOARD_TEST_FROM_CTEST&gt; is set.</p> <p>Interactive Mode allows Windows Error Reporting (WER) to show debug popup windows and to create core dumps. To enable core dumps in tests, use interactive mode, and follow the Windows documentation on Collecting User-Mode Dumps &lt;https://learn.microsoft.com/en-us/windows/win32/wer/collecting-user-mode-dumps&gt;.</p> <p>Changed in version 4.0: Windows Error Reporting (WER) is enabled in interactive mode, so test processes may show debug popup windows and create core dumps. This was made possible by updates to <b>libuv</b>.</p>  <p>Changed in version 3.11: Windows Error Reporting (WER) is disabled in both interactive and non-interactive modes, so test processes do not show popup windows or create core dumps. This is due to launching test processes with <b>libuv</b>.</p>  </dd>
</dl><dl> 
<dt><b>--no-label-summary</b></dt> 
<dd>Disable timing summary information for labels. <p>This option tells CTest not to print summary information for each label associated with the tests run. If there are no labels on the tests, nothing extra is printed.</p> <p>See Label and Subproject Summary.</p> </dd>
</dl><dl> 
<dt><b>--no-subproject-summary</b></dt> 
<dd>Disable timing summary information for subprojects. <p>This option tells CTest not to print summary information for each subproject associated with the tests run. If there are no subprojects on the tests, nothing extra is printed.</p> <p>See Label and Subproject Summary.</p> </dd>
</dl><dl> 
<dt><b>--test-dir &lt;dir&gt;</b></dt> 
<dd>Added in version 3.20.  <p>Specify the directory in which to look for tests, typically a CMake project build directory. If not specified, the current directory is used.</p> </dd>
</dl><dl> 
<dt><b>--test-output-size-passed &lt;size&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Limit the output for passed tests to <b>&lt;size&gt;</b> bytes.</p> </dd>
</dl><dl> 
<dt><b>--test-output-size-failed &lt;size&gt;</b></dt> 
<dd>Added in version 3.4.  <p>Limit the output for failed tests to <b>&lt;size&gt;</b> bytes.</p> </dd>
</dl><dl> 
<dt><b>--test-output-truncation &lt;mode&gt;</b></dt> 
<dd>Added in version 3.24.  <p>Truncate <b>tail</b> (default), <b>middle</b> or <b>head</b> of test output once maximum output size is reached.</p> </dd>
</dl><dl> 
<dt><b>--overwrite</b></dt> 
<dd>Overwrite CTest configuration option. <p>By default CTest uses configuration options from configuration file. This option will overwrite the configuration option.</p> </dd>
</dl><dl> 
<dt><b>--force-new-ctest-process</b></dt> 
<dd>Ignored. This option once disabled a now-removed optimization for tests running <b>ctest</b> itself.</dd>
</dl><dl> 
<dt><b>--schedule-random</b></dt> 
<dd>Use a random order for scheduling tests. <p>This option will run the tests in a random order. It is commonly used to detect implicit dependencies in a test suite.</p> </dd>
</dl><dl> 
<dt><b>--schedule-random-seed</b></dt> 
<dd>Added in version 4.1.  <p>Override the random order seed</p> <p>This option is used to allow recreating failures owing to random order of execution by <b>--schedule-random</b>.</p> </dd>
</dl><dl> 
<dt><b>--submit-index</b></dt> 
<dd>Legacy option for old Dart2 dashboard server feature. Do not use.</dd>
</dl><dl> 
<dt><b>--timeout &lt;seconds&gt;</b></dt> 
<dd>Set the default test timeout. <p>This option effectively sets a timeout on all tests that do not already have a timeout set on them via the <b>TIMEOUT</b> &lt;#prop_test:TIMEOUT&gt; property.</p> </dd>
</dl><dl> 
<dt><b>--stop-time &lt;time&gt;</b></dt> 
<dd>Set a time at which all tests should stop running. <p>Set a real time of day at which all tests should timeout. Example: <b>7:00:00 -0400</b>. Any time format understood by the curl date parser is accepted. Local time is assumed if no timezone is specified.</p> </dd>
</dl><dl> 
<dt><b>--print-labels</b></dt> 
<dd>Print all available test labels. <p>This option will not run any tests, it will simply print the list of all labels associated with the test set.</p> </dd>
</dl><dl> 
<dt><b>--no-tests=&lt;action&gt;</b></dt> 
<dd>Regard no tests found either as error (when <b>&lt;action&gt;</b> is set to <b>error</b>) or ignore it (when <b>&lt;action&gt;</b> is set to <b>ignore</b>). <p>If no tests were found, the default behavior of CTest is to always log an error message but to return an error code in script mode only. This option unifies the behavior of CTest by either returning an error code if no tests were found or by ignoring it.</p> <p>Added in version 3.26.</p>  <p>This option can also be set by setting the <b>CTEST_NO_TESTS_ACTION</b> &lt;#envvar:CTEST_NO_TESTS_ACTION&gt; environment variable.</p> </dd>
</dl><dl> 
<dt><b>--collect-instrumentation &lt;build&gt;</b></dt> 
<dd>Added in version 4.0.  <p>Manually collect instrumentation data from the specified build directory. See the Indexing &lt;#cmake-instrumentation-indexing&gt; section of CMake instrumentation for more details.</p> </dd>
</dl><h2>VIEW HELP</h2>
<p>To print version details or selected pages from the CMake documentation, use one of the following options:</p> <dl> 
<dt><b>-version[=json-v1] [&lt;file&gt;], --version[=json-v1] [&lt;file&gt;], /V[=json-v1] [&lt;file&gt;], /version[=json-v1] [&lt;file&gt;]</b></dt> 
<dd>Show program name/version banner and exit. If <b>json-v1</b> is specified, print extended version information in JSON format. The JSON output contains the versions for the CMake and its dependencies. The output is printed to a named <b>&lt;file&gt;</b> if given. <p>The JSON output format is described in machine-readable form by <b>this JSON schema</b>.</p> </dd>
</dl><dl> 
<dt><b>-h, -H, --help, -help, -usage, /?</b></dt> 
<dd>Print usage information and exit. <p>Usage describes the basic command line interface and its options.</p> </dd>
</dl><dl> 
<dt><b>--help &lt;keyword&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one CMake keyword. <p><b>&lt;keyword&gt;</b> can be a property, variable, command, policy, generator or module.</p> <p>The relevant manual entry for <b>&lt;keyword&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> <p>Changed in version 3.28: Prior to CMake 3.28, this option supported command names only.</p>  </dd>
</dl><dl> 
<dt><b>--help-full [&lt;file&gt;]</b></dt> 
<dd>Print all help manuals and exit. <p>All manuals are printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-manual &lt;man&gt; [&lt;file&gt;]</b></dt> 
<dd>Print one help manual and exit. <p>The specified manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-manual-list [&lt;file&gt;]</b></dt> 
<dd>List help manuals available and exit. <p>The list contains all manuals for which help may be obtained by using the <b>--help-manual</b> option followed by a manual name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-command &lt;cmd&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one command and exit. <p>The <b><a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)&gt; manual entry for <b>&lt;cmd&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-command-list [&lt;file&gt;]</b></dt> 
<dd>List commands with help available and exit. <p>The list contains all commands for which help may be obtained by using the <b>--help-command</b> option followed by a command name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-commands [&lt;file&gt;]</b></dt> 
<dd>Print cmake-commands manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-commands/">cmake-commands</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-module &lt;mod&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one module and exit. <p>The <b><a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)&gt; manual entry for <b>&lt;mod&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-module-list [&lt;file&gt;]</b></dt> 
<dd>List modules with help available and exit. <p>The list contains all modules for which help may be obtained by using the <b>--help-module</b> option followed by a module name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-modules [&lt;file&gt;]</b></dt> 
<dd>Print cmake-modules manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-modules/">cmake-modules</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-policy &lt;cmp&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one policy and exit. <p>The <b><a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)&gt; manual entry for <b>&lt;cmp&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-policy-list [&lt;file&gt;]</b></dt> 
<dd>List policies with help available and exit. <p>The list contains all policies for which help may be obtained by using the <b>--help-policy</b> option followed by a policy name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-policies [&lt;file&gt;]</b></dt> 
<dd>Print cmake-policies manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-policies/">cmake-policies</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-property &lt;prop&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one property and exit. <p>The <b><a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)&gt; manual entries for <b>&lt;prop&gt;</b> are printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-property-list [&lt;file&gt;]</b></dt> 
<dd>List properties with help available and exit. <p>The list contains all properties for which help may be obtained by using the <b>--help-property</b> option followed by a property name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-properties [&lt;file&gt;]</b></dt> 
<dd>Print cmake-properties manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-properties/">cmake-properties</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-variable &lt;var&gt; [&lt;file&gt;]</b></dt> 
<dd>Print help for one variable and exit. <p>The <b><a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)&gt; manual entry for <b>&lt;var&gt;</b> is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-variable-list [&lt;file&gt;]</b></dt> 
<dd>List variables with help available and exit. <p>The list contains all variables for which help may be obtained by using the <b>--help-variable</b> option followed by a variable name. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><dl> 
<dt><b>--help-variables [&lt;file&gt;]</b></dt> 
<dd>Print cmake-variables manual and exit. <p>The <b><a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-variables/">cmake-variables</a>(7)&gt; manual is printed in a human-readable text format. The output is printed to a named <b>&lt;file&gt;</b> if given.</p> </dd>
</dl><h2>LABEL MATCHING</h2>
<p>Tests may have labels attached to them. Tests may be included or excluded from a test run by filtering on the labels. Each individual filter is a regular expression applied to the labels attached to a test.</p>
<p>When <b>-L</b> is used, in order for a test to be included in a test run, each regular expression must match at least one label. Using more than one <b>-L</b> option means &quot;match <b>all</b> of these&quot;.</p>
<p>The <b>-LE</b> option works just like <b>-L</b>, but excludes tests rather than including them. A test is excluded if each regular expression matches at least one label.</p>
<p>If a test has no labels attached to it, then <b>-L</b> will never include that test, and <b>-LE</b> will never exclude that test. As an example of tests with labels, consider five tests, with the following labels:</p> <ul> <li><i>test1</i> has labels <i>tuesday</i> and <i>production</i></li> <li><i>test2</i> has labels <i>tuesday</i> and <i>test</i></li> <li><i>test3</i> has labels <i>wednesday</i> and <i>production</i></li> <li><i>test4</i> has label <i>wednesday</i></li> <li><i>test5</i> has labels <i>friday</i> and <i>test</i></li>
</ul><p>Running <b>ctest</b> with <b>-L tuesday -L test</b> will select <i>test2</i>, which has both labels. Running CTest with <b>-L test</b> will select <i>test2</i> and <i>test5</i>, because both of them have a label that matches that regular expression.</p>
<p>Because the matching works with regular expressions, take note that running CTest with <b>-L es</b> will match all five tests. To select the <i>tuesday</i> and <i>wednesday</i> tests together, use a single regular expression that matches either of them, like <b>-L &quot;tue|wed&quot;</b>.</p> <h2>LABEL AND SUBPROJECT SUMMARY</h2>
<p>CTest prints timing summary information for each <b>LABEL</b> and subproject associated with the tests run. The label time summary will not include labels that are mapped to subprojects.</p>
<p>Added in version 3.22: Labels added dynamically during test execution are also reported in the timing summary. See Additional Labels &lt;#additional-labels&gt;.</p>

<p>When the <b>PROCESSORS</b> &lt;#prop_test:PROCESSORS&gt; test property is set, CTest will display a weighted test timing result in label and subproject summaries. The time is reported with <b>sec * proc</b> instead of just <b>sec</b>.</p>
<p>The weighted time summary reported for each label or subproject <b>j</b> is computed as:</p> 
<pre>Weighted Time Summary for Label/Subproject j =
    sum(raw_test_time[j,i] * num_processors[j,i], i=1...num_tests[j])
for labels/subprojects j=1...total
</pre>
<p>where:</p> <ul> <li><b>raw_test_time[j,i]</b>: Wall-clock time for the <b>i</b> test for the <b>j</b> label or subproject</li> <li><b>num_processors[j,i]</b>: Value of the CTest <b>PROCESSORS</b> &lt;#prop_test:PROCESSORS&gt; property for the <b>i</b> test for the <b>j</b> label or subproject</li> <li><b>num_tests[j]</b>: Number of tests associated with the <b>j</b> label or subproject</li> <li><b>total</b>: Total number of labels or subprojects that have at least one test run</li>
</ul><p>Therefore, the weighted time summary for each label or subproject represents the amount of time that CTest gave to run the tests for each label or subproject and gives a good representation of the total expense of the tests for each label or subproject when compared to other labels or subprojects.</p>
<p>For example, if <b>SubprojectA</b> showed <b>100 sec*proc</b> and <b>SubprojectB</b> showed <b>10 sec*proc</b>, then CTest allocated approximately 10 times the CPU/core time to run the tests for <b>SubprojectA</b> than for <b>SubprojectB</b> (e.g. so if effort is going to be expended to reduce the cost of the test suite for the whole project, then reducing the cost of the test suite for <b>SubprojectA</b> would likely have a larger impact than effort to reduce the cost of the test suite for <b>SubprojectB</b>).</p> <h2>BUILD AND TEST MODE</h2>
<p>CTest provides a command-line signature to configure (i.e. run cmake on), build, and/or execute a test:</p> 
<pre>ctest --build-and-test &lt;path-to-source&gt; &lt;path-to-build&gt;
      --build-generator &lt;generator&gt;
      [&lt;options&gt;...]
      [--build-options &lt;opts&gt;...]
      [--test-command &lt;command&gt; [&lt;args&gt;...]]
</pre>
<p>The configure and test steps are optional. The arguments to this command line are the source and binary directories. The <b>--build-generator</b> option <i>must</i> be provided to use <b>--build-and-test</b>. If <b>--test-command</b> is specified then that will be run after the build is complete. Other options that affect this mode include:</p> <dl> 
<dt><b>--build-and-test</b></dt> 
<dd>Switch into the build and test mode.</dd>
</dl><dl> 
<dt><b>--build-target</b></dt> 
<dd>Specify a specific target to build. The option can be given multiple times with different targets, in which case each target is built in turn. A clean will be done before building each target unless the <b>--build-noclean</b> option is given. <p>If no <b>--build-target</b> is specified, the <b>all</b> target is built.</p> </dd>
</dl><dl> 
<dt><b>--build-nocmake</b></dt> 
<dd>Run the build without running cmake first. <p>Skip the cmake step.</p> </dd>
</dl><dl> 
<dt><b>--build-run-dir</b></dt> 
<dd>Specify directory to run programs from. <p>Directory where programs will be after it has been compiled.</p> </dd>
</dl><dl> 
<dt><b>--build-two-config</b></dt> 
<dd>Run CMake twice.</dd>
</dl><dl> 
<dt><b>--build-exe-dir</b></dt> 
<dd>Specify the directory for the executable.</dd>
</dl><dl> 
<dt><b>--build-generator</b></dt> 
<dd>Specify the generator to use. See the <b><a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-generators/">cmake-generators</a>(7)&gt; manual.</dd>
</dl><dl> 
<dt><b>--build-generator-platform</b></dt> 
<dd>Specify the generator-specific platform.</dd>
</dl><dl> 
<dt><b>--build-generator-toolset</b></dt> 
<dd>Specify the generator-specific toolset.</dd>
</dl><dl> 
<dt><b>--build-project</b></dt> 
<dd>Specify the name of the project to build.</dd>
</dl><dl> 
<dt><b>--build-makeprogram</b></dt> 
<dd>Specify the explicit make program to be used by CMake when configuring and building the project. Only applicable for Make and Ninja based generators.</dd>
</dl><dl> 
<dt><b>--build-noclean</b></dt> 
<dd>Skip the make clean step.</dd>
</dl><dl> 
<dt><b>--build-config-sample</b></dt> 
<dd>A sample executable to use to determine the configuration that should be used. e.g. <b>Debug</b>, <b>Release</b> etc.</dd>
</dl><dl> 
<dt><b>--build-options</b></dt> 
<dd>Additional options for configuring the build (i.e. for CMake, not for the build tool). Note that if this is specified, the <b>--build-options</b> keyword and its arguments must be the last option given on the command line, with the possible exception of <b>--test-command</b>.</dd>
</dl><dl> 
<dt><b>--test-command</b></dt> 
<dd>The command to run as the test step with the <b>--build-and-test</b> option. All arguments following this keyword will be assumed to be part of the test command line, so it must be the last option given.</dd>
</dl><dl> 
<dt><b>--test-timeout</b></dt> 
<dd>The time limit in seconds</dd>
</dl><h2>DASHBOARD CLIENT</h2>
<p>CTest can operate as a client for the CDash &lt;https://www.cdash.org&gt; software quality dashboard application. As a dashboard client, CTest performs a sequence of steps to configure, build, and test software, and then submits the results to a CDash &lt;https://www.cdash.org&gt; server. The command-line signature used to submit to CDash &lt;https://www.cdash.org&gt; is:</p> 
<pre>ctest -D &lt;dashboard&gt;         [-- &lt;dashboard-options&gt;...]
ctest -M &lt;model&gt; -T &lt;action&gt; [-- &lt;dashboard-options&gt;...]
ctest -S &lt;script&gt;            [-- &lt;dashboard-options&gt;...]
ctest -SP &lt;script&gt;           [-- &lt;dashboard-options&gt;...]
</pre>
<p>Options for Dashboard Client include:</p> <dl> 
<dt><b>-D &lt;dashboard&gt;, --dashboard &lt;dashboard&gt;</b></dt> 
<dd>Execute dashboard test. <p>This option tells CTest to act as a CDash client and perform a dashboard test. All tests are <b>&lt;Mode&gt;&lt;Test&gt;</b>, where <b>&lt;Mode&gt;</b> can be <b>Experimental</b>, <b>Nightly</b>, and <b>Continuous</b>, and <b>&lt;Test&gt;</b> can be <b>Start</b>, <b>Update</b>, <b>Configure</b>, <b>Build</b>, <b>Test</b>, <b>Coverage</b>, and <b>Submit</b>.</p> <p>If <b>&lt;dashboard&gt;</b> is not one of the recognized <b>&lt;Mode&gt;&lt;Test&gt;</b> values, this will be treated as a variable definition instead (see the dashboard-options further below).</p> </dd>
</dl><dl> 
<dt><b>-M &lt;model&gt;, --test-model &lt;model&gt;</b></dt> 
<dd>Sets the model for a dashboard. <p>This option tells CTest to act as a CDash client where the <b>&lt;model&gt;</b> can be <b>Experimental</b>, <b>Nightly</b>, and <b>Continuous</b>. Combining <b>-M</b> and <b>-T</b> is similar to <b>-D</b>.</p> </dd>
</dl><dl> 
<dt><b>-T &lt;action&gt;, --test-action &lt;action&gt;</b></dt> 
<dd>Sets the dashboard action to perform. <p>This option tells CTest to act as a CDash client and perform some action such as <b>start</b>, <b>build</b>, <b>test</b> etc. See Dashboard Client Steps for the full list of actions. Combining <b>-M</b> and <b>-T</b> is similar to <b>-D</b>.</p> </dd>
</dl><dl> 
<dt><b>-S &lt;script&gt;, --script &lt;script&gt;</b></dt> 
<dd>Execute a dashboard for a configuration. <p>This option tells CTest to load in a configuration script which sets a number of parameters such as the binary and source directories. Then CTest will do what is required to create and run a dashboard. This option basically sets up a dashboard and then runs <b>ctest -D</b> with the appropriate options.</p> </dd>
</dl><dl> 
<dt><b>-SP &lt;script&gt;, --script-new-process &lt;script&gt;</b></dt> 
<dd>Execute a dashboard for a configuration. <p>This option does the same operations as <b>-S</b> but it will do them in a separate process. This is primarily useful in cases where the script may modify the environment and you do not want the modified environment to impact other <b>-S</b> scripts.</p> </dd>
</dl><p>The available <b>&lt;dashboard-options&gt;</b> are the following:</p> <dl> 
<dt><b>-D &lt;var&gt;:&lt;type&gt;=&lt;value&gt;</b></dt> 
<dd>Define a variable for script mode. <p>Pass in variable values on the command line. Use in conjunction with <b>-S</b> to pass variable values to a dashboard script. Parsing <b>-D</b> arguments as variable values is only attempted if the value following <b>-D</b> does not match any of the known dashboard types.</p> </dd>
</dl><dl> 
<dt><b>--group &lt;group&gt;</b></dt> 
<dd>Specify what group you'd like to submit results to <p>Submit dashboard to specified group instead of default one. By default, the dashboard is submitted to Nightly, Experimental, or Continuous group, but by specifying this option, the group can be arbitrary.</p> <p>This replaces the deprecated option <b>--track</b>. Despite the name change its behavior is unchanged.</p> </dd>
</dl><dl> 
<dt><b>-A &lt;file&gt;, --add-notes &lt;file&gt;</b></dt> 
<dd>Add a notes file with submission. <p>This option tells CTest to include a notes file when submitting dashboard.</p> </dd>
</dl><dl> 
<dt><b>--tomorrow-tag</b></dt> 
<dd><b>Nightly</b> or <b>Experimental</b> starts with next day tag. <p>This is useful if the build will not finish in one day.</p> </dd>
</dl><dl> 
<dt><b>--extra-submit &lt;file&gt;[;&lt;file&gt;]</b></dt> 
<dd>Submit extra <b>.xml</b> part files to the dashboard. See the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command's <b>PARTS ExtraFiles</b> option.</dd>
</dl><dl> 
<dt><b>--http-header &lt;header&gt;</b></dt> 
<dd>Added in version 3.29.  <p>Append HTTP header when submitting to the dashboard.</p> <p>This option will cause CTest to append the specified header when submitting to the dashboard. This option may be specified more than once.</p> </dd>
</dl><dl> 
<dt><b>--http1.0</b></dt> 
<dd>Submit using <b>HTTP 1.0</b>. <p>This option will force CTest to use <b>HTTP 1.0</b> to submit files to the dashboard, instead of <b>HTTP 1.1</b>.</p> </dd>
</dl><dl> 
<dt><b>--no-compress-output</b></dt> 
<dd>Do not compress test output when submitting. <p>This flag will turn off automatic compression of test output. Use this to maintain compatibility with an older version of CDash which doesn't support compressed test output.</p> </dd>
</dl><h3>Dashboard Client Steps</h3>
<p>CTest defines an ordered list of testing steps of which some or all may be run as a dashboard client:</p> <dl> 
<dt><b><b>Start</b></b></dt> 
<dd>Start a new dashboard submission to be composed of results recorded by the following steps. See the CTest Start Step section below.</dd> 
<dt><b><b>Update</b></b></dt> 
<dd>Update the source tree from its version control repository. Record the old and new versions and the list of updated source files. See the CTest Update Step section below.</dd> 
<dt><b><b>Configure</b></b></dt> 
<dd>Configure the software by running a command in the build tree. Record the configuration output log. See the CTest Configure Step section below.</dd> 
<dt><b><b>Build</b></b></dt> 
<dd>Build the software by running a command in the build tree. Record the build output log and detect warnings and errors. See the CTest Build Step section below.</dd> 
<dt><b><b>Test</b></b></dt> 
<dd>Test the software by loading a <b>CTestTestfile.cmake</b> from the build tree and executing the defined tests. Record the output and result of each test. See the CTest Test Step section below.</dd> 
<dt><b><b>Coverage</b></b></dt> 
<dd>Compute coverage of the source code by running a coverage analysis tool and recording its output. See the CTest Coverage Step section below.</dd> 
<dt><b><b>MemCheck</b></b></dt> 
<dd>Run the software test suite through a memory check tool. Record the test output, results, and issues reported by the tool. See the CTest MemCheck Step section below.</dd> 
<dt><b><b>Submit</b></b></dt> 
<dd>Submit results recorded from other testing steps to the software quality dashboard server. See the CTest Submit Step section below.</dd>
</dl><h3>Dashboard Client Modes</h3>
<p>CTest defines three modes of operation as a dashboard client:</p> <dl> 
<dt><b><b>Nightly</b></b></dt> 
<dd>This mode is intended to be invoked once per day, typically at night. It enables the <b>Start</b>, <b>Update</b>, <b>Configure</b>, <b>Build</b>, <b>Test</b>, <b>Coverage</b>, and <b>Submit</b> steps by default. Selected steps run even if the <b>Update</b> step reports no changes to the source tree.</dd> 
<dt><b><b>Continuous</b></b></dt> 
<dd>This mode is intended to be invoked repeatedly throughout the day. It enables the <b>Start</b>, <b>Update</b>, <b>Configure</b>, <b>Build</b>, <b>Test</b>, <b>Coverage</b>, and <b>Submit</b> steps by default, but exits after the <b>Update</b> step if it reports no changes to the source tree.</dd> 
<dt><b><b>Experimental</b></b></dt> 
<dd>This mode is intended to be invoked by a developer to test local changes. It enables the <b>Start</b>, <b>Configure</b>, <b>Build</b>, <b>Test</b>, <b>Coverage</b>, and <b>Submit</b> steps by default.</dd>
</dl><h3>Dashboard Client via CTest Command-Line</h3>
<p>CTest can perform testing on an already-generated build tree. Run the <b>ctest</b> command with the current working directory set to the build tree and use one of these signatures:</p> 
<pre>ctest -D &lt;mode&gt;[&lt;step&gt;]
ctest -M &lt;mode&gt; [-T &lt;step&gt;]...
</pre>
<p>The <b>&lt;mode&gt;</b> must be one of the above Dashboard Client Modes, and each <b>&lt;step&gt;</b> must be one of the above Dashboard Client Steps.</p>
<p>CTest reads the Dashboard Client Configuration settings from a file in the build tree called either <b>CTestConfiguration.ini</b> or <b>DartConfiguration.tcl</b> (the names are historical). The format of the file is:</p> 
<pre># Lines starting in '#' are comments.
# Other non-blank lines are key-value pairs.
&lt;setting&gt;: &lt;value&gt;
</pre>
<p>where <b>&lt;setting&gt;</b> is the setting name and <b>&lt;value&gt;</b> is the setting value.</p>
<p>In build trees generated by CMake, this configuration file is generated by the <b>CTest</b> &lt;#module:CTest&gt; module if included by the project. The module uses variables to obtain a value for each setting as documented with the settings below.</p> <h3>Dashboard Client via CTest Script</h3>
<p>CTest can perform testing driven by a <b><a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)</b> &lt;#manual:<a href="/docs/linux/man/7-cmake-language/">cmake-language</a>(7)&gt; script that creates and maintains the source and build tree as well as performing the testing steps. Run the <b>ctest</b> command with the current working directory set outside of any build tree and use one of these signatures:</p> 
<pre>ctest -S &lt;script&gt;
ctest -SP &lt;script&gt;
</pre>
<p>The <b>&lt;script&gt;</b> file must call CTest Commands &lt;#ctest-commands&gt; commands to run testing steps explicitly as documented below. The commands obtain Dashboard Client Configuration settings from their arguments or from variables set in the script.</p> <h2>DASHBOARD CLIENT CONFIGURATION</h2>
<p>The Dashboard Client Steps may be configured by named settings as documented in the following sections.</p> <h3>CTest Start Step</h3>
<p>Start a new dashboard submission to be composed of results recorded by the following steps.</p>
<p>In a CTest Script, the <b>ctest_start()</b> &lt;#command:ctest_start&gt; command runs this step. Arguments to the command may specify some of the step settings. The command first runs the command-line specified by the <b>CTEST_CHECKOUT_COMMAND</b> variable, if set, to initialize the source directory.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>BuildDirectory</b></b></dt> 
<dd>The full path to the project build tree.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_BINARY_DIRECTORY</b> &lt;#variable:CTEST_BINARY_DIRECTORY&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>PROJECT_BINARY_DIR</b> &lt;#variable:PROJECT_BINARY_DIR&gt;</li>
</ul>
<dl> 
<dt><b><b>SourceDirectory</b></b></dt> 
<dd>The full path to the project source tree.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SOURCE_DIRECTORY</b> &lt;#variable:CTEST_SOURCE_DIRECTORY&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>PROJECT_SOURCE_DIR</b> &lt;#variable:PROJECT_SOURCE_DIR&gt;</li>
</ul>
<h3>CTest Update Step</h3>
<p>In a CTest Script, the <b>ctest_update()</b> &lt;#command:ctest_update&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings to specify the version control tool include:</p> <dl> 
<dt><b><b>BZRCommand</b></b></dt> 
<dd><b>bzr</b> command-line tool to use if source tree is managed by Bazaar.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_BZR_COMMAND</b> &lt;#variable:CTEST_BZR_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: none</li>
</ul>
<dl> 
<dt><b><b>BZRUpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>BZRCommand</b> when updating the source.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_BZR_UPDATE_OPTIONS</b> &lt;#variable:CTEST_BZR_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: none</li>
</ul>
<dl> 
<dt><b><b>CVSCommand</b></b></dt> 
<dd><b>cvs</b> command-line tool to use if source tree is managed by CVS.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_CVS_COMMAND</b> &lt;#variable:CTEST_CVS_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CVSCOMMAND</b></li>
</ul>
<dl> 
<dt><b><b>CVSUpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>CVSCommand</b> when updating the source.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_CVS_UPDATE_OPTIONS</b> &lt;#variable:CTEST_CVS_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CVS_UPDATE_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>GITCommand</b></b></dt> 
<dd><b>git</b> command-line tool to use if source tree is managed by Git.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_GIT_COMMAND</b> &lt;#variable:CTEST_GIT_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>GITCOMMAND</b></li>
</ul>
<p>The source tree is updated by <b>git fetch</b> followed by <b>git reset --hard</b> to the <b>FETCH_HEAD</b>. The result is the same as <b>git pull</b> except that any local modifications are overwritten. Use <b>GITUpdateCustom</b> to specify a different approach.</p>
<dl> 
<dt><b><b>GITInitSubmodules</b></b></dt> 
<dd>If set, CTest will update the repository's submodules before updating.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_GIT_INIT_SUBMODULES</b> &lt;#variable:CTEST_GIT_INIT_SUBMODULES&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_GIT_INIT_SUBMODULES</b></li>
</ul>
<dl> 
<dt><b><b>GITUpdateCustom</b></b></dt> 
<dd>Specify a custom command line (as a semicolon-separated list) to run in the source tree (Git work tree) to update it instead of running the <b>GITCommand</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_GIT_UPDATE_CUSTOM</b> &lt;#variable:CTEST_GIT_UPDATE_CUSTOM&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_GIT_UPDATE_CUSTOM</b></li>
</ul>
<dl> 
<dt><b><b>GITUpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>GITCommand</b> when updating the source.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_GIT_UPDATE_OPTIONS</b> &lt;#variable:CTEST_GIT_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>GIT_UPDATE_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>HGCommand</b></b></dt> 
<dd><b>hg</b> command-line tool to use if source tree is managed by Mercurial.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_HG_COMMAND</b> &lt;#variable:CTEST_HG_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: none</li>
</ul>
<dl> 
<dt><b><b>HGUpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>HGCommand</b> when updating the source.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_HG_UPDATE_OPTIONS</b> &lt;#variable:CTEST_HG_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: none</li>
</ul>
<dl> 
<dt><b><b>P4Client</b></b></dt> 
<dd>Value of the <b>-c</b> option to the <b>P4Command</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_P4_CLIENT</b> &lt;#variable:CTEST_P4_CLIENT&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_P4_CLIENT</b></li>
</ul>
<dl> 
<dt><b><b>P4Command</b></b></dt> 
<dd><b>p4</b> command-line tool to use if source tree is managed by Perforce.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_P4_COMMAND</b> &lt;#variable:CTEST_P4_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>P4COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>P4Options</b></b></dt> 
<dd>Command-line options to the <b>P4Command</b> for all invocations.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_P4_OPTIONS</b> &lt;#variable:CTEST_P4_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_P4_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>P4UpdateCustom</b></b></dt> 
<dd>Specify a custom command line (as a semicolon-separated list) to run in the source tree (Perforce tree) to update it instead of running the <b>P4Command</b>.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_P4_UPDATE_CUSTOM</b></li>
</ul>
<dl> 
<dt><b><b>P4UpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>P4Command</b> when updating the source.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_P4_UPDATE_OPTIONS</b> &lt;#variable:CTEST_P4_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_P4_UPDATE_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>SVNCommand</b></b></dt> 
<dd><b>svn</b> command-line tool to use if source tree is managed by Subversion.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SVN_COMMAND</b> &lt;#variable:CTEST_SVN_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>SVNCOMMAND</b></li>
</ul>
<dl> 
<dt><b><b>SVNOptions</b></b></dt> 
<dd>Command-line options to the <b>SVNCommand</b> for all invocations.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SVN_OPTIONS</b> &lt;#variable:CTEST_SVN_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_SVN_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>SVNUpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>SVNCommand</b> when updating the source.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SVN_UPDATE_OPTIONS</b> &lt;#variable:CTEST_SVN_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>SVN_UPDATE_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>UpdateCommand</b></b></dt> 
<dd>Specify the version-control command-line tool to use without detecting the VCS that manages the source tree.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_UPDATE_COMMAND</b> &lt;#variable:CTEST_UPDATE_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>&lt;VCS&gt;COMMAND</b> when <b>UPDATE_TYPE</b> is <b>&lt;vcs&gt;</b>, else <b>UPDATE_COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>UpdateOptions</b></b></dt> 
<dd>Command-line options to the <b>UpdateCommand</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_UPDATE_OPTIONS</b> &lt;#variable:CTEST_UPDATE_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>&lt;VCS&gt;_UPDATE_OPTIONS</b> when <b>UPDATE_TYPE</b> is <b>&lt;vcs&gt;</b>, else <b>UPDATE_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>UpdateType</b></b></dt> 
<dd>Specify the version-control system that manages the source tree if it cannot be detected automatically. The value may be <b>bzr</b>, <b>cvs</b>, <b>git</b>, <b>hg</b>, <b>p4</b>, or <b>svn</b>.</dd>
</dl> <ul> <li>CTest Script variable: none, detected from source tree</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>UPDATE_TYPE</b> if set, else <b>CTEST_UPDATE_TYPE</b></li>
</ul>
<dl> 
<dt><b><b>UpdateVersionOnly</b></b></dt> 
<dd>Specify that you want the version control update command to only discover the current version that is checked out, and not to update to a different version.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>CTest Script variable: <b>CTEST_UPDATE_VERSION_ONLY</b> &lt;#variable:CTEST_UPDATE_VERSION_ONLY&gt;</dd>
</dl>
<dl> 
<dt><b><b>UpdateVersionOverride</b></b></dt> 
<dd>Specify the current version of your source tree. <p>When this variable is set to a non-empty string, CTest will report the value you specified rather than using the update command to discover the current version that is checked out. Use of this variable supersedes <b>UpdateVersionOnly</b>. Like <b>UpdateVersionOnly</b>, using this variable tells CTest not to update the source tree to a different version.</p> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd>CTest Script variable: <b>CTEST_UPDATE_VERSION_OVERRIDE</b> &lt;#variable:CTEST_UPDATE_VERSION_OVERRIDE&gt;</dd>
</dl>
<p>Additional configuration settings include:</p> <dl> 
<dt><b><b>NightlyStartTime</b></b></dt> 
<dd>In the <b>Nightly</b> dashboard mode, specify the &quot;nightly start time&quot;. With centralized version control systems (<b>cvs</b> and <b>svn</b>), the <b>Update</b> step checks out the version of the software as of this time so that multiple clients choose a common version to test. This is not well-defined in distributed version-control systems so the setting is ignored.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_NIGHTLY_START_TIME</b> &lt;#variable:CTEST_NIGHTLY_START_TIME&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>NIGHTLY_START_TIME</b> if set, else <b>CTEST_NIGHTLY_START_TIME</b></li>
</ul>
<h3>CTest Configure Step</h3>
<p>In a CTest Script, the <b>ctest_configure()</b> &lt;#command:ctest_configure&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>ConfigureCommand</b></b></dt> 
<dd>Command-line to launch the software configuration process. It will be executed in the location specified by the <b>BuildDirectory</b> setting.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_CONFIGURE_COMMAND</b> &lt;#variable:CTEST_CONFIGURE_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CMAKE_COMMAND</b> &lt;#variable:CMAKE_COMMAND&gt; followed by <b>PROJECT_SOURCE_DIR</b> &lt;#variable:PROJECT_SOURCE_DIR&gt;</li>
</ul>
<dl> 
<dt><b><b>LabelsForSubprojects</b></b></dt> 
<dd>Specify a semicolon-separated list of labels that will be treated as subprojects. This mapping will be passed on to CDash when configure, test or build results are submitted.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_LABELS_FOR_SUBPROJECTS</b> &lt;#variable:CTEST_LABELS_FOR_SUBPROJECTS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_LABELS_FOR_SUBPROJECTS</b></li>
</ul>
<p>See Label and Subproject Summary.</p><h3>CTest Build Step</h3>
<p>In a CTest Script, the <b>ctest_build()</b> &lt;#command:ctest_build&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>DefaultCTestConfigurationType</b></b></dt> 
<dd>When the build system to be launched allows build-time selection of the configuration (e.g. <b>Debug</b>, <b>Release</b>), this specifies the default configuration to be built when no <b>-C</b> option is given to the <b>ctest</b> command. The value will be substituted into the value of <b>MakeCommand</b> to replace the literal string <b>${CTEST_CONFIGURATION_TYPE}</b> if it appears.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_CONFIGURATION_TYPE</b> &lt;#variable:CTEST_CONFIGURATION_TYPE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DEFAULT_CTEST_CONFIGURATION_TYPE</b>, initialized by the <b>CMAKE_CONFIG_TYPE</b> &lt;#envvar:CMAKE_CONFIG_TYPE&gt; environment variable</li>
</ul>
<dl> 
<dt><b><b>LabelsForSubprojects</b></b></dt> 
<dd>Specify a semicolon-separated list of labels that will be treated as subprojects. This mapping will be passed on to CDash when configure, test or build results are submitted.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_LABELS_FOR_SUBPROJECTS</b> &lt;#variable:CTEST_LABELS_FOR_SUBPROJECTS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_LABELS_FOR_SUBPROJECTS</b></li>
</ul>
<p>See Label and Subproject Summary.</p>
<dl> 
<dt><b><b>MakeCommand</b></b></dt> 
<dd>Command-line to launch the software build process. It will be executed in the location specified by the <b>BuildDirectory</b> setting.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_BUILD_COMMAND</b> &lt;#variable:CTEST_BUILD_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>MAKECOMMAND</b>, initialized by the <b>build_command()</b> &lt;#command:build_command&gt; command</li>
</ul>
<dl> 
<dt><b><b>UseLaunchers</b></b></dt> 
<dd>For build trees generated by CMake using one of the Makefile Generators &lt;#makefile-generators&gt; or the <b>Ninja</b> &lt;#generator:Ninja&gt; generator, specify whether the <b>CTEST_USE_LAUNCHERS</b> feature is enabled by the <b>CTestUseLaunchers</b> &lt;#module:CTestUseLaunchers&gt; module (also included by the <b>CTest</b> &lt;#module:CTest&gt; module). When enabled, the generated build system wraps each invocation of the compiler, linker, or custom command line with a &quot;launcher&quot; that communicates with CTest via environment variables and files to report granular build warning and error information. Otherwise, CTest must &quot;scrape&quot; the build output log for diagnostics.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_USE_LAUNCHERS</b> &lt;#variable:CTEST_USE_LAUNCHERS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_USE_LAUNCHERS</b></li>
</ul>
<h3>CTest Test Step</h3>
<p>In a CTest Script, the <b>ctest_test()</b> &lt;#command:ctest_test&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>ResourceSpecFile</b></b></dt> 
<dd>Specify a resource specification file.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_RESOURCE_SPEC_FILE</b> &lt;#variable:CTEST_RESOURCE_SPEC_FILE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_RESOURCE_SPEC_FILE</b></li>
</ul>
<p>See Resource Allocation for more information.</p>
<dl> 
<dt><b><b>LabelsForSubprojects</b></b></dt> 
<dd>Specify a semicolon-separated list of labels that will be treated as subprojects. This mapping will be passed on to CDash when configure, test or build results are submitted.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_LABELS_FOR_SUBPROJECTS</b> &lt;#variable:CTEST_LABELS_FOR_SUBPROJECTS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_LABELS_FOR_SUBPROJECTS</b></li>
</ul>
<p>See Label and Subproject Summary.</p>
<dl> 
<dt><b><b>TestLoad</b></b></dt> 
<dd>While running tests in parallel (e.g. with <b>-j</b>), try not to start tests when they may cause the CPU load to pass above a given threshold.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_TEST_LOAD</b> &lt;#variable:CTEST_TEST_LOAD&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_TEST_LOAD</b></li>
</ul>
<dl> 
<dt><b><b>TimeOut</b></b></dt> 
<dd>The default timeout for each test if not specified by the <b>TIMEOUT</b> &lt;#prop_test:TIMEOUT&gt; test property or the <b>--timeout</b> flag.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_TEST_TIMEOUT</b> &lt;#variable:CTEST_TEST_TIMEOUT&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DART_TESTING_TIMEOUT</b></li>
</ul>
<p>To report extra test values to CDash, see Additional Test Measurements &lt;#additional-test-measurements&gt;.</p> <h3>CTest Coverage Step</h3>
<p>In a CTest Script, the <b>ctest_coverage()</b> &lt;#command:ctest_coverage&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>CoverageCommand</b></b></dt> 
<dd>Command-line tool to perform software coverage analysis. It will be executed in the location specified by the <b>BuildDirectory</b> setting.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_COVERAGE_COMMAND</b> &lt;#variable:CTEST_COVERAGE_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>COVERAGE_COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>CoverageExtraFlags</b></b></dt> 
<dd>Specify command-line options to the <b>CoverageCommand</b> tool.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_COVERAGE_EXTRA_FLAGS</b> &lt;#variable:CTEST_COVERAGE_EXTRA_FLAGS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>COVERAGE_EXTRA_FLAGS</b></li>
</ul>
<p>These options are the first arguments passed to <b>CoverageCommand</b>.</p><h3>CTest MemCheck Step</h3>
<p>In a CTest Script, the <b>ctest_memcheck()</b> &lt;#command:ctest_memcheck&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>MemoryCheckCommand</b></b></dt> 
<dd>Command-line tool to perform dynamic analysis. Test command lines will be launched through this tool.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_MEMORYCHECK_COMMAND</b> &lt;#variable:CTEST_MEMORYCHECK_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>MEMORYCHECK_COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>MemoryCheckCommandOptions</b></b></dt> 
<dd>Specify command-line options to the <b>MemoryCheckCommand</b> tool. They will be placed prior to the test command line.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_MEMORYCHECK_COMMAND_OPTIONS</b> &lt;#variable:CTEST_MEMORYCHECK_COMMAND_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>MEMORYCHECK_COMMAND_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>MemoryCheckType</b></b></dt> 
<dd>Specify the type of memory checking to perform.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_MEMORYCHECK_TYPE</b> &lt;#variable:CTEST_MEMORYCHECK_TYPE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>MEMORYCHECK_TYPE</b></li>
</ul>
<dl> 
<dt><b><b>MemoryCheckSanitizerOptions</b></b></dt> 
<dd>Specify options to sanitizers when running with a sanitize-enabled build.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_MEMORYCHECK_SANITIZER_OPTIONS</b> &lt;#variable:CTEST_MEMORYCHECK_SANITIZER_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>MEMORYCHECK_SANITIZER_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>MemoryCheckSuppressionFile</b></b></dt> 
<dd>Specify a file containing suppression rules for the <b>MemoryCheckCommand</b> tool. It will be passed with options appropriate to the tool.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_MEMORYCHECK_SUPPRESSIONS_FILE</b> &lt;#variable:CTEST_MEMORYCHECK_SUPPRESSIONS_FILE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>MEMORYCHECK_SUPPRESSIONS_FILE</b></li>
</ul>
<p>Additional configuration settings include:</p> <dl> 
<dt><b><b>BoundsCheckerCommand</b></b></dt> 
<dd>Specify a <b>MemoryCheckCommand</b> that is known to be command-line compatible with Bounds Checker.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: none</li>
</ul>
<dl> 
<dt><b><b>PurifyCommand</b></b></dt> 
<dd>Specify a <b>MemoryCheckCommand</b> that is known to be command-line compatible with Purify.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>PURIFYCOMMAND</b></li>
</ul>
<dl> 
<dt><b><b>ValgrindCommand</b></b></dt> 
<dd>Specify a <b>MemoryCheckCommand</b> that is known to be command-line compatible with Valgrind.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>VALGRIND_COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>ValgrindCommandOptions</b></b></dt> 
<dd>Specify command-line options to the <b>ValgrindCommand</b> tool. They will be placed prior to the test command line.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>VALGRIND_COMMAND_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>DrMemoryCommand</b></b></dt> 
<dd>Specify a <b>MemoryCheckCommand</b> that is known to be a command-line compatible with DrMemory.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DRMEMORY_COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>DrMemoryCommandOptions</b></b></dt> 
<dd>Specify command-line options to the <b>DrMemoryCommand</b> tool. They will be placed prior to the test command line.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DRMEMORY_COMMAND_OPTIONS</b></li>
</ul>
<dl> 
<dt><b><b>CudaSanitizerCommand</b></b></dt> 
<dd>Specify a <b>MemoryCheckCommand</b> that is known to be a command-line compatible with cuda-memcheck or compute-sanitizer.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CUDA_SANITIZER_COMMAND</b></li>
</ul>
<dl> 
<dt><b><b>CudaSanitizerCommandOptions</b></b></dt> 
<dd>Specify command-line options to the <b>CudaSanitizerCommand</b> tool. They will be placed prior to the test command line.</dd>
</dl> <ul> <li>CTest Script variable: none</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CUDA_SANITIZER_COMMAND_OPTIONS</b></li>
</ul>
<h3>CTest Submit Step</h3>
<p>In a CTest Script, the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; command runs this step. Arguments to the command may specify some of the step settings.</p>
<p>Configuration settings include:</p> <dl> 
<dt><b><b>BuildName</b></b></dt> 
<dd>Describe the dashboard client platform with a short string. (Operating system, compiler, etc.)</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_BUILD_NAME</b> &lt;#variable:CTEST_BUILD_NAME&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>BUILDNAME</b></li>
</ul>
<dl> 
<dt><b><b>CDashVersion</b></b></dt> 
<dd>Legacy option. Not used.</dd>
</dl> <ul> <li>CTest Script variable: none, detected from server</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_CDASH_VERSION</b></li>
</ul>
<dl> 
<dt><b><b>CTestSubmitRetryCount</b></b></dt> 
<dd>Specify a number of attempts to retry submission on network failure.</dd>
</dl> <ul> <li>CTest Script variable: none, use the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; <b>RETRY_COUNT</b> option.</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_SUBMIT_RETRY_COUNT</b></li>
</ul>
<dl> 
<dt><b><b>CTestSubmitRetryDelay</b></b></dt> 
<dd>Specify a delay before retrying submission on network failure.</dd>
</dl> <ul> <li>CTest Script variable: none, use the <b>ctest_submit()</b> &lt;#command:ctest_submit&gt; <b>RETRY_DELAY</b> option.</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_SUBMIT_RETRY_DELAY</b></li>
</ul>
<dl> 
<dt><b><b>CurlOptions</b></b></dt> 
<dd>Deprecated since version 3.30: Use <b>TLSVerify</b> instead.  <p>Specify a semicolon-separated list of options to control the Curl library that CTest uses internally to connect to the server.</p> </dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_CURL_OPTIONS</b> &lt;#variable:CTEST_CURL_OPTIONS&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_CURL_OPTIONS</b></li>
</ul>
<p>Possible options are:</p> <dl> 
<dt><b><b>CURLOPT_SSL_VERIFYPEER_OFF</b></b></dt> 
<dd>Disable the <b>CURLOPT_SSL_VERIFYPEER</b> curl option.</dd> 
<dt><b><b>CURLOPT_SSL_VERIFYHOST_OFF</b></b></dt> 
<dd>Disable the <b>CURLOPT_SSL_VERIFYHOST</b> curl option.</dd>
</dl>
<dl> 
<dt><b><b>DropLocation</b></b></dt> 
<dd>Legacy option. When <b>SubmitURL</b> is not set, it is constructed from <b>DropMethod</b>, <b>DropSiteUser</b>, <b>DropSitePassword</b>, <b>DropSite</b>, and <b>DropLocation</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_DROP_LOCATION</b> &lt;#variable:CTEST_DROP_LOCATION&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DROP_LOCATION</b> if set, else <b>CTEST_DROP_LOCATION</b></li>
</ul>
<dl> 
<dt><b><b>DropMethod</b></b></dt> 
<dd>Legacy option. When <b>SubmitURL</b> is not set, it is constructed from <b>DropMethod</b>, <b>DropSiteUser</b>, <b>DropSitePassword</b>, <b>DropSite</b>, and <b>DropLocation</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_DROP_METHOD</b> &lt;#variable:CTEST_DROP_METHOD&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DROP_METHOD</b> if set, else <b>CTEST_DROP_METHOD</b></li>
</ul>
<dl> 
<dt><b><b>DropSite</b></b></dt> 
<dd>Legacy option. When <b>SubmitURL</b> is not set, it is constructed from <b>DropMethod</b>, <b>DropSiteUser</b>, <b>DropSitePassword</b>, <b>DropSite</b>, and <b>DropLocation</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_DROP_SITE</b> &lt;#variable:CTEST_DROP_SITE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DROP_SITE</b> if set, else <b>CTEST_DROP_SITE</b></li>
</ul>
<dl> 
<dt><b><b>DropSitePassword</b></b></dt> 
<dd>Legacy option. When <b>SubmitURL</b> is not set, it is constructed from <b>DropMethod</b>, <b>DropSiteUser</b>, <b>DropSitePassword</b>, <b>DropSite</b>, and <b>DropLocation</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_DROP_SITE_PASSWORD</b> &lt;#variable:CTEST_DROP_SITE_PASSWORD&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DROP_SITE_PASSWORD</b> if set, else <b>CTEST_DROP_SITE_PASSWORD</b></li>
</ul>
<dl> 
<dt><b><b>DropSiteUser</b></b></dt> 
<dd>Legacy option. When <b>SubmitURL</b> is not set, it is constructed from <b>DropMethod</b>, <b>DropSiteUser</b>, <b>DropSitePassword</b>, <b>DropSite</b>, and <b>DropLocation</b>.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_DROP_SITE_USER</b> &lt;#variable:CTEST_DROP_SITE_USER&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>DROP_SITE_USER</b> if set, else <b>CTEST_DROP_SITE_USER</b></li>
</ul>
<dl> 
<dt><b><b>IsCDash</b></b></dt> 
<dd>Legacy option. Not used.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_DROP_SITE_CDASH</b> &lt;#variable:CTEST_DROP_SITE_CDASH&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_DROP_SITE_CDASH</b></li>
</ul>
<dl> 
<dt><b><b>ScpCommand</b></b></dt> 
<dd>Legacy option. Not used.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SCP_COMMAND</b> &lt;#variable:CTEST_SCP_COMMAND&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>SCPCOMMAND</b></li>
</ul>
<dl> 
<dt><b><b>Site</b></b></dt> 
<dd>Describe the dashboard client host site with a short string. (Hostname, domain, etc.)</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SITE</b> &lt;#variable:CTEST_SITE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>SITE</b>, initialized by the <b>site_name()</b> &lt;#command:site_name&gt; command</li>
</ul>
<dl> 
<dt><b><b>SubmitURL</b></b></dt> 
<dd>The <b>http</b> or <b>https</b> URL of the dashboard server to send the submission to.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SUBMIT_URL</b> &lt;#variable:CTEST_SUBMIT_URL&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>SUBMIT_URL</b> if set, else <b>CTEST_SUBMIT_URL</b></li>
</ul>
<dl> 
<dt><b><b>SubmitInactivityTimeout</b></b></dt> 
<dd>The time to wait for the submission after which it is canceled if not completed. Specify a zero value to disable timeout.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_SUBMIT_INACTIVITY_TIMEOUT</b> &lt;#variable:CTEST_SUBMIT_INACTIVITY_TIMEOUT&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_SUBMIT_INACTIVITY_TIMEOUT</b></li>
</ul>
<dl> 
<dt><b><b>TLSVersion</b></b></dt> 
<dd>Added in version 3.30.  <p>Specify a minimum TLS version allowed when submitting to a dashboard via <b>https://</b> URLs.</p> </dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_TLS_VERSION</b> &lt;#variable:CTEST_TLS_VERSION&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_TLS_VERSION</b></li>
</ul>
<p>Changed in version 3.31: The default is TLS 1.2. Previously, no minimum version was enforced by default.</p>

<dl> 
<dt><b><b>TLSVerify</b></b></dt> 
<dd>Added in version 3.30.  <p>Specify a boolean value indicating whether to verify the server certificate when submitting to a dashboard via <b>https://</b> URLs.</p> </dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_TLS_VERIFY</b> &lt;#variable:CTEST_TLS_VERIFY&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>CTEST_TLS_VERIFY</b></li>
</ul>
<p>Changed in version 3.31: The default is on. Previously, the default was off. Users may set the <b>CMAKE_TLS_VERIFY</b> &lt;#envvar:CMAKE_TLS_VERIFY&gt; environment variable to <b>0</b> to restore the old default.</p>

<dl> 
<dt><b><b>TriggerSite</b></b></dt> 
<dd>Legacy option. Not used.</dd>
</dl> <ul> <li>CTest Script variable: <b>CTEST_TRIGGER_SITE</b> &lt;#variable:CTEST_TRIGGER_SITE&gt;</li> <li><b>CTest</b> &lt;#module:CTest&gt; module variable: <b>TRIGGER_SITE</b> if set, else <b>CTEST_TRIGGER_SITE</b></li>
</ul>
<h2>SHOW AS JSON OBJECT MODEL</h2>
<p>Added in version 3.14.</p>

<p>When the <b>--show-only=json-v1</b> command line option is given, the test information is output in JSON format. Version 1.0 of the JSON object model is defined as follows:</p> <dl> 
<dt><b><b>kind</b></b></dt> 
<dd>The string &quot;ctestInfo&quot;.</dd> 
<dt><b><b>version</b></b></dt> 
<dd>A JSON object specifying the version components. Its members are:</dd>
</dl> <dl> 
<dt><b><b>major</b></b></dt> 
<dd>A positive integer specifying the major version component of the JSON object model.</dd> 
<dt><b><b>minor</b></b></dt> 
<dd>A non-negative integer specifying the minor version component of the JSON object model.</dd>
</dl>
<dl> 
<dt><b><b>backtraceGraph</b></b></dt> 
<dd>JSON object representing backtrace information with the following members:</dd>
</dl> <dl> 
<dt><b><b>commands</b></b></dt> 
<dd>List of command names.</dd> 
<dt><b><b>files</b></b></dt> 
<dd>List of file names.</dd> 
<dt><b><b>nodes</b></b></dt> 
<dd>List of node JSON objects with members:</dd>
</dl> <dl> 
<dt><b><b>command</b></b></dt> 
<dd>An optional member present when the node represents a command invocation within the file. The value is an unsigned integer 0-based index into the <b>commands</b> member of the <b>backtraceGraph</b>.</dd> 
<dt><b><b>file</b></b></dt> 
<dd>An unsigned integer 0-based index into the <b>files</b> member of the <b>backtraceGraph</b>.</dd> 
<dt><b><b>line</b></b></dt> 
<dd>An optional member present when the node represents a line within the file. The value is an unsigned integer 1-based line number in the file where the backtrace was added.</dd> 
<dt><b><b>parent</b></b></dt> 
<dd>An optional member present when the node is not the bottom of the call stack. The value is an unsigned integer 0-based index into the <b>nodes</b> member of the <b>backtraceGraph</b> representing the parent in the graph.</dd>
</dl>
<dl> 
<dt><b><b>tests</b></b></dt> 
<dd>A JSON array listing information about each test. Each entry is a JSON object with members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>Test name. This cannot be empty.</dd> 
<dt><b><b>config</b></b></dt> 
<dd>Optional field specifying the configuration for which the test will run. This will always match the <b>-C</b> option specified on the <b>ctest</b> command line. If no such option was given, this field will not be present.</dd> 
<dt><b><b>command</b></b></dt> 
<dd>Optional array where the first element is the test command and the remaining elements are the command arguments. Normally, this field should be present and non-empty, but in certain corner cases involving generator expressions, it is possible for a test to have no command and therefore this field can be missing.</dd> 
<dt><b><b>backtrace</b></b></dt> 
<dd>Index into the <b>nodes</b> member of the <b>backtraceGraph</b>.</dd> 
<dt><b><b>properties</b></b></dt> 
<dd>Optional array of test properties. Each array item will be a JSON object with the following members:</dd>
</dl> <dl> 
<dt><b><b>name</b></b></dt> 
<dd>The name of the test property. This cannot be empty.</dd> 
<dt><b><b>value</b></b></dt> 
<dd>The property value, which can be a string, a number, a boolean, or an array of strings.</dd>
</dl>
<p>Added in version 4.1: The JSON output format is described in machine-readable form by <b>this JSON schema</b>.</p>
 <h2>RESOURCE ALLOCATION</h2>
<p>CTest provides a mechanism for tests to specify the resources that they need in a fine-grained way, and for users to specify the resources available on the running machine. This allows CTest to internally keep track of which resources are in use and which are free, scheduling tests in a way that prevents them from trying to claim resources that are not available.</p>
<p>When the resource allocation feature is used, CTest will not oversubscribe resources. For example, if a resource has 8 slots, CTest will not run tests that collectively use more than 8 slots at a time. This has the effect of limiting how many tests can run at any given time, even if a high <b>-j</b> argument is used, if those tests all use some slots from the same resource. In addition, it means that a single test that uses more of a resource than is available on a machine will not run at all (and will be reported as <b>Not Run</b>).</p>
<p>A common use case for this feature is for tests that require the use of a GPU. Multiple tests can simultaneously allocate memory from a GPU, but if too many tests try to do this at once, some of them will fail to allocate, resulting in a failed test, even though the test would have succeeded if it had the memory it needed. By using the resource allocation feature, each test can specify how much memory it requires from a GPU, allowing CTest to schedule tests in a way that running several of these tests at once does not exhaust the GPU's memory pool.</p>
<p>Please note that CTest has no concept of what a GPU is or how much memory it has. It does not have any way of communicating with a GPU to retrieve this information or perform any memory management, although the project can define a test that provides details about the test machine (see Dynamically-Generated Resource Specification File).</p>
<p>CTest keeps track of a list of abstract resource types, each of which has a certain number of slots available for tests to use. Each test specifies the number of slots that it requires from a certain resource, and CTest then schedules them in a way that prevents the total number of slots in use from exceeding the listed capacity. When a test is executed, and slots from a resource are allocated to that test, tests may assume that they have exclusive use of those slots for the duration of the test's process.</p>
<p>The CTest resource allocation feature consists of at least two inputs:</p> <ul> <li>The resource specification file, described below, which describes the resources available on the system.</li> <li>The <b>RESOURCE_GROUPS</b> &lt;#prop_test:RESOURCE_GROUPS&gt; property of tests, which describes the resources required by the test.</li>
</ul><p>When CTest runs a test, the resources allocated to that test are passed in the form of a set of environment variables as described below. Using this information to decide which resource to connect to is left to the test writer.</p>
<p>The <b>RESOURCE_GROUPS</b> property tells CTest what resources a test expects to use grouped in a way meaningful to the test. The test itself must read the environment variables to determine which resources have been allocated to each group. For example, each group may correspond to a process the test will spawn when executed.</p>
<p>Note that even if a test specifies a <b>RESOURCE_GROUPS</b> property, it is still possible for that to test to run without any resource allocation (and without the corresponding environment variables) if the user does not pass a resource specification file. Passing this file, either through the <b>--resource-spec-file</b> command-line argument or the <b>RESOURCE_SPEC_FILE</b> argument to <b>ctest_test()</b> &lt;#command:ctest_test&gt;, is what activates the resource allocation feature. Tests should check the <b>CTEST_RESOURCE_GROUP_COUNT</b> environment variable to find out whether or not resource allocation is activated. This variable will always (and only) be defined if resource allocation is activated. If resource allocation is not activated, then the <b>CTEST_RESOURCE_GROUP_COUNT</b> variable will not exist, even if it exists for the parent <b>ctest</b> process. If a test absolutely must have resource allocation, then it can return a failing exit code or use the <b>SKIP_RETURN_CODE</b> &lt;#prop_test:SKIP_RETURN_CODE&gt; or <b>SKIP_REGULAR_EXPRESSION</b> &lt;#prop_test:SKIP_REGULAR_EXPRESSION&gt; properties to indicate a skipped test.</p> <h3>Resource Specification File</h3>
<p>The resource specification file is a JSON file which is passed to CTest in one of a number of ways. It can be specified on the command line with the <b>ctest --resource-spec-file</b> option, it can be given using the <b>RESOURCE_SPEC_FILE</b> argument of <b>ctest_test()</b> &lt;#command:ctest_test&gt;, or it can be generated dynamically as part of test execution (see Dynamically-Generated Resource Specification File).</p>
<p>If a dashboard script is used and <b>RESOURCE_SPEC_FILE</b> is not specified, the value of <b>CTEST_RESOURCE_SPEC_FILE</b> &lt;#variable:CTEST_RESOURCE_SPEC_FILE&gt; in the dashboard script is used instead. If <b>--resource-spec-file</b>, <b>RESOURCE_SPEC_FILE</b>, and <b>CTEST_RESOURCE_SPEC_FILE</b> &lt;#variable:CTEST_RESOURCE_SPEC_FILE&gt; in the dashboard script are not specified, the value of <b>CTEST_RESOURCE_SPEC_FILE</b> &lt;#variable:CTEST_RESOURCE_SPEC_FILE&gt; in the CMake build is used instead. If none of these are specified, no resource spec file is used.</p>
<p>The resource specification file must be a JSON object. All examples in this document assume the following resource specification file:</p> 
<pre>{
  &quot;version&quot;: {
    &quot;major&quot;: 1,
    &quot;minor&quot;: 0
  },
  &quot;local&quot;: [
    {
      &quot;gpus&quot;: [
        {
          &quot;id&quot;: &quot;0&quot;,
          &quot;slots&quot;: 2
        },
        {
          &quot;id&quot;: &quot;1&quot;,
          &quot;slots&quot;: 4
        },
        {
          &quot;id&quot;: &quot;2&quot;,
          &quot;slots&quot;: 2
        },
        {
          &quot;id&quot;: &quot;3&quot;
        }
      ],
      &quot;crypto_chips&quot;: [
        {
          &quot;id&quot;: &quot;card0&quot;,
          &quot;slots&quot;: 4
        }
      ]
    }
  ]
}
</pre>
<p>The members are:</p> <dl> 
<dt><b><b>version</b></b></dt> 
<dd>An object containing a <b>major</b> integer field and a <b>minor</b> integer field. Currently, the only supported version is major <b>1</b>, minor <b>0</b>. Any other value is an error.</dd> 
<dt><b><b>local</b></b></dt> 
<dd>A JSON array of resource sets present on the system. Currently, this array is restricted to being of size 1. <p>Each array element is a JSON object with members whose names are equal to the desired resource types, such as <b>gpus</b>. These names must start with a lowercase letter or an underscore, and subsequent characters can be a lowercase letter, a digit, or an underscore. Uppercase letters are not allowed, because certain platforms have case-insensitive environment variables. See the Environment Variables section below for more information. It is recommended that the resource type name be the plural of a noun, such as <b>gpus</b> or <b>crypto_chips</b> (and not <b>gpu</b> or <b>crypto_chip</b>.)</p> <p>Please note that the names <b>gpus</b> and <b>crypto_chips</b> are just examples, and CTest does not interpret them in any way. You are free to make up any resource type you want to meet your own requirements.</p> <p>The value for each resource type is a JSON array consisting of JSON objects, each of which describe a specific instance of the specified resource. These objects have the following members:</p> </dd>
</dl> <dl> 
<dt><b><b>id</b></b></dt> 
<dd>A string consisting of an identifier for the resource. Each character in the identifier can be a lowercase letter, a digit, or an underscore. Uppercase letters are not allowed. <p>Identifiers must be unique within a resource type. However, they do not have to be unique across resource types. For example, it is valid to have a <b>gpus</b> resource named <b>0</b> and a <b>crypto_chips</b> resource named <b>0</b>, but not two <b>gpus</b> resources both named <b>0</b>.</p> <p>Please note that the IDs <b>0</b>, <b>1</b>, <b>2</b>, <b>3</b>, and <b>card0</b> are just examples, and CTest does not interpret them in any way. You are free to make up any IDs you want to meet your own requirements.</p> </dd> 
<dt><b><b>slots</b></b></dt> 
<dd>An optional unsigned number specifying the number of slots available on the resource. For example, this could be megabytes of RAM on a GPU, or cryptography units available on a cryptography chip. If <b>slots</b> is not specified, a default value of <b>1</b> is assumed.</dd>
</dl>
<p>In the example file above, there are four GPUs with ID's 0 through 3. GPU 0 has 2 slots, GPU 1 has 4, GPU 2 has 2, and GPU 3 has a default of 1 slot. There is also one cryptography chip with 4 slots.</p> <h3><b>RESOURCE_GROUPS</b> Property</h3>
<p>See <b>RESOURCE_GROUPS</b> &lt;#prop_test:RESOURCE_GROUPS&gt; for a description of this property.</p> <h3>Environment Variables</h3>
<p>Once CTest has decided which resources to allocate to a test, it passes this information to the test executable as a series of environment variables. For each example below, we will assume that the test in question has a <b>RESOURCE_GROUPS</b> &lt;#prop_test:RESOURCE_GROUPS&gt; property of <b>2,gpus:2;gpus:4,gpus:1,crypto_chips:2</b>.</p>
<p>The following variables are passed to the test process:</p> <dl> 
<dt><b>CTEST_RESOURCE_GROUP_COUNT</b></dt> 
<dd>The total number of groups specified by the <b>RESOURCE_GROUPS</b> &lt;#prop_test:RESOURCE_GROUPS&gt; property. For example:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>CTEST_RESOURCE_GROUP_COUNT=3</b></dd>
</dl>
<p>This variable will only be defined if <b><a href="/docs/linux/man/1-ctest/">ctest</a>(1)</b> has been given a <b>--resource-spec-file</b>, or if <b>ctest_test()</b> &lt;#command:ctest_test&gt; has been given a <b>RESOURCE_SPEC_FILE</b>. If no resource specification file has been given, this variable will not be defined.</p><dl> 
<dt><b>CTEST_RESOURCE_GROUP_&lt;num&gt;</b></dt> 
<dd>The list of resource types allocated to each group, with each item separated by a comma. <b>&lt;num&gt;</b> is a number from zero to <b>CTEST_RESOURCE_GROUP_COUNT</b> minus one. <b>CTEST_RESOURCE_GROUP_&lt;num&gt;</b> is defined for each <b>&lt;num&gt;</b> in this range. For example:</dd>
</dl> <ul> <li><b>CTEST_RESOURCE_GROUP_0=gpus</b></li> <li><b>CTEST_RESOURCE_GROUP_1=gpus</b></li> <li><b>CTEST_RESOURCE_GROUP_2=crypto_chips,gpus</b></li>
</ul>
<dl> 
<dt><b>CTEST_RESOURCE_GROUP_&lt;num&gt;_&lt;resource-type&gt;</b></dt> 
<dd>The list of resource IDs and number of slots from each ID allocated to each group for a given resource type. This variable consists of a series of pairs, each pair separated by a semicolon, and with the two items in the pair separated by a comma. The first item in each pair is <b>id:</b> followed by the ID of a resource of type <b>&lt;resource-type&gt;</b>, and the second item is <b>slots:</b> followed by the number of slots from that resource allocated to the given group. For example:</dd>
</dl> <ul> <li><b>CTEST_RESOURCE_GROUP_0_GPUS=id:0,slots:2</b></li> <li><b>CTEST_RESOURCE_GROUP_1_GPUS=id:2,slots:2</b></li> <li><b>CTEST_RESOURCE_GROUP_2_GPUS=id:1,slots:4;id:3,slots:1</b></li> <li><b>CTEST_RESOURCE_GROUP_2_CRYPTO_CHIPS=id:card0,slots:2</b></li>
</ul>
<p>In this example, group 0 gets 2 slots from GPU <b>0</b>, group 1 gets 2 slots from GPU <b>2</b>, and group 2 gets 4 slots from GPU <b>1</b>, 1 slot from GPU <b>3</b>, and 2 slots from cryptography chip <b>card0</b>.</p>
<p><b>&lt;num&gt;</b> is a number from zero to <b>CTEST_RESOURCE_GROUP_COUNT</b> minus one. <b>&lt;resource-type&gt;</b> is the name of a resource type, converted to uppercase. <b>CTEST_RESOURCE_GROUP_&lt;num&gt;_&lt;resource-type&gt;</b> is defined for the product of each <b>&lt;num&gt;</b> in the range listed above and each resource type listed in <b>CTEST_RESOURCE_GROUP_&lt;num&gt;</b>.</p>
<p>Because some platforms have case-insensitive names for environment variables, the names of resource types may not clash in a case-insensitive environment. Because of this, for the sake of simplicity, all resource types must be listed in all lowercase in the resource specification file and in the <b>RESOURCE_GROUPS</b> &lt;#prop_test:RESOURCE_GROUPS&gt; property, and they are converted to all uppercase in the <b>CTEST_RESOURCE_GROUP_&lt;num&gt;_&lt;resource-type&gt;</b> environment variable.</p><h3>Dynamically-Generated Resource Specification File</h3>
<p>Added in version 3.28.</p>

<p>A project may optionally specify a single test which will be used to dynamically generate the resource specification file that CTest will use for scheduling tests that use resources. The test that generates the file must have the <b>GENERATED_RESOURCE_SPEC_FILE</b> &lt;#prop_test:GENERATED_RESOURCE_SPEC_FILE&gt; property set, and must have exactly one fixture in its <b>FIXTURES_SETUP</b> &lt;#prop_test:FIXTURES_SETUP&gt; property. This fixture is considered by CTest to have special meaning: it's the fixture that generates the resource spec file. The fixture may have any name. If such a fixture exists, all tests that have <b>RESOURCE_GROUPS</b> &lt;#prop_test:RESOURCE_GROUPS&gt; set must have the fixture in their <b>FIXTURES_REQUIRED</b> &lt;#prop_test:FIXTURES_REQUIRED&gt;, and a resource spec file may not be specified with the <b>--resource-spec-file</b> argument or the <b>CTEST_RESOURCE_SPEC_FILE</b> &lt;#variable:CTEST_RESOURCE_SPEC_FILE&gt; variable.</p> <h2>JOB SERVER INTEGRATION</h2>
<p>Added in version 3.29.</p>

<p>On POSIX systems, when running under the context of a Job Server &lt;https://www.gnu.org/software/make/manual/html_node/Job-Slots.html&gt;, CTest shares its job slots. This is independent of the <b>PROCESSORS</b> &lt;#prop_test:PROCESSORS&gt; test property, which still counts against CTest's <b>-j</b> parallel level. CTest acquires exactly one token from the job server before running each test, and returns it when the test finishes.</p>
<p>For example, consider the <b>Makefile</b>:</p> 
<pre>test:
	+ctest -j 8
</pre>
<p>When invoked via <b>make -j 2 test</b>, <b>ctest</b> connects to the job server, acquires a token for each test, and runs at most 2 tests concurrently.</p>
<p>On Windows systems, job server integration is not yet implemented.</p> <h2>SEE ALSO</h2>
<p>The following resources are available to get help using CMake:</p> <dl> 
<dt><b>Home Page</b></dt> 
<dd>&lt;https://cmake.org&gt; <p>The primary starting point for learning about CMake.</p> </dd> 
<dt><b>Online Documentation and Community Resources</b></dt> 
<dd>&lt;https://cmake.org/documentation&gt; <p>Links to available documentation and community resources may be found on this web page.</p> </dd> 
<dt><b>Discourse Forum</b></dt> 
<dd>&lt;https://discourse.cmake.org&gt; <p>The Discourse Forum hosts discussion and questions about CMake.</p> </dd>
</dl><h2>Copyright</h2>
<p>2000-2026 Kitware, Inc. and Contributors</p>
