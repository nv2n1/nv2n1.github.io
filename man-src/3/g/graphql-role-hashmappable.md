---
title: "GraphQL::Role::HashMappable(3)"
name: "graphql-role-hashmappable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-graphql-role-hashmappable/"
description: "GraphQL::Role::HashMappable – GraphQL object role"
---

<p>GraphQL::Role::HashMappable – GraphQL object role</p> <h2>SYNOPSIS</h2>
<pre><code>  with qw(GraphQL::Role::HashMappable);
  # or runtime
  Role::Tiny-&gt;apply_roles_to_object($foo, qw(GraphQL::Role::HashMappable));</code></pre><h2>DESCRIPTION</h2>
<p>Provides method for mapping code over a hash-ref.</p> <h2>METHODS</h2> <h3>hashmap</h3>
<p>Given a hash-ref, returns a modified copy of the data. Returns undef if given that. Parameters:</p>
<dl> 
<dt>$item</dt> 
<dd>Hash-ref.</dd> 
<dt>$source</dt> 
<dd>Hash-ref of the source data for this hash. Will be used only for its keys.</dd> 
<dt>$code</dt> 
<dd>Code-ref.</dd>
</dl>
<p>Each value will be the original value returned by the given code-ref, which is called with $keyname, $value. Will call the code for all given keys, but not copy over any values not existing in original item.</p>
<p>If code throws an exception, the message will have added to it information about which data element caused it.</p>
