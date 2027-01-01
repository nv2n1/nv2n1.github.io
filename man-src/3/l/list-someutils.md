---
title: "List::SomeUtils(3)"
name: "list-someutils"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-someutils/"
description: "List::SomeUtils – Provide the stuff missing in List::Util"
---

<p>List::SomeUtils – Provide the stuff missing in List::Util</p> <h2>VERSION</h2>
<p>version 0.59</p> <h2>SYNOPSIS</h2>
<pre><code>    # import specific functions
    use List::SomeUtils qw( any uniq );
    if ( any {/foo/} uniq @has_duplicates ) {
        # do stuff
    }
    # import everything
    use List::SomeUtils ':all';</code></pre><h2>DESCRIPTION</h2>
<p><b>List::SomeUtils</b> provides some trivial but commonly needed functionality on lists which is not going to go into List::Util.</p>
<p>All of the below functions are implementable in only a couple of lines of Perl code. Using the functions from this module however should give slightly better performance as everything is implemented in C. The pure-Perl implementation of these functions only serves as a fallback in case the C portions of this module couldn't be compiled on this machine.</p> <h2>WHY DOES THIS MODULE EXIST?</h2>
<p>You might wonder why this module exists when we already have List::MoreUtils. In fact, this module is (nearly) the same code as is found in LMU with no significant changes. However, the LMU distribution depends on several modules for configuration (to run the Makefile.PL) that some folks in the Perl community don't think are appropriate for a module high upstream in the CPAN river.</p>
<p>I (Dave Rolsky) don't have a strong opinion on this, but I <i>do</i> like the functions provided by LMU, and I'm tired of getting patches and PRs to remove LMU from my code.</p>
<p>This distribution exists to let me use the functionality I like without having to get into tiring arguments about issues I don't really care about.</p> <h2>EXPORTS</h2> <h3>Default behavior</h3>
<p>Nothing by default. To import all of this module's symbols use the &quot;:all&quot; tag. Otherwise functions can be imported by name as usual:</p>

<pre>    use List::SomeUtils ':all';
    use List::SomeUtils qw{ any firstidx };
</pre>
<p>Because historical changes to the API might make upgrading List::SomeUtils difficult for some projects, the legacy API is available via special import tags.</p> <h2>FUNCTIONS</h2> <h3>Junctions</h3>
<p><i></i><i>Treatment of an empty list</i><i></i></p>
<p>There are two schools of thought for how to evaluate a junction on an empty list:</p>
<ul> <li>Reduction to an identity (boolean)</li> <li>Result is undefined (three-valued)</li>
</ul>
<p>In the first case, the result of the junction applied to the empty list is determined by a mathematical reduction to an identity depending on whether the underlying comparison is &quot;or&quot; or &quot;and&quot;. Conceptually:</p>

<pre>                    &quot;any are true&quot;      &quot;all are true&quot;
                    --------------      --------------
    2 elements:     A || B || 0         A &amp;&amp; B &amp;&amp; 1
    1 element:      A || 0              A &amp;&amp; 1
    0 elements:     0                   1
</pre>
<p>In the second case, three-value logic is desired, in which a junction applied to an empty list returns &quot;undef&quot; rather than true or false</p>
<p>Junctions with a &quot;_u&quot; suffix implement three-valued logic. Those without are boolean.</p>
<p><i>all BLOCK LIST</i></p>
<p><i>all_u BLOCK LIST</i></p>
<p>Returns a true value if all items in LIST meet the criterion given through BLOCK. Sets $_ for each item in LIST in turn:</p>

<pre>  print &quot;All values are non-negative&quot;
    if all { $_ &gt;= 0 } ($x, $y, $z);
</pre>
<p>For an empty LIST, &quot;all&quot; returns true (i.e. no values failed the condition) and &quot;all_u&quot; returns &quot;undef&quot;.</p>
<p>Thus, &quot;all_u(@list)&quot; is equivalent to &quot;@list ? all(@list) : undef&quot;.</p>
<p><b>Note</b>: because Perl treats &quot;undef&quot; as false, you must check the return value of &quot;all_u&quot; with &quot;defined&quot; or you will get the opposite result of what you expect.</p>
<p><i>any BLOCK LIST</i></p>
<p><i>any_u BLOCK LIST</i></p>
<p>Returns a true value if any item in LIST meets the criterion given through BLOCK. Sets $_ for each item in LIST in turn:</p>

