---
title: "Specio::Constraint::Structured(3)"
name: "specio-constraint-structured"
section: "3"
letter: "s"
url: "/docs/linux/man/3-specio-constraint-structured/"
description: "Specio::Constraint::Structured – A class which represents structured constraints"
---

<p>Specio::Constraint::Structured – A class which represents structured constraints</p> <h2>VERSION</h2>
<p>version 0.53</p> <h2>SYNOPSIS</h2>
<pre><code>    my $tuple = t('Tuple');
    my $tuple_of_str_int = $tuple-&gt;parameterize( of =&gt; [ t('Str'), t('Int') ] );
    my $parent = $tuple_of_str_int-&gt;parent; # returns Tuple
    my $parameters = $arrayref_of_int-&gt;parameters; # returns { of =&gt; [ t('Str'), t('Int') ] }</code></pre><h2>DESCRIPTION</h2>
<p>This class implements the API for structured types.</p> <h2>API</h2>
<p>This class implements the same API as Specio::Constraint::Simple, with a few additions.</p> <h3>Specio::Constraint::Structured-&gt;new(...)</h3>
<p>This class's constructor accepts two additional parameters:</p>
<ul> <li>parent <p>This should be the Specio::Constraint::Structurable object from which this object was created.</p> <p>This parameter is required.</p> </li> <li>parameters <p>This is the hashref of parameters for the structured type. These are the parameters returned by the &quot;Structurable&quot; type's &quot;parameterization_args_builder&quot;. The exact form of this hashref will vary for each structured type.</p> <p>This parameter is required.</p> </li>
</ul> <h3>$type-&gt;parameters</h3>
<p>Returns the hashref that was passed to the constructor.</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Specio/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for Specio can be found at &lt;https://github.com/houseabsolute/Specio&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2012 - 2025 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
