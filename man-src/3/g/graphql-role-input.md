---
title: "GraphQL::Role::Input(3)"
name: "graphql-role-input"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-input/"
description: "GraphQL::Role::Input – GraphQL object role"
---

<p>GraphQL::Role::Input – GraphQL object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Input);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Input));</code></pre><h2>DESCRIPTION</h2>
<p>Allows type constraints for input objects.</p>
