---
title: "jest(1)"
name: "jest"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jest/"
description: "jest.js – Delightful JavaScript Testing"
---

<p>jest.js – Delightful JavaScript Testing</p> <h2>SYNOPSIS</h2>
<pre><code>jest.js [--config=&lt;pathToConfigFile&gt;] [TestPathPattern]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help [boolean]</dd> 
<dt><b>--version</b></dt> 
<dd>Show version number [boolean]</dd> 
<dt><b>--all</b></dt> 
<dd>The opposite of `onlyChanged`. If `onlyChanged` is set by default, running jest with `--all` will force Jest to run all tests instead of running only tests related to changed files. [boolean]</dd> 
<dt><b>--automock</b></dt> 
<dd>Automock all files by default. [boolean]</dd> 
<dt><b>-b</b>, <b>--bail</b></dt> 
<dd>Exit the test suite immediately after `n` number of failing tests. [boolean]</dd> 
<dt><b>--cache</b></dt> 
<dd>Whether to use the transform cache. Disable the cache using <b>--no-cache</b>. [boolean]</dd> 
<dt><b>--cacheDirectory</b></dt> 
<dd>The directory where Jest should store its cached dependency information. [string]</dd> 
<dt><b>--changedFilesWithAncestor</b></dt> 
<dd>Runs tests related to the current changes and the changes made in the last commit. Behaves similarly to `--onlyChanged`.</dd>
<dd>[boolean]</dd></dl>
<dl> 
<dt><b>--changedSince</b></dt> 
<dd>Runs tests related to the changes since the provided branch. If the current branch has diverged from the given branch, then only changes made locally will be tested. Behaves similarly to `--onlyChanged`. [string]</dd> 
<dt><b>--ci</b></dt> 
<dd>Whether to run Jest in continuous integration (CI) mode. This option is on by default in most popular CI environments. It will prevent snapshots from being written unless explicitly requested. [boolean]</dd> 
<dt><b>--clearCache</b></dt> 
<dd>Clears the configured Jest cache directory and then exits. Default directory can be found by calling jest <b>--showConfig</b> [boolean]</dd> 
<dt><b>--clearMocks</b></dt> 
<dd>Automatically clear mock calls, instances, contexts and results before every test. Equivalent to calling jest.clearAllMocks() before each test. [boolean]</dd> 
<dt><b>--collectCoverage</b></dt> 
<dd>Alias for <b>--coverage</b>. [boolean]</dd> 
<dt><b>--collectCoverageFrom</b></dt> 
<dd>A glob pattern relative to &lt;rootDir&gt; matching the files that coverage info needs to be collected from. [string]</dd> 
<dt><b>--color</b></dt> 
<dd>Forces test results output color highlighting (even if stdout is not a TTY). Set to false if you would like to have no colors. [boolean]</dd> 
<dt><b>--colors</b></dt> 
<dd>Alias for `--color`. [boolean]</dd> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>The path to a jest config file specifying how to find and execute tests. If no rootDir is set in the config, the directory containing the config file is assumed to be the rootDir for the project. This can also be a JSON encoded value which Jest will use as configuration. [string]</dd> 
<dt><b>--coverage</b></dt> 
<dd>Indicates that test coverage information should be collected and reported in the output. [boolean]</dd> 
<dt><b>--coverageDirectory</b></dt> 
<dd>The directory where Jest should output its coverage files. [string]</dd> 
<dt><b>--coveragePathIgnorePatterns</b></dt> 
<dd>An array of regexp pattern strings that are matched against all file paths before executing the test. If the file path matches any of the patterns, coverage information will be skipped. [array]</dd> 
<dt><b>--coverageProvider</b></dt> 
<dd>Select between Babel and V8 to collect coverage [choices: &quot;babel&quot;, &quot;v8&quot;]</dd> 
<dt><b>--coverageReporters</b></dt> 
<dd>A list of reporter names that Jest uses when writing coverage reports. Any istanbul reporter can be used. [array]</dd> 
<dt><b>--coverageThreshold</b></dt> 
<dd>A JSON string with which will be used to configure minimum threshold enforcement for coverage results [string]</dd> 
<dt><b>--debug</b></dt> 
<dd>Print debugging info about your jest config. [boolean]</dd> 
<dt><b>--detectLeaks</b></dt> 
<dd>**EXPERIMENTAL**: Detect memory leaks in tests. After executing a test, it will try to garbage collect the global object used, and fail if it was leaked [boolean]</dd> 
<dt><b>--detectOpenHandles</b></dt> 
<dd>Print out remaining open handles preventing Jest from exiting at the end of a test run. Implies `runInBand`. [boolean]</dd> 
<dt><b>--env</b></dt> 
<dd>The test environment used for all tests. This can point to any file or node module. Examples: `jsdom`, `node` or `path/to/my-environment.js` [string]</dd> 
<dt><b>--errorOnDeprecated</b></dt> 
<dd>Make calling deprecated APIs throw helpful error messages. [boolean]</dd> 
<dt><b>-e</b>, <b>--expand</b></dt> 
<dd>Use this flag to show full diffs instead of a patch. [boolean]</dd> 
<dt><b>--filter</b></dt> 
<dd>Path to a module exporting a filtering function. This method receives a list of tests which can be manipulated to exclude tests from running. Especially useful when used in conjunction with a testing infrastructure to filter known broken tests.</dd>
<dd>[string]</dd></dl>
<dl> 
<dt><b>--findRelatedTests</b></dt> 
<dd>Find related tests for a list of source files that were passed in as arguments. Useful for pre-commit hook integration to run the minimal amount of tests necessary.</dd>
<dd>[boolean]</dd></dl>
<dl> 
<dt><b>--forceExit</b></dt> 
<dd>Force Jest to exit after all tests have completed running. This is useful when resources set up by test code cannot be adequately cleaned up. [boolean]</dd> 
<dt><b>--globalSetup</b></dt> 
<dd>The path to a module that runs before All Tests. [string]</dd> 
<dt><b>--globalTeardown</b></dt> 
<dd>The path to a module that runs after All Tests. [string]</dd> 
<dt><b>--globals</b></dt> 
<dd>A JSON string with map of global variables that need to be available in all test environments. [string]</dd> 
<dt><b>--haste</b></dt> 
<dd>A JSON string with map of variables for the haste module system [string]</dd> 
<dt><b>--ignoreProjects</b></dt> 
<dd>Ignore the tests of the specified projects. Jest uses the attribute `displayName` in the configuration to identify each project.</dd>
<dd>[array]</dd></dl>
<dl> 
<dt><b>--init</b></dt> 
<dd>Generate a basic configuration file[boolean]</dd> 
<dt><b>--injectGlobals</b></dt> 
<dd>Should Jest inject global variables or not [boolean]</dd> 
<dt><b>--json</b></dt> 
<dd>Prints the test results in JSON. This mode will send all other test output and user messages to stderr. [boolean]</dd> 
<dt><b>--lastCommit</b></dt> 
<dd>Run all tests affected by file changes in the last commit made. Behaves similarly to `--onlyChanged`. [boolean]</dd> 
<dt><b>--listTests</b></dt> 
<dd>Lists all tests Jest will run given the arguments and exits. Most useful in a CI system together with `--findRelatedTests` to determine the tests Jest will run based on specific files [boolean]</dd> 
<dt><b>--logHeapUsage</b></dt> 
<dd>Logs the heap usage after every test. Useful to debug memory leaks. Use together with `--runInBand` and `--expose-gc` in node.</dd>
<dd>[boolean]</dd></dl>
<dl> 
<dt><b>--maxConcurrency</b></dt> 
<dd>Specifies the maximum number of tests that are allowed to run concurrently. This only affects tests using `test.concurrent`.</dd>
<dd>[number]</dd></dl>
<dl> 
<dt><b>-w</b>, <b>--maxWorkers</b></dt> 
<dd>Specifies the maximum number of workers the worker-pool will spawn for running tests. This defaults to the number of the cores available on your machine. (its usually best not to override this default) [string]</dd> 
<dt><b>--moduleDirectories</b></dt> 
<dd>An array of directory names to be searched recursively up from the requiring module's location. [array]</dd> 
<dt><b>--moduleFileExtensions</b></dt> 
<dd>An array of file extensions your modules use. If you require modules without specifying a file extension, these are the extensions Jest will look for. [array]</dd> 
<dt><b>--moduleNameMapper</b></dt> 
<dd>A JSON string with a map from regular expressions to module names or to arrays of module names that allow to stub out resources, like images or styles with a single module [string]</dd> 
<dt><b>--modulePathIgnorePatterns</b></dt> 
<dd>An array of regexp pattern strings that are matched against all module paths before those paths are to be considered &quot;visible&quot; to the module loader. [array]</dd> 
<dt><b>--modulePaths</b></dt> 
<dd>An alternative API to setting the NODE_PATH env variable, modulePaths is an array of absolute paths to additional locations to search when resolving modules. [array]</dd> 
<dt><b>--noStackTrace</b></dt> 
<dd>Disables stack trace in test results output [boolean]</dd> 
<dt><b>--notify</b></dt> 
<dd>Activates notifications for test results. [boolean]</dd> 
<dt><b>--notifyMode</b></dt> 
<dd>Specifies when notifications will appear for test results. [string]</dd> 
<dt><b>-o</b>, <b>--onlyChanged</b></dt> 
<dd>Attempts to identify which tests to run based on which files have changed in the current repository. Only works if you're running tests in a git or hg repository at the moment. [boolean]</dd> 
<dt><b>-f</b>, <b>--onlyFailures</b></dt> 
<dd>Run tests that failed in the previous execution. [boolean]</dd> 
<dt><b>--openHandlesTimeout</b></dt> 
<dd>Print a warning about probable open handles if Jest does not exit cleanly after this number of milliseconds. `0` to disable.</dd>
<dd>[number]</dd></dl>
<dl> 
<dt><b>--outputFile</b></dt> 
<dd>Write test results to a file when the <b>--json</b> option is also specified. [string]</dd> 
<dt><b>--passWithNoTests</b></dt> 
<dd>Will not fail if no tests are found (for example while using `--testPathPattern`.)</dd>
<dd>[boolean]</dd></dl>
<dl> 
<dt><b>--preset</b></dt> 
<dd>A preset that is used as a base for Jest's configuration. [string]</dd> 
<dt><b>--prettierPath</b></dt> 
<dd>The path to the &quot;prettier&quot; module used for inline snapshots. [string]</dd> 
<dt><b>--projects</b></dt> 
<dd>A list of projects that use Jest to run all tests of all projects in a single instance of Jest. [array]</dd> 
<dt><b>--randomize</b></dt> 
<dd>Shuffle the order of the tests within a file. In order to choose the seed refer to the `--seed` CLI option. [boolean]</dd> 
<dt><b>--reporters</b></dt> 
<dd>A list of custom reporters for the test suite. [array]</dd> 
<dt><b>--resetMocks</b></dt> 
<dd>Automatically reset mock state before every test. Equivalent to calling jest.resetAllMocks() before each test.</dd>
<dd>[boolean]</dd></dl>
<dl> 
<dt><b>--resetModules</b></dt> 
<dd>If enabled, the module registry for every test file will be reset before running each individual test. [boolean]</dd> 
<dt><b>--resolver</b></dt> 
<dd>A JSON string which allows the use of a custom resolver. [string]</dd> 
<dt><b>--restoreMocks</b></dt> 
<dd>Automatically restore mock state and implementation before every test. Equivalent to calling jest.restoreAllMocks() before each test. [boolean]</dd> 
<dt><b>--rootDir</b></dt> 
<dd>The root directory that Jest should scan for tests and modules within. [string]</dd> 
<dt><b>--roots</b></dt> 
<dd>A list of paths to directories that Jest should use to search for files in. [array]</dd> 
<dt><b>-i</b>, <b>--runInBand</b></dt> 
<dd>Run all tests serially in the current process (rather than creating a worker pool of child processes that run tests). This is sometimes useful for debugging, but such use cases are pretty rare. [boolean]</dd> 
<dt><b>--runTestsByPath</b></dt> 
<dd>Used when provided patterns are exact file paths. This avoids converting them into a regular expression and matching it against every single file. [boolean]</dd> 
<dt><b>--runner</b></dt> 
<dd>Allows to use a custom runner instead of Jest's default test runner. [string]</dd> 
<dt><b>--seed</b></dt> 
<dd>Sets a seed value that can be retrieved in a tests file via `jest.getSeed()`. If this option is not specified Jest will randomly generate the value. The seed value must be between `-0x80000000` and `0x7fffffff` inclusive. [number]</dd> 
<dt><b>--selectProjects</b></dt> 
<dd>Run the tests of the specified projects. Jest uses the attribute `displayName` in the configuration to identify each project.</dd>
<dd>[array]</dd></dl>
<dl> 
<dt><b>--setupFiles</b></dt> 
<dd>A list of paths to modules that run some code to configure or set up the testing environment before each test. [array]</dd> 
<dt><b>--setupFilesAfterEnv</b></dt> 
<dd>A list of paths to modules that run some code to configure or set up the testing framework before each test [array]</dd> 
<dt><b>--shard</b></dt> 
<dd>Shard tests and execute only the selected shard, specify in the form &quot;current/all&quot;. 1-based, for example &quot;3/5&quot;. [string]</dd> 
<dt><b>--showConfig</b></dt> 
<dd>Print your jest config and then exits. [boolean]</dd> 
<dt><b>--showSeed</b></dt> 
<dd>Prints the seed value in the test report summary. See `--seed` for how to set this value [boolean]</dd> 
<dt><b>--silent</b></dt> 
<dd>Prevent tests from printing messages through the console. [boolean]</dd> 
<dt><b>--skipFilter</b></dt> 
<dd>Disables the filter provided by <b>--filter</b>. Useful for CI jobs, or local enforcement when fixing tests. [boolean]</dd> 
<dt><b>--snapshotSerializers</b></dt> 
<dd>A list of paths to snapshot serializer modules Jest should use for snapshot testing. [array]</dd> 
<dt><b>--testEnvironment</b></dt> 
<dd>Alias for <b>--env</b> [string]</dd> 
<dt><b>--testEnvironmentOptions</b></dt> 
<dd>A JSON string with options that will be passed to the `testEnvironment`. The relevant options depend on the environment.</dd>
<dd>[string]</dd></dl>
<dl> 
<dt><b>--testFailureExitCode</b></dt> 
<dd>Exit code of `jest` command if the test run failed [string]</dd> 
<dt><b>--testLocationInResults</b></dt> 
<dd>Add `location` information to the test results [boolean]</dd> 
<dt><b>--testMatch</b></dt> 
<dd>The glob patterns Jest uses to detect test files. [array]</dd> 
<dt><b>-t</b>, <b>--testNamePattern</b></dt> 
<dd>Run only tests with a name that matches the regex pattern. [string]</dd> 
<dt><b>--testPathIgnorePatterns</b></dt> 
<dd>An array of regexp pattern strings that are matched against all test paths before executing the test. If the test path matches any of the patterns, it will be skipped.</dd>
<dd>[array]</dd></dl>
<dl> 
<dt><b>--testPathPattern</b></dt> 
<dd>A regexp pattern string that is matched against all tests paths before executing the test. [array]</dd> 
<dt><b>--testRegex</b></dt> 
<dd>A string or array of string regexp patterns that Jest uses to detect test files. [array]</dd> 
<dt><b>--testResultsProcessor</b></dt> 
<dd>Allows the use of a custom results processor. This processor must be a node module that exports a function expecting as the first argument the result object.</dd>
<dd>[string]</dd></dl>
<dl> 
<dt><b>--testRunner</b></dt> 
<dd>Allows to specify a custom test runner. The default is `jest-circus/runner`. A path to a custom test runner can be provided: `&lt;rootDir&gt;/path/to/testRunner.js`. [string]</dd> 
<dt><b>--testSequencer</b></dt> 
<dd>Allows to specify a custom test sequencer. The default is `@jest/test-sequencer`. A path to a custom test sequencer can be provided: `&lt;rootDir&gt;/path/to/testSequencer.js`[string]</dd> 
<dt><b>--testTimeout</b></dt> 
<dd>This option sets the default timeouts of test cases. [number]</dd> 
<dt><b>--transform</b></dt> 
<dd>A JSON string which maps from regular expressions to paths to transformers.</dd>
<dd>[string]</dd></dl>
<dl> 
<dt><b>--transformIgnorePatterns</b></dt> 
<dd>An array of regexp pattern strings that are matched against all source file paths before transformation. [array]</dd> 
<dt><b>--unmockedModulePathPatterns</b></dt> 
<dd>An array of regexp pattern strings that are matched against all modules before the module loader will automatically return a mock for them. [array]</dd> 
<dt><b>-u</b>, <b>--updateSnapshot</b></dt> 
<dd>Use this flag to re-record snapshots. Can be used together with a test suite pattern or with `--testNamePattern` to re-record snapshot for test matching the pattern</dd>
<dd>[boolean]</dd></dl>
<dl> 
<dt><b>--useStderr</b></dt> 
<dd>Divert all output to stderr. [boolean]</dd> 
<dt><b>--verbose</b></dt> 
<dd>Display individual test results with the test suite hierarchy. [boolean]</dd> 
<dt><b>--watch</b></dt> 
<dd>Watch files for changes and rerun tests related to changed files. If you want to re-run all tests when a file has changed, use the `--watchAll` option. [boolean]</dd> 
<dt><b>--watchAll</b></dt> 
<dd>Watch files for changes and rerun all tests. If you want to re-run only the tests related to the changed files, use the `--watch` option. [boolean]</dd> 
<dt><b>--watchPathIgnorePatterns</b></dt> 
<dd>An array of regexp pattern strings that are matched against all paths before trigger test re-run in watch mode. If the test path matches any of the patterns, it will be skipped. [array]</dd> 
<dt><b>--watchman</b></dt> 
<dd>Whether to use watchman for file crawling. Disable using <b>--no-watchman</b>. [boolean]</dd> 
<dt><b>--workerThreads</b></dt> 
<dd>Whether to use worker threads for parallelization. Child processes are used by default. [boolean]</dd>
</dl>
<p>Documentation: https://jestjs.io/</p>
