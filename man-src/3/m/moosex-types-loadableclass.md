---
title: "MooseX::Types::LoadableClass(3)"
name: "moosex-types-loadableclass"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-types-loadableclass/"
description: "MooseX::Types::LoadableClass – ClassName type constraint with coercion to load the class."
---

<p>MooseX::Types::LoadableClass – ClassName type constraint with coercion to load the class.</p> <h2>VERSION</h2>
<p>version 0.016</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyClass;
    use Moose;
    use MooseX::Types::LoadableClass qw/ LoadableClass /;
    has foobar_class =&gt; (
        is =&gt; 'ro',
        required =&gt; 1,
        isa =&gt; LoadableClass,
    );
    MyClass-&gt;new(foobar_class =&gt; 'FooBar'); # FooBar.pm is loaded or an
                                            # exception is thrown.</code></pre><h2>DESCRIPTION</h2>
<pre>    use Moose::Util::TypeConstraints;
    my $tc = subtype as ClassName;
    coerce $tc, from Str, via { Class::Load::load_class($_); $_ };
</pre>
<p>I've written those three lines of code quite a lot of times, in quite a lot of places.</p>
<p>Now I don't have to.</p> <h2>TYPES EXPORTED</h2> <h3>&quot;LoadableClass&quot;</h3>
<p>A normal class / package.</p> <h3>&quot;LoadableRole&quot;</h3>
<p>Like &quot;LoadableClass&quot;, except the loaded package must be a Moose::Role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=MooseX-Types-LoadableClass&gt; (or bug-MooseX-Types-LoadableClass@rt.cpan.org &lt;mailto:bug-MooseX-Types-LoadableClass@rt.cpan.org&gt;).</p>
<p>There is also a mailing list available for users of this distribution, at &lt;http://lists.perl.org/list/moose.html&gt;.</p>
<p>There is also an irc channel available for users of this distribution, at &quot;#moose&quot; on &quot;irc.perl.org&quot; &lt;irc://irc.perl.org/#moose&gt;.</p> <h2>AUTHOR</h2>
<p>Tomas Doran &lt;bobtfish@bobtfish.net&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Dagfinn Ilmari Mannsåker &lt;ilmari@ilmari.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Gregory Oschwald &lt;goschwald@maxmind.com&gt;</li> <li>Сергей Романов &lt;sromanov@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2010 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
