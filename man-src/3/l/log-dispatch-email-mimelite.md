---
title: "Log::Dispatch::Email::MIMELite(3)"
name: "log-dispatch-email-mimelite"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-dispatch-email-mimelite/"
description: "Log::Dispatch::Email::MIMELite – Subclass of Log::Dispatch::Email that uses the MIME::Lite module"
---

<p>Log::Dispatch::Email::MIMELite – Subclass of Log::Dispatch::Email that uses the MIME::Lite module</p> <h2>VERSION</h2>
<p>version 2.71</p> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Dispatch;
  my $log = Log::Dispatch-&gt;new(
      outputs =&gt; [
          [
              'Email::MIMELite',
              min_level =&gt; 'emerg',
              to        =&gt; [qw( foo@example.com bar@example.org )],
              subject   =&gt; 'Big error!'
          ]
      ],
  );
  $log-&gt;emerg("Something bad is happening");</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of Log::Dispatch::Email that implements the send_email method using the MIME::Lite module.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Log-Dispatch/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Log-Dispatch can be found at &lt;https://github.com/houseabsolute/Log-Dispatch&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2023 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
