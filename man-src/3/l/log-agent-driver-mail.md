---
title: "Log::Agent::Driver::Mail(3)"
name: "log-agent-driver-mail"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-agent-driver-mail/"
description: "Log::Agent::Driver::Mail – email driver for Log::Agent"
---

<p>Log::Agent::Driver::Mail – email driver for Log::Agent</p> <h2>SYNOPSIS</h2>
<pre><code> use Log::Agent;
 require Log::Agent::Driver::Mail;
 my $driver = Log::Agent::Driver::Mail-&gt;make(
     -to      =&gt; 'oncall@example.org',
     -cc      =&gt; [ qw( noc@example.org admin@example,net ) ],
     -subject =&gt; "ALERT! ALERT!",
     -mailer  =&gt; [ 'smtp', Server =&gt; 'mail.example.net' ]
 );
 logconfig(-driver =&gt; $driver);</code></pre><h2>DESCRIPTION</h2>
<p>This driver maps the <b>logxxx()</b> calls to email messages. Each call generates a separate email message. The Mail::Mailer module is required.</p> <h2>CONSTRUCTOR</h2> <h3><b>make OPTIONS</b></h3>
<p>The OPTIONS argument is a hash with the following keys:</p>
<dl> 
<dt><b>-prefix</b></dt> 
<dd>An optional prefix for the message body.</dd> 
<dt><b>-to</b></dt> 
<dd>The destination addresses, may be a scalar containing a valid email address or a reference to an array of addresses.</dd> 
<dt><b>-reply_to</b></dt> 
<dd>The reply-to addresses, may be a scalar containing a valid email address or a reference to an array of addresses.</dd> 
<dt><b>-from</b></dt> 
<dd>The source address, must be a scalar containing a valid email address.</dd> 
<dt><b>-subject</b></dt> 
<dd>The subject line of the email message.</dd> 
<dt><b>-cc</b></dt> 
<dd>The carbon copy addresses, may be a scalar containing a valid email address or a reference to an array of addresses.</dd> 
<dt><b>-bcc</b></dt> 
<dd>The blind carbon copy addresses, may be a scalar containing a valid email address or a reference to an array of addresses.</dd> 
<dt><b>-priority</b></dt> 
<dd>The priority level for the email message. This is NOT related to the logging priority.</dd> 
<dt><b>-mailer</b></dt> 
<dd>A reference to an array containing the optional arguments to Mail::Mailer-&gt;<b>new()</b>. Generally, this can be omitted.</dd>
</dl> <h2>NOTES</h2>
<p>Thanks to Shirley Wang for the idea for this module.</p> <h2>AUTHOR</h2>
<p>Mark Rogaski &lt;mrogaski@pobox.com&gt;</p> <h2>LICENSE</h2>
<p>Copyright (C) 2002 Mark Rogaski; all rights reserved.</p>
<p>See <b>Log::Agent</b>(3) or the README file included with the distribution for license information.</p> <h2>SEE ALSO</h2>
<p>Mail::Mailer, <b>Log::Agent::Driver</b>(3), <b>Log::Agent</b>(3).</p>
