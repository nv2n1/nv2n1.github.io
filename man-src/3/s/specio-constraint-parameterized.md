---
title: "Specio::Constraint::Parameterized(3)"
name: "specio-constraint-parameterized"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-parameterized/"
description: "Specio::Constraint::Parameterized – A class which represents parameterized constraints"
---

<p>Specio::Constraint::Parameterized – A class which represents parameterized constraints</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $arrayref = t('ArrayRef');
    my $arrayref_of_int = $arrayref-&gt;parameterize( of =&gt; t('Int') );
    my $parent = $arrayref_of_int-&gt;parent; # returns ArrayRef
    my $parameter = $arrayref_of_int-&gt;parameter; # returns Int</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the API for parameterized types.</p> <h2>API</h2>
<p>This class implements the same API as Specio::Constraint::Simple, with a few additions.</p> <h3>Specio::Constraint::Parameterized-&gt;new(...)</h3>
<p>This class's constructor accepts two additional parameters:</p>
<ul> <li>parent <p>This should be the Specio::Constraint::Parameterizable object from which this object was created.</p> <p>This parameter is required.</p> </li> <li>parameter <p>This is the type parameter for the parameterized type. This must be an object which does the Specio::Constraint::Role::Interface role.</p> <p>This parameter is required.</p> </li>
</ul> <h3>$type-&gt;parameter</h3>
<p>Returns the type that was passed to the constructor.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
