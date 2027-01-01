---
title: "Specio::DeclaredAt(3)"
name: "specio-declaredat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-declaredat/"
description: "Specio::DeclaredAt – A class to represent where a type or coercion was declared"
---

<p>Specio::DeclaredAt – A class to represent where a type or coercion was declared</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $declared = Specio::DeclaredAt-&gt;new_from_caller(1);
    print $declared-&gt;description;</code></pre><h2>DESCRIPTION</h2>
<p>This class provides a thin wrapper around some of the return values from Perl's &quot;caller&quot; built-in. It's used internally to identify where types and coercions are being declared, which is useful when generating error messages.</p> <h2>API</h2>
<p>This class provides the following methods.</p> <h3>Specio::DeclaredAt-&gt;new_from_caller($depth)</h3>
<p>Given a call stack depth, this method returns a new &quot;Specio::DeclaredAt&quot; object.</p> <h3>$declared_at-&gt;package, $declared_at-&gt;filename, $declared_at-&gt;line</h3>
<p>Returns the call stack information recorded when the object was created. These values are always populated.</p> <h3>$declared_at-&gt;subroutine</h3>
<p>Returns the subroutine from the call stack. This may be an &quot;udnef&quot;</p> <h3>$declared_at-&gt;has_subroutine</h3>
<p>Returns true if there is a subroutine name associated with this object.</p> <h3>$declared_at-&gt;description</h3>
<p>Puts all the information together into a single string like &quot;declared in package Foo::Bar (.../Foo/Bar.pm) at line 42 in sub named blah&quot;.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
