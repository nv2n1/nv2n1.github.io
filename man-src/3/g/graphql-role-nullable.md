---
title: "GraphQL::Role::Nullable(3)"
name: "graphql-role-nullable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-nullable/"
description: "GraphQL::Role::Nullable – GraphQL object role"
---

<p>GraphQL::Role::Nullable – GraphQL object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Nullable);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Nullable));</code></pre><h2>DESCRIPTION</h2>
<p>Allows type constraints for nullable objects.</p> <h2>METHODS</h2> <h3>non_null</h3>
<p>Returns a wrapped version of the type using GraphQL::Type::NonNull, i.e. that may not be null.</p>
