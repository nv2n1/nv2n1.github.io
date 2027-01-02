---
title: "GraphQL::Role::Abstract(3)"
name: "graphql-role-abstract"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-abstract/"
description: "GraphQL::Role::Abstract – GraphQL object role"
---

<p>GraphQL::Role::Abstract – GraphQL object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Abstract);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Abstract));</code></pre><h2>DESCRIPTION</h2>
<p>Allows type constraints for abstract objects.</p>
