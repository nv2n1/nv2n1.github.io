---
title: "Crypt::Random::Source::Base::RandomDevice(3)"
name: "crypt-random-source-base-randomdevice"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-random-source-base-randomdevice/"
description: "Crypt::Random::Source::Base::RandomDevice – Base class for random devices"
---

<p>Crypt::Random::Source::Base::RandomDevice – Base class for random devices</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moo;
    extends qw(Crypt::Random::Source::Base::RandomDevice);
    sub default_path { "/dev/myrandom" }</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for random device sources.</p>
<p>See Crypt::Random::Source::Strong::devrandom and Crypt::Random::Source::Weak::devurandom for actual implementations.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Crypt-Random-Source&gt; (or bug-Crypt-Random-Source@rt.cpan.org &lt;mailto:bug-Crypt-Random-Source@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
