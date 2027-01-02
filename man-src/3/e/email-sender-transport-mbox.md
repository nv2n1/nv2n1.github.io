---
title: "Email::Sender::Transport::Mbox(3)"
name: "email-sender-transport-mbox"
section: "3"
letter: "e"
url: "/docs/linux/man/3-email-sender-transport-mbox/"
description: "Email::Sender::Transport::Mbox – deliver mail to an mbox on disk"
---

<p>Email::Sender::Transport::Mbox – deliver mail to an mbox on disk</p> <h2>VERSION</h2>
<p>version 2.601</p> <h2>DESCRIPTION</h2>
<p>This transport delivers into an mbox. The mbox file may be given by the <i>filename</i> argument to the constructor, and defaults to <i>mbox</i>.</p>
<p>The transport <i>currently</i> assumes that the mbox is in <i>mboxo</i> format, but this may change or be configurable in the future.</p> <h2>PERL VERSION</h2>
<p>This library should run on perls released even a long time ago. It should work on any version of perl released in the last five years.</p>
<p>Although it may work on older versions of perl, no guarantee is made that the minimum required version will not be increased. The version may be increased for any reason, and there is no promise that patches will be accepted to lower the minimum required perl.</p> <h2>AUTHOR</h2>
<p>Ricardo Signes &lt;cpan@semiotic.systems&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Ricardo Signes.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
