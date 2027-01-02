---
title: "Sub::Prototype(3)"
name: "sub-prototype"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sub-prototype/"
description: "Sub::Prototype – Set a sub's prototype"
---

<p>Sub::Prototype – Set a sub's prototype</p> <h2>VERSION</h2>
<p>version 0.03</p> <h2>SYNOPSIS</h2>
<pre><code>    use Sub::Prototype;
    BEGIN {
        my $code = sub { ... };
        set_prototype($code, '&amp;@');
        *main::my_func = $code;
    }
    my_func { ... } @list;</code></pre><h2>FUNCTIONS</h2>
<p>This module only has one function, which is also exported by default:</p> <h3>set_prototype(\&amp;coderef, $prototype)</h3>
<pre>    set_prototype(\&amp;some_function, '$$');
</pre>
<p>Sets the prototype for &quot;coderef&quot; to $prototype.</p> <h2>THANKS</h2>
<p>Shawn M Moore for the idea and tests.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Sub-Prototype&gt; (or bug-Sub-Prototype@rt.cpan.org &lt;mailto:bug-Sub-Prototype@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
