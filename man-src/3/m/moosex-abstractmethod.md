---
title: "MooseX::AbstractMethod(3)"
name: "moosex-abstractmethod"
section: "3"
letter: "m"
url: "/docs/linux/man/3-moosex-abstractmethod/"
description: "MooseX::AbstractMethod – Declare methods requirements that must be satisfied"
---

<p>MooseX::AbstractMethod – Declare methods requirements that must be satisfied</p> <h2>VERSION</h2>
<p>This document describes version 0.004 of MooseX::AbstractMethod - released August 31, 2012 as part of MooseX-AbstractMethod.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Moose;
    use MooseX::Abstract;
    requires 'bar';
    # synonm to 'requires'
    abstract 'foo';</code></pre><h2>DESCRIPTION</h2>
<p>This extensions allows classes to flag certain methods as being required to be implemented by a subclass, much as a Moose::Role does with 'requires'.</p> <h2>USAGE</h2>
<p>As in the synopsis, simply mark certain methods as being required by subclasses by passing their names to &quot;abstract&quot; or &quot;requires&quot;. This will cause a method of the same name to be installed in the class that will die horribly if it's ever called. Additionally, when a class is made immutable, all of its methods are checked to see if they're marked as abstract; if any abstract methods exists that were not created in the current class, we die horribly.</p>
<p>Checking for method satisfaction on make_immutable isn't perfect, but AFAICT it's the most reasonable approach possible at the moment. (Corrections welcome.)</p> <h2>NEW SUGAR</h2> <h3>abstract</h3>
<p><b>abstract()</b> allows one to declare a method dependency that must be satisfied by a subclass before it is invoked, and before the subclass is made immutable.</p>

<pre>    abstract 'method_name_that_must_be_satisfied';
</pre> <h3>requires</h3>
<p><b>requires()</b> is a synonym for <b>abstract()</b> and works in the way you'd expect.</p> <h2>SOURCE</h2>
<p>The development version is on github at &lt;http://github.com/RsrchBoy/moosex-abstractmethod&gt; and may be cloned from &lt;git://github.com/RsrchBoy/moosex-abstractmethod.git&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website https://github.com/RsrchBoy/moosex-abstractmethod/issues</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Chris Weyl &lt;cweyl@alumni.drew.edu&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2011 by Chris Weyl.</p>
<p>This is free software, licensed under:</p>

<pre>  The GNU Lesser General Public License, Version 2.1, February 1999
</pre>
