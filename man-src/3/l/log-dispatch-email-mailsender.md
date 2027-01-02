---
title: "Log::Dispatch::Email::MailSender(3)"
name: "log-dispatch-email-mailsender"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-email-mailsender/"
description: "Log::Dispatch::Email::MailSender – Subclass of Log::Dispatch::Email that uses the Mail::Sender module"
---

<p>Log::Dispatch::Email::MailSender – Subclass of Log::Dispatch::Email that uses the Mail::Sender module</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'Email::MailSender',
              min_level =&gt; 'emerg',
              to        =&gt; [qw( foo@example.com bar@example.org )],
              subject   =&gt; 'Big error!'
          ]
      ],
  );
  $log-&gt;emerg("Something bad is happening");</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Log::Dispatch::Email that implements the send_email method using the Mail::Sender module.</p> <h2>CONSTRUCTOR</h2>
<p>The constructor takes the following parameters in addition to the parameters documented in Log::Dispatch::Output and Log::Dispatch::Email:</p>
<ul> <li>smtp ($) <p>The smtp server to connect to. This defaults to &quot;localhost&quot;.</p> </li> <li>port ($) <p>The port to use when connecting. This defaults to 25.</p> </li> <li>auth ($) <p>Optional. The SMTP authentication protocol to use to login to the server. At the time of writing Mail::Sender only supports LOGIN, PLAIN, CRAM-MD5 and NTLM.</p> <p>Some protocols have module dependencies. CRAM-MD5 depends on Digest::HMAC_MD5 and NTLM on Authen::NTLM.</p> </li> <li>authid ($) <p>Optional. The username used to login to the server.</p> </li> <li>authpwd ($) <p>Optional. The password used to login to the server.</p> </li> <li>tls_required ($) <p>Optional. If you set this option to a true value, Mail::Sender will fail whenever it's unable to use TLS.</p> </li> <li>fake_from ($) <p>The From address that will be shown in headers. If not specified we use the value of from.</p> </li> <li>replyto ($) <p>The reply-to address.</p> </li>
</ul> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
