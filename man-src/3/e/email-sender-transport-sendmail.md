---
title: "Email::Sender::Transport::Sendmail(3)"
name: "email-sender-transport-sendmail"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-sendmail/"
description: "Email::Sender::Transport::Sendmail – send mail via sendmail(1)"
---

<p>Email::Sender::Transport::Sendmail – send mail via <a href="/docs/linux/man/1-sendmail/">sendmail</a>(1)</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h3>DESCRIPTION</h3>
<p>This transport sends mail by piping it to the <i>sendmail</i> command. If the location of the <i>sendmail</i> command is not provided in the constructor (see below) then the library will look for an executable file called <i>sendmail</i> in the path.</p>
<p>To specify the location of sendmail:</p>

<pre>  my $sender = Email::Sender::Transport::Sendmail-&gt;new({ sendmail =&gt; $path });
</pre> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