<pre>  print &quot;At least one non-negative value&quot;
    if any { $_ &gt;= 0 } ($x, $y, $z);
</pre>
<p>For an empty LIST, &quot;any&quot; returns false and &quot;any_u&quot; returns &quot;undef&quot;.</p>
<p>Thus, &quot;any_u(@list)&quot; is equivalent to &quot;@list ? any(@list) : undef&quot;.</p>
<p><i>none BLOCK LIST</i></p>
<p><i>none_u BLOCK LIST</i></p>
<p>Logically the negation of &quot;any&quot;. Returns a true value if no item in LIST meets the criterion given through BLOCK. Sets $_ for each item in LIST in turn:</p>

<pre>  print &quot;No non-negative values&quot;
    if none { $_ &gt;= 0 } ($x, $y, $z);
</pre>
<p>For an empty LIST, &quot;none&quot; returns true (i.e. no values failed the condition) and &quot;none_u&quot; returns &quot;undef&quot;.</p>
<p>Thus, &quot;none_u(@list)&quot; is equivalent to &quot;@list ? none(@list) : undef&quot;.</p>
<p><b>Note</b>: because Perl treats &quot;undef&quot; as false, you must check the return value of &quot;none_u&quot; with &quot;defined&quot; or you will get the opposite result of what you expect.</p>
<p><i>notall BLOCK LIST</i></p>
<p><i>notall_u BLOCK LIST</i></p>
<p>Logically the negation of &quot;all&quot;. Returns a true value if not all items in LIST meet the criterion given through BLOCK. Sets $_ for each item in LIST in turn:</p>

<pre>  print &quot;Not all values are non-negative&quot;
    if notall { $_ &gt;= 0 } ($x, $y, $z);
</pre>
<p>For an empty LIST, &quot;notall&quot; returns false and &quot;notall_u&quot; returns &quot;undef&quot;.</p>
<p>Thus, &quot;notall_u(@list)&quot; is equivalent to &quot;@list ? notall(@list) : undef&quot;.</p>
<p><i>one BLOCK LIST</i></p>
<p><i>one_u BLOCK LIST</i></p>
<p>Returns a true value if precisely one item in LIST meets the criterion given through BLOCK. Sets $_ for each item in LIST in turn:</p>

<pre>    print &quot;Precisely one value defined&quot;
        if one { defined($_) } @list;
</pre>
<p>Returns false otherwise.</p>
<p>For an empty LIST, &quot;one&quot; returns false and &quot;one_u&quot; returns &quot;undef&quot;.</p>
<p>The expression &quot;one BLOCK LIST&quot; is almost equivalent to &quot;1 == true BLOCK LIST&quot;, except for short-cutting. Evaluation of BLOCK will immediately stop at the second true value.</p> <h3>Transformation</h3>
<p><i>apply BLOCK LIST</i></p>
<p>Makes a copy of the list and then passes each element <i>from the copy</i> to the BLOCK. Any changes or assignments to $_ in the BLOCK will only affect the elements of the new list. However, if $_ is a reference then changes to the referenced value will be seen in both the original and new list.</p>
<p>This function is similar to &quot;map&quot; but will not modify the elements of the input list:</p>

<pre>  my @list = (1 .. 4);
  my @mult = apply { $_ *= 2 } @list;
  print &quot;\@list = @list\n&quot;;
  print &quot;\@mult = @mult\n&quot;;
  __END__
  @list = 1 2 3 4
  @mult = 2 4 6 8
</pre>
<p>Think of it as syntactic sugar for</p>

<pre>  for (my @mult = @list) { $_ *= 2 }
</pre>
<p>Note that you must alter $_ directly inside BLOCK in order for changes to make effect. New value returned from the BLOCK are ignored:</p>

<pre>  # @new is identical to @list.
  my @new = apply { $_ * 2 } @list;
  # @new is different from @list
  my @new = apply { $_ =* 2 } @list;
</pre>
<p><i>insert_after BLOCK VALUE LIST</i></p>
<p>Inserts VALUE after the first item in LIST for which the criterion in BLOCK is true. Sets $_ for each item in LIST in turn.</p>

