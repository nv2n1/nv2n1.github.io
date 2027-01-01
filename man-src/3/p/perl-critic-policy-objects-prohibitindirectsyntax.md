---
title: "Perl::Critic::Policy::Objects::ProhibitIndirectSyntax(3)"
name: "perl-critic-policy-objects-prohibitindirectsyntax"
section: "3"
letter: "p"
url: "/docs/linux/man/3-perl-critic-policy-objects-prohibitindirectsyntax/"
description: "Perl::Critic::Policy::Objects::ProhibitIndirectSyntax – Prohibit indirect object call syntax."
---

<p>Perl::Critic::Policy::Objects::ProhibitIndirectSyntax – Prohibit indirect object call syntax.</p> <h2>AFFILIATION</h2>
<p>This Policy is part of the core Perl::Critic distribution.</p> <h2>DESCRIPTION</h2>
<p>Indirect object syntax is commonly used in other object-oriented languages for instantiating objects. Perl allows this, but to say that it supports it may be going too far. Instead of writing</p>

<pre>    my $foo = new Foo;
</pre>
<p>it is preferable to write</p>

<pre>    my $foo = Foo-&gt;new;
</pre>
<p>The problem is that Perl needs to make a number of assumptions at compile time to disambiguate the first form, so it tends to be fragile and to produce hard-to-track-down bugs.</p> <h2>CONFIGURATION</h2>
<p>Indirect object syntax is also hard for Perl::Critic to disambiguate, so this policy only checks certain subroutine calls. The names of the subroutines can be configured using the &quot;forbid&quot; configuration option:</p>

<pre>    [Objects::ProhibitIndirectSyntax]
    forbid = create destroy
</pre>
<p>The &quot;new&quot; subroutine is configured by default; any additional &quot;forbid&quot; values are in addition to &quot;new&quot;.</p> <h2>CAVEATS</h2>
<p>The general situation can not be handled via static analysis.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::Dynamic::NoIndirect and indirect both do a better job with this, but they require that you compile/execute your code.</p> <h2>AUTHOR</h2>
<p>Thomas R. Wyant, III <i>wyant at cpan dot org</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2009-2023 Tom Wyant</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. The full text of this license can be found in the LICENSE file included with this module.</p>
