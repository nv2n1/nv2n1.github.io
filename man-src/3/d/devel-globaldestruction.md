---
title: "Devel::GlobalDestruction(3)"
name: "devel-globaldestruction"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-globaldestruction/"
description: "Devel::GlobalDestruction – Provides function returning the equivalent of \"${^GLOBAL_PHASE} eq 'DESTRUCT'\" for older perls."
---

<p>Devel::GlobalDestruction – Provides function returning the equivalent of &quot;${^GLOBAL_PHASE} eq 'DESTRUCT'&quot; for older perls.</p> <h2>SYNOPSIS</h2>
<pre><code>    package Foo;
    use Devel::GlobalDestruction;
    use namespace::clean; # to avoid having an "in_global_destruction" method
    sub DESTROY {
        return if in_global_destruction;
        do_something_a_little_tricky();
    }</code></pre><h2>DESCRIPTION</h2>
<p>Perl's global destruction is a little tricky to deal with WRT finalizers because it's not ordered and objects can sometimes disappear.</p>
<p>Writing defensive destructors is hard and annoying, and usually if global destruction is happening you only need the destructors that free up non process local resources to actually execute.</p>
<p>For these constructors you can avoid the mess by simply bailing out if global destruction is in effect.</p> <h2>EXPORTS</h2>
<p>This module uses Sub::Exporter::Progressive so the exports may be renamed, aliased, etc. if Sub::Exporter is present.</p>
<dl> 
<dt>in_global_destruction</dt> 
<dd>Returns true if the interpreter is in global destruction. In perl 5.14+, this returns &quot;${^GLOBAL_PHASE} eq 'DESTRUCT'&quot;, and on earlier perls, detects it using the value of &quot;PL_main_cv&quot; or &quot;PL_dirty&quot;.</dd>
</dl> <h2>AUTHORS</h2>
<p>Yuval Kogman &lt;nothingmuch@woobling.org&gt;</p>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p>
<p>Jesse Luehrs &lt;doy@tozt.net&gt;</p>
<p>Peter Rabbitson &lt;ribasushi@cpan.org&gt;</p>
<p>Arthur Axel 'fREW' Schmidt &lt;frioux@gmail.com&gt;</p>
<p>Elizabeth Mattijsen &lt;liz@dijkmat.nl&gt;</p>
<p>Greham Knop &lt;haarg@haarg.org&gt;</p> <h2>COPYRIGHT</h2>
<pre>    Copyright (c) 2008 Yuval Kogman. All rights reserved
    This program is free software; you can redistribute
    it and/or modify it under the same terms as Perl itself.
</pre>