<pre>  my @list = qw/This is a list/;
  insert_after { $_ eq &quot;a&quot; } &quot;longer&quot; =&gt; @list;
  print &quot;@list&quot;;
  __END__
  This is a longer list
</pre>
<p><i>insert_after_string STRING VALUE LIST</i></p>
<p>Inserts VALUE after the first item in LIST which is equal to STRING.</p>

<pre>  my @list = qw/This is a list/;
  insert_after_string &quot;a&quot;, &quot;longer&quot; =&gt; @list;
  print &quot;@list&quot;;
  __END__
  This is a longer list
</pre>
<p><i>pairwise BLOCK ARRAY1 ARRAY2</i></p>
<p>Evaluates BLOCK for each pair of elements in ARRAY1 and ARRAY2 and returns a new list consisting of BLOCK's return values. The two elements are set to $a and $b. Note that those two are aliases to the original value so changing them will modify the input arrays.</p>

<pre>  @a = (1 .. 5);
  @b = (11 .. 15);
  @x = pairwise { $a + $b } @a, @b;     # returns 12, 14, 16, 18, 20
  # mesh with pairwise
  @a = qw/a b c/;
  @b = qw/1 2 3/;
  @x = pairwise { ($a, $b) } @a, @b;    # returns a, 1, b, 2, c, 3
</pre>
<p><i>mesh ARRAY1 ARRAY2 [ ARRAY3 ... ]</i></p>
<p><i>zip ARRAY1 ARRAY2 [ ARRAY3 ... ]</i></p>
<p>Returns a list consisting of the first elements of each array, then the second, then the third, etc, until all arrays are exhausted.</p>
<p>Examples:</p>

<pre>  @x = qw/a b c d/;
  @y = qw/1 2 3 4/;
  @z = mesh @x, @y;         # returns a, 1, b, 2, c, 3, d, 4
  @a = ('x');
  @b = ('1', '2');
  @c = qw/zip zap zot/;
  @d = mesh @a, @b, @c;   # x, 1, zip, undef, 2, zap, undef, undef, zot
</pre>
<p>&quot;zip&quot; is an alias for &quot;mesh&quot;.</p>
<p><i>uniq LIST</i></p>
<p><i>distinct LIST</i></p>
<p>Returns a new list by stripping duplicate values in LIST by comparing the values as hash keys, except that undef is considered separate from ''. The order of elements in the returned list is the same as in LIST. In scalar context, returns the number of unique elements in LIST.</p>

<pre>  my @x = uniq 1, 1, 2, 2, 3, 5, 3, 4; # returns 1 2 3 5 4
  my $x = uniq 1, 1, 2, 2, 3, 5, 3, 4; # returns 5
  # returns &quot;Mike&quot;, &quot;Michael&quot;, &quot;Richard&quot;, &quot;Rick&quot;
  my @n = distinct &quot;Mike&quot;, &quot;Michael&quot;, &quot;Richard&quot;, &quot;Rick&quot;, &quot;Michael&quot;, &quot;Rick&quot;
  # returns '', undef, 'S1', A5'
  my @s = distinct '', undef, 'S1', 'A5'
  # returns '', undef, 'S1', A5'
  my @w = uniq undef, '', 'S1', 'A5'
</pre>
<p>&quot;distinct&quot; is an alias for &quot;uniq&quot;.</p>
<p><b>RT#49800</b> can be used to give feedback about this behavior.</p>
<p><i>singleton</i></p>
<p>Returns a new list by stripping values in LIST occurring more than once by comparing the values as hash keys, except that undef is considered separate from ''. The order of elements in the returned list is the same as in LIST. In scalar context, returns the number of elements occurring only once in LIST.</p>

<pre>  my @x = singleton 1,1,2,2,3,4,5 # returns 3 4 5
</pre> <h3>Partitioning</h3>
<p><i>after BLOCK LIST</i></p>
<p>Returns a list of the values of LIST after (and not including) the point where BLOCK returns a true value. Sets $_ for each element in LIST in turn.</p>

