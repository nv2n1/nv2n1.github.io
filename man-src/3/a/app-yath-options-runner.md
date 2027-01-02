---
title: "App::Yath::Options::Runner(3)"
name: "app-yath-options-runner"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-runner/"
description: "App::Yath::Options::Runner – Runner options for Yath."
---

<p>App::Yath::Options::Runner – Runner options for Yath.</p> <h2>DESCRIPTION</h2>
<p>This is where command line options for the runner are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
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
</dl> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
