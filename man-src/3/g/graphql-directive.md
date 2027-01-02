---
title: "GraphQL::Directive(3)"
name: "graphql-directive"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-directive/"
description: "GraphQL::Directive – GraphQL directive"
---

<p>GraphQL::Directive – GraphQL directive</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Directive;
  my $directive = GraphQL::Directive-&gt;new(
    name =&gt; 'Object',
    interfaces =&gt; [ $interfaceType ],
    fields =&gt; { field_name =&gt; { type =&gt; $scalar_type, resolve =&gt; sub { '' } }},
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Has &quot;name&quot;, &quot;description&quot; from GraphQL::Role::Named.</p> <h3>locations</h3>
<p>Array-ref of locations where the directive can occur. Must be one of these strings:</p>

<pre>  QUERY
  MUTATION
  SUBSCRIPTION
  FIELD
  FRAGMENT_DEFINITION
  FRAGMENT_SPREAD
  INLINE_FRAGMENT
  SCHEMA
  SCALAR
  OBJECT
  FIELD_DEFINITION
  ARGUMENT_DEFINITION
  INTERFACE
  UNION
  ENUM
  ENUM_VALUE
  INPUT_OBJECT
  INPUT_FIELD_DEFINITION
</pre> <h3>args</h3>
<p>Hash-ref of arguments. See &quot;FieldMapInput&quot; in GraphQL::Type::Library.</p> <h2>METHODS</h2> <h3>from_ast</h3>
<p>See &quot;from_ast&quot; in GraphQL::Type.</p> <h2>PACKAGE VARIABLES</h2> <h3>$GraphQL::Directive::DEPRECATED</h3> <h3>$GraphQL::Directive::INCLUDE</h3> <h3>$GraphQL::Directive::SKIP</h3> <h3>@GraphQL::Directive::SPECIFIED_DIRECTIVES</h3>
<p>Not exported. Contains the three GraphQL-specified directives: @skip, @include, @deprecated, each of which are available with the variables above. Use if you want to have these plus your own directives in your schema:</p>

<pre>  my $schema = GraphQL::Schema-&gt;new(
    # ...
    directives =&gt; [ @GraphQL::Directive::SPECIFIED_DIRECTIVES, $my_directive ],
  );
</pre>
