---
title: "GraphQL::Type::NonNull(3)"
name: "graphql-type-nonnull"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-nonnull/"
description: "GraphQL::Type::NonNull – GraphQL type that is a non-null version of another type"
---

<p>GraphQL::Type::NonNull – GraphQL type that is a non-null version of another type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::NonNull;
  my $type = GraphQL::Type::NonNull-&gt;new(of =&gt; $other_type);</code></pre><h2>DESCRIPTION</h2>
<p>Type that is a wrapper for another type. Means data cannot be a null value.</p> <h2>ATTRIBUTES</h2> <h3>of</h3>
<p>GraphQL type object of which this is a non-null version.</p> <h2>METHODS</h2> <h3>BUILD</h3>
<p>Moo method that applies the relevant roles.</p> <h3>to_string</h3>
<p>Part of serialisation.</p> <h3>is_valid</h3>
<p>True if given Perl value is a valid value for this type.</p> <h3>name</h3>
<p>The &quot;name&quot; of the type this object is a non-null version of.</p>
