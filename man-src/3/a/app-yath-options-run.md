---
title: "App::Yath::Options::Run(3)"
name: "app-yath-options-run"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-options-run/"
description: "App::Yath::Options::Run – Run options for Yath."
---

<p>App::Yath::Options::Run – Run options for Yath.</p> <h2>DESCRIPTION</h2>
<p>This is where command lines options for a single test run are defined.</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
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
