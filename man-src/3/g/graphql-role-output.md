---
title: "GraphQL::Role::Output(3)"
name: "graphql-role-output"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-output/"
description: "GraphQL::Role::Output – GraphQL \"output\" object role"
---

<p>GraphQL::Role::Output – GraphQL &quot;output&quot; object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Output);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Output));</code></pre><h2>DESCRIPTION</h2>
<p>Allows type constraints for output objects.</p>
