---
title: "Text::Bidi::Array::Byte(3)"
name: "text-bidi-array-byte"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bidi-array-byte/"
description: "Text::Bidi::Array::Byte – Dual-life byte arrays"
---

<p>Text::Bidi::Array::Byte – Dual-life byte arrays</p> <h2>VERSION</h2>
<p>version 2.18</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Bidi::Array::Byte;
    my $a = new Text::Bidi::Array::Byte "abc";
    say $a-&gt;[1]; # says 98
    say $$a; # says abc
    say "$a"; # also says abc</code></pre><h2>DESCRIPTION</h2>
<p>This is an derived class of Text::Bidi::Array designed to hold &quot;byte&quot; arrays. See Text::Bidi::Array for details on usage of this class. Each element of the array representation corresponds to an octet in the string representation, at the same location.</p> <h2>AUTHOR</h2>
<p>Moshe Kamensky &lt;kamensky@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Moshe Kamensky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
