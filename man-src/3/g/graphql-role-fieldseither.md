---
title: "GraphQL::Role::FieldsEither(3)"
name: "graphql-role-fieldseither"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-fieldseither/"
description: "GraphQL::Role::FieldsEither – GraphQL object role with code common to all fields"
---

<p>GraphQL::Role::FieldsEither – GraphQL object role with code common to all fields</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::FieldsEither);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::FieldsEither));</code></pre><h2>DESCRIPTION</h2>
<p>Provides code useful to either type of fields.</p>
