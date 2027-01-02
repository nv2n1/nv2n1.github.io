---
title: "Crypt::Random::Source::Base::Proc(3)"
name: "crypt-random-source-base-proc"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-random-source-base-proc/"
description: "Crypt::Random::Source::Base::Proc – Base class for helper processes (e.g. \"openssl\")"
---

<p>Crypt::Random::Source::Base::Proc – Base class for helper processes (e.g. &quot;openssl&quot;)</p> <h2>VERSION</h2>
<p>version 0.14</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moo;
    extends qw(Crypt::Random::Source::Base::Proc);
    has '+command' =&gt; ( default =&gt; ... );</code></pre><h2>DESCRIPTION</h2>
<p>This is a base class for using command line utilities which output random data on STDOUT as Crypt::Random::Source objects.</p> <h2>ATTRIBUTES</h2> <h3>command</h3>
<p>An array reference or string that is the command to run.</p> <h2>METHODS</h2> <h3>open_handle</h3>
<p>Opens a pipe for reading using &quot;command&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Crypt-Random-Source&gt; (or bug-Crypt-Random-Source@rt.cpan.org &lt;mailto:bug-Crypt-Random-Source@rt.cpan.org&gt;).</p> <h2>AUTHOR</h2>
<p>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2008 by Yuval Kogman.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
