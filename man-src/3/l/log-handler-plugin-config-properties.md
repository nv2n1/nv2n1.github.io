---
title: "Log::Handler::Plugin::Config::Properties(3)"
name: "log-handler-plugin-config-properties"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-plugin-config-properties/"
description: "Log::Handler::Plugin::Config::Properties – Config loader for Config::Properties."
---

<p>Log::Handler::Plugin::Config::Properties – Config loader for Config::Properties.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Plugin::Config::Properties;
    my $config = Log::Handler::Plugin::Config::Properties-&gt;get_config( $config_file );</code></pre><h2>ROUTINES</h2> <h3><b>get_config()</b></h3>
<p>Expect the config file name and returns the config as a reference.</p>
<p>The configuration uses full stops &quot;.&quot; as a delimiter.</p> <h2>CONFIG STYLE</h2>
<pre>    file.mylog.reopen = 1
    file.mylog.fileopen = 1
    file.mylog.maxlevel = info
    file.mylog.permissions = 0640
    file.mylog.mode = append
    file.mylog.timeformat = %b %d %H:%M:%S
    file.mylog.debug_mode = 2
    file.mylog.minlevel = warn
    file.mylog.filename = example.log
    file.mylog.newline = 1
    file.mylog.message_layout = %T %H[%P] [%L] %S: %m
</pre> <h2>PREREQUISITES</h2>
<pre>    Config::Properties
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
