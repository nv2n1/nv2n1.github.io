---
title: "Email::Sender::Transport(3)"
name: "email-sender-transport"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport/"
description: "Email::Sender::Transport – a role for email transports"
---

<p>Email::Sender::Transport – a role for email transports</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>Email::Sender::Transport is a Moo role to aid in writing classes used to send mail. For the most part, its behavior comes entirely from the role Email::Sender::Role::CommonSending, which it includes. The important difference is that Transports are often intended to be used by Email::Sender::Simple, and they provide two methods related to that purpose.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p>
<p>First, they provide an &quot;allow_partial_success&quot; method which returns true or false to indicate whether the transport will ever signal partial success.</p>
<p>Second, they provide an &quot;is_simple&quot; method, which returns true if the transport is suitable for use with Email::Sender::Simple. By default, this method returns the inverse of &quot;allow_partial_success&quot;.</p>
<p>It is <b>imperative</b> that these methods be accurate to prevent Email::Sender::Simple users from sending partially successful transmissions. Partial success is a complex case that almost all users will wish to avoid at all times.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
