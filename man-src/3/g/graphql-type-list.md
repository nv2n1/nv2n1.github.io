---
title: "GraphQL::Type::List(3)"
name: "graphql-type-list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-list/"
description: "GraphQL::Type::List – GraphQL type that is a list of another type"
---

<p>GraphQL::Type::List – GraphQL type that is a list of another type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::List;
  my $type = GraphQL::Type::List-&gt;new(of =&gt; $other_type);</code></pre><h2>DESCRIPTION</h2>
<p>Type that is a wrapper for the type it is a list of. If the wrapped type has any of these roles, it will assume them: GraphQL::Role::Input, GraphQL::Role::Output. It is always GraphQL::Role::Nullable.</p> <h2>ATTRIBUTES</h2> <h3>of</h3>
<p>GraphQL type object of which this is a list.</p> <h2>METHODS</h2> <h3>BUILD</h3>
<p>Moo method that applies the relevant roles.</p> <h3>to_string</h3>
<p>Part of serialisation.</p> <h3>is_valid</h3>
<p>True if given Perl array-ref is a valid value for this type.</p> <h3>uplift</h3>
<p>Turn given Perl entity into valid value for this type if possible. Mainly to promote single value into a list if type dictates.</p> <h3>name</h3>
<p>The &quot;name&quot; of the type this object is a list of.</p>
