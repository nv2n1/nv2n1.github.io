---
title: "List::Objects::WithUtils::Role::Hash::Typed(3)"
name: "list-objects-withutils-role-hash-typed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-hash-typed/"
description: "List::Objects::WithUtils::Role::Hash::Typed – Type-checking hash behavior"
---

<p>List::Objects::WithUtils::Role::Hash::Typed – Type-checking hash behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  # Via List::Objects::WithUtils::Hash::Typed -&gt;
  use List::Objects::WithUtils 'hash_of';
  use Types::Standard -all;
  my $arr = hash_of(Int, foo =&gt; 1, bar =&gt; 2);
  $arr-&gt;set(baz =&gt; 3.14159);    # dies, failed type check</code></pre><h2>DESCRIPTION</h2>
<p>This role makes use of Type::Tie to add type-checking behavior to List::Objects::WithUtils::Role::Hash consumers.</p>
<p>The first argument passed to the constructor should be a Type::Tiny type (or other object conforming to Type::API, as of &quot;v2.25&quot;):</p>

<pre>  use Types::Standard -all;
  my $arr = hash_of ArrayRef() =&gt; (foo =&gt; [], bar =&gt; []);
</pre>
<p>Values are checked against the specified type when the object is constructed or new elements are added.</p>
<p>If the initial type-check fails, a coercion is attempted.</p>
<p>Values that cannot be coerced will throw an exception.</p>
<p>Also see Types::Standard, List::Objects::Types</p> <h3>type</h3>
<p>Returns the Type::Tiny type the object was created with.</p> <h3>untyped</h3>
<p>Returns a (shallow) clone that is a plain List::Objects::WithUtils::Hash.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;; typed hashes implemented by Toby Inkster (CPAN: TOBYINK)</p>
