---
title: "Crypt::Random::Source::Factory(3)"
name: "crypt-random-source-factory"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-random-source-factory/"
description: "Crypt::Random::Source::Factory – Load and instantiate sources of random data"
---

<p>Crypt::Random::Source::Factory – Load and instantiate sources of random data</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Crypt::Random::Source::Factory;
    my $f = Crypt::Random::Source::Factory-&gt;new;
    my $strong = $f-&gt;get_strong;
    my $weak = $f-&gt;get_weak;
    my $any = $f-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>This class implements a loading and instantiation factory for Crypt::Random::Source objects.</p>
<p>If $ENV{CRYPT_RANDOM_NOT_PLUGGABLE} is set then only a preset list of sources will be tried. Otherwise Module::Find will be used to locate any installed sources, and use the first available one.</p> <h2>METHODS</h2> <h3>get %args</h3>
<p>Instantiate any random source, passing %args to the constructor.</p>
<p>The &quot;type&quot; argument can be &quot;weak&quot;, &quot;strong&quot; or &quot;any&quot;.</p> <h3>get_weak %args</h3> <h3>get_strong %args</h3>
<p>Instantiate a new weak or strong random source.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Crypt-Random-Source&gt; (or bug-Crypt-Random-Source@rt.cpan.org &lt;mailto:bug-Crypt-Random-Source@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
