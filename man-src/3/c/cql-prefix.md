---
title: "CQL::Prefix(3)"
name: "cql-prefix"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cql-prefix/"
description: "CQL::Prefix – represents a CQL prefix mapping"
---

<p>CQL::Prefix – represents a CQL prefix mapping</p> <h2>SYNOPSIS</h2>
<pre><code>    use CQL::Prefix;</code></pre><h2>DESCRIPTION</h2>
<p>Represents a CQL prefix mapping from short name to long identifier.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>You need to pass in the name and identifier parameters.</p>
<p>The name is the short name of the prefix mapping. That is, the prefix itself, such as dc, as it might be used in a qualifier like dc.title.</p>
<p>The identifier is the name of the prefix mapping. That is, typically, a URI permanently allocated to a specific qualifier set, such as http://zthes.z3950.org/cql/1.0.</p>

<pre>    my $prefix = CQL::Prefix-&gt;new(
        name        =&gt; 'dc',
        identifier  =&gt; 'http://zthes.z3950.org/cql/1.0'
    );
</pre> <h3><b>getName()</b></h3> <h3><b>getIdentifier()</b></h3>
