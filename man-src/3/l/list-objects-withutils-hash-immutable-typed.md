---
title: "List::Objects::WithUtils::Hash::Immutable::Typed(3)"
name: "list-objects-withutils-hash-immutable-typed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-hash-immutable-typed/"
description: "List::Objects::WithUtils::Hash::Immutable::Typed – Immutable typed hashes"
---

<p>List::Objects::WithUtils::Hash::Immutable::Typed – Immutable typed hashes</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'immhash_of';
  use Types::Standard -types;
  my $hash = immhash_of Int() =&gt; ( foo =&gt; 1, bar =&gt; 2 );</code></pre><h2>DESCRIPTION</h2>
<p>These are immutable type-checking hash objects, essentially a combination of List::Objects::WithUtils::Hash::Typed and List::Objects::WithUtils::Hash::Immutable.</p>
<p>Type-checking is performed when the object is created; attempts to modify the object will throw an exception.</p>
<p>This class consumes the following roles, which contain most of the relevant documentation:</p>
<p>List::Objects::WithUtils::Role::Hash</p>
<p>List::Objects::WithUtils::Role::Hash::Typed</p>
<p>List::Objects::WithUtils::Role::Hash::Immutable</p> <h3>immhash_of</h3>
<p>Creates a new immutable typed hash object.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
