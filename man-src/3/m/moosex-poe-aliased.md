---
title: "MooseX::POE::Aliased(3)"
name: "moosex-poe-aliased"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-poe-aliased/"
description: "MooseX::POE::Aliased – A sane alias attribute for your MooseX::POE objects."
---

<p>MooseX::POE::Aliased – A sane alias attribute for your MooseX::POE objects.</p> <h2>VERSION</h2>
<p>version 0.215</p> <h2>SYNOPSIS</h2>
<pre><code>        use MooseX::POE;
    with qw(MooseX::POE::Aliased);
    my $obj = Foo-&gt;new( alias =&gt; "blah" );
    $obj-&gt;alias("arf"); # previous one is removed, new one is set
    $obj-&gt;alias(undef); # no alias set</code></pre><h2>DESCRIPTION</h2>
<p>This role provides an &quot;alias&quot; attribute for your MooseX::POE objects.</p>
<p>The attribute can be set, causing the current alias to be cleared and the new value to be set.</p> <h2>METHODS</h2> <h3>alias</h3>
<p>The alias to set for the session.</p>
<p>Defaults to the &quot;overload::StrVal&quot; of the object.</p>
<p>If the value is set at runtime the alias will be updated in the POE::Kernel.</p>
<p>A value of &quot;undef&quot; inhibits aliasing.</p>  <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Chris Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>Yuval (nothingmuch) Kogman</li> <li>Torsten Raudssus &lt;torsten@raudssus.de&gt; &lt;http://www.raudssus.de/&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Chris Prather, Ash Berlin, Chris Williams, Yuval Kogman, Torsten Raudssus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
