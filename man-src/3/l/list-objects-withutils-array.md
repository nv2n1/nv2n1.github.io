---
title: "List::Objects::WithUtils::Array(3)"
name: "list-objects-withutils-array"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-array/"
description: "List::Objects::WithUtils::Array – Array-type objects WithUtils"
---

<p>List::Objects::WithUtils::Array – Array-type objects WithUtils</p> <h2>SYNOPSIS</h2>
<pre><code>  use List::Objects::WithUtils 'array';
  my $array = array(qw/ a b c /);</code></pre><h2>DESCRIPTION</h2>
<p>This class is the basic concrete implementation of List::Objects::WithUtils::Role::Array. Methods are documented there.</p>
<p>This class also consumes List::Objects::WithUtils::Role::Array::WithJunctions, which adds the <b>any_items</b> &amp; <b>all_items</b> junction-returning methods; see the POD for List::Objects::WithUtils::Role::Array::WithJunctions and List::Objects::WithUtils::Array::Junction for details.</p> <h3>array</h3>
<p>Creates a new array object.</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
<p>Derived from Data::Perl by Matt Phillips (CPAN: MATTP) et al</p>
<p>Licensed under the same terms as Perl</p>
