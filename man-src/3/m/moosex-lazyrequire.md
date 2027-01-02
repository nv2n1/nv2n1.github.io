---
title: "MooseX::LazyRequire(3)"
name: "moosex-lazyrequire"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-lazyrequire/"
description: "MooseX::LazyRequire – Required attributes which fail only when trying to use them"
---

<p>MooseX::LazyRequire – Required attributes which fail only when trying to use them</p> <h2>VERSION</h2>
<p>version 0.11</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Moose;
    use MooseX::LazyRequire;
    has foo =&gt; (
        is            =&gt; 'ro',
        lazy_required =&gt; 1,
    );
    has bar =&gt; (
        is      =&gt; 'ro',
        builder =&gt; '_build_bar',
    );
    sub _build_bar { shift-&gt;foo }
    Foo-&gt;new(foo =&gt; 42); # succeeds, foo and bar will be 42
    Foo-&gt;new(bar =&gt; 42); # succeeds, bar will be 42
    Foo-&gt;new;            # fails, neither foo nor bare were given</code></pre><h2>DESCRIPTION</h2>
<p>This module adds a &quot;lazy_required&quot; option to Moose attribute declarations.</p>
<p>The reader methods for all attributes with that option will throw an exception unless a value for the attributes was provided earlier by a constructor parameter or through a writer method.</p> <h2>CAVEATS</h2>
<p>Prior to Moose 1.9900, roles didn't have an attribute metaclass, so this module can't easily apply its magic to attributes defined in roles. If you want to use &quot;lazy_required&quot; in role attributes, you'll have to apply the attribute trait yourself:</p>

<pre>    has foo =&gt; (
        traits        =&gt; ['LazyRequire'],
        is            =&gt; 'ro',
        lazy_required =&gt; 1,
    );
</pre>
<p>With Moose 1.9900, you can use this module in roles just the same way you can in classes.</p> <h2>AUTHORS</h2>
<ul> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2009 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>David Precious &lt;davidp@preshweb.co.uk&gt;</li> <li>Jesse Luehrs &lt;doy@tozt.net&gt;</li>
</ul>
