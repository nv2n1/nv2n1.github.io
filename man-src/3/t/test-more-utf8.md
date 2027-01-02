---
title: "Test::More::UTF8(3)"
name: "test-more-utf8"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-more-utf8/"
description: "Test::More::UTF8 – Enhancing Test::More for UTF8-based projects"
---

<p>Test::More::UTF8 – Enhancing Test::More for UTF8-based projects</p> <h2>SYNOPSIS</h2>
<pre><code>        use Test::More;
        use Test::More::UTF8;
        # now we can easily use flagged strings without warnings like "Wide character in print ..."
        is("\x{410}","\x{420}"); # got a failure message without warnings</code></pre><h2>LIMITATIONS</h2>
<pre>        This module have reason only for perl 5.8 and higher
</pre> <h2>FEATURES</h2>
<p>This module also switch on by default utf8 pragma. To disable this, add &quot;-utf8&quot; option</p>

<pre>        use Test::More::UTF8 qw(-utf8);
</pre>
<p>By default binmode ':utf8' will be done on all output handles: failure_output, todo_output, output. It is possible to choose only some of them</p>

<pre>        use Test::More::UTF8 qw(failure); # enable :utf8 only on failure_output
        use Test::More::UTF8 qw(todo); # enable :utf8 only on todo_output
        use Test::More::UTF8 qw(out); # enable :utf8 only on output
</pre> <h2>AUTHOR</h2>
<p>Mons Anderson, &lt;mons@cpan.org&gt;</p> <h2>BUGS</h2>
<p>None known</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Mons Anderson, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
