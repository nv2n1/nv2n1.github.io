---
title: "Math::Combinatorics(3)"
name: "math-combinatorics"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-combinatorics/"
description: "Math::Combinatorics – Perform combinations and permutations on lists"
---

<p>Math::Combinatorics – Perform combinations and permutations on lists</p> <h2>SYNOPSIS</h2>
<p>Available as an object oriented API.</p><pre><code>  use Math::Combinatorics;
  my @n = qw(a b c);
  my $combinat = Math::Combinatorics-&gt;new(count =&gt; 2,
                                          data =&gt; [@n],
                                         );
  print "combinations of 2 from: ".join(" ",@n)."\n";
  print "------------------------".("--" x scalar(@n))."\n";
  while(my @combo = $combinat-&gt;next_combination){
    print join(' ', @combo)."\n";
  }
  print "\n";
  print "permutations of 3 from: ".join(" ",@n)."\n";
  print "------------------------".("--" x scalar(@n))."\n";
  while(my @permu = $combinat-&gt;next_permutation){
    print join(' ', @permu)."\n";
  }
  output:</code></pre><p>Or available via exported functions 'permute', 'combine', and 'factorial'.</p><pre><code>  use Math::Combinatorics;
  my @n = qw(a b c);
  print "combinations of 2 from: ".join(" ",@n)."\n";
  print "------------------------".("--" x scalar(@n))."\n";
  print join("\n", map { join " ", @$_ } combine(2,@n)),"\n";
  print "\n";
  print "permutations of 3 from: ".join(" ",@n)."\n";
  print "------------------------".("--" x scalar(@n))."\n";
  print join("\n", map { join " ", @$_ } permute(@n)),"\n";</code></pre><p>Output:</p><pre><code>  combinations of 2 from: a b c
  ------------------------------
  a b
  a c
  b c
  permutations of 3 from: a b c
  ------------------------------
  a b c
  a c b
  b a c
  b c a
  c a b
  c b a</code></pre><p>Output from both types of calls is the same, but the object-oriented approach consumes much less memory for large sets.</p><h2>DESCRIPTION</h2>
<p>Combinatorics is the branch of mathematics studying the enumeration, combination, and permutation of sets of elements and the mathematical relations that characterize their properties. As a jumping off point, refer to:</p>

<pre> http://mathworld.wolfram.com/Combinatorics.html
</pre>
<p>This module provides a pure-perl implementation of nCk, nCRk, nPk, nPRk, !n and n! (combination, multiset, permutation, string, derangement, and factorial, respectively). Functional and object-oriented usages allow problems such as the following to be solved:</p>
<dl> 
<dt>combine - nCk</dt> 
<dd> <pre> http://mathworld.wolfram.com/Combination.html
    </pre> <p>&quot;Fun questions to ask the pizza parlor wait staff: how many possible combinations of 2 toppings can I get on my pizza?&quot;.</p> </dd> 
<dt>derange - !n</dt> 
<dd> <pre> http://mathworld.wolfram.com/Derangement.html
    </pre> <p>&quot;A derangement of n ordered objects, denoted !n, is a permutation in which none of the objects appear in their &quot;natural&quot; (i.e., ordered) place.&quot;</p> </dd> 
<dt>permute - nPk</dt> 
<dd> <pre> http://mathworld.wolfram.com/Permutation.html
    </pre> <p>&quot;Master Mind Game: ways to arrange pieces of different colors in a certain number of positions, without repetition of a color&quot;.</p> </dd>
</dl>
<p>Object-oriented usage additionally allows solving these problems by calling &quot;<b>new()</b>&quot; with a <b>frequency</b> vector:</p>
<dl> 
<dt>string - nPRk</dt> 
<dd> <pre> http://mathworld.wolfram.com/String.html
    </pre> <p>&quot;Morse signals: different signals of 3 positions using the two symbols - and .&quot;.</p>  <pre> $o = Math::Combinatorics-&gt;new( count=&gt;3 , data=&gt;[qw(. -)] , frequency=&gt;[3,3] );
 while ( my @x = $o-&gt;next_multiset ) {
   my $p = Math::Combinatorics-&gt;new( data=&gt;\@x , frequency=&gt;[map{1} @x] );
   while ( my @y = $p-&gt;next_string ) {
     #do something
   }
 }
    </pre> </dd> 
