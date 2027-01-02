---
title: "Log::Handler::Output::Screen(3)"
name: "log-handler-output-screen"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-screen/"
description: "Log::Handler::Output::Screen – Log messages to the screen."
---

<p>Log::Handler::Output::Screen – Log messages to the screen.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::Screen;
    my $screen = Log::Handler::Output::Screen-&gt;new(
        log_to =&gt; "STDERR",
        dump   =&gt; 1,
    );
    $screen-&gt;log($message);</code></pre><h2>DESCRIPTION</h2>
<p>This output module makes it possible to log messages to your screen.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::Screen object.</p>
<p>The following options are possible:</p>
<dl> 
<dt><b>log_to</b></dt> 
<dd>Where do you want to log? Possible is: STDOUT, STDERR and WARN. <p>WARN means to call &quot;warn()&quot;.</p> <p>The default is STDOUT.</p> </dd> 
<dt><b>dump</b></dt> 
<dd>Set this option to 1 if you want that the message will be dumped with &quot;Data::Dumper&quot; to the screen.</dd> 
<dt><b>utf8</b>, <b>utf-8</b></dt> 
<dd>Set utf8 or utf-8 on STDOUT or STDERR. It depends on the parameter <b>log_to</b>.  <pre>    utf8   =  binmode, $fh, &quot;:utf8&quot;;
    utf-8  =  binmode, $fh, &quot;encoding(utf-8)&quot;;
    </pre> <p>Yes, there is a difference.</p> <p>&lt;http://perldoc.perl.org/perldiag.html#Malformed-UTF-8-character-(%25s)&gt;</p> <p>&lt;http://perldoc.perl.org/Encode.html#UTF-8-vs.-utf8-vs.-UTF8&gt;</p> </dd>
</dl> <h3><b>log()</b></h3>
<p>Call &quot;log()&quot; if you want to log a message to the screen.</p>
<p>Example:</p>

<pre>    $screen-&gt;log(&quot;this message goes to the screen&quot;);
</pre> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>This function returns the last error message.</p> <h2>PREREQUISITES</h2>
<pre>    Data::Dumper
    Params::Validate
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
