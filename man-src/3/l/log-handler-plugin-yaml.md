---
title: "Log::Handler::Plugin::YAML(3)"
name: "log-handler-plugin-yaml"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-plugin-yaml/"
description: "Log::Handler::Plugin::YAML – Config loader for YAML."
---

<p>Log::Handler::Plugin::YAML – Config loader for YAML.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Plugin::YAML;
    my $config = Log::Handler::Plugin::YAML-&gt;get_config( $config_file );</code></pre><h2>ROUTINES</h2> <h3><b>get_config()</b></h3>
<p>Expect the config file name and returns the config as a reference.</p> <h2>CONFIG STYLE</h2>
<pre>    ---
    file:
      mylog:
        debug_mode: 2
        filename: example.log
        fileopen: 1
        maxlevel: info
        minlevel: warn
        mode: append
        newline: 1
        permissions: 0640
        message_layout: %T %H[%P] [%L] %S: %m
        reopen: 1
        timeformat: %b %d %H:%M:%S
</pre> <h2>PREREQUISITES</h2>
<pre>    YAML
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
