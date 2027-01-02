---
title: "GraphQL::Role::FieldsOutput(3)"
name: "graphql-role-fieldsoutput"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-fieldsoutput/"
description: "GraphQL::Role::FieldsOutput – GraphQL object role implementing output fields"
---

<p>GraphQL::Role::FieldsOutput – GraphQL object role implementing output fields</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::FieldsOutput);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::FieldsOutput));</code></pre><h2>DESCRIPTION</h2>
<p>Implements output fields.</p> <h2>ATTRIBUTES</h2> <h3>fields</h3>
<p>Thunk of hash-ref mapping fields to their types. See &quot;FieldMapOutput&quot; in GraphQL::Type::Library.</p>
