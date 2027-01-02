---
title: "Email::Sender::Transport::Failable(3)"
name: "email-sender-transport-failable"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-failable/"
description: "Email::Sender::Transport::Failable – a wrapper to makes things fail predictably"
---

<p>Email::Sender::Transport::Failable – a wrapper to makes things fail predictably</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>This transport extends Email::Sender::Transport::Wrapper, meaning that it must be created with a &quot;transport&quot; attribute of another Email::Sender::Transport. It will proxy all email sending to that transport, but only after first deciding if it should fail.</p>
<p>It does this by calling each coderef in its &quot;failure_conditions&quot; attribute, which must be an arrayref of code references. Each coderef will be called and will be passed the Failable transport, the Email::Abstract object, the envelope, and a reference to an array containing the rest of the arguments to &quot;send&quot;.</p>
<p>If any coderef returns a true value, the value will be used to signal failure.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