<dt>multiset/multichoose - nCRk</dt> 
<dd> <pre> http://mathworld.wolfram.com/Multiset.html
    </pre> <p>&quot;ways to extract 3 balls at once of a bag with 3 black and 3 white balls&quot;.</p>  <pre> $o = Math::Combinatorics-&gt;new( count=&gt;3 , data=&gt;[qw(white black)] , frequency=&gt;[3,3] );
 while ( my @x = $o-&gt;next_multiset ) {
   #do something
 }
    </pre> </dd>
</dl> <h3>EXPORT</h3>
<p>the following export tags will bring a single method into the caller's namespace. no symbols are exported by default. see pod documentation below for method descriptions.</p>

<pre>  combine
  derange
  multiset
  permute
  string
  factorial
</pre> <h2>AUTHOR</h2>
<p>Allen Day &lt;allenday@ucla.edu&gt;, with algorithmic contributions from Christopher Eltschka and Tye.</p>
<p>Copyright (c) 2004-2005 Allen Day. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>A sincere thanks to everyone for helping to make this a better module. After initial development I've only had time to accept patches and improvements. Math::Combinatorics continues to be developed and improved by the community. Contributors of note include:</p>
<p>For adding new features: Carlos Rica, David Coppit, Carlos Segre, Lyon Lemmens</p>
<p>For bug reports: Ying Yang, Joerg Beyer, Marc Logghe, Yunheng Wang, Torsten Seemann, Gerrit Haase, Joern Behre, Lyon Lemmens, Federico Lucifredi</p> <h2>BUGS / TODO</h2>
<p>Report them to the author.</p>

<pre> * Need more extensive unit tests.
   * tests for new()'s frequency argument
 * A known bug (more of a missing feature, actually) does not allow parameterization of k
 for nPk in permute().  it is assumed k == n.  L&lt;/permute()&gt; for details.  You can work
 around this by making calls to both L&lt;/permute()&gt; and L&lt;/combine()&gt;
 * Lots of really interesting stuff from Mathworld.Wolfram.com.  MathWorld rocks!  Expect
 to see implementation of more concepts from their site, e.g.:
   http://mathworld.wolfram.com/BellNumber.html
   http://mathworld.wolfram.com/StirlingNumberoftheSecondKind.html
   http://mathworld.wolfram.com/Word.html
 * Other combinatorics stuff
   http://en.wikipedia.org/wiki/Catalan_number
   http://en.wikipedia.org/wiki/Stirling_number
</pre> <h2>SEE ALSO</h2>
<p>Set::Scalar</p>
<p>Set::Bag</p>
<p>String::Combination (alas misnamed, it actually returns permutations on a string).</p>

<pre> http://perlmonks.thepen.com/29374.html
 http://groups.google.com/groups?selm=38568F79.13680B86%40physik.tu-muenchen.de&amp;output=gplain
</pre> <h2>EXPORTED FUNCTIONS</h2> <h3><b>combine()</b></h3>
<pre> Usage   : my @combinations = combine($k,@n);
 Function: implements nCk (n choose k), or n!/(k!*(n-k!)).
           returns all unique unordered combinations of k items from set n.
           items in n are assumed to be character data, and are
           copied into the return data structure (see &quot;Returns&quot; below).
 Example : my @n = qw(a b c);
           my @c = combine(2,@n);
           print join &quot;\n&quot;, map { join &quot; &quot;, @$_ } @c;
           # prints:
           # b c
           # a c
           # a b
 Returns : a list of arrays, where each array contains a unique combination
           of k items from n
 Args    : a list of items to be combined
 Notes   : data is internally assumed to be alphanumeric.  this is necessary
           to efficiently generate combinations of large sets.  if you need
           combinations of non-alphanumeric data, or on data
           C&lt;sort {$a cmp $b}&gt; would not be appropriate, use the
           object-oriented API.  See L&lt;/new()&gt; and the B&lt;compare&gt; option.
           Identical items are assumed to be non-unique.  That is, calling
           C&lt;combine(1,'a','a') yields two sets: {a}, and {a}.  See
           L&lt;/next_multiset() if this is not the desired behavior.
</pre> <h3><b>derange()</b></h3>
<pre> Usage   : my @deranges = derange(@n);
 Function: implements !n, a derangement of n items in which none of the
           items appear in their originally ordered place.
 Example : my @n = qw(a b c);
           my @d = derange(@n);
           print join &quot;\n&quot;, map { join &quot; &quot;, @$_ } @d;
           # prints:
           # a c b
           # b a c
           # b c a
           # c a b
           # c b a
 Returns : a list of arrays, where each array contains a derangement of
           k items from n (where k == n).
 Args    : a list of items to be deranged.
 Note    : k should really be parameterizable.  this will happen
           in a later version of the module.  send me a patch to
           make that version come out sooner.
 Notes   : data is internally assumed to be alphanumeric.  this is necessary
           to efficiently generate combinations of large sets.  if you need
           combinations of non-alphanumeric data, or on data
           C&lt;sort {$a cmp $b}&gt; would not be appropriate, use the
           object-oriented API.  See L&lt;/new()&gt;, and the B&lt;compare&gt; option.
