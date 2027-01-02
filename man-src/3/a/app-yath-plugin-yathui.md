---
title: "App::Yath::Plugin::YathUI(3)"
name: "app-yath-plugin-yathui"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-plugin-yathui/"
description: "App::Yath::Plugin::YathUI – Plugin to interact with a YathUI server"
---

<p>App::Yath::Plugin::YathUI – Plugin to interact with a YathUI server</p> <h2>DESCRIPTION</h2>
<p>If you have a Yath-UI Test2::Harness::UI server, you can use this module to have yath automatically upload logs or retrieve durations data</p> <h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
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
<p>Copyright 2020 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
