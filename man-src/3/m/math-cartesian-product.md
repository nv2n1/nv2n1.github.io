---
title: "Math::Cartesian::Product(3)"
name: "math-cartesian-product"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-cartesian-product/"
description: "Math::Cartesian::Product – Generate the Cartesian product of zero or more lists."
---

<p>Math::Cartesian::Product - Generate the Cartesian product of zero or more lists.</p> <h2>Synopsis</h2>
<pre><code> use Math::Cartesian::Product;
 cartesian {print "@_\n"} [qw(a b c)], [1..2];
 #  a 1
 #  a 2
 #  b 1
 #  b 2
 #  c 1
 #  c 2
 cartesian {print "@_\n"} ([0..1]) x 8;
 #  0 0 0 0 0 0 0 0
 #  0 0 0 0 0 0 0 1
 #  0 0 0 0 0 0 1 0
 #  ...
 #  1 1 1 1 1 1 1 0
 #  1 1 1 1 1 1 1 1
 print "@$_\n" for
   cartesian {"@{[reverse @_]}" eq "@_"}
     ([' ', '*']) x 8;
 #       * *
 #     *     *
 #     * * * *
 #   *         *
 #   *   * *   *
 #   * *     * *
 #   * * * * * *
 # *             *
 # *     * *     *
 # *   *     *   *
 # *   * * * *   *
 # * *         * *
 # * *   * *   * *
 # * * *     * * *
 # * * * * * * * *</code></pre><h2>Description</h2>
<p>Generate the Cartesian product of zero or more lists.</p>
<p>Given two lists, say: [a,b] and [1,2,3], the Cartesian product is the set of all ordered pairs:</p>

<pre> (a,1), (a,2), (a,3), (b,1), (b,2), (b,3)
</pre>
<p>which select their first element from all the possibilities listed in the first list, and select their second element from all the possibilities in the second list.</p>
<p>The idea can be generalized to n-tuples selected from n lists where all the elements of the first list are combined with all the elements of the second list, the results of which are then combined with all the member of the third list and so on over all the input lists.</p>
<p>It should be noted that Cartesian product of one or more lists where one or more of the lists are empty (representing the empty set) is the empty set and thus has zero members; and that the Cartesian product of zero lists is a set with exactly one member, namely the empty set.</p>
<p>cartesian() takes the following parameters:</p>
<p>1. A block of code to process each n-tuple. this code should return true if the current n-tuple should be included in the returned value of the cartesian() function, otherwise false.</p>
<p>2. Zero or more lists.</p>
<p>cartesian() returns an array of references to all the n-tuples selected by the code block supplied as parameter 1 if called in list context, else it returns a count of the selected n-tuples.</p>
<p>cartesian() croaks if you try to form the Cartesian product of something other than lists of things or prior Cartesian products.</p>
<p>The cartesian product of lists A,B,C is associative, that is:</p>

<pre>  (A X B) X C = A X (B X C)
</pre>
<p>cartesian() respects associativity by allowing you to include a Cartesian product produced by an earlier call to cartesian() in the set of lists whose Cartesian product is to be formed, at the cost of a performance penalty if this option is chosen.</p>

<pre>  use Math::Cartesian::Product;
  my $a = [qw(a b)];
  my $b = [cartesian {1} $a, $a];
  cartesian {print &quot;@_\n&quot;} $b, $b;
  # a a a a
  # a a a b
  # a a b a
  # ...
</pre>
<p>cartesian() is easy to use and fast. It is written in 100% Pure Perl.</p> <h2>Export</h2>
<p>The cartesian() function is exported.</p> <h2>Installation</h2>
<p>Standard Module::Build process for building and installing modules:</p>

<pre>  perl Build.PL
  ./Build
  ./Build test
  ./Build install
</pre>
<p>Or, if you're on a platform (like DOS or Windows) that doesn't require the &quot;./&quot; notation, you can do this:</p>

<pre>  perl Build.PL
  Build
  Build test
  Build install
</pre> <h2>Author</h2>
<p>Philip R Brenan at gmail dot com</p>
<p>http://www.appaapps.com</p> <h2>Acknowledgements</h2>
<p>With much help and good natured advice from Philipp Rumpf and Justin Case to whom I am indebted.</p> <h2>See Also</h2>
<dl> 
<dt>Math::Disarrange::List</dt> 
 
<dt>Math::Permute::List</dt> 
 
<dt>Math::Permute::Lists</dt> 
 
<dt>Math::Permute::Partitions</dt> 
 
<dt>Math::Subsets::List</dt> 
 
<dt>Math::Transform::List</dt> 

</dl> <h2>Copyright</h2>
<p>Copyright (c) 2009-2015 Philip R Brenan.</p>
<p>This module is free software. It may be used, redistributed and/or modified under the same terms as Perl itself.</p>