<pre>  @x = after { $_ % 5 == 0 } (1..9);    # returns 6, 7, 8, 9
</pre>
<p><i>after_incl BLOCK LIST</i></p>
<p>Same as &quot;after&quot; but also includes the element for which BLOCK is true.</p>
<p><i>before BLOCK LIST</i></p>
<p>Returns a list of values of LIST up to (and not including) the point where BLOCK returns a true value. Sets $_ for each element in LIST in turn.</p>
<p><i>before_incl BLOCK LIST</i></p>
<p>Same as &quot;before&quot; but also includes the element for which BLOCK is true.</p>
<p><i>part BLOCK LIST</i></p>
<p>Partitions LIST based on the return value of BLOCK which denotes into which partition the current value is put.</p>
<p>Returns a list of the partitions thusly created. Each partition created is a reference to an array.</p>

<pre>  my $i = 0;
  my @part = part { $i++ % 2 } 1 .. 8;   # returns [1, 3, 5, 7], [2, 4, 6, 8]
</pre>
<p>You can have a sparse list of partitions as well where non-set partitions will be undef:</p>

<pre>  my @part = part { 2 } 1 .. 10;            # returns undef, undef, [ 1 .. 10 ]
</pre>
<p>Be careful with negative values, though:</p>

<pre>  my @part = part { -1 } 1 .. 10;
  __END__
  Modification of non-creatable array value attempted, subscript -1 ...
</pre>
<p>Negative values are only ok when they refer to a partition previously created:</p>

<pre>  my @idx  = ( 0, 1, -1 );
  my $i    = 0;
  my @part = part { $idx[$i++ % 3] } 1 .. 8; # [1, 4, 7], [2, 3, 5, 6, 8]
</pre> <h3>Iteration</h3>
<p><i>each_array ARRAY1 ARRAY2 ...</i></p>
<p>Creates an array iterator to return the elements of the list of arrays ARRAY1, ARRAY2 throughout ARRAYn in turn. That is, the first time it is called, it returns the first element of each array. The next time, it returns the second elements. And so on, until all elements are exhausted.</p>
<p>This is useful for looping over more than one array at once:</p>

<pre>  my $ea = each_array(@a, @b, @c);
  while ( my ($a, $b, $c) = $ea-&gt;() )   { .... }
</pre>
<p>The iterator returns the empty list when it reached the end of all arrays.</p>
<p>If the iterator is passed an argument of '&quot;index&quot;', then it returns the index of the last fetched set of values, as a scalar.</p>
<p><i>each_arrayref LIST</i></p>
<p>Like each_array, but the arguments are references to arrays, not the plain arrays.</p>
<p><i>natatime EXPR, LIST</i></p>
<p>Creates an array iterator, for looping over an array in chunks of $n items at a time. (n at a time, get it?). An example is probably a better explanation than I could give in words.</p>
<p>Example:</p>

<pre>  my @x = ('a' .. 'g');
  my $it = natatime 3, @x;
  while (my @vals = $it-&gt;())
  {
    print &quot;@vals\n&quot;;
  }
</pre>
<p>This prints</p>

<pre>  a b c
  d e f
  g
