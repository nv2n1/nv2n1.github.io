---
title: "Specio::Constraint::AnyIsa(3)"
name: "specio-constraint-anyisa"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-anyisa/"
description: "Specio::Constraint::AnyIsa – A class for constraints which require a class name or an object that inherit from a specific class"
---

<p>Specio::Constraint::AnyIsa – A class for constraints which require a class name or an object that inherit from a specific class</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $type = Specio::Constraint::AnyIsa-&gt;new(...);
    print $type-&gt;class;</code></pre><h2>DESCRIPTION</h2>
<p>This is a specialized type constraint class for types which require a class name or an object that inherit from a specific class.</p> <h2>API</h2>
<p>This class provides all of the same methods as Specio::Constraint::Simple, with a few differences:</p> <h3>Specio::Constraint::AnyIsa-&gt;new( ... )</h3>
<p>The &quot;parent&quot; parameter is ignored if it passed, as it is always set to the &quot;Defined&quot; type.</p>
<p>The &quot;inline_generator&quot; and &quot;constraint&quot; parameters are also ignored. This class provides its own default inline generator subroutine reference.</p>
<p>This class overrides the &quot;message_generator&quot; default if none is provided.</p>
<p>Finally, this class requires an additional parameter, &quot;class&quot;. This must be a single class name.</p> <h3>$any_isa-&gt;class</h3>
<p>Returns the class name passed to the constructor.</p> <h2>ROLES</h2>
<p>This class does the Specio::Constraint::Role::IsaType, Specio::Constraint::Role::Interface, and Specio::Role::Inlinable roles.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
