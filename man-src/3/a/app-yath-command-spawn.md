---
title: "App::Yath::Command::spawn(3)"
name: "app-yath-command-spawn"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-command-spawn/"
description: "App::Yath::Command::spawn – Launch a perl script from the preloaded environment"
---

<p>App::Yath::Command::spawn – Launch a perl script from the preloaded environment</p> <h2>DESCRIPTION</h2>
<p>This will launch the specified script from the preloaded yath process.</p>
<p>NOTE: environment variables are not automatically passed to the spawned process. You must use -e or -E (see help) to specify what environment variables you care about.</p> <h2>USAGE</h2>
<pre>    $ yath [YATH OPTIONS] spawn [COMMAND OPTIONS]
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
</dl>
<p><i>spawn options</i></p>
<dl> 
<dt>--copy-env HOME</dt> 
 
<dt>--copy-env SHELL</dt> 
 
<dt>--copy-env /PERL_.*/i</dt> 
 
<dt>-e HOME</dt> 
 
<dt>-e SHELL</dt> 
 
<dt>-e /PERL_.*/i</dt> 
 
<dt>--no-copy-env</dt> 
<dd>Specify environment variables to pass along with their current values, can also use a regex <p>Can be specified multiple times</p> </dd> 
<dt>--env-var VAR=VAL</dt> 
 
<dt>-EVAR=VAL</dt> 
 
<dt>-E VAR=VAL</dt> 
 
<dt>--no-env-var</dt> 
<dd>Set environment variables for the spawn <p>Can be specified multiple times</p> </dd> 
<dt>--stage foo</dt> 
 
<dt>-s foo</dt> 
 
<dt>--no-stage</dt> 
<dd>Specify the stage to be used for launching the script</dd>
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
