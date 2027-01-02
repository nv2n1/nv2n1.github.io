---
title: "Log::Handler::Plugin::Config::General(3)"
name: "log-handler-plugin-config-general"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-plugin-config-general/"
description: "Log::Handler::Plugin::Config::General – Config loader for Config::General."
---

<p>Log::Handler::Plugin::Config::General – Config loader for Config::General.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Plugin::Config::General;
    my $config = Log::Handler::Plugin::Config::General-&gt;get_config( $config_file );</code></pre><h2>ROUTINES</h2> <h3><b>get_config()</b></h3>
<p>Expect the config file name and returns the config as a reference.</p> <h2>CONFIG STYLE</h2>
<pre>    &lt;file&gt;
        &lt;mylog&gt;
            fileopen = 1
            reopen = 1
            permissions = 0640
            maxlevel = info
            mode = append
            timeformat = %b %d %H:%M:%S
            debug_mode = 2
            filename = example.log
            minlevel = warn
            message_layout = %T %H[%P] [%L] %S: %m
            newline = 1
        &lt;/mylog&gt;
    &lt;/file&gt;
</pre> <h2>PREREQUISITES</h2>
<pre>    Config::General
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
