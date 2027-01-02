---
title: "Test2::Harness::Runner::Job(3)"
name: "test2-harness-runner-job"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner-job/"
description: "Test2::Harness::Runner::Job – Representation of a test job."
---

<p>Test2::Harness::Runner::Job – Representation of a test job.</p> <h2>DESCRIPTION</h2>
<p>This module takes all the data from a test file queue item, a run, and runner settings, and mashes them together to figure out what is actually needed to run a job.</p> <h2>METHODS</h2>
<p>Note, this object subclasses Test2::Harness::IPC::Process.</p>
<dl> 
<dt>$arrayref = $job-&gt;args</dt> 
<dd>Get the arguments for the test either formt he queue item, or from the run.</dd> 
<dt>$path = $job-&gt;bail_file</dt> 
<dd>Path to the events-file used in case of a bail-out</dd> 
<dt>$bool = $job-&gt;bailed_out</dt> 
<dd>True if the test job bailed out.</dd> 
<dt>$cat $job-&gt;category</dt> 
<dd>Process category, always 'job' unless overriden in a subclass.</dd> 
<dt>$path = $job-&gt;ch_dir</dt> 
<dd>If this job first requires a change in directory before running, this will return the path.</dd> 
<dt>@list = $job-&gt;cli_includes</dt> 
<dd>List of includes for a command line launch of this job.</dd> 
<dt>@list = $job-&gt;cli_options</dt> 
<dd>List of options for a command line launch of this job.</dd> 
<dt>$hashref = $job-&gt;env_vars</dt> 
<dd>Get environment variables to set when launching this job.</dd> 
<dt>$path = $job-&gt;out_file</dt> 
<dd>File to which all STDOUT for the job will be written.</dd> 
<dt>$path = $job-&gt;err_file</dt> 
<dd>File to which all STDERR for the job will be written.</dd> 
<dt>$path = $job-&gt;et_file</dt> 
<dd>File to which event timeout notifications will be written.</dd> 
<dt>$path = $job-&gt;pet_file</dt> 
<dd>File to which post exit timeout events will be written.</dd> 
<dt>$path = $job-&gt;event_dir</dt> 
<dd>Directory to which Test2::Formatter::Stream events will be written.</dd> 
<dt>$time = $job-&gt;event_timeout</dt> 
<dd>Event timeout specification, if any, first from test queue item, then from runner.</dd> 
<dt>$time = $job-&gt;post_exit_timeout</dt> 
<dd>Post exit timeout specification, if any, first from test queue item, then from runner.</dd> 
<dt>$bool = $job-&gt;event_uuids</dt> 
<dd>Use Test2::Plugin::UUID inside the test.</dd> 
<dt>$path = $job-&gt;file</dt> 
<dd>Test file the job will be running.</dd> 
<dt>$coderef = $job-&gt;fork_callback</dt> 
<dd>If the job is to be launched via fork, use this callback.</dd> 
<dt>$path = $job-&gt;in_file</dt> 
<dd>File containing STDIN to be provided to the test.</dd> 
<dt>@list = $job-&gt;includes</dt> 
<dd>Paths to add to @INC for the test.</dd> 
<dt>$bool = $job-&gt;io_events</dt> 
<dd>True if Test2::Plugin::IOEvents should be used.</dd> 
<dt>$int = $job-&gt;is_try</dt> 
<dd>This starts at 0 and will be incremented for every retry of the job.</dd> 
<dt>$path = $job-&gt;job_dir</dt> 
<dd>Temporary directory housing all files related to this job when it runs.</dd> 
<dt>$uuid = $job-&gt;job_id</dt> 
<dd>UUID for this job.</dd> 
<dt>@list = $job-&gt;load</dt> 
<dd>Modules to load when starting this job.</dd> 
<dt>@list = $job-&gt;load_import</dt> 
<dd>Modules to load and import when starting this job.</dd> 
<dt>$bool = $job-&gt;mem_usage</dt> 
<dd>True if the Test2::Plugin::MemUsage plugin should be used.</dd> 
<dt>$path = $job-&gt;run_file</dt> 
<dd>Usually the same as rel_file, but you can specify an alternative file to actually run.</dd> 
<dt>$path = $job-&gt;rel_file</dt> 
<dd>Relative path to the file.</dd> 
<dt>$int = $job-&gt;retry</dt> 
<dd>How many times the test should be retried if it fails.</dd> 
<dt>$bool = $job-&gt;retry_isolated</dt> 
<dd>True if the test should be retried in isolation if it fails.</dd> 
<dt>$run = $job-&gt;run</dt> 
<dd>The Test2::Harness::Runner::Run instance.</dd> 
<dt>$path = $job-&gt;run_dir</dt> 
<dd>Path to the temporary directory housing all the data about the run.</dd> 
<dt>$runner = $job-&gt;runner</dt> 
<dd>The Test2::Harness::Runner instance.</dd> 
<dt>@list = $job-&gt;runner_includes</dt> 
<dd>Search path includes provided directly by the runner.</dd> 
<dt>$settings = $job-&gt;settings</dt> 
<dd>The Test2::Harness::Settings instance.</dd> 
<dt>$bool = $job-&gt;smoke</dt> 
<dd>True if the test is a priority smoke test.</dd> 
<dt>$hashref = $job-&gt;spawn_params</dt> 
<dd>Parameters for run_cmd() in Test2::Harness::Util::IPC when launching this job. If the task has a &quot;resource_skip&quot; set (indicating permanently unavailable resources), the command will emit TAP to skip the test. When the &quot;--fail-on-resource-skip&quot; runner option is enabled, the command will instead emit a TAP test failure.</dd> 
<dt>@list = $job-&gt;switches</dt> 
<dd>Command line switches for perl when running this test.</dd> 
<dt>$hashref = $job-&gt;task</dt> 
<dd>Task data from the queue.</dd> 
<dt>$path = $job-&gt;tmp_dir</dt> 
<dd>Temp dir created specifically for this job.</dd> 
<dt>$bool = $job-&gt;unsafe_inc</dt> 
<dd>True if '.' should be added to @INC.</dd> 
<dt>$bool = $job-&gt;use_fork</dt> 
<dd>True if this job should be launched via fork.</dd> 
<dt>$bool = $job-&gt;use_stream</dt> 
<dd>True if this job should use Test2::Formatter::Stream.</dd> 
<dt>$bool = $job-&gt;use_timeout</dt> 
<dd>True if this job should timeout due to lack of activity.</dd> 
<dt>$bool = $job-&gt;use_w_switch</dt> 
<dd>True if the &quot;-w&quot; switch should be used for this test.</dd>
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
