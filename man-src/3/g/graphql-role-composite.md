---
title: "GraphQL::Role::Composite(3)"
name: "graphql-role-composite"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-composite/"
description: "GraphQL::Role::Composite – GraphQL object role"
---

<p>GraphQL::Role::Composite – GraphQL object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Composite);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Composite));</code></pre><h2>DESCRIPTION</h2>
<p>Allows type constraints for composite objects.</p>
