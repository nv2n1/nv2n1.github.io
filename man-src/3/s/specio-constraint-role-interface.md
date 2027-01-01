---
title: "Specio::Constraint::Role::Interface(3)"
name: "specio-constraint-role-interface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-role-interface/"
description: "Specio::Constraint::Role::Interface – The interface all type constraints should provide"
---

<p>Specio::Constraint::Role::Interface – The interface all type constraints should provide</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>DESCRIPTION</h2>
<p>This role defines the interface that all type constraints must provide, and provides most (or all) of the implementation. The Specio::Constraint::Simple class simply consumes this role and provides no additional code. Other constraint classes add features or override some of this role's functionality.</p> <h2>API</h2>
<p>See the Specio::Constraint::Simple documentation for details. See the internals of various constraint classes to see how this role can be overridden or expanded upon.</p> <h2>ROLES</h2>
<p>This role does the Specio::Role::Inlinable role.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
