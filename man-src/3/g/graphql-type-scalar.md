---
title: "GraphQL::Type::Scalar(3)"
name: "graphql-type-scalar"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-scalar/"
description: "GraphQL::Type::Scalar – GraphQL scalar type"
---

<p>GraphQL::Type::Scalar – GraphQL scalar type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::Scalar;
  my $int_type = GraphQL::Type::Scalar-&gt;new(
    name =&gt; 'Int',
    description =&gt;
      'The `Int` scalar type represents non-fractional signed whole numeric ' .
      'values. Int can represent values between -(2^31) and 2^31 - 1. ',
    serialize =&gt; \&amp;coerce_int,
    parse_value =&gt; \&amp;coerce_int,
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Has &quot;name&quot;, &quot;description&quot; from GraphQL::Role::Named.</p> <h3>serialize</h3>
<p>Code-ref. Required.</p>
<p>Coerces <b>from</b> a Perl entity of the required type, <b>to</b> a GraphQL entity, or throws an exception.</p>
<p>Must throw an exception if passed a defined (i.e. non-null) but invalid Perl object of the relevant type. &quot;undef&quot; must always be valid.</p> <h3>parse_value</h3>
<p>Code-ref. Required if is for an input type.</p>
<p>Coerces <b>from</b> a GraphQL entity, <b>to</b> a Perl entity of the required type, or throws an exception.</p> <h2>METHODS</h2> <h3>is_valid</h3>
<p>True if given Perl entity is valid value for this type. Uses &quot;serialize&quot; attribute.</p> <h2>EXPORTED VARIABLES</h2> <h3>$Int</h3> <h3>$Float</h3> <h3>$String</h3> <h3>$Boolean</h3> <h3>$ID</h3>