</pre> <h3><b>next_derangement()</b></h3>
<pre> Usage   : my @derangement = $c-&gt;next_derangement();
 Function: get derangements for @data.
 Returns : returns a permutation of items from @data (see L&lt;/new()&gt;),
           where none of the items appear in their natural order.  repeated calls
           retrieve all unique derangements of @data elements.  a returned empty
           list signifies all derangements have been iterated.
 Args    : none.
</pre> <h3><b>factorial()</b></h3>
<pre> Usage   : my $f = factorial(4); #returns 24, or 4*3*2*1
 Function: calculates n! (n factorial).
 Returns : undef if n is non-integer or n &lt; 0
 Args    : a positive, non-zero integer
 Note    : this function is used internally by combine() and permute()
</pre> <h3><b>permute()</b></h3>
<pre> Usage   : my @permutations = permute(@n);
 Function: implements nPk (n permute k) (where k == n), or n!/(n-k)!
            returns all unique permutations of k items from set n
           (where n == k, see &quot;Note&quot; below).  items in n are assumed to
           be character data, and are copied into the return data
           structure.
 Example : my @n = qw(a b c);
           my @p = permute(@n);
           print join &quot;\n&quot;, map { join &quot; &quot;, @$_ } @p;
           # prints:
           # b a c
           # b c a
           # c b a
           # c a b
           # a c b
           # a b c
 Returns : a list of arrays, where each array contains a permutation of
           k items from n (where k == n).
 Args    : a list of items to be permuted.
 Note    : k should really be parameterizable.  this will happen
           in a later version of the module.  send me a patch to
           make that version come out sooner.
 Notes   : data is internally assumed to be alphanumeric.  this is necessary
           to efficiently generate combinations of large sets.  if you need
           combinations of non-alphanumeric data, or on data
           C&lt;sort {$a cmp $b}&gt; would not be appropriate, use the
           object-oriented API.  See L&lt;/new()&gt;, and the B&lt;compare&gt; option.
           Identical items are assumed to be non-unique.  That is, calling
           C&lt;permute('a','a') yields two sets: {a,a}, and {a,a}.  See
           L&lt;/next_string() if this is not the desired behavior.
</pre> <h2>CONSTRUCTOR</h2> <h3><b>new()</b></h3>
<pre> Usage   : my $c = Math::Combinatorics-&gt;new( count =&gt; 2,       #treated as int
                                             data =&gt; [1,2,3,4] #arrayref or anonymous array
                                           );
 Function: build a new Math::Combinatorics object.
 Returns : a Math::Combinatorics object
 Args    : count     - required for combinatoric functions/methods.  number of elements to be
                       present in returned set(s).
           data      - required for combinatoric B&lt;AND&gt; permutagenic functions/methods.  this is the
                       set elements are chosen from.  B&lt;NOTE&gt;: this array is modified in place; make
                       a copy of your array if the order matters in the caller's space.
           frequency - optional vector of data frequencies.  must be the same length as the B&lt;data&gt;
                       constructor argument.  These two constructor calls here are equivalent:
                         $a = 'a';
                         $b = 'b';
                         Math::Combinatorics-&gt;new( count=&gt;2, data=&gt;[\$a,\$a,\$a,\$a,\$a,\$b,\$b] );
                         Math::Combinatorics-&gt;new( count=&gt;2, data=&gt;[\$a,\$b], frequency=&gt;[5,2] );
                       so why use this?  sometimes it's useful to have multiple identical entities in
                       a set (in set theory jargon, this is called a &quot;bag&quot;, See L&lt;Set::Bag&gt;).
           compare   - optional subroutine reference used in sorting elements of the set.  examples:
                       #appropriate for character elements
                       compare =&gt; sub { $_[0] cmp $_[1] }
                       #appropriate for numeric elements
                       compare =&gt; sub { $_[0] &lt;=&gt; $_[1] }
                       #appropriate for object elements, perhaps
                       compare =&gt; sub { $_[0]-&gt;value &lt;=&gt; $_[1]-&gt;value }
                     The default sort mechanism is based on references, and cannot be predicted.
                     Improvements for a more flexible compare() mechanism are most welcome.
