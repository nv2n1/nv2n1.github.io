---
title: "Email::Sender(3)"
name: "email-sender"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender/"
description: "Email::Sender – a library for sending email"
---

<p>Email::Sender – a library for sending email</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>SYNOPSIS</h2>
<pre><code>  my $message = Email::MIME-&gt;create( ... );
  # produce an Email::Abstract compatible message object,
  # e.g. produced by Email::Simple, Email::MIME, Email::Stuff
  use Email::Sender::Simple qw(sendmail);
  use Email::Sender::Transport::SMTP qw();
  use Try::Tiny;
  try {
    sendmail(
      $message,
      {
        from =&gt; $SMTP_ENVELOPE_FROM_ADDRESS,
        transport =&gt; Email::Sender::Transport::SMTP-&gt;new({
            host =&gt; $SMTP_HOSTNAME,
            port =&gt; $SMTP_PORT,
        })
      }
    );
  } catch {
      warn "sending failed: $_";
  };</code></pre><h2>OVERVIEW</h2>
<p>Email::Sender replaces the old and sometimes problematic Email::Send library, which did a decent job at handling very simple email sending tasks, but was not suitable for serious use, for a variety of reasons.</p>
<p>Most users will be able to use Email::Sender::Simple to send mail. Users with more specific needs should look at the available Email::Sender::Transport classes.</p>
<p>Documentation may be found in Email::Sender::Manual, and new users should start with Email::Sender::Manual::QuickStart.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>IMPLEMENTING</h2>
<p>Email::Sender itself is a Moo role. Any class that implements Email::Sender is required to provide a method called &quot;send&quot;. This method should accept any input that can be understood by Email::Abstract, followed by a hashref containing &quot;to&quot; and &quot;from&quot; arguments to be used as the envelope. The method should return an Email::Sender::Success object on success or throw an Email::Sender::Failure on failure.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Alex Efros &lt;powerman@powerman.name&gt;</li> <li>Aristotle Pagaltzis &lt;pagaltzis@gmx.de&gt;</li> <li>Bernhard Graf &lt;augensalat@gmail.com&gt;</li> <li>Christian Walde &lt;walde.christian@googlemail.com&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>David Steinbrunner &lt;dsteinbrunner@pobox.com&gt;</li> <li>Erik Huelsmann &lt;ehuels@gmail.com&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>HIROSE Masaaki &lt;hirose31@gmail.com&gt;</li> <li>James E Keenan &lt;jkeenan@cpan.org&gt;</li> <li>Justin Hunter &lt;justin.d.hunter@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Kenichi Ishigaki &lt;ishigaki@cpan.org&gt;</li> <li>kga &lt;watrty@gmail.com&gt;</li> <li>Kris Matthews &lt;kris@tigerlms.com&gt;</li> <li>Marc Bradshaw &lt;marc@marcbradshaw.net&gt;</li> <li>Ricardo Signes &lt;rjbs@semiotic.systems&gt;</li> <li>Ricardo Signes &lt;rjbs@users.noreply.github.com&gt;</li> <li>Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;</li> <li>William Blunn &lt;zgpmax@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
