---
title: "Log::Handler::Output::Sendmail(3)"
name: "log-handler-output-sendmail"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-sendmail/"
description: "Log::Handler::Output::Sendmail – Log messages with sendmail."
---

<p>Log::Handler::Output::Sendmail – Log messages with sendmail.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::Sendmail;
    my $email = Log::Handler::Output::Sendmail-&gt;new(
        from    =&gt; 'bar@foo.example',
        to      =&gt; 'foo@bar.example',
        subject =&gt; 'your subject',
    );
    $email-&gt;log(message =&gt; $message);</code></pre><h2>DESCRIPTION</h2>
<p>With this output module it's possible to log messages via &quot;sendmail&quot;.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::Sendmail object.</p>
<p>The following options are possible:</p>
<dl> 
<dt><b>from</b></dt> 
<dd>The sender address (From).</dd> 
<dt><b>to</b></dt> 
<dd>The receipient address (To).</dd> 
<dt><b>cc</b></dt> 
<dd>Carbon Copy (Cc).</dd> 
<dt><b>bcc</b></dt> 
<dd>Blind Carbon Copy (Bcc)</dd> 
<dt><b>subject</b></dt> 
<dd>The subject of the mail.</dd> 
<dt><b>sender</b></dt> 
<dd>This option is identical with &quot;sendmail -f&quot;.</dd> 
<dt><b>header</b></dt> 
<dd>With this options it's possible to set your own header.  <pre>    my $email = Log::Handler::Output::Sendmail-&gt;new(
        from   =&gt; 'bar@foo.example',
        to     =&gt; 'foo@bar.example',
        header =&gt; 'Content-Type: text/plain; charset= UTF-8',
    );
    </pre> <p>Or</p>  <pre>    my $email = Log::Handler::Output::Sendmail-&gt;new(
        header =&gt; {
            From    =&gt; 'bar@foo.example',
            To      =&gt; 'foo@bar.example',
            Subject =&gt; 'my subject',
            'Content-Type' =&gt; text/plain; charset= UTF-8',
        }
    );
    </pre> <p>Or</p>  <pre>    my $email = Log::Handler::Output::Sendmail-&gt;new(
        header =&gt; [
            'From: bar@foo.example',
            'To: foo@bar.example',
            'Subject: my subject',
            'Content-Type: text/plain; charset= UTF-8',
        ]
    );
    </pre> </dd> 
<dt><b>sendmail</b></dt> 
<dd>The default is set to &quot;/usr/sbin/sendmail&quot;.</dd> 
<dt><b>params</b></dt> 
<dd>Parameters for &quot;sendmail&quot;. <p>The default is set to &quot;-t&quot;.</p> </dd> 
<dt><b>maxsize</b></dt> 
<dd>Set the maximum size of the buffer in bytes. <p>All messages will be buffered and if &quot;maxsize&quot; is exceeded the buffer is flushed and the messages will be send as email.</p> <p>The default is set to 1048576 bytes.</p> <p>Set 0 if you want no buffering and send a mail for each log message.</p> </dd> 
<dt><b>debug</b></dt> 
<dd>Set 1 if you want to enable debugging. <p>The messages can be fetched with $SIG{__WARN__}.</p> </dd>
</dl> <h3><b>log()</b></h3>
<p>Call &quot;log()&quot; if you want to log a message as email.</p>

<pre>    $email-&gt;log(message =&gt; &quot;this message will be mailed&quot;);
</pre>
<p>If you pass the level then its placed into the subject:</p>

<pre>    $email-&gt;log(message =&gt; &quot;foo&quot;, level =&gt; &quot;INFO&quot;);
    $email-&gt;log(message =&gt; &quot;bar&quot;, level =&gt; &quot;ERROR&quot;);
    $email-&gt;log(message =&gt; &quot;baz&quot;, level =&gt; &quot;DEBUG&quot;);
</pre>
<p>The lowest level is used:</p>

<pre>    Subject: ERROR ...
</pre>
<p>You can pass the level with &quot;Log::Handler&quot; by setting</p>

<pre>    message_pattern =&gt; '%L'
</pre> <h3><b>flush()</b></h3>
<p>Call &quot;flush()&quot; if you want to flush the buffered messages.</p> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>This function returns the last error message.</p> <h2>DESTROY</h2>
<p>&quot;DESTROY&quot; is defined and called &quot;flush()&quot;.</p> <h2>PREREQUISITES</h2>
<pre>    Carp
    Params::Validate
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