</pre> <h2>OBJECT METHODS</h2> <h3><b>next_combination()</b></h3>
<pre> Usage   : my @combo = $c-&gt;next_combination();
 Function: get combinations of size $count from @data.
 Returns : returns a combination of $count items from @data (see L&lt;/new()&gt;).
           repeated calls retrieve all unique combinations of $count elements.
           a returned empty list signifies all combinations have been iterated.
 Note    : this method may only be used if a B&lt;frequency&gt; argument is B&lt;NOT&gt;
           given to L&lt;/new()&gt;, otherwise use L&lt;/next_multiset()&gt;.
 Args    : none.
</pre> <h3><b>next_multiset()</b></h3>
<pre> Usage   : my @multiset = $c-&gt;next_multiset();
 Function: get multisets for @data.
 Returns : returns a multiset of items from @data (see L&lt;/new()&gt;).
           a multiset is a special type of combination where the set from which
           combinations are drawn contains items that are indistinguishable.  use
           L&lt;/next_multiset()&gt; when a B&lt;frequency&gt; argument is passed to L&lt;/new()&gt;.
           repeated calls retrieve all unique multisets of @data elements.  a
           returned empty list signifies all multisets have been iterated.
 Note    : this method may only be used if a B&lt;frequency&gt; argument is given to
           L&lt;/new()&gt;, otherwise use L&lt;/next_combination()&gt;.
 Args    : none.
</pre> <h3><b>next_permutation()</b></h3>
<pre> Usage   : my @permu = $c-&gt;next_permutation();
 Function: get permutations of elements in @data.
 Returns : returns a permutation of items from @data (see L&lt;/new()&gt;).
           repeated calls retrieve all unique permutations of @data elements.
           a returned empty list signifies all permutations have been iterated.
 Note    : this method may only be used if a B&lt;frequency&gt; argument is B&lt;NOT&gt;
           given to L&lt;/new()&gt;, otherwise use L&lt;/next_string()&gt;.
 Args    : none.
</pre> <h3><b>next_string()</b></h3>
<pre> Usage   : my @string = $c-&gt;next_string();
 Function: get strings for @data.
 Returns : returns a multiset of items from @data (see L&lt;/new()&gt;).
           a multiset is a special type of permutation where the set from which
           combinations are drawn contains items that are indistinguishable.  use
           L&lt;/next_permutation()&gt; when a B&lt;frequency&gt; argument is passed to L&lt;/new()&gt;.
           repeated calls retrieve all unique multisets of @data elements.  a
           returned empty list signifies all strings have been iterated.
 Note    : this method may only be used if a B&lt;frequency&gt; argument is given to
           L&lt;/new()&gt;, otherwise use L&lt;/next_permutation()&gt;.
 Args    : none.
</pre> <h2>INTERNAL FUNCTIONS AND METHODS</h2> <h3><b>sum()</b></h3>
<pre> Usage   : my $sum = sum(1,2,3); # returns 6
 Function: sums a list of integers.  non-integer list elements are ignored
 Returns : sum of integer items in arguments passed in
 Args    : a list of integers
 Note    : this function is used internally by combine()
</pre> <h3><b>compare()</b></h3>
<pre> Usage   : $obj-&gt;compare()
 Function: internal, undocumented.  holds a comparison coderef.
 Returns : value of compare (a coderef)
</pre> <h3><b>count()</b></h3>
<pre> Usage   : $obj-&gt;count()
 Function: internal, undocumented.  holds the &quot;k&quot; in nCk or nPk.
 Returns : value of count (an int)
</pre> <h3><b>data()</b></h3>
<pre> Usage   : $obj-&gt;data()
 Function: internal, undocumented.  holds the set &quot;n&quot; in nCk or nPk.
 Returns : value of data (an arrayref)
</pre> <h3><b>swap()</b></h3>
<p>internal, undocumented.</p> <h3><b>reverse()</b></h3>
<p>internal, undocumented.</p> <h3><b>rotate()</b></h3>
<p>internal, undocumented.</p> <h3><b>upper_bound()</b></h3>
<p>internal, undocumented.</p> <h3><b>lower_bound()</b></h3>
<p>internal, undocumented.</p> <h3><b>_permutation_cursor()</b></h3>
<pre> Usage   : $obj-&gt;_permutation_cursor()
 Function: internal method.  cursor on permutation iterator order.
 Returns : value of _permutation_cursor (an arrayref)
 Args    : none
</pre>
