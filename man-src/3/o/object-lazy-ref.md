---
title: "Object::Lazy::Ref(3)"
name: "object-lazy-ref"
section: "3"
letter: "o"
url: "/docs/linux/man/3-object-lazy-ref/"
description: "Object::Lazy::Ref – Simulation of \"ref $object\" for Object::Lazy"
---

<p>Object::Lazy::Ref – Simulation of &quot;ref $object&quot; for Object::Lazy</p> <h2>VERSION</h2>
<p>0.12</p> <h2>SYNOPSIS</h2>
<pre><code>    use Object::Lazy::Ref;
    Object::Lazy::Ref::register($object);</code></pre><h2>DESCRIPTION</h2>
<p>Simulation of &quot;ref $obj&quot; for Object::Lazy</p> <h2>SUBROUTINES/METHODS</h2> <h3>sub register</h3>
<p>switch on the simulation.</p>

<pre>    Object::Lazy::Ref::register($object);
</pre> <h2>DIAGNOSTICS</h2>
<p>nothing</p> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>nothing</p> <h2>DEPENDENCIES</h2>
<p>Carp</p> <h2>INCOMPATIBILITIES</h2>
<p>This module will change *CORE::GLOBAL::ref premanently. If a call of sub ref not matched with an registered Object::Lazy object the *CORE::GLOBAL::ref will be restored during call and will fall back after that.</p>
<p>When another programm decided to change *CORE::GLOBAL::ref permanently it has to fallback to the old *CORE::GLOBAL::ref too. This is than the Object::Lazy one. When it bails out to CORE::ref, the pipe is broken.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>not known</p> <h2>AUTHOR</h2>
<p>Steffen Winkler</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>Copyright (c) 2007 - 2012, Steffen Winkler &quot;&lt;steffenw at cpan.org&gt;&quot;. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
