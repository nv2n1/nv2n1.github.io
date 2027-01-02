---
title: "GraphQL::Role::Leaf(3)"
name: "graphql-role-leaf"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-leaf/"
description: "GraphQL::Role::Leaf – GraphQL \"leaf\" object role"
---

<p>GraphQL::Role::Leaf – GraphQL &quot;leaf&quot; object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Leaf);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Leaf));</code></pre><h2>DESCRIPTION</h2>
<p>Allows type constraints for leaf objects.</p>
