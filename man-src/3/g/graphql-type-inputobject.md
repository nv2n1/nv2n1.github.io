---
title: "GraphQL::Type::InputObject(3)"
name: "graphql-type-inputobject"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-inputobject/"
description: "GraphQL::Type::InputObject – GraphQL input object type"
---

<p>GraphQL::Type::InputObject – GraphQL input object type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::InputObject;
  my $type = GraphQL::Type::InputObject-&gt;new(
    name =&gt; 'InputObject',
    fields =&gt; { field_name =&gt; { type =&gt; $scalar_type, resolve =&gt; sub { '' } }},
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Has &quot;name&quot;, &quot;description&quot; from GraphQL::Role::Named. Has &quot;fields&quot; from GraphQL::Role::FieldsInput.</p> <h2>METHODS</h2> <h3>is_valid</h3>
<p>True if given Perl hash-ref is a valid value for this type.</p> <h3>uplift</h3>
<p>Turn given Perl entity into valid value for this type if possible. Applies default values.</p>
