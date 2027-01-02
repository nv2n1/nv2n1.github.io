---
title: "Email::Sender::Transport::SMTP::Persistent(3)"
name: "email-sender-transport-smtp-persistent"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-smtp-persistent/"
description: "Email::Sender::Transport::SMTP::Persistent – an SMTP client that stays online"
---

<p>Email::Sender::Transport::SMTP::Persistent – an SMTP client that stays online</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>The stock Email::Sender::Transport::SMTP reconnects each time it sends a message. This transport only reconnects when the existing connection fails.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>METHODS</h2> <h3>disconnect</h3>
<pre>  $transport-&gt;disconnect;
</pre>
<p>This method sends an SMTP QUIT command and destroys the SMTP client, if on exists and is connected.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
