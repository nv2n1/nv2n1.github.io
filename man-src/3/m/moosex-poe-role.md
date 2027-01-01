---
title: "MooseX::POE::Role(3)"
name: "moosex-poe-role"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-poe-role/"
description: "MooseX::POE::Role – Eventful roles"
---

<p>MooseX::POE::Role – Eventful roles</p> <h2>VERSION</h2>
<p>version 0.215</p> <h2>SYNOPSIS</h2>
<pre><code>    package Counter;
    use MooseX::POE::Role;
    ...
    package RealCounter;
    with qw(Counter);</code></pre><h2>DESCRIPTION</h2>
<p>This is what MooseX::POE is to Moose but with Moose::Role.</p> <h2>METHODS</h2> <h3>event $name $subref</h3>
<p>Create an event handler named $name.</p>  <h2>AUTHORS</h2>
<ul> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Ash Berlin &lt;ash@cpan.org&gt;</li> <li>Chris Williams &lt;chris@bingosnet.co.uk&gt;</li> <li>Yuval (nothingmuch) Kogman</li> <li>Torsten Raudssus &lt;torsten@raudssus.de&gt; &lt;http://www.raudssus.de/&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Chris Prather, Ash Berlin, Chris Williams, Yuval Kogman, Torsten Raudssus.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
