---
title: "Text::Bidi::Array::Long(3)"
name: "text-bidi-array-long"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-bidi-array-long/"
description: "Text::Bidi::Array::Long – Dual-life long arrays"
---

<p>Text::Bidi::Array::Long – Dual-life long arrays</p> <h2>VERSION</h2>
<p>version 2.18</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Bidi::Array::Long;
    my $a = new Text::Bidi::Array::Long "abc";
    say $a-&gt;[0]; # says 6513249 (possibly)
    say $a-&gt;[1]; # says 0
    say $$a; # says abc
    say "$a"; # also says abc</code></pre><h2>DESCRIPTION</h2>
<p>This is an derived class of Text::Bidi::Array designed to hold &quot;long&quot; arrays. See Text::Bidi::Array for details on usage of this class. Each element of the array representation corresponds to 4 octets in the string representation. The 4 octets are packed in the endianness of the native machine.</p> <h2>AUTHOR</h2>
<p>Moshe Kamensky &lt;kamensky@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Moshe Kamensky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
