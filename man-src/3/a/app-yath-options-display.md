---
title: "App::Yath::Options::Display(3)"
name: "app-yath-options-display"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-display/"
description: "App::Yath::Options::Display – Display options for Yath."
---

<p>App::Yath::Options::Display – Display options for Yath.</p> <h2>DESCRIPTION</h2>
<p>This is where display options are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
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
