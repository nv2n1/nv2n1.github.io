---
title: "GraphQL::Role::Listable(3)"
name: "graphql-role-listable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-listable/"
description: "GraphQL::Role::Listable – GraphQL object role"
---

<p>GraphQL::Role::Listable – GraphQL object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::Listable);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::Listable));</code></pre><h2>DESCRIPTION</h2>
<p>Provides shortcut method for getting a type object's list wrapper.</p> <h2>METHODS</h2> <h3>list</h3>
<p>Returns a wrapped version of the type using GraphQL::Type::List.</p>
