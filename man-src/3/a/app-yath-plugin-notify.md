---
title: "App::Yath::Plugin::Notify(3)"
name: "app-yath-plugin-notify"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-yath-plugin-notify/"
description: "App::Yath::Plugin::Notify – Plugin to send email and/or slack notifications"
---

<p>App::Yath::Plugin::Notify – Plugin to send email and/or slack notifications</p> <h2>DESCRIPTION</h2>
<p>This plugin is used for sending email and/or slack notifications from yath.</p> <h2>SYNOPSIS</h2>
<h3>IN A TEST</h3><pre><code>    #!/usr/bin/perl
    use Test2::V0;
    # HARNESS-META owner author@example.com
    # HARNESS-META slack #slack_channel
    # HARNESS-META slack #slack_user</code></pre><p>You can use the "# HARNESS-META owner EMAIL_ADDRESS" to specify an "owner" email address. You can use the "# HARNESS-META slack USER/CHANNEL" to specify a slack user or channel that owns the test.</p><h3>RUNNING WITH NOTIFICATIONS ENABLED</h3><pre><code>    $ yath test -pNotify ...</code></pre><p>Also of note, most of the time you can just specify the notification options you want and the plugin will load as needed as long as "--no-scan-plugins" was not specified.</p><p>EMAIL</p><pre><code>    $ yath test --notify-email-owner --notify-email-from user@example.com --notify-email-fail fixer@example.com</code></pre><p>SLACK</p><p>A slack hooks url is always needed for slack to work.</p><pre><code>    $ yath test --notify-slack-url https://hooks.slack.com/... --notify-slack-fail '#foo' --notify-slack-owner</code></pre><h2>PROVIDED OPTIONS</h2> <h3>COMMAND OPTIONS</h3>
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
