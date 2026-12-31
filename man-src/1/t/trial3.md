---

title: "trial3(1)"
name: "trial3"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trial3/"
description: "trial – run unit tests"
---

<p>trial – run unit tests</p> <h2>SYNOPSIS</h2>
<p>trial [ options ] [ file | package | module | TestCase | testmethod ] ...</p><p>trial --help | -h</p><h2>DESCRIPTION</h2>
<p>trial loads and executes a suite of unit tests, obtained from modules, packages and files listed on the command line.</p>
<p>trial will take either filenames or fully qualified Python names as arguments. Thus `trial myproject/foo.py', `trial myproject.foo' and `trial myproject.foo.SomeTestCase.test_method' are all valid ways to invoke trial. Multiple such arguments are also accepted, and their order will determine the order in which the corresponding tests are run.</p>
<p>After running the given test suite, the default test reporter prints a summary of the test run. This consists of the word &quot;PASSED&quot; (if all tests ran as expected) or &quot;FAILED&quot; (if any test behaved unexpectedly) followed by a count of the different kinds of test results encountered. The possible kinds of test results includes:</p>
<dl> 
<dt>successes</dt> 
<dd>Tests that passed all their assertions and completed without error. These are marked &quot;PASSED&quot; in the normal test output.</dd> 
<dt>failures</dt> 
<dd>Tests that failed an assertion, called self.fail() or explicitly raised self.failureException for some reason. These are marked &quot;FAILED&quot; in the normal test output.</dd> 
<dt>errors</dt> 
<dd>Tests that raised an unexpected exception (including AssertionError), tests that caused the tearDown() method to raise an exception, tests that run for longer than the timeout interval, tests that caused something to call twisted.python.log.err() without subsequently calling self.flushLoggedErrors(), tests that leave the reactor in an unclean state, etc. These are marked &quot;ERROR&quot; in the normal test output.</dd>
<dd>Note that because errors can be caused after the actual test method returns, it is possible for a single test to be reported as both an error and a failure, and hence the total number of test results can be greater than the total number of tests executed.</dd></dl>
<dl> 
<dt>skips</dt> 
<dd>Tests that were skipped, usually because of missing dependencies. These are marked &quot;SKIPPED&quot; in the normal test output.</dd> 
<dt>expectedFailures</dt> 
<dd>Tests that failed, but were expected to fail, usually because the test is for a feature that hasn't been implemented yet. These are marked &quot;TODO&quot; in the normal test output.</dd> 
<dt>unexpectedSuccesses</dt> 
<dd>Tests that should have been listed under expectedFailures, except that for some reason the test succeeded. These are marked &quot;SUCCESS!?!&quot; in the normal test output.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-j</b>, <b>--jobs</b> <i>number</i></dt> 
<dd>Set the number of process workers to run. It conflicts with the debug, exitfirst and profile options.</dd> 
<dt><b>-b</b>, <b>--debug</b></dt> 
<dd>Run the tests in a debugger. If that debugger is 'pdb' (which is the default if unspecified), a `.pdbrc' will be loaded from the current directory if it exists. Also does post-mortem debugging on exceptions.</dd> 
<dt><b>-B</b>, <b>--debug-stacktraces</b></dt> 
<dd>Report Deferred creation and callback stack traces.</dd> 
<dt><b>--coverage</b></dt> 
<dd>Generate coverage information in the `coverage' subdirectory of the trial temp directory (`_trial_temp' by default). For each Python module touched by the execution of the given tests, a file will be created in the coverage directory named for the module's fully-qualified name with the suffix `.cover'. For example, because the trial test runner is written in Python, the coverage directory will almost always contain a file named `twisted.trial.runner.cover'. <p>Each `.cover' file contains a copy of the Python source of the module in question, with a prefix at the beginning of each line containing coverage information. For lines that are not executable (blank lines, comments, etc.) the prefix is blank. For executable lines that were run in the course of the test suite, the prefix is a number indicating the number of times that line was executed. The string `&gt;&gt;&gt;&gt;&gt;&gt;' prefixes executable lines that were not executed in the course of the test suite.</p> <p>Note that this functionality uses Python's sys.settrace() function, so tests that call sys.settrace() themselves are likely to break trial's coverage functionality.</p> </dd> 
<dt><b>--debugger</b></dt> 
<dd>Specifies the debugger to use when the --debug option is passed. The argument should be the fully qualified name of an object that implements the same interface as the standard library's `pdb'.</dd> 
<dt><b>--disablegc</b></dt> 
<dd>Disable the garbage collector for the duration of the test run. As each test is run, trial saves the TestResult objects, which means that Python's garbage collector has more non-garbage objects to wade through, making each garbage-collection run slightly slower. Disabling garbage collection entirely will make some test suites complete faster (contrast --force-gc, below), at the cost of increasing (possibly greatly) memory consumption. This option also makes tests slightly more deterministic, which might help debugging in extreme circumstances.</dd> 
<dt><b>-e</b>, <b>--rterrors</b></dt> 
<dd>Print tracebacks to standard output as soon as they occur.</dd> 
<dt><b>--force-gc</b></dt> 
<dd>Run gc.collect() before and after each test case. This can be used to isolate errors that occur when objects get collected. This option would be the default, except it makes tests run about ten times slower.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a usage message to standard output, then exit.</dd> 
<dt><b>--help-order</b></dt> 
<dd>Print a list of possible orders that TestCase test methods can be run in, then exit. The orders can be used with the --order option described below.</dd> 
<dt><b>--help-reporters</b></dt> 
<dd>Print a list of valid reporters to standard output, then exit. Reporters can be selected with the --reporter option described below.</dd> 
<dt><b>--help-reactors</b></dt> 
<dd>Print a list of possible reactors to standard output, then exit. Not all listed reactors are available on every platform. Reactors can be selected with the --reactor option described below.</dd> 
<dt><b>-l</b>, <b>--logfile</b> <i>logfile</i></dt> 
<dd>Direct the log to a different file. The default file is `test.log'. <i>logfile</i> is relative to _trial_temp.</dd> 
<dt><b>-n</b>, <b>--dry-run</b></dt> 
<dd>Go through all the tests and make them pass without running.</dd> 
<dt><b>-N</b>, <b>--no-recurse</b></dt> 
<dd>By default, trial recurses through packages to find every module inside every subpackage. Unless, that is, you specify this option.</dd> 
<dt><b>--nopm</b></dt> 
<dd>Don't automatically jump into debugger for post-mortem analysis of exceptions. Only usable in conjunction with --debug.</dd> 
<dt><b>--order</b> <i>order</i></dt> 
<dd>Specify what order to run the individual test methods within the given TestCases. By default, they are run alphabetically. See --help-order for a list of other valid values.</dd> 
<dt><b>--profile</b></dt> 
<dd>Run tests under the Python profiler.</dd> 
<dt><b>-r</b>, <b>--reactor</b> <i>reactor</i></dt> 
<dd>Choose which reactor to use. See --help-reactors for a list.</dd> 
<dt><b>--recursionlimit</b> <i>limit</i></dt> 
<dd>Set Python's recursion limit. See sys.setrecursionlimit().</dd> 
<dt><b>--reporter</b> <i>reporter</i></dt> 
<dd>Select the reporter to use for trial's output. Use the --help-reporters option to see a list of valid reporters.</dd> 
<dt><b>-x</b>, <b>--exitfirst</b></dt> 
<dd>Stop the test run after the first test which does not succeed. This includes failures, errors, or unexpected successes. Won't work with the --jobs option currently.</dd> 
<dt><b>--spew</b></dt> 
<dd>Print an insanely verbose log of everything that happens. Useful when debugging freezes or locks in complex code.</dd> 
<dt><b>--tbformat</b> <i>format</i></dt> 
<dd>Format to display tracebacks with. Acceptable values are `default', `brief' and `verbose'. `brief' produces tracebacks that play nicely with Emacs' GUD.</dd> 
<dt><b>--temp-directory</b> <i>directory</i></dt> 
<dd>WARNING: Do not use this option unless you know what you are doing. By default, trial creates a directory called _trial_temp under the current working directory. When trial runs, it first <i>deletes</i> this directory, then creates it, then changes into the directory to run the tests. The log file and any coverage files are stored here. Use this option if you wish to have trial run in a directory other than _trial_temp. Be warned, trial will <i>delete</i> the directory before re-creating it.</dd> 
<dt><b>--testmodule</b> <i>filename</i></dt> 
<dd>Ask trial to look into <i>filename</i> and run any tests specified using the Emacs-style buffer variable `test-case-name'.</dd> 
<dt><b>--unclean-warnings</b></dt> 
<dd>As of Twisted 8.0, trial will report an error if the reactor is left unclean at the end of the test. This option is provided to assist in migrating from Twisted 2.5 to Twisted 8.0 and later. Enabling this option will turn the errors into warnings.</dd> 
<dt><b>-u</b>, <b>--until-failure</b></dt> 
<dd>Keep looping the tests until one of them raises an error or a failure. This is particularly useful for reproducing intermittent failures.</dd> 
<dt><b>--version</b></dt> 
<dd>Prints the Twisted version number and exit.</dd> 
<dt><b>--without-module</b> <i>modulenames</i></dt> 
<dd>Simulate the lack of the specified comma-separated list of modules. This makes it look like the modules are not present in the system, causing tests to check the behavior for that configuration.</dd> 
<dt><b>-z</b>, <b>--random</b> <i>seed</i></dt> 
<dd>Run the tests in random order using the specified seed. Don't pass this option if you also are passing --order.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The latest version of the trial documentation can be found at http://twistedmatrix.com/documents/current/core/howto/testing.html</p> <h2>AUTHOR</h2>
<p>Written by Jonathan M. Lange</p> <h2>REPORTING BUGS</h2>
<p>To report a bug, visit http://twistedmatrix.com/trac/newticket</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2013 Twisted Matrix Laboratories <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
