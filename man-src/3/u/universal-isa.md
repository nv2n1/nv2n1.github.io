---
title: "UNIVERSAL::isa(3)"
name: "universal-isa"
section: "3"
letter: "u"
url: "/docs/linux/man/3-universal-isa/"
description: "UNIVERSAL::isa – Attempt to recover from people calling UNIVERSAL::isa as a function"
---

<p>UNIVERSAL::isa – Attempt to recover from people calling UNIVERSAL::isa as a function</p> <h2>VERSION</h2>
<p>version 1.20171012</p> <h2>SYNOPSIS</h2>
<pre><code>    # from the shell
    echo 'export PERL5OPT=-MUNIVERSAL::isa' &gt;&gt; /etc/profile
    # within your program
    use UNIVERSAL::isa;
    # enable warnings for all dodgy uses of UNIVERSAL::isa
    use UNIVERSAL::isa 'verbose';</code></pre><h2>DESCRIPTION</h2>
<p>Whenever you use &quot;isa&quot; in UNIVERSAL as a function, a kitten using Test::MockObject dies. Normally, the kittens would be helpless, but if they use UNIVERSAL::isa (the module whose docs you are reading), the kittens can live long and prosper.</p>
<p>This module replaces &quot;UNIVERSAL::isa&quot; with a version that makes sure that, when called as a function on objects which override &quot;isa&quot;, &quot;isa&quot; will call the appropriate method on those objects</p>
<p>In all other cases, the real &quot;UNIVERSAL::isa&quot; gets called directly.</p>
<p><b>NOTE:</b> You should use this module only for debugging purposes. It does not belong as a dependency in running code.</p> <h2>FUNCTIONS</h2> <h3>original_isa</h3>
<p>This sub contains the definition of the <i>original</i> &quot;UNIVERSAL::isa&quot; definition, in case you need it.</p> <h2>WARNINGS</h2>
<p>If the lexical warnings pragma is available, this module will emit a warning for each naughty invocation of &quot;UNIVERSAL::isa&quot;. Silence these warnings by saying:</p>

<pre>    no warnings 'UNIVERSAL::isa';
</pre>
<p>in the lexical scope of the naughty code.</p>
<p>After version 1.00, warnings only appear when naughty code calls <b>UNIVERSAL::isa()</b> as a function on an invocant for which there is an overridden <b>isa()</b>. These are really truly <i>active</i> bugs, and you should fix them rather than relying on this module to find them.</p>
<p>To get warnings for all potentially dangerous uses of <b>UNIVERSAL::isa()</b> as a function, not a method (that is, for <i>all</i> uses of the method as a function, which are latent bugs, if not bugs that will break your code as it exists now), pass the &quot;verbose&quot; flag when using the module. This can generate many extra warnings, but they're more specific as to the actual wrong practice and they usually suggest proper fixes.</p> <h2>SEE ALSO</h2>
<p>Perl::Critic::Policy::BuiltinFunctions::ProhibitUniversalIsa</p>
<p>UNIVERSAL::can for another discussion of the problem at hand.</p>
<p>Test::MockObject for one example of a module that really needs to override &quot;isa()&quot;.</p>
<p>Any decent explanation of OO to understand why calling methods as functions is a staggeringly bad idea.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted through the RT bug tracker &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=UNIVERSAL-isa&gt; (or bug-UNIVERSAL-isa@rt.cpan.org &lt;mailto:bug-UNIVERSAL-isa@rt.cpan.org&gt;).</p> <h2>AUTHORS</h2>
<ul> <li>Audrey Tang &lt;cpan@audreyt.org&gt;</li> <li>chromatic &lt;chromatic@wgz.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Graham Knop &lt;haarg@haarg.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2011 by chromatic@wgz.org.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