</pre> <h3>Searching</h3>
<p><i>bsearch BLOCK LIST</i></p>
<p>Performs a binary search on LIST which must be a sorted list of values. BLOCK must return a negative value if the current element (stored in $_) is smaller, a positive value if it is bigger and zero if it matches.</p>
<p>Returns a boolean value in scalar context. In list context, it returns the element if it was found, otherwise the empty list.</p>
<p><i>bsearchidx BLOCK LIST</i></p>
<p><i>bsearch_index BLOCK LIST</i></p>
<p>Performs a binary search on LIST which must be a sorted list of values. BLOCK must return a negative value if the current element (stored in $_) is smaller, a positive value if it is bigger and zero if it matches.</p>
<p>Returns the index of found element, otherwise &quot;-1&quot;.</p>
<p>&quot;bsearch_index&quot; is an alias for &quot;bsearchidx&quot;.</p>
<p><i>firstval BLOCK LIST</i></p>
<p><i>first_value BLOCK LIST</i></p>
<p>Returns the first element in LIST for which BLOCK evaluates to true. Each element of LIST is set to $_ in turn. Returns &quot;undef&quot; if no such element has been found.</p>
<p>&quot;first_value&quot; is an alias for &quot;firstval&quot;.</p>
<p><i>onlyval BLOCK LIST</i></p>
<p><i>only_value BLOCK LIST</i></p>
<p>Returns the only element in LIST for which BLOCK evaluates to true. Sets $_ for each item in LIST in turn. Returns &quot;undef&quot; if no such element has been found.</p>
<p>&quot;only_value&quot; is an alias for &quot;onlyval&quot;.</p>
<p><i>lastval BLOCK LIST</i></p>
<p><i>last_value BLOCK LIST</i></p>
<p>Returns the last value in LIST for which BLOCK evaluates to true. Each element of LIST is set to $_ in turn. Returns &quot;undef&quot; if no such element has been found.</p>
<p>&quot;last_value&quot; is an alias for &quot;lastval&quot;.</p>
<p><i>firstres BLOCK LIST</i></p>
<p><i>first_result BLOCK LIST</i></p>
<p>Returns the result of BLOCK for the first element in LIST for which BLOCK evaluates to true. Each element of LIST is set to $_ in turn. Returns &quot;undef&quot; if no such element has been found.</p>
<p>&quot;first_result&quot; is an alias for &quot;firstres&quot;.</p>
<p><i>onlyres BLOCK LIST</i></p>
<p><i>only_result BLOCK LIST</i></p>
<p>Returns the result of BLOCK for the first element in LIST for which BLOCK evaluates to true. Sets $_ for each item in LIST in turn. Returns &quot;undef&quot; if no such element has been found.</p>
<p>&quot;only_result&quot; is an alias for &quot;onlyres&quot;.</p>
<p><i>lastres BLOCK LIST</i></p>
<p><i>last_result BLOCK LIST</i></p>
<p>Returns the result of BLOCK for the last element in LIST for which BLOCK evaluates to true. Each element of LIST is set to $_ in turn. Returns &quot;undef&quot; if no such element has been found.</p>
<p>&quot;last_result&quot; is an alias for &quot;lastres&quot;.</p>
<p><i>indexes BLOCK LIST</i></p>
<p>Evaluates BLOCK for each element in LIST (assigned to $_) and returns a list of the indices of those elements for which BLOCK returned a true value. This is just like &quot;grep&quot; only that it returns indices instead of values:</p>

<pre>  @x = indexes { $_ % 2 == 0 } (1..10);   # returns 1, 3, 5, 7, 9
</pre>
<p><i>firstidx BLOCK LIST</i></p>
<p><i>first_index BLOCK LIST</i></p>
<p>Returns the index of the first element in LIST for which the criterion in BLOCK is true. Sets $_ for each item in LIST in turn:</p>

<pre>  my @list = (1, 4, 3, 2, 4, 6);
  printf &quot;item with index %i in list is 4&quot;, firstidx { $_ == 4 } @list;
  __END__
  item with index 1 in list is 4
</pre>
<p>Returns &quot;-1&quot; if no such item could be found.</p>
<p>&quot;first_index&quot; is an alias for &quot;firstidx&quot;.</p>
<p><i>onlyidx BLOCK LIST</i></p>
<p><i>only_index BLOCK LIST</i></p>
<p>Returns the index of the only element in LIST for which the criterion in BLOCK is true. Sets $_ for each item in LIST in turn:</p>

<pre>    my @list = (1, 3, 4, 3, 2, 4);
    printf &quot;unique index of item 2 in list is %i&quot;, onlyidx { $_ == 2 } @list;
    __END__
    unique index of item 2 in list is 4
</pre>
<p>Returns &quot;-1&quot; if either no such item or more than one of these has been found.</p>
<p>&quot;only_index&quot; is an alias for &quot;onlyidx&quot;.</p>
<p><i>lastidx BLOCK LIST</i></p>
<p><i>last_index BLOCK LIST</i></p>
<p>Returns the index of the last element in LIST for which the criterion in BLOCK is true. Sets $_ for each item in LIST in turn:</p>

<pre>  my @list = (1, 4, 3, 2, 4, 6);
  printf &quot;item with index %i in list is 4&quot;, lastidx { $_ == 4 } @list;
  __END__
  item with index 4 in list is 4
</pre>
<p>Returns &quot;-1&quot; if no such item could be found.</p>
<p>&quot;last_index&quot; is an alias for &quot;lastidx&quot;.</p> <h3>Sorting</h3>
<p><i>sort_by BLOCK LIST</i></p>
<p>Returns the list of values sorted according to the string values returned by the KEYFUNC block or function. A typical use of this may be to sort objects according to the string value of some accessor, such as</p>

