---
title: "Email::Sender::Transport::Maildir(3)"
name: "email-sender-transport-maildir"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-maildir/"
description: "Email::Sender::Transport::Maildir – deliver mail to a maildir on disk"
---

<p>Email::Sender::Transport::Maildir – deliver mail to a maildir on disk</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>This transport delivers into a maildir. The maildir's location may be given as the <i>dir</i> argument to the constructor, and defaults to <i>Maildir</i> in the current directory (at the time of transport initialization).</p>
<p>If the directory does not exist, it will be created.</p>
<p>By default, three headers will be added:</p>

<pre> * X-Email-Sender-From - the envelope sender
 * X-Email-Sender-To   - the envelope recipients (one header per rcpt)
 * Lines               - the number of lines in the body
</pre>
<p>These can be controlled with the &quot;add_lines_header&quot; and &quot;add_envelope_headers&quot; constructor arguments.</p>
<p>The Email::Sender::Success object returned on success has a &quot;filename&quot; method that returns the filename to which the message was delivered.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
