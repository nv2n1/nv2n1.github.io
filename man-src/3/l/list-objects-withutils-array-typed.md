---
title: "List::Objects::WithUtils::Array::Typed(3)"
name: "list-objects-withutils-array-typed"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-array-typed/"
description: "List::Objects::WithUtils::Array::Typed – Type-checking array objects"
---

<p>List::Objects::WithUtils::Array::Typed – Type-checking array objects</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'array_of';
  use Types::Standard -all;
  use List::Objects::Types -all;
  my $arr = array_of( Int() =&gt; 1 .. 10 );
  $arr-&gt;push('foo');    # dies, failed type check
  $arr-&gt;push(11 .. 15); # ok
  my $arr_of_arrs = array_of( ArrayObj );
  $arr_of_arrs-&gt;push([], []); # ok, coerces to ArrayObj</code></pre><h2>DESCRIPTION</h2>
<p>These are type-checking array objects; elements are checked against the specified type when the object is constructed or new elements are added.</p>
<p>The first argument passed to the constructor should be a Type::Tiny type:</p>

<pre>  use Types::Standard -all;
  my $arr = array_of Str() =&gt; qw/foo bar baz/;
</pre>
<p>If the initial type-check fails, a coercion is attempted.</p>
<p>This class consumes the following roles, which contain most of the relevant documentation:</p>
<p>List::Objects::WithUtils::Role::Array</p>
<p>List::Objects::WithUtils::Role::Array::WithJunctions</p>
<p>List::Objects::WithUtils::Role::Array::Typed</p>
<p>Also see Types::Standard, List::Objects::Types</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt; with significant contributions from Toby Inkster (CPAN: TOBYINK)</p>
