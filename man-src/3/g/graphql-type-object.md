---
title: "GraphQL::Type::Object(3)"
name: "graphql-type-object"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-object/"
description: "GraphQL::Type::Object – GraphQL object type"
---

<p>GraphQL::Type::Object – GraphQL object type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::Object;
  my $interface_type;
  my $implementing_type = GraphQL::Type::Object-&gt;new(
    name =&gt; 'Object',
    interfaces =&gt; [ $interface_type ],
    fields =&gt; { field_name =&gt; { type =&gt; $scalar_type, resolve =&gt; sub { '' } }},
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Has &quot;name&quot;, &quot;description&quot; from GraphQL::Role::Named. Has &quot;fields&quot; from GraphQL::Role::FieldsOutput.</p> <h3>interfaces</h3>
<p>Optional, thunked array-ref of interface type objects implemented.</p> <h3>is_type_of</h3>
<p>Optional code-ref. Input is a value, an execution context hash-ref, and resolve-info hash-ref.</p>