<pre>  sort_by { $_-&gt;name } @people
</pre>
<p>The key function is called in scalar context, being passed each value in turn as both $_ and the only argument in the parameters, @_. The values are then sorted according to string comparisons on the values returned. This is equivalent to</p>

<pre>  sort { $a-&gt;name cmp $b-&gt;name } @people
</pre>
<p>except that it guarantees the name accessor will be executed only once per value. One interesting use-case is to sort strings which may have numbers embedded in them &quot;naturally&quot;, rather than lexically.</p>

<pre>  sort_by { s/(\d+)/sprintf &quot;%09d&quot;, $1/eg; $_ } @strings
</pre>
<p>This sorts strings by generating sort keys which zero-pad the embedded numbers to some level (9 digits in this case), helping to ensure the lexical sort puts them in the correct order.</p>
<p><i>nsort_by BLOCK LIST</i></p>
<p>Similar to sort_by but compares its key values numerically.</p> <h3>Counting and calculation</h3>
<p><i>true BLOCK LIST</i></p>
<p>Counts the number of elements in LIST for which the criterion in BLOCK is true. Sets $_ for each item in LIST in turn:</p>

<pre>  printf &quot;%i item(s) are defined&quot;, true { defined($_) } @list;
</pre>
<p><i>false BLOCK LIST</i></p>
<p>Counts the number of elements in LIST for which the criterion in BLOCK is false. Sets $_ for each item in LIST in turn:</p>

<pre>  printf &quot;%i item(s) are not defined&quot;, false { defined($_) } @list;
</pre>
<p><i>minmax LIST</i></p>
<p>Calculates the minimum and maximum of LIST and returns a two element list with the first element being the minimum and the second the maximum. Returns the empty list if LIST was empty.</p>
<p>The &quot;minmax&quot; algorithm differs from a naive iteration over the list where each element is compared to two values being the so far calculated min and max value in that it only requires 3n/2 - 2 comparisons. Thus it is the most efficient possible algorithm.</p>
<p>However, the Perl implementation of it has some overhead simply due to the fact that there are more lines of Perl code involved. Therefore, LIST needs to be fairly big in order for &quot;minmax&quot; to win over a naive implementation. This limitation does not apply to the XS version.</p>
<p><i>mode LIST</i></p>
<p>Calculates the most common items in the list and returns them as a list. This is effectively done by string comparisons, so references will be stringified. If they implement string overloading, this will be used.</p>
<p>If more than one item appears the same number of times in the list, all such items will be returned. For example, the mode of a unique list is the list itself.</p>
<p>This function returns a list in list context. In scalar context it returns a count indicating the number of modes in the list.</p> <h2>MAINTENANCE</h2>
<p>The maintenance goal is to preserve the documented semantics of the API; bug fixes that bring actual behavior in line with semantics are allowed. New API functions may be added over time. If a backwards incompatible change is unavoidable, we will attempt to provide support for the legacy API using the same export tag mechanism currently in place.</p>
<p>This module attempts to use few non-core dependencies. Non-core configuration and testing modules will be bundled when reasonable; run-time dependencies will be added only if they deliver substantial benefit.</p> <h2>KNOWN ISSUES</h2>
<p>There is a problem with a bug in 5.6.x perls. It is a syntax error to write things like:</p>

<pre>    my @x = apply { s/foo/bar/ } qw{ foo bar baz };
</pre>
<p>It has to be written as either</p>

<pre>    my @x = apply { s/foo/bar/ } 'foo', 'bar', 'baz';
</pre>
<p>or</p>

