---
title: "GraphQL::Role::FieldDeprecation(3)"
name: "graphql-role-fielddeprecation"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-fielddeprecation/"
description: "GraphQL::Role::FieldDeprecation – object role implementing deprecation of fields"
---

<p>GraphQL::Role::FieldDeprecation – object role implementing deprecation of fields</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::FieldDeprecation);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::FieldDeprecation));</code></pre><h2>DESCRIPTION</h2>
<p>Implements deprecation of fields.</p>
