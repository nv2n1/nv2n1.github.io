---
title: "List::Objects::WithUtils::Role::Array::Immutable(3)"
name: "list-objects-withutils-role-array-immutable"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-array-immutable/"
description: "List::Objects::WithUtils::Role::Array::Immutable – Immutable array behavior"
---

<p>List::Objects::WithUtils::Role::Array::Immutable – Immutable array behavior</p> <h2>SYNOPSIS</h2>
<pre><code>  # Via List::Objects::WithUtils::Array::Immutable -&gt;
  use List::Objects::WithUtils 'immarray';
  my $array = immarray(qw/ a b c /);
  $array-&gt;push('d');  # dies</code></pre><h2>DESCRIPTION</h2>
<p>This role adds immutable behavior to List::Objects::WithUtils::Role::Array consumers.</p>
<p>The following methods are not available and will throw an exception:</p>

<pre>  clear
  set
  pop push
  shift unshift
  delete delete_when
  insert
  rotate_in_place
  splice
</pre>
<p>(The backing array is also marked read-only.)</p>
<p>See List::Objects::WithUtils::Array::Immutable for a consumer implementation that also pulls in List::Objects::WithUtils::Role::Array &amp; List::Objects::WithUtils::Role::Array::WithJunctions.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
<p>Licensed under the same terms as Perl.</p>