<pre>    my @x = apply { s/foo/bar/ } my @dummy = qw/foo bar baz/;
</pre>
<p>Perl 5.5.x and Perl 5.8.x don't suffer from this limitation.</p>
<p>If you have a functionality that you could imagine being in this module, please drop me a line. This module's policy will be less strict than List::Util's when it comes to additions as it isn't a core module.</p>
<p>When you report bugs, it would be nice if you could additionally give me the output of your program with the environment variable &quot;LIST_MOREUTILS_PP&quot; set to a true value. That way I know where to look for the problem (in XS, pure-Perl or possibly both).</p> <h2>THANKS</h2> <h3>Tassilo von Parseval</h3>
<p>Credits go to a number of people: Steve Purkis for giving me namespace advice and James Keenan and Terrence Branno for their effort of keeping the CPAN tidier by making List::Util obsolete.</p>
<p>Brian McCauley suggested the inclusion of <b>apply()</b> and provided the pure-Perl implementation for it.</p>
<p>Eric J. Roode asked me to add all functions from his module &quot;List::SomeUtil&quot; into this one. With minor modifications, the pure-Perl implementations of those are by him.</p>
<p>The bunch of people who almost immediately pointed out the many problems with the glitchy 0.07 release (Slaven Rezic, Ron Savage, CPAN testers).</p>
<p>A particularly nasty memory leak was spotted by Thomas A. Lowery.</p>
<p>Lars Thegler made me aware of problems with older Perl versions.</p>
<p>Anno Siegel de-orphaned <b>each_arrayref()</b>.</p>
<p>David Filmer made me aware of a problem in each_arrayref that could ultimately lead to a segfault.</p>
<p>Ricardo Signes suggested the inclusion of <b>part()</b> and provided the Perl-implementation.</p>
<p>Robin Huston kindly fixed a bug in perl's MULTICALL API to make the XS-implementation of <b>part()</b> work.</p> <h3>Jens Rehsack</h3>
<p>Credits goes to all people contributing feedback during the v0.400 development releases.</p>
<p>Special thanks goes to David Golden who spent a lot of effort to develop a design to support current state of CPAN as well as ancient software somewhere in the dark. He also contributed a lot of patches to refactor the API frontend to welcome any user of List::SomeUtils - from ancient past to recently last used.</p>
<p>Toby Inkster provided a lot of useful feedback for sane importer code and was a nice sounding board for API discussions.</p>
<p>Peter Rabbitson provided a sane git repository setup containing entire package history.</p> <h2>TODO</h2>
<p>A pile of requests from other people is still pending further processing in my mailbox. This includes:</p>
<ul> <li>List::Util export pass-through <p>Allow <b>List::SomeUtils</b> to pass-through the regular List::Util functions to end users only need to &quot;use&quot; the one module.</p> </li> <li>uniq_by(&amp;@) <p>Use code-reference to extract a key based on which the uniqueness is determined. Suggested by Aaron Crane.</p> </li> <li>delete_index</li> <li>random_item</li> <li>random_item_delete_index</li> <li>list_diff_hash</li> <li>list_diff_inboth</li> <li>list_diff_infirst</li> <li>list_diff_insecond <p>These were all suggested by Dan Muey.</p> </li> <li>listify <p>Always return a flat list when either a simple scalar value was passed or an array-reference. Suggested by Mark Summersault.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>List::Util, List::AllUtils, List::UtilsBy</p> <h2>HISTORICAL COPYRIGHT</h2>
<p>Some parts copyright 2011 Aaron Crane.</p>
<p>Copyright 2004 - 2010 by Tassilo von Parseval</p>
<p>Copyright 2013 - 2015 by Jens Rehsack</p> <h2>SUPPORT</h2>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/List-SomeUtils/issues&gt;.</p> <h2>SOURCE</h2>
<p>The source code repository for List-SomeUtils can be found at &lt;https://github.com/houseabsolute/List-SomeUtils&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://houseabsolute.com/foss-donations/&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</li> <li>Adam Kennedy &lt;adamk@cpan.org&gt;</li> <li>Jens Rehsack &lt;rehsack@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>CONTRIBUTORS</h2>
<ul> <li>Aaron Crane &lt;arc@cpan.org&gt;</li> <li>BackPan &lt;BackPan&gt;</li> <li>bay-max1 &lt;34803732+bay-max1@users.noreply.github.com&gt;</li> <li>Brad Forschinger &lt;bnjf@bnjf.id.au&gt;</li> <li>David Golden &lt;dagolden@cpan.org&gt;</li> <li>jddurand &lt;jeandamiendurand@free.fr&gt;</li> <li>Jens Rehsack &lt;sno@netbsd.org&gt;</li> <li>J.R. Mash &lt;jrmash@cpan.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Toby Inkster &lt;mail@tobyinkster.co.uk&gt;</li> <li>Tokuhiro Matsuno &lt;tokuhirom@cpan.org&gt;</li> <li>Tom Wyant &lt;wyant@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Dave Rolsky &lt;autarch@urth.org&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
