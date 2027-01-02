---
title: "GraphQL::Type::Interface(3)"
name: "graphql-type-interface"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-interface/"
description: "GraphQL::Type::Interface – GraphQL interface type"
---

<p>GraphQL::Type::Interface – GraphQL interface type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::Interface;
  my $ImplementingType;
  my $InterfaceType = GraphQL::Type::Interface-&gt;new(
    name =&gt; 'Interface',
    fields =&gt; { field_name =&gt; { type =&gt; $scalar_type } },
    resolve_type =&gt; sub {
      return $ImplementingType;
    },
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Has &quot;name&quot;, &quot;description&quot; from GraphQL::Role::Named. Has &quot;fields&quot; from GraphQL::Role::FieldsOutput.</p> <h3>resolve_type</h3>
<p>Optional code-ref to resolve types.</p>
