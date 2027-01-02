---
title: "GraphQL::Role::FieldsInput(3)"
name: "graphql-role-fieldsinput"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-fieldsinput/"
description: "GraphQL::Role::FieldsInput – GraphQL object role implementing input fields"
---

<p>GraphQL::Role::FieldsInput – GraphQL object role implementing input fields</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::FieldsInput);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::FieldsInput));</code></pre><h2>DESCRIPTION</h2>
<p>Implements input fields.</p> <h2>ATTRIBUTES</h2> <h3>fields</h3>
<p>Thunk of hash-ref mapping fields to their types. See &quot;FieldMapInput&quot; in GraphQL::Type::Library.</p>
