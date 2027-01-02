---
title: "Crypt::Random::Source::Base(3)"
name: "crypt-random-source-base"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-random-source-base/"
description: "Crypt::Random::Source::Base – Abstract base class for Crypt::Random::Source classes"
---

<p>Crypt::Random::Source::Base – Abstract base class for Crypt::Random::Source classes</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moo;
    extends qw(Crypt::Random::Source::Base);</code></pre><h2>DESCRIPTION</h2>
<p>This is an abstract base class.</p>
<p>In the future it will be a role.</p> <h2>METHODS</h2> <h3>get $n, %args</h3>
<p>Gets $n random bytes and returns them as a string.</p>
<p>This method may produce fatal errors if the source was unable to provide enough data.</p> <h3>read $buf, $n, [ $off ]</h3>
<p>This method is cannibalized from IO::Scalar. It provides an IO::Handle work-alike.</p>
<p>Note that subclasses override this to operate on a real handle directly if available.</p> <h3>seed @stuff</h3>
<p>On supporting sources this method will add @stuff, whatever it may be, to the random seed.</p>
<p>Some sources may not support this, so be careful.</p> <h3>available</h3>
<p>This is a class method, such that when it returns true calling &quot;new&quot; without arguments on the class should provide a working source of random data.</p>
<p>This is use by Crypt::Random::Source::Factory.</p> <h3>rank</h3>
<p>This is a class method, with some futz value for a ranking, to help known good sources be tried before known bad (slower, less available) sources.</p> <h3>get_data %Params</h3>
<p>Provided for compatibility with Crypt::Random</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Crypt-Random-Source&gt; (or bug-Crypt-Random-Source@rt.cpan.org &lt;mailto:bug-Crypt-Random-Source@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
