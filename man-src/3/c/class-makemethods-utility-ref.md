---
title: "Class::MakeMethods::Utility::Ref(3)"
name: "class-makemethods-utility-ref"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-utility-ref/"
description: "Class::MakeMethods::Utility::Ref – Deep copying and comparison"
---

<p>Class::MakeMethods::Utility::Ref – Deep copying and comparison</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MakeMethods::Utility::Ref qw( ref_clone ref_compare );
  
  $deep_copy = ref_clone( $original );
  $positive_zero_or_negative = ref_compare( $item_a, $item_b );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides utility functions to copy and compare arbitrary references, including full traversal of nested data structures.</p> <h3>REFERENCE</h3>
<p>The following functions are provided:</p> <h3><b>ref_clone()</b></h3>
<p>Make a recursive copy of a reference.</p> <h3><b>ref_compare()</b></h3>
<p>Attempt to recursively compare two references.</p>
<p>If they are not the same, try to be consistent about returning a positive or negative number so that it can be used for sorting. The sort order is kinda arbitrary.</p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Ref for the original version of the clone and compare functions used above.</p>
<p>See Clone (v0.09 on CPAN as of 2000-09-21) for a clone method with an XS implementation.</p>
<p>The Perl6 RFP #67 proposes including clone functionality in the core.</p>
<p>See Data::Compare (v0.01 on CPAN as of 1999-04-24) for a Compare method which checks two references for similarity, but it does not provide positive/negative values for ordering purposes.</p>
