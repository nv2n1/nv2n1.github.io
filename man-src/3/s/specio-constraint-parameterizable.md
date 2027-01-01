---
title: "Specio::Constraint::Parameterizable(3)"
name: "specio-constraint-parameterizable"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-parameterizable/"
description: "Specio::Constraint::Parameterizable – A class which represents parameterizable constraints"
---

<p>Specio::Constraint::Parameterizable – A class which represents parameterizable constraints</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $arrayref = t('ArrayRef');
    my $arrayref_of_int = $arrayref-&gt;parameterize( of =&gt; t('Int') );</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the API for parameterizable types like &quot;ArrayRef&quot; and &quot;Maybe&quot;.</p> <h2>API</h2>
<p>This class implements the same API as Specio::Constraint::Simple, with a few additions.</p> <h3>Specio::Constraint::Parameterizable-&gt;new(...)</h3>
<p>This class's constructor accepts two additional parameters:</p>
<ul> <li>parameterized_constraint_generator <p>This is a subroutine that generates a new constraint subroutine when the type is parameterized.</p> <p>It will be called as a method on the type and will be passed a single argument, the type object for the type parameter.</p> <p>This parameter is mutually exclusive with the &quot;parameterized_inline_generator&quot; parameter.</p> </li> <li>parameterized_inline_generator <p>This is a subroutine that generates a new inline generator subroutine when the type is parameterized.</p> <p>It will be called as a method on the Specio::Constraint::Parameterized object when that object needs to generate an inline constraint. It will receive the type parameter as the first argument and the variable name as a string as the second.</p> <p>This probably seems fairly confusing, so looking at the examples in the Specio::Library::Builtins code may be helpful.</p> <p>This parameter is mutually exclusive with the &quot;parameterized_constraint_generator&quot; parameter.</p> </li>
</ul> <h3>$type-&gt;parameterize(...)</h3>
<p>This method takes two arguments. The &quot;of&quot; argument should be an object which does the Specio::Constraint::Role::Interface role, and is required.</p>
<p>The other argument, &quot;declared_at&quot;, is optional. If it is not given, then a new Specio::DeclaredAt object is creating using a call stack depth of 1.</p>
<p>This method returns a new Specio::Constraint::Parameterized object.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
