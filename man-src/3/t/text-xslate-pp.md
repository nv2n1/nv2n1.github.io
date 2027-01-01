---
title: "Text::Xslate::PP(3)"
name: "text-xslate-pp"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-xslate-pp/"
description: "Text::Xslate::PP – Yet another Text::Xslate runtime in pure Perl"
---

<p>Text::Xslate::PP – Yet another Text::Xslate runtime in pure Perl</p> <h2>VERSION</h2>
<p>This document describes Text::Xslate::PP version v3.5.9.</p> <h2>DESCRIPTION</h2>
<p>This module implements a Text::Xslate runtime engine in pure Perl. Normally it will be loaded if it fails to load XS. So you do not need to use this module explicitly.</p>

<pre>    # Text::Xslate loads PP if needed
    use Text::Xslate;
    my $tx = Text::Xslate-&gt;new();
</pre>
<p>If you want to use Text::Xslate::PP, however, you can use it.</p>

<pre>    use Text::Xslate::PP;
    my $tx = Text::Xslate-&gt;new();
</pre>
<p>XS/PP mode might be switched with &quot;$ENV{XSLATE} = 'pp' or 'xs'&quot;.</p>
<p>&quot;$ENV{XSLATE} = 'pp=verbose' }&quot; may be useful for debugging.</p> <h2>SEE ALSO</h2>
<p>Text::Xslate</p>
<p>Text::Xslate::PP::Opcode</p> <h2>AUTHOR</h2>
<p>Text::Xslate::PP stuff is originally written by Makamaka Hannyaharamitu &lt;makamaka at cpan.org&gt;, and also maintained by Fuji, Goro (gfx).</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2010 by Makamaka Hannyaharamitu (makamaka).</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
