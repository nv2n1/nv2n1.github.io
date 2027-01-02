---
title: "Log::Handler::Output::Email(3)"
name: "log-handler-output-email"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-handler-output-email/"
description: "Log::Handler::Output::Email – Log messages as email (via Net::SMTP)."
---

<p>Log::Handler::Output::Email – Log messages as email (via Net::SMTP).</p> <h2>SYNOPSIS</h2>
<pre><code>    use Log::Handler::Output::Email;
    my $email = Log::Handler::Output::Email-&gt;new(
        host     =&gt; "mx.bar.example",
        hello    =&gt; "EHLO my.domain.example",
        timeout  =&gt; 120,
        debug    =&gt; 0,
        from     =&gt; 'bar@foo.example',
        to       =&gt; 'foo@bar.example',
        subject  =&gt; "your subject",
        buffer   =&gt; 0
    );
    $email-&gt;log(message =&gt; $message);</code></pre><h2>DESCRIPTION</h2>
<p>With this output module it's possible to log messages via email and it used Net::SMTP to do it. The date for the email is generated with &quot;Email::Date::format_date&quot;.</p>
<p>Net::SMTP is from Graham Barr and it does it's job very well.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>Call &quot;new()&quot; to create a new Log::Handler::Output::Email object.</p>
<p>The following opts are possible:</p>
<dl> 
<dt><b>host</b></dt> 
<dd>With this option you has to define the SMTP host to connect to.  <pre>    host =&gt; &quot;mx.host.com&quot;
    # or
    host =&gt; [ &quot;mx.host.example&quot;, &quot;mx.host-backup.example&quot; ]
    </pre> </dd> 
<dt><b>hello</b></dt> 
<dd>Identify yourself with a HELO. The default is set to &quot;EHLO BELO&quot;.</dd> 
<dt><b>timeout</b></dt> 
<dd>With this option you can set the maximum time in seconds to wait for a response from the SMTP server. The default is set to 120 seconds.</dd> 
<dt><b>from</b></dt> 
<dd>The sender address (MAIL FROM).</dd> 
<dt><b>to</b></dt> 
<dd>The receipient address (RCPT TO). <p>Additional options are <b>cc</b> and <b>bcc</b>.</p> </dd> 
<dt><b>subject</b></dt> 
<dd>The subject of the mail. <p>The default subject is &quot;Log message from $progname&quot;.</p> </dd> 
<dt><b>buffer</b></dt> 
<dd>This opts exists only for security. The thing is that it would be very bad if something wents wrong in your program and hundreds of mails would be send. For this reason you can set a buffer to take care. <p>With the buffer you can set the maximum size of the buffer in lines. If you set</p>  <pre>    buffer =&gt; 10
    </pre> <p>then 10 messages would be buffered. Set &quot;buffer&quot; to 0 if you want to disable the buffer.</p> <p>The default buffer size is set to 20.</p> </dd> 
<dt><b>debug</b></dt> 
<dd>With this option it's possible to enable debugging. The information can be intercepted with $SIG{__WARN__}.</dd>
</dl> <h3><b>log()</b></h3>
<p>Call &quot;log()&quot; if you want to log a message as email.</p>
<p>If you set a buffer size then the message will be pushed into the buffer first.</p>
<p>Example:</p>

<pre>    $email-&gt;log(message =&gt; &quot;this message will be mailed&quot;);
</pre>
<p>If you pass the level then its placed into the subject:</p>

<pre>    $email-&gt;log(message =&gt; &quot;foo&quot;, level =&gt; &quot;INFO&quot;);
    $email-&gt;log(message =&gt; &quot;bar&quot;, level =&gt; &quot;ERROR&quot;);
    $email-&gt;log(message =&gt; &quot;baz&quot;, level =&gt; &quot;DEBUG&quot;);
</pre>
<p>The lowest level is used:</p>

<pre>    Subject: ERROR: ...
</pre>
<p>You can pass the level with &quot;Log::Handler&quot; by setting</p>

<pre>    message_pattern =&gt; '%L'
</pre> <h3><b>flush()</b></h3>
<p>Call &quot;flush()&quot; if you want to flush the buffered lines.</p> <h3><b>sendmail()</b></h3>
<p>Call &quot;sendmail()&quot; if you want to send an email.</p>
<p>The difference to &quot;log()&quot; is that the message won't be buffered.</p> <h3><b>validate()</b></h3>
<p>Validate a configuration.</p> <h3><b>reload()</b></h3>
<p>Reload with a new configuration.</p> <h3><b>errstr()</b></h3>
<p>This function returns the last error message.</p> <h2>DESTROY</h2>
<p>&quot;DESTROY&quot; is defined and called &quot;flush()&quot;.</p> <h2>PREREQUISITES</h2>
<pre>    Carp
    Email::Date
    Net::SMTP
    Params::Validate
</pre> <h2>EXPORTS</h2>
<p>No exports.</p> <h2>REPORT BUGS</h2>
<p>Please report all bugs to &lt;jschulz.cpan(at)bloonix.de&gt;.</p>
<p>If you send me a mail then add Log::Handler into the subject.</p> <h2>AUTHOR</h2>
<p>Jonny Schulz &lt;jschulz.cpan(at)bloonix.de&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2009 by Jonny Schulz. All rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
