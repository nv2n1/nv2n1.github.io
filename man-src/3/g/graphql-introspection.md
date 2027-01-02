---
title: "GraphQL::Introspection(3)"
name: "graphql-introspection"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-introspection/"
description: "GraphQL::Introspection – Perl implementation of GraphQL"
---

<p>GraphQL::Introspection – Perl implementation of GraphQL</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Introspection qw($QUERY);
  my $schema_data = execute($schema, $QUERY);</code></pre><h2>DESCRIPTION</h2>
<p>Provides infrastructure implementing GraphQL's introspection.</p> <h2>EXPORT</h2> <h3>$QUERY</h3>
<p>The GraphQL query to introspect the schema.</p> <h3>$TYPE_KIND_META_TYPE</h3>
<p>The enum type describing kinds of type. The second-most-meta type here, after $TYPE_META_TYPE itself.</p> <h3>$DIRECTIVE_LOCATION_META_TYPE</h3>
<p>The enum type describing directive locations.</p> <h3>$ENUM_VALUE_META_TYPE</h3>
<p>The type describing enum values.</p> <h3>$INPUT_VALUE_META_TYPE</h3>
<p>The type describing input values.</p> <h3>$FIELD_META_TYPE</h3>
<p>The type describing fields.</p> <h3>$DIRECTIVE_META_TYPE</h3>
<p>The type describing directives.</p> <h3>$TYPE_META_TYPE</h3>
<p>The type describing a type. &quot;Yo dawg...&quot;</p> <h3>$SCHEMA_META_TYPE</h3>
<p>The type describing the schema itself.</p> <h3>$SCHEMA_META_FIELD_DEF</h3>
<p>The meta-field existing on the top query.</p> <h3>$TYPE_META_FIELD_DEF</h3>
<p>The meta-field existing on the top query, describing a named type.</p> <h3>$TYPE_NAME_META_FIELD_DEF</h3>
<p>The meta-field existing on each object field, naming its type.</p>
