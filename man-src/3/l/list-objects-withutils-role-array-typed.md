---
title: "List::Objects::WithUtils::Role::Array::Typed(3)"
name: "list-objects-withutils-role-array-typed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-array-typed/"
description: "List::Objects::WithUtils::Role::Array::Typed – Type-checking array behavior"
---

<p>List::Objects::WithUtils::Role::Array::Typed – Type-checking array behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  # Via List::Objects::WithUtils::Array::Typed -&gt;
  use List::Objects::WithUtils 'array_of';
  use Types::Standard -all;
  use List::Objects::Types -all;
  # Array of Ints:
  my $arr = array_of Int() =&gt; (1,2,3);
  # Array of array objects of Ints (coerced from ARRAYs):
  my $arr = array_of TypedArray[Int] =&gt; [1,2,3], [4,5,6];</code></pre><h2>DESCRIPTION</h2>
<p>This role makes use of Type::Tie to add type-checking behavior to List::Objects::WithUtils::Role::Array consumers.</p>
<p>The first argument passed to the constructor should be a Type::Tiny type (or other object conforming to Type::API, as of &quot;v2.25&quot;):</p>

<pre>  use Types::Standard -all;
  my $arr = array_of Str() =&gt; qw/foo bar baz/;
</pre>
<p>Elements are checked against the specified type when the object is constructed or new elements are added.</p>
<p>If the initial type-check fails, a coercion is attempted.</p>
<p>Values that cannot be coerced will throw an exception.</p>
<p>Also see Types::Standard, List::Objects::Types</p> <h3>type</h3>
<p>Returns the Type::Tiny type the object was created with.</p> <h3>untyped</h3>
<p>Returns a (shallow) clone that is a plain List::Objects::WithUtils::Array.</p>
<p>Since most methods that return a new list will (attempt to) return a list object of the same type as their parent, this can be useful to avoid type check failures in a method chain that creates intermediate lists.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt; with significant contributions from Toby Inkster (CPAN: TOBYINK)</p>
