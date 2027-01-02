---
title: "App::Yath::Command::test(3)"
name: "app-yath-command-test"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-command-test/"
description: "App::Yath::Command::test – Run tests"
---

<p>App::Yath::Command::test – Run tests</p> <h2>DESCRIPTION</h2>
<p>This yath command (which is also the default command) will run all the test files for the current project. If no test files are specified this command will look for the 't', and 't2' directories, as well as the 'test.pl' file.</p>
<p>This command is always recursive when given directories.</p>
<p>This command will add 'lib', 'blib/arch' and 'blib/lib' to the perl path for you by default (after any -I's). You can specify -l if you just want lib, -b if you just want the blib paths. If you specify both -l and -b both will be added in the order you specify (order relative to any -I options will also be preserved. If you do not specify they will be added in this order: -I's, lib, blib/lib, blib/arch. You can also add --no-lib and --no-blib to avoid both.</p>
<p>Any command line argument that is not an option will be treated as a test file or directory of test files to be run.</p>
<p>If you wish to specify the ARGV for tests you may append them after '::'. This is mainly useful for Test::Class::Moose and similar tools. EVERY test run will get the same ARGV.</p> <h2>USAGE</h2>
<pre>    $ yath [YATH OPTIONS] test [COMMAND OPTIONS]
</pre> <h3>YATH OPTIONS</h3>
<p><i>Developer</i></p>
<dl> 
<dt>--dev-lib</dt> 
 
<dt>--dev-lib=lib</dt> 
 
<dt>-D</dt> 
 
<dt>-D=lib</dt> 
 
<dt>-Dlib</dt> 
 
<dt>--no-dev-lib</dt> 
<dd>Add paths to @INC before loading ANYTHING. This is what you use if you are developing yath or yath plugins to make sure the yath script finds the local code instead of the installed versions of the same code. You can provide an argument (-Dfoo) to provide a custom path, or you can just use -D without and arg to add lib, blib/lib and blib/arch. <p>Can be specified multiple times</p> </dd>
</dl>
<p><i>Environment</i></p>
<dl> 
<dt>--persist-dir ARG</dt> 
 
<dt>--persist-dir=ARG</dt> 
 
<dt>--no-persist-dir</dt> 
<dd>Where to find persistence files.</dd> 
<dt>--persist-file ARG</dt> 
 
<dt>--persist-file=ARG</dt> 
 
<dt>--pfile ARG</dt> 
 
<dt>--pfile=ARG</dt> 
 
<dt>--no-persist-file</dt> 
<dd>Where to find the persistence file. The default is /{system-tempdir}/project-yath-persist.json. If no project is specified then it will fall back to the current directory. If the current directory is not writable it will default to /tmp/yath-persist.json which limits you to one persistent runner on your system.</dd> 
<dt>--project ARG</dt> 
 
<dt>--project=ARG</dt> 
 
<dt>--project-name ARG</dt> 
 
<dt>--project-name=ARG</dt> 
 
<dt>--no-project</dt> 
<dd>This lets you provide a label for your current project/codebase. This is best used in a .yath.rc file. This is necessary for a persistent runner.</dd>
</dl>
<p><i>Finder Options</i></p>
<dl> 
<dt>--finder MyFinder</dt> 
 
<dt>--finder +Test2::Harness::Finder::MyFinder</dt> 
 
<dt>--no-finder</dt> 
<dd>Specify what Finder subclass to use when searching for files/processing the file list. Use the &quot;+&quot; prefix to specify a fully qualified namespace, otherwise Test2::Harness::Finder::XXX namespace is assumed.</dd>
</dl>
<p><i>Help and Debugging</i></p>
<dl> 
<dt>--show-opts</dt> 
 
<dt>--no-show-opts</dt> 
<dd>Exit after showing what yath thinks your options mean</dd> 
<dt>--version</dt> 
 
<dt>-V</dt> 
 
<dt>--no-version</dt> 
<dd>Exit after showing a helpful usage message</dd>
</dl>
<p><i>Plugins</i></p>
<dl> 
<dt>--no-scan-plugins</dt> 
 
<dt>--no-no-scan-plugins</dt> 
<dd>Normally yath scans for and loads all App::Yath::Plugin::* modules in order to bring in command-line options they may provide. This flag will disable that. This is useful if you have a naughty plugin that is loading other modules when it should not.</dd> 
<dt>--plugins PLUGIN</dt> 
 
<dt>--plugins +App::Yath::Plugin::PLUGIN</dt> 
 
<dt>--plugins PLUGIN=arg1,arg2,...</dt> 
 
<dt>--plugin PLUGIN</dt> 
 
<dt>--plugin +App::Yath::Plugin::PLUGIN</dt> 
 
<dt>--plugin PLUGIN=arg1,arg2,...</dt> 
 
<dt>-pPLUGIN</dt> 
 
<dt>--no-plugins</dt> 
<dd>Load a yath plugin. <p>Can be specified multiple times</p> </dd>
</dl> <h3>COMMAND OPTIONS</h3>
<p><i>Collector Options</i></p>
<dl> 
<dt>--max-open-jobs 18</dt> 
 
<dt>--no-max-open-jobs</dt> 
<dd>Maximum number of jobs a collector can process at a time, if more jobs are pending their output will be delayed until the earlier jobs have been processed. (Default: double the -j value)</dd> 
<dt>--max-poll-events 1000</dt> 
 
<dt>--no-max-poll-events</dt> 
<dd>Maximum number of events to poll from a job before jumping to the next job. (Default: 1000)</dd>
</dl>
<p><i>Cover Options</i></p>
<dl> 
<dt>--cover-aggregator ByTest</dt> 
 
<dt>--cover-aggregator ByRun</dt> 
 
<dt>--cover-aggregator +Custom::Aggregator</dt> 
 
<dt>--cover-agg ByTest</dt> 
 
<dt>--cover-agg ByRun</dt> 
 
<dt>--cover-agg +Custom::Aggregator</dt> 
 
<dt>--no-cover-aggregator</dt> 
<dd>Choose a custom aggregator subclass</dd> 
<dt>--cover-class ARG</dt> 
 
<dt>--cover-class=ARG</dt> 
 
<dt>--no-cover-class</dt> 
<dd>Choose a Test2::Plugin::Cover subclass</dd> 
<dt>--cover-dirs ARG</dt> 
 
<dt>--cover-dirs=ARG</dt> 
 
<dt>--cover-dir ARG</dt> 
 
<dt>--cover-dir=ARG</dt> 
 
<dt>--no-cover-dirs</dt> 
<dd>NO DESCRIPTION - FIX ME <p>Can be specified multiple times</p> </dd> 
<dt>--cover-exclude-private</dt> 
 
<dt>--no-cover-exclude-private</dt> 
 
<dt>--cover-files</dt> 
 
<dt>--no-cover-files</dt> 
<dd>Use Test2::Plugin::Cover to collect coverage data for what files are touched by what tests. Unlike Devel::Cover this has very little performance impact (About 4% difference)</dd> 
<dt>--cover-from path/to/log.jsonl</dt> 
 
<dt>--cover-from http://example.com/coverage</dt> 
 
<dt>--cover-from path/to/coverage.jsonl</dt> 
 
<dt>--no-cover-from</dt> 
<dd>This can be a test log, a coverage dump (old style json or new jsonl format), or a url to any of the previous. Tests will not be run if the file/url is invalid.</dd> 
<dt>--cover-from-type json</dt> 
 
<dt>--cover-from-type jsonl</dt> 
 
<dt>--cover-from-type log</dt> 
 
<dt>--no-cover-from-type</dt> 
<dd>File type for coverage source. Usually it can be detected, but when it cannot be you should specify. &quot;json&quot; is old style single-blob coverage data, &quot;jsonl&quot; is the new by-test style, &quot;log&quot; is a logfile from a previous run.</dd> 
<dt>--cover-manager My::Coverage::Manager</dt> 
 
<dt>--no-cover-manager</dt> 
<dd>Coverage 'from' manager to use when coverage data does not provide one</dd> 
<dt>--cover-maybe-from path/to/log.jsonl</dt> 
 
<dt>--cover-maybe-from http://example.com/coverage</dt> 
 
<dt>--cover-maybe-from path/to/coverage.jsonl</dt> 
 
<dt>--no-cover-maybe-from</dt> 
<dd>This can be a test log, a coverage dump (old style json or new jsonl format), or a url to any of the previous. Tests will coninue if even if the coverage file/url is invalid.</dd> 
<dt>--cover-maybe-from-type json</dt> 
 
<dt>--cover-maybe-from-type jsonl</dt> 
 
<dt>--cover-maybe-from-type log</dt> 
 
<dt>--no-cover-maybe-from-type</dt> 
<dd>Same as &quot;from_type&quot; but for &quot;maybe_from&quot;. Defaults to &quot;from_type&quot; if that is specified, otherwise auto-detect</dd> 
<dt>--cover-metrics</dt> 
 
<dt>--no-cover-metrics</dt> 
 
<dt>--cover-types ARG</dt> 
 
<dt>--cover-types=ARG</dt> 
 
<dt>--cover-type ARG</dt> 
 
<dt>--cover-type=ARG</dt> 
 
<dt>--no-cover-types</dt> 
<dd>NO DESCRIPTION - FIX ME <p>Can be specified multiple times</p> </dd> 
<dt>--cover-write</dt> 
 
<dt>--cover-write=coverage.jsonl</dt> 
 
<dt>--cover-write=coverage.json</dt> 
 
<dt>--no-cover-write</dt> 
<dd>Create a json or jsonl file of all coverage data seen during the run (This implies --cover-files).</dd>
</dl>
<p><i>Display Options</i></p>
<dl> 
<dt>--color</dt> 
 
<dt>--no-color</dt> 
<dd>Turn color on, default is true if STDOUT is a TTY.</dd> 
<dt>--hide-runner-output</dt> 
 
<dt>--no-hide-runner-output</dt> 
<dd>Hide output from the runner, showing only test output. (See Also truncate_runner_output)</dd> 
<dt>--no-final-table</dt> 
 
<dt>--no-no-final-table</dt> 
<dd>When printing final results, don't use table-style display</dd> 
<dt>--no-wrap</dt> 
 
<dt>--no-no-wrap</dt> 
<dd>Do not do fancy text-wrapping, let the terminal handle it</dd> 
<dt>--progress</dt> 
 
<dt>--no-progress</dt> 
<dd>Toggle progress indicators. On by default if STDOUT is a TTY. You can use --no-progress to disable the 'events seen' counter and buffered event pre-display</dd> 
<dt>--quiet</dt> 
 
<dt>-q</dt> 
 
<dt>--no-quiet</dt> 
<dd>Be very quiet. <p>Can be specified multiple times</p> </dd> 
<dt>--renderers +My::Renderer</dt> 
 
<dt>--renderers Renderer=arg1,arg2,...</dt> 
 
<dt>--renderer +My::Renderer</dt> 
 
<dt>--renderer Renderer=arg1,arg2,...</dt> 
 
<dt>--no-renderers</dt> 
<dd>Specify renderers, (Default: &quot;Formatter=Test2&quot;). Use &quot;+&quot; to give a fully qualified module name. Without &quot;+&quot; &quot;Test2::Harness::Renderer::&quot; will be prepended to your argument. <p>Can be specified multiple times. If the same key is listed multiple times the value lists will be appended together.</p> </dd> 
<dt>--show-times</dt> 
 
<dt>-T</dt> 
 
<dt>--no-show-times</dt> 
<dd>Show the timing data for each job</dd> 
<dt>--term-width 80</dt> 
 
<dt>--term-width 200</dt> 
 
<dt>--term-size 80</dt> 
 
<dt>--term-size 200</dt> 
 
<dt>--no-term-width</dt> 
<dd>Alternative to setting $TABLE_TERM_SIZE. Setting this will override the terminal width detection to the number of characters specified.</dd> 
<dt>--truncate-runner-output</dt> 
 
<dt>--no-truncate-runner-output</dt> 
<dd>Only show runner output that was generated after the current command. This is only useful with a persistent runner.</dd> 
<dt>--verbose</dt> 
 
<dt>-v</dt> 
 
<dt>--no-verbose</dt> 
<dd>Be more verbose <p>Can be specified multiple times</p> </dd>
</dl>
<p><i>Finder Options</i></p>
<dl> 
<dt>--changed path/to/file</dt> 
 
<dt>--no-changed</dt> 
<dd>Specify one or more files as having been changed. <p>Can be specified multiple times</p> </dd> 
<dt>--changed-only</dt> 
 
<dt>--no-changed-only</dt> 
<dd>Only search for tests for changed files (Requires a coverage data source, also requires a list of changes either from the --changed option, or a plugin that implements <b>changed_files()</b> or <b>changed_diff()</b>)</dd> 
<dt>--changes-diff path/to/diff.diff</dt> 
 
<dt>--no-changes-diff</dt> 
<dd>Path to a diff file that should be used to find changed files for use with --changed-only. This must be in the same format as `git diff -W --minimal -U1000000`</dd> 
<dt>--changes-exclude-file path/to/file</dt> 
 
<dt>--no-changes-exclude-file</dt> 
<dd>Specify one or more files to ignore when looking at changes <p>Can be specified multiple times</p> </dd> 
<dt>--changes-exclude-loads</dt> 
 
<dt>--no-changes-exclude-loads</dt> 
<dd>Exclude coverage tests which only load changed files, but never call code from them. (default: off)</dd> 
<dt>--changes-exclude-nonsub</dt> 
 
<dt>--no-changes-exclude-nonsub</dt> 
<dd>Exclude changes outside of subroutines (perl files only) (default: off)</dd> 
<dt>--changes-exclude-opens</dt> 
 
<dt>--no-changes-exclude-opens</dt> 
<dd>Exclude coverage tests which only <b>open()</b> changed files, but never call code from them. (default: off)</dd> 
<dt>--changes-exclude-pattern '(apple|pear|orange)'</dt> 
 
<dt>--no-changes-exclude-pattern</dt> 
<dd>Ignore files matching this pattern when looking for changes. Your pattern will be inserted unmodified into a `$file =~ m/$pattern/` check. <p>Can be specified multiple times</p> </dd> 
<dt>--changes-filter-file path/to/file</dt> 
 
<dt>--no-changes-filter-file</dt> 
<dd>Specify one or more files to check for changes. Changes to other files will be ignored <p>Can be specified multiple times</p> </dd> 
<dt>--changes-filter-pattern '(apple|pear|orange)'</dt> 
 
<dt>--no-changes-filter-pattern</dt> 
<dd>Specify a pattern for change checking. When only running tests for changed files this will limit which files are checked for changes. Only files that match this pattern will be checked. Your pattern will be inserted unmodified into a `$file =~ m/$pattern/` check. <p>Can be specified multiple times</p> </dd> 
<dt>--changes-include-whitespace</dt> 
 
<dt>--no-changes-include-whitespace</dt> 
<dd>Include changed lines that are whitespace only (default: off)</dd> 
<dt>--changes-plugin Git</dt> 
 
<dt>--changes-plugin +App::Yath::Plugin::Git</dt> 
 
<dt>--no-changes-plugin</dt> 
<dd>What plugin should be used to detect changed files.</dd> 
<dt>--default-at-search ARG</dt> 
 
<dt>--default-at-search=ARG</dt> 
 
<dt>--no-default-at-search</dt> 
<dd>Specify the default file/dir search when 'AUTHOR_TESTING' is set. Defaults to './xt'. The default AT search is only used if no files were specified at the command line <p>Can be specified multiple times</p> </dd> 
<dt>--default-search ARG</dt> 
 
<dt>--default-search=ARG</dt> 
 
<dt>--no-default-search</dt> 
<dd>Specify the default file/dir search. defaults to './t', './t2', and 'test.pl'. The default search is only used if no files were specified at the command line <p>Can be specified multiple times</p> </dd> 
<dt>--durations file.json</dt> 
 
<dt>--durations http://example.com/durations.json</dt> 
 
<dt>--no-durations</dt> 
<dd>Point at a json file or url which has a hash of relative test filenames as keys, and 'SHORT', 'MEDIUM', or 'LONG' as values. This will override durations listed in the file headers. An exception will be thrown if the durations file or url does not work.</dd> 
<dt>--durations-threshold ARG</dt> 
 
<dt>--durations-threshold=ARG</dt> 
 
<dt>--Dt ARG</dt> 
 
<dt>--Dt=ARG</dt> 
 
<dt>--no-durations-threshold</dt> 
<dd>Only fetch duration data if running at least this number of tests. Default (-j value + 1)</dd> 
<dt>--exclude-file t/nope.t</dt> 
 
<dt>--no-exclude-file</dt> 
<dd>Exclude a file from testing <p>Can be specified multiple times</p> </dd> 
<dt>--exclude-list file.txt</dt> 
 
<dt>--exclude-list http://example.com/exclusions.txt</dt> 
 
<dt>--no-exclude-list</dt> 
<dd>Point at a file or url which has a new line separated list of test file names to exclude from testing. Starting a line with a '#' will comment it out (for compatibility with Test2::Aggregate list files). <p>Can be specified multiple times</p> </dd> 
<dt>--exclude-pattern t/nope.t</dt> 
 
<dt>--no-exclude-pattern</dt> 
<dd>Exclude a pattern from testing, matched using m/$PATTERN/ <p>Can be specified multiple times</p> </dd> 
<dt>--extension ARG</dt> 
 
<dt>--extension=ARG</dt> 
 
<dt>--ext ARG</dt> 
 
<dt>--ext=ARG</dt> 
 
<dt>--no-extension</dt> 
<dd>Specify valid test filename extensions, default: t and t2 <p>Can be specified multiple times</p> </dd> 
<dt>--maybe-durations file.json</dt> 
 
<dt>--maybe-durations http://example.com/durations.json</dt> 
 
<dt>--no-maybe-durations</dt> 
<dd>Point at a json file or url which has a hash of relative test filenames as keys, and 'SHORT', 'MEDIUM', or 'LONG' as values. This will override durations listed in the file headers. An exception will be thrown if the durations file or url does not work.</dd> 
<dt>--no-long</dt> 
 
<dt>--no-no-long</dt> 
<dd>Do not run tests that have their duration flag set to 'LONG'</dd> 
<dt>--only-long</dt> 
 
<dt>--no-only-long</dt> 
<dd>Only run tests that have their duration flag set to 'LONG'</dd> 
<dt>--rerun</dt> 
 
<dt>--rerun=path/to/log.jsonl</dt> 
 
<dt>--rerun=plugin_specific_string</dt> 
 
<dt>--no-rerun</dt> 
<dd>Re-Run tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-all</dt> 
 
<dt>--rerun-all=path/to/log.jsonl</dt> 
 
<dt>--rerun-all=plugin_specific_string</dt> 
 
<dt>--no-rerun-all</dt> 
<dd>Re-Run all tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-failed</dt> 
 
<dt>--rerun-failed=path/to/log.jsonl</dt> 
 
<dt>--rerun-failed=plugin_specific_string</dt> 
 
<dt>--no-rerun-failed</dt> 
<dd>Re-Run failed tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-missed</dt> 
 
<dt>--rerun-missed=path/to/log.jsonl</dt> 
 
<dt>--rerun-missed=plugin_specific_string</dt> 
 
<dt>--no-rerun-missed</dt> 
<dd>Run missed tests from a previously aborted/stopped run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-modes failed,missed,...</dt> 
 
<dt>--rerun-modes all</dt> 
 
<dt>--rerun-modes failed</dt> 
 
<dt>--rerun-modes missed</dt> 
 
<dt>--rerun-modes passed</dt> 
 
<dt>--rerun-modes retried</dt> 
 
<dt>--rerun-mode failed,missed,...</dt> 
 
<dt>--rerun-mode all</dt> 
 
<dt>--rerun-mode failed</dt> 
 
<dt>--rerun-mode missed</dt> 
 
<dt>--rerun-mode passed</dt> 
 
<dt>--rerun-mode retried</dt> 
 
<dt>--no-rerun-modes</dt> 
<dd>Pick which test categories to run <p>Can be specified multiple times</p> </dd> 
<dt>--rerun-passed</dt> 
 
<dt>--rerun-passed=path/to/log.jsonl</dt> 
 
<dt>--rerun-passed=plugin_specific_string</dt> 
 
<dt>--no-rerun-passed</dt> 
<dd>Re-Run passed tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--rerun-plugin Foo</dt> 
 
<dt>--rerun-plugin +App::Yath::Plugin::Foo</dt> 
 
<dt>--no-rerun-plugin</dt> 
<dd>What plugin(s) should be used for rerun (will fallback to other plugins if the listed ones decline the value, this is just used ot set an order of priority) <p>Can be specified multiple times</p> </dd> 
<dt>--rerun-retried</dt> 
 
<dt>--rerun-retried=path/to/log.jsonl</dt> 
 
<dt>--rerun-retried=plugin_specific_string</dt> 
 
<dt>--no-rerun-retried</dt> 
<dd>Re-Run retried tests from a previous run from a log file (or last log file). Plugins can intercept this, such as YathUIDB which will grab a run UUID and derive tests to re-run from that.</dd> 
<dt>--search ARG</dt> 
 
<dt>--search=ARG</dt> 
 
<dt>--no-search</dt> 
<dd>List of tests and test directories to use instead of the default search paths. Typically these can simply be listed as command line arguments without the --search prefix. <p>Can be specified multiple times</p> </dd> 
<dt>--show-changed-files</dt> 
 
<dt>--no-show-changed-files</dt> 
<dd>Print a list of changed files if any are found</dd>
</dl>
<p><i>Formatter Options</i></p>
<dl> 
<dt>--formatter ARG</dt> 
 
<dt>--formatter=ARG</dt> 
 
<dt>--no-formatter</dt> 
<dd>NO DESCRIPTION - FIX ME</dd> 
<dt>--qvf</dt> 
 
<dt>--no-qvf</dt> 
<dd>[Q]uiet, but [V]erbose on [F]ailure. Hide all output from tests when they pass, except to say they passed. If a test fails then ALL output from the test is verbosely output.</dd> 
<dt>--show-job-end</dt> 
 
<dt>--no-show-job-end</dt> 
<dd>Show output when a job ends. (Default: on)</dd> 
<dt>--show-job-info</dt> 
 
<dt>--no-show-job-info</dt> 
<dd>Show the job configuration when a job starts. (Default: off, unless -vv)</dd> 
<dt>--show-job-launch</dt> 
 
<dt>--no-show-job-launch</dt> 
<dd>Show output for the start of a job. (Default: off unless -v)</dd> 
<dt>--show-run-info</dt> 
 
<dt>--no-show-run-info</dt> 
<dd>Show the run configuration when a run starts. (Default: off, unless -vv)</dd>
</dl>
<p><i>Git Options</i></p>
<dl> 
<dt>--git-change-base master</dt> 
 
<dt>--git-change-base HEAD^</dt> 
 
<dt>--git-change-base df22abe4</dt> 
 
<dt>--no-git-change-base</dt> 
<dd>Find files changed by all commits in the current branch from most recent stopping when a commit is found that is also present in the history of the branch/commit specified as the change base.</dd>
</dl>
<p><i>Help and Debugging</i></p>
<dl> 
<dt>--dummy</dt> 
 
<dt>-d</dt> 
 
<dt>--no-dummy</dt> 
<dd>Dummy run, do not actually execute anything <p>Can also be set with the following environment variables: &quot;T2_HARNESS_DUMMY&quot;</p> </dd> 
<dt>--help</dt> 
 
<dt>-h</dt> 
 
<dt>--no-help</dt> 
<dd>exit after showing help information</dd> 
<dt>--interactive</dt> 
 
<dt>-i</dt> 
 
<dt>--no-interactive</dt> 
<dd>Use interactive mode, 1 test at a time, stdin forwarded to it</dd> 
<dt>--keep-dirs</dt> 
 
<dt>--keep_dir</dt> 
 
<dt>-k</dt> 
 
<dt>--no-keep-dirs</dt> 
<dd>Do not delete directories when done. This is useful if you want to inspect the directories used for various commands.</dd> 
<dt>--procname-prefix ARG</dt> 
 
<dt>--procname-prefix=ARG</dt> 
 
<dt>--no-procname-prefix</dt> 
<dd>Add a prefix to all proc names (as seen by ps).</dd> 
<dt>--summary</dt> 
 
<dt>--summary=/path/to/summary.json</dt> 
 
<dt>--no-summary</dt> 
<dd>Write out a summary json file, if no path is provided 'summary.json' will be used. The .json extension is added automatically if omitted.</dd>
</dl>
<p><i>Logging Options</i></p>
<dl> 
<dt>--bzip2</dt> 
 
<dt>--bz2</dt> 
 
<dt>--bzip2_log</dt> 
 
<dt>-B</dt> 
 
<dt>--no-bzip2</dt> 
<dd>Use bzip2 compression when writing the log. This option implies -L. The .bz2 prefix is added to log file name for you</dd> 
<dt>--gzip</dt> 
 
<dt>--gz</dt> 
 
<dt>--gzip_log</dt> 
 
<dt>-G</dt> 
 
<dt>--no-gzip</dt> 
<dd>Use gzip compression when writing the log. This option implies -L. The .gz prefix is added to log file name for you</dd> 
<dt>--log</dt> 
 
<dt>-L</dt> 
 
<dt>--no-log</dt> 
<dd>Turn on logging</dd> 
<dt>--log-dir ARG</dt> 
 
<dt>--log-dir=ARG</dt> 
 
<dt>--no-log-dir</dt> 
<dd>Specify a log directory. Will fall back to the system temp dir.</dd> 
<dt>--log-file ARG</dt> 
 
<dt>--log-file=ARG</dt> 
 
<dt>-F ARG</dt> 
 
<dt>-F=ARG</dt> 
 
<dt>--no-log-file</dt> 
<dd>Specify the name of the log file. This option implies -L.</dd> 
<dt>--log-file-format ARG</dt> 
 
<dt>--log-file-format=ARG</dt> 
 
<dt>--lff ARG</dt> 
 
<dt>--lff=ARG</dt> 
 
<dt>--no-log-file-format</dt> 
<dd>Specify the format for automatically-generated log files. Overridden by --log-file, if given. This option implies -L (Default: \$YATH_LOG_FILE_FORMAT, if that is set, or else &quot;%!P%Y-%m-%d~%H:%M:%S~%!U~%!p.jsonl&quot;). This is a string in which percent-escape sequences will be replaced as per POSIX::strftime. The following special escape sequences are also replaced: (%!P : Project name followed by a ~, if a project is defined, otherwise empty string) (%!U : the unique test run ID) (%!p : the process ID) (%!S : the number of seconds since local midnight UTC) <p>Can also be set with the following environment variables: &quot;YATH_LOG_FILE_FORMAT&quot;, &quot;TEST2_HARNESS_LOG_FORMAT&quot;</p> </dd>
</dl>
<p><i>Notification Options</i></p>
<dl> 
<dt>--notify-email foo@example.com</dt> 
 
<dt>--no-notify-email</dt> 
<dd>Email the test results to the specified email address(es) <p>Can be specified multiple times</p> </dd> 
<dt>--notify-email-fail foo@example.com</dt> 
 
<dt>--no-notify-email-fail</dt> 
<dd>Email failing results to the specified email address(es) <p>Can be specified multiple times</p> </dd> 
<dt>--notify-email-from foo@example.com</dt> 
 
<dt>--no-notify-email-from</dt> 
<dd>If any email is sent, this is who it will be from</dd> 
<dt>--notify-email-owner</dt> 
 
<dt>--no-notify-email-owner</dt> 
<dd>Email the owner of broken tests files upon failure. Add `# HARNESS-META-OWNER foo@example.com` to the top of a test file to give it an owner</dd> 
<dt>--notify-no-batch-email</dt> 
 
<dt>--no-notify-no-batch-email</dt> 
<dd>Usually owner failures are sent as a single batch at the end of testing. Toggle this to send failures as they happen.</dd> 
<dt>--notify-no-batch-slack</dt> 
 
<dt>--no-notify-no-batch-slack</dt> 
<dd>Usually owner failures are sent as a single batch at the end of testing. Toggle this to send failures as they happen.</dd> 
<dt>--notify-slack '#foo'</dt> 
 
<dt>--notify-slack '@bar'</dt> 
 
<dt>--no-notify-slack</dt> 
<dd>Send results to a slack channel and/or user <p>Can be specified multiple times</p> </dd> 
<dt>--notify-slack-fail '#foo'</dt> 
 
<dt>--notify-slack-fail '@bar'</dt> 
 
<dt>--no-notify-slack-fail</dt> 
<dd>Send failing results to a slack channel and/or user <p>Can be specified multiple times</p> </dd> 
<dt>--notify-slack-owner</dt> 
 
<dt>--no-notify-slack-owner</dt> 
<dd>Send slack notifications to the slack channels/users listed in test meta-data when tests fail.</dd> 
<dt>--notify-slack-url https://hooks.slack.com/...</dt> 
 
<dt>--no-notify-slack-url</dt> 
<dd>Specify an API endpoint for slack webhook integrations</dd> 
<dt>--notify-text ARG</dt> 
 
<dt>--notify-text=ARG</dt> 
 
<dt>--message ARG</dt> 
 
<dt>--message=ARG</dt> 
 
<dt>--msg ARG</dt> 
 
<dt>--msg=ARG</dt> 
 
<dt>--no-notify-text</dt> 
<dd>Add a custom text snippet to email/slack notifications</dd> 
<dt>--notify-text-module ARG</dt> 
 
<dt>--notify-text-module=ARG</dt> 
 
<dt>--message_module ARG</dt> 
 
<dt>--message_module=ARG</dt> 
 
<dt>--no-notify-text-module</dt> 
<dd>Use the specified module to generate messages for emails and/or slack.</dd>
</dl>
<p><i>Run Options</i></p>
<dl> 
<dt>--author-testing</dt> 
 
<dt>-A</dt> 
 
<dt>--no-author-testing</dt> 
<dd>This will set the AUTHOR_TESTING environment to true</dd> 
<dt>--dbi-profiling</dt> 
 
<dt>--no-dbi-profiling</dt> 
<dd>Use Test2::Plugin::DBIProfile to collect database profiling data</dd> 
<dt>--env-var VAR=VAL</dt> 
 
<dt>-EVAR=VAL</dt> 
 
<dt>-E VAR=VAL</dt> 
 
<dt>--no-env-var</dt> 
<dd>Set environment variables to set when each test is run. <p>Can be specified multiple times</p> </dd> 
<dt>--event-uuids</dt> 
 
<dt>--uuids</dt> 
 
<dt>--no-event-uuids</dt> 
<dd>Use Test2::Plugin::UUID inside tests (default: on)</dd> 
<dt>--fields name:details</dt> 
 
<dt>--fields JSON_STRING</dt> 
 
<dt>-f name:details</dt> 
 
<dt>-f JSON_STRING</dt> 
 
<dt>--no-fields</dt> 
<dd>Add custom data to the harness run <p>Can be specified multiple times</p> </dd> 
<dt>--input ARG</dt> 
 
<dt>--input=ARG</dt> 
 
<dt>--no-input</dt> 
<dd>Input string to be used as standard input for ALL tests. See also: --input-file</dd> 
<dt>--input-file ARG</dt> 
 
<dt>--input-file=ARG</dt> 
 
<dt>--no-input-file</dt> 
<dd>Use the specified file as standard input to ALL tests</dd> 
<dt>--io-events</dt> 
 
<dt>--no-io-events</dt> 
<dd>Use Test2::Plugin::IOEvents inside tests to turn all prints into test2 events (default: off)</dd> 
<dt>--link 'https://travis.work/builds/42'</dt> 
 
<dt>--link 'https://jenkins.work/job/42'</dt> 
 
<dt>--link 'https://buildbot.work/builders/foo/builds/42'</dt> 
 
<dt>--no-link</dt> 
<dd>Provide one or more links people can follow to see more about this run. <p>Can be specified multiple times</p> </dd> 
<dt>--load ARG</dt> 
 
<dt>--load=ARG</dt> 
 
<dt>--load-module ARG</dt> 
 
<dt>--load-module=ARG</dt> 
 
<dt>-m ARG</dt> 
 
<dt>-m=ARG</dt> 
 
<dt>--no-load</dt> 
<dd>Load a module in each test (after fork). The &quot;import&quot; method is not called. <p>Can be specified multiple times</p> </dd> 
<dt>--load-import Module</dt> 
 
<dt>--load-import Module=import_arg1,arg2,...</dt> 
 
<dt>--loadim Module</dt> 
 
<dt>--loadim Module=import_arg1,arg2,...</dt> 
 
<dt>-M Module</dt> 
 
<dt>-M Module=import_arg1,arg2,...</dt> 
 
<dt>--no-load-import</dt> 
<dd>Load a module in each test (after fork). Import is called. <p>Can be specified multiple times. If the same key is listed multiple times the value lists will be appended together.</p> </dd> 
<dt>--mem-usage</dt> 
 
<dt>--no-mem-usage</dt> 
<dd>Use Test2::Plugin::MemUsage inside tests (default: on)</dd> 
<dt>--retry ARG</dt> 
 
<dt>--retry=ARG</dt> 
 
<dt>-r ARG</dt> 
 
<dt>-r=ARG</dt> 
 
<dt>--no-retry</dt> 
<dd>Run any jobs that failed a second time. NOTE: --retry=1 means failing tests will be attempted twice!</dd> 
<dt>--retry-isolated</dt> 
 
<dt>--retry-iso</dt> 
 
<dt>--no-retry-isolated</dt> 
<dd>If true then any job retries will be done in isolation (as though -j1 was set)</dd> 
<dt>--run-id</dt> 
 
<dt>--id</dt> 
 
<dt>--no-run-id</dt> 
<dd>Set a specific run-id. (Default: a UUID)</dd> 
<dt>--test-args ARG</dt> 
 
<dt>--test-args=ARG</dt> 
 
<dt>--no-test-args</dt> 
<dd>Arguments to pass in as @ARGV for all tests that are run. These can be provided easier using the '::' argument separator. <p>Can be specified multiple times</p> </dd> 
<dt>--stream</dt> 
 
<dt>--no-stream</dt> 
<dd>Use the stream formatter (default is on)</dd> 
<dt>--tap</dt> 
 
<dt>--TAP</dt> 
 
<dt>----no-stream</dt> 
 
<dt>--no-tap</dt> 
<dd>The TAP format is lossy and clunky. Test2::Harness normally uses a newer streaming format to receive test results. There are old/legacy tests where this causes problems, in which case setting --TAP or --no-stream can help.</dd>
</dl>
<p><i>Runner Options</i></p>
<dl> 
<dt>--abort-on-bail</dt> 
 
<dt>--no-abort-on-bail</dt> 
<dd>Abort all testing if a bail-out is encountered (default: on)</dd> 
<dt>--blib</dt> 
 
<dt>-b</dt> 
 
<dt>--no-blib</dt> 
<dd>(Default: include if it exists) Include 'blib/lib' and 'blib/arch' in your module path</dd> 
<dt>--cover</dt> 
 
<dt>--cover=-silent,1,+ignore,^t/,+ignore,^t2/,+ignore,^xt,+ignore,^test.pl</dt> 
 
<dt>--no-cover</dt> 
<dd>Use Devel::Cover to calculate test coverage. This disables forking. If no args are specified the following are used: -silent,1,+ignore,^t/,+ignore,^t2/,+ignore,^xt,+ignore,^test.pl</dd> 
<dt>--dump-depmap</dt> 
 
<dt>--no-dump-depmap</dt> 
<dd>When using staged preload, dump the depmap for each stage as json files</dd> 
<dt>--event-timeout SECONDS</dt> 
 
<dt>--et SECONDS</dt> 
 
<dt>--no-event-timeout</dt> 
<dd>Kill test if no output is received within timeout period. (Default: 60 seconds). Add the &quot;# HARNESS-NO-TIMEOUT&quot; comment to the top of a test file to disable timeouts on a per-test basis. This prevents a hung test from running forever.</dd> 
<dt>--fail-on-resource-skip</dt> 
 
<dt>--no-fail-on-resource-skip</dt> 
<dd>Treat resource-skipped tests as failures instead of skips. When enabled, tests that would be skipped due to unavailable resources will be marked as failing.</dd> 
<dt>--include ARG</dt> 
 
<dt>--include=ARG</dt> 
 
<dt>-I ARG</dt> 
 
<dt>-I=ARG</dt> 
 
<dt>--no-include</dt> 
<dd>Add a directory to your include paths <p>Can be specified multiple times</p> </dd> 
<dt>--job-count 4</dt> 
 
<dt>--job-count 8:2</dt> 
 
<dt>--jobs 4</dt> 
 
<dt>--jobs 8:2</dt> 
 
<dt>-j4</dt> 
 
<dt>-j8:2</dt> 
 
<dt>--no-job-count</dt> 
<dd>Set the number of concurrent jobs to run. Add a :# if you also wish to designate multiple slots per test. 8:2 means 8 slots, but each test gets 2 slots, so 4 tests run concurrently. Tests can find their concurrency assignemnt in the &quot;T2_HARNESS_MY_JOB_CONCURRENCY&quot; environment variable. <p>Can also be set with the following environment variables: &quot;YATH_JOB_COUNT&quot;, &quot;T2_HARNESS_JOB_COUNT&quot;, &quot;HARNESS_JOB_COUNT&quot;</p> </dd> 
<dt>--lib</dt> 
 
<dt>-l</dt> 
 
<dt>--no-lib</dt> 
<dd>(Default: include if it exists) Include 'lib' in your module path</dd> 
<dt>--nytprof</dt> 
 
<dt>--no-nytprof</dt> 
<dd>Use Devel::NYTProf on tests. This will set addpid=1 for you. This works with or without fork.</dd> 
<dt>--post-exit-timeout SECONDS</dt> 
 
<dt>--pet SECONDS</dt> 
 
<dt>--no-post-exit-timeout</dt> 
<dd>Stop waiting post-exit after the timeout period. (Default: 15 seconds) Some tests fork and allow the parent to exit before writing all their output. If Test2::Harness detects an incomplete plan after the test exits it will monitor for more events until the timeout period. Add the &quot;# HARNESS-NO-TIMEOUT&quot; comment to the top of a test file to disable timeouts on a per-test basis.</dd> 
<dt>--preload-threshold ARG</dt> 
 
<dt>--preload-threshold=ARG</dt> 
 
<dt>--Pt ARG</dt> 
 
<dt>--Pt=ARG</dt> 
 
<dt>-W ARG</dt> 
 
<dt>-W=ARG</dt> 
 
<dt>--no-preload-threshold</dt> 
<dd>Only do preload if at least N tests are going to be run. In some cases a full preload takes longer than simply running the tests, this lets you specify a minimum number of test jobs that will be run for preload to happen. This has no effect for a persistent runner. The default is 0, and it means always preload.</dd> 
<dt>--preloads ARG</dt> 
 
<dt>--preloads=ARG</dt> 
 
<dt>--preload ARG</dt> 
 
<dt>--preload=ARG</dt> 
 
<dt>-P ARG</dt> 
 
<dt>-P=ARG</dt> 
 
<dt>--no-preloads</dt> 
<dd>Preload a module before running tests <p>Can be specified multiple times</p> </dd> 
<dt>--resource-timeout SECONDS</dt> 
 
<dt>--rt SECONDS</dt> 
 
<dt>--no-resource-timeout</dt> 
<dd>Abort the test run if no tests have been able to start for SECONDS seconds while there are pending tests and none running. This is useful when a resource class is broken and always claims a resource will become available, preventing yath from ever finishing. (Default: 0, meaning no timeout)</dd> 
<dt>--resource Port</dt> 
 
<dt>--resource +Test2::Harness::Runner::Resource::Port</dt> 
 
<dt>-R Port</dt> 
 
<dt>--no-resource</dt> 
<dd>Use a resource module to assign resource assignments to individual tests <p>Can be specified multiple times</p> </dd> 
<dt>--runner-id ARG</dt> 
 
<dt>--runner-id=ARG</dt> 
 
<dt>--no-runner-id</dt> 
<dd>Runner ID (usually a generated uuid)</dd> 
<dt>--shared-jobs-config .sharedjobslots.yml</dt> 
 
<dt>--shared-jobs-config relative/path/.sharedjobslots.yml</dt> 
 
<dt>--shared-jobs-config /absolute/path/.sharedjobslots.yml</dt> 
 
<dt>--no-shared-jobs-config</dt> 
<dd>Where to look for a shared slot config file. If a filename with no path is provided yath will search the current and all parent directories for the name.</dd> 
<dt>--slots-per-job 2</dt> 
 
<dt>-x2</dt> 
 
<dt>--no-slots-per-job</dt> 
<dd>This sets the number of slots each job will use (default 1). This is normally set by the ':#' in '-j#:#'. <p>Can also be set with the following environment variables: &quot;T2_HARNESS_JOB_CONCURRENCY&quot;</p> </dd> 
<dt>--switch ARG</dt> 
 
<dt>--switch=ARG</dt> 
 
<dt>-S ARG</dt> 
 
<dt>-S=ARG</dt> 
 
<dt>--no-switch</dt> 
<dd>Pass the specified switch to perl for each test. This is not compatible with preload. <p>Can be specified multiple times</p> </dd> 
<dt>--tlib</dt> 
 
<dt>--no-tlib</dt> 
<dd>(Default: off) Include 't/lib' in your module path</dd> 
<dt>--unsafe-inc</dt> 
 
<dt>--no-unsafe-inc</dt> 
<dd>perl is removing '.' from @INC as a security concern. This option keeps things from breaking for now. <p>Can also be set with the following environment variables: &quot;PERL_USE_UNSAFE_INC&quot;</p> </dd> 
<dt>--use-fork</dt> 
 
<dt>--fork</dt> 
 
<dt>--no-use-fork</dt> 
<dd>(default: on, except on windows) Normally tests are run by forking, which allows for features like preloading. This will turn off the behavior globally (which is not compatible with preloading). This is slower, it is better to tag misbehaving tests with the '# HARNESS-NO-PRELOAD' comment in their header to disable forking only for those tests. <p>Can also be set with the following environment variables: &quot;!T2_NO_FORK&quot;, &quot;T2_HARNESS_FORK&quot;, &quot;!T2_HARNESS_NO_FORK&quot;, &quot;YATH_FORK&quot;, &quot;!YATH_NO_FORK&quot;</p> </dd> 
<dt>--use-timeout</dt> 
 
<dt>--timeout</dt> 
 
<dt>--no-use-timeout</dt> 
<dd>(default: on) Enable/disable timeouts</dd>
</dl>
<p><i>Workspace Options</i></p>
<dl> 
<dt>--clear</dt> 
 
<dt>-C</dt> 
 
<dt>--no-clear</dt> 
<dd>Clear the work directory if it is not already empty</dd> 
<dt>--tmp-dir ARG</dt> 
 
<dt>--tmp-dir=ARG</dt> 
 
<dt>--tmpdir ARG</dt> 
 
<dt>--tmpdir=ARG</dt> 
 
<dt>-t ARG</dt> 
 
<dt>-t=ARG</dt> 
 
<dt>--no-tmp-dir</dt> 
<dd>Use a specific temp directory (Default: use system temp dir) <p>Can also be set with the following environment variables: &quot;T2_HARNESS_TEMP_DIR&quot;, &quot;YATH_TEMP_DIR&quot;, &quot;TMPDIR&quot;, &quot;TEMPDIR&quot;, &quot;TMP_DIR&quot;, &quot;TEMP_DIR&quot;</p> </dd> 
<dt>--workdir ARG</dt> 
 
<dt>--workdir=ARG</dt> 
 
<dt>-w ARG</dt> 
 
<dt>-w=ARG</dt> 
 
<dt>--no-workdir</dt> 
<dd>Set the work directory (Default: new temp directory) <p>Can also be set with the following environment variables: &quot;T2_WORKDIR&quot;, &quot;YATH_WORKDIR&quot;</p> </dd>
</dl>
<p><i>YathUI Options</i></p>
<dl> 
<dt>--yathui-api-key ARG</dt> 
 
<dt>--yathui-api-key=ARG</dt> 
 
<dt>--no-yathui-api-key</dt> 
<dd>Yath-UI API key. This is not necessary if your Yath-UI instance is set to single-user</dd> 
<dt>--yathui-coverage</dt> 
 
<dt>--no-yathui-coverage</dt> 
<dd>Poll coverage data from Yath-UI to determine what tests should be run for changed files</dd> 
<dt>--yathui-durations</dt> 
 
<dt>--no-yathui-durations</dt> 
<dd>Poll duration data from Yath-UI to help order tests efficiently</dd> 
<dt>--yathui-grace</dt> 
 
<dt>--no-yathui-grace</dt> 
<dd>If yath cannot connect to yath-ui it normally throws an error, use this to make it fail gracefully. You get a warning, but things keep going.</dd> 
<dt>--yathui-long-duration 10</dt> 
 
<dt>--no-yathui-long-duration</dt> 
<dd>Minimum duration length (seconds) before a test goes from MEDIUM to LONG</dd> 
<dt>--yathui-medium-duration 5</dt> 
 
<dt>--no-yathui-medium-duration</dt> 
<dd>Minimum duration length (seconds) before a test goes from SHORT to MEDIUM</dd> 
<dt>--yathui-mode summary</dt> 
 
<dt>--yathui-mode qvf</dt> 
 
<dt>--yathui-mode qvfd</dt> 
 
<dt>--yathui-mode complete</dt> 
 
<dt>--no-yathui-mode</dt> 
<dd>Set the upload mode (default 'qvfd')</dd> 
<dt>--yathui-project ARG</dt> 
 
<dt>--yathui-project=ARG</dt> 
 
<dt>--no-yathui-project</dt> 
<dd>The Yath-UI project for your test results</dd> 
<dt>--yathui-retry</dt> 
 
<dt>--no-yathui-retry</dt> 
<dd>How many times to try an operation before giving up <p>Can be specified multiple times</p> </dd> 
<dt>--yathui-upload</dt> 
 
<dt>--no-yathui-upload</dt> 
<dd>Upload the log to Yath-UI</dd> 
<dt>--yathui-url http://my-yath-ui.com/...</dt> 
 
<dt>--uri http://my-yath-ui.com/...</dt> 
 
<dt>--no-yathui-url</dt> 
<dd>Yath-UI url</dd>
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2026 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
