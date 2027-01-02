---
title: "Term::Slang(3)"
name: "term-slang"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-slang/"
description: "Term::Slang – Interface to the S-Lang terminal library."
---

<p>Term::Slang – Interface to the S-Lang terminal library.</p> <h2>SYNOPSIS</h2>
<pre><code>use Term::Slang qw(:all);
SLtt_get_terminfo(); SLang_init_tty(-1,0,1);
SLsig_block_signals();
SLsmg_init_smg;
SLsig_unblock_signals();
SLkp_init();</code></pre><h2>DESCRIPTION</h2>
<p>Please see the S-Lang API documentation.</p> <h2>AUTHOR</h2>
<p>Daniel Sully &lt;daniel-cpan-slang@electricrain.com&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>slang</b>(1), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1)</p>
