---
title: "GraphQL::Type::Union(3)"
name: "graphql-type-union"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-union/"
description: "GraphQL::Type::Union – GraphQL union type"
---

<p>GraphQL::Type::Union – GraphQL union type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::Union;
  my $union_type = GraphQL::Type::Union-&gt;new(
    name =&gt; 'Union',
    types =&gt; [ $type1, $type2 ],
    resolve_type =&gt; sub {
      return $type1 if ref $_[0] eq 'Type1';
      return $type2 if ref $_[0] eq 'Type2';
    },
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Inherits &quot;name&quot;, &quot;description&quot; from GraphQL::Type.</p> <h3>types</h3>
<p>Thunked array-ref of GraphQL::Type::Object objects.</p> <h3>resolve_type</h3>
<p>Optional code-ref. Input is a value, returns a GraphQL type object for it. If not given, relies on its possible type objects having a provided &quot;is_type_of&quot;.</p> <h2>METHODS</h2> <h3>get_types</h3>
<p>Returns list of GraphQL::Type::Objects of which the object is a union, performing validation.</p>
