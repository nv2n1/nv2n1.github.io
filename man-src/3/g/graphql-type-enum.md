---
title: "GraphQL::Type::Enum(3)"
name: "graphql-type-enum"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-type-enum/"
description: "GraphQL::Type::Enum – GraphQL enum type"
---

<p>GraphQL::Type::Enum – GraphQL enum type</p> <h2>SYNOPSIS</h2>
<pre><code>  use GraphQL::Type::Enum;
  my %text2value;
  my $type = GraphQL::Type::Enum-&gt;new(
    name =&gt; 'Enum',
    values =&gt; { value1 =&gt; {}, value2 =&gt; { value =&gt; 'yo' } },
  );</code></pre><h2>ATTRIBUTES</h2>
<p>Has &quot;name&quot;, &quot;description&quot; from GraphQL::Role::Named.</p> <h3>values</h3>
<p>Hash-ref mapping value labels to a hash-ref description. Description keys, all optional:</p>
<dl> 
<dt>value</dt> 
<dd>Perl value of that item. If not specified, will be the string name of the value. Integers are often useful.</dd> 
<dt>deprecation_reason</dt> 
<dd>Reason if deprecated. If supplied, the hash for that value will also have a key &quot;is_deprecated&quot; with a true value.</dd> 
<dt>description</dt> 
<dd>Description.</dd>
</dl> <h2>METHODS</h2> <h3>is_valid</h3>
<p>True if given Perl entity is valid value for this type. Relies on unique stringification of the value.</p> <h3>BUILD</h3>
<p>Internal method.</p>
