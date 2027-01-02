---
title: "List::Objects::WithUtils::Hash::Typed(3)"
name: "list-objects-withutils-hash-typed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-hash-typed/"
description: "List::Objects::WithUtils::Hash::Typed – Type-checking hash objects"
---

<p>List::Objects::WithUtils::Hash::Typed – Type-checking hash objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'hash_of';
  use Types::Standard -all;
  my $arr = hash_of Int() =&gt; ( foo =&gt; 1, bar =&gt; 2 );</code></pre><h2>DESCRIPTION</h2>
<p>These are type-checking hash objects; values are checked against the specified type when the object is constructed or new elements are added.</p>
<p>The first argument passed to the constructor should be a Type::Tiny type:</p>

<pre>  use Types::Standard -all;
  my $hash = hash_of Int() =&gt; ( foo =&gt; 1 );
</pre>
<p>If the initial type-check fails, a coercion is attempted.</p>
<p>This class consumes the following roles, which contain most of the relevant documentation:</p>
<p>List::Objects::WithUtils::Role::Hash</p>
<p>List::Objects::WithUtils::Role::Hash::Typed</p>
<p>Also see Types::Standard, List::Objects::Types</p> <h3>hash_of</h3>
<p>Creates a new typed hash object.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt; with significant contributions from Toby Inkster (CPAN: TOBYINK)</p>
