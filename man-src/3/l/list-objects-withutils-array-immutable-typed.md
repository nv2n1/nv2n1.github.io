---
title: "List::Objects::WithUtils::Array::Immutable::Typed(3)"
name: "list-objects-withutils-array-immutable-typed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-array-immutable-typed/"
description: "List::Objects::WithUtils::Array::Immutable::Typed – Immutable typed arrays"
---

<p>List::Objects::WithUtils::Array::Immutable::Typed – Immutable typed arrays</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'immarray_of';
  use Types::Standard -types;
  my $array = immarray_of( Int() =&gt; 1, 2, 3 );</code></pre><h2>DESCRIPTION</h2>
<p>These are immutable type-checking array objects, essentially a combination of List::Objects::WithUtils::Array::Typed and List::Objects::WithUtils::Array::Immutable.</p>
<p>Type-checking is performed when the object is created; attempts to modify the object will throw an exception.</p>
<p>This class consumes the following roles, which contain most of the relevant documentation:</p>
<p>List::Objects::WithUtils::Role::Array</p>
<p>List::Objects::WithUtils::Role::Array::WithJunctions</p>
<p>List::Objects::WithUtils::Role::Array::Typed</p>
<p>List::Objects::WithUtils::Role::Array::Immutable</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
