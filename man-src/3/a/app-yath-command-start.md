---
title: "App::Yath::Command::start(3)"
name: "app-yath-command-start"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-command-start/"
description: "App::Yath::Command::start – Start the persistent test runner"
---

<p>App::Yath::Command::start – Start the persistent test runner</p> <h2>DESCRIPTION</h2>
<p>This command is used to start a persistant instance of yath. A persistant instance is useful because it allows you to preload modules in advance, reducing start time for any tests you decide to run as you work.</p>
<p>A running instance will watch for changes to any preloaded files, and restart itself if anything changes. Changed files are blacklisted for subsequent reloads so that reloading is not a frequent occurence when editing the same file over and over again.</p> <h2>USAGE</h2>
<pre>    $ yath [YATH OPTIONS] start [COMMAND OPTIONS]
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
</dl>
<p><i>Persistent Runner Options</i></p>
<dl> 
<dt>--quiet</dt> 
 
<dt>-q</dt> 
 
<dt>--no-quiet</dt> 
<dd>Be very quiet. <p>Can be specified multiple times</p> </dd> 
<dt>--reload</dt> 
 
<dt>-r</dt> 
 
<dt>--no-reload</dt> 
<dd>Attempt to reload modified modules in-place, restarting entire stages only when necessary.</dd> 
<dt>--restrict-reload</dt> 
 
<dt>--restrict-reload=path</dt> 
 
<dt>--no-restrict-reload</dt> 
<dd>Only reload modules under the specified path, if no path is specified look at anything under the .yath.rc path, or the current working directory. <p>Can be specified multiple times</p> </dd>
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
<dt>--daemon</dt> 
 
<dt>--no-daemon</dt> 
<dd>Start the runner as a daemon (Default: True)</dd> 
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
