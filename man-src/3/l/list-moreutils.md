---
title: "List::MoreUtils(3)"
name: "list-moreutils"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-moreutils/"
description: "List::MoreUtils – Provide the stuff missing in List::Util"
---

<p>List::MoreUtils – Provide the stuff missing in List::Util</p> <h2>SYNOPSIS</h2>
<pre><code>    # import specific functions
    use List::MoreUtils qw(any uniq);
    if ( any { /foo/ } uniq @has_duplicates ) {
        # do stuff
    }
    # import everything
    use List::MoreUtils ':all';
    # import by API
    # has "original" any/all/none/notall behavior
    use List::MoreUtils ':like_0.22';
    # 0.22 + bsearch
    use List::MoreUtils ':like_0.24';
    # has "simplified" any/all/none/notall behavior + (n)sort_by
    use List::MoreUtils ':like_0.33';</code></pre><h2>DESCRIPTION</h2>
<p><b>List::MoreUtils</b> provides some trivial but commonly needed functionality on lists which is not going to go into List::Util.</p>
<p>All of the below functions are implementable in only a couple of lines of Perl code. Using the functions from this module however should give slightly better performance as everything is implemented in C. The pure-Perl implementation of these functions only serves as a fallback in case the C portions of this module couldn't be compiled on this machine.</p> <h2>EXPORTS</h2> <h3>Default behavior</h3>
<p>Nothing by default. To import all of this module's symbols use the &quot;:all&quot; tag. Otherwise functions can be imported by name as usual:</p>

<pre>    use List::MoreUtils ':all';
    use List::MoreUtils qw{ any firstidx };
</pre>
<p>Because historical changes to the API might make upgrading List::MoreUtils difficult for some projects, the legacy API is available via special import tags.</p> <h3>Like version 0.22 (last release with original API)</h3>
<p>This API was available from 2006 to 2009, returning undef for empty lists on &quot;all&quot;/&quot;any&quot;/&quot;none&quot;/&quot;notall&quot;:</p>

<pre>    use List::MoreUtils ':like_0.22';
</pre>
<p>This import tag will import all functions available as of version 0.22. However, it will import &quot;any_u&quot; as &quot;any&quot;, &quot;all_u&quot; as &quot;all&quot;, &quot;none_u&quot; as &quot;none&quot;, and &quot;notall_u&quot; as &quot;notall&quot;.</p> <h3>Like version 0.24 (first incompatible change)</h3>
<p>This API was available from 2010 to 2011. It changed the return value of &quot;none&quot; and added the &quot;bsearch&quot; function.</p>

<pre>    use List::MoreUtils ':like_0.24';
</pre>
<p>This import tag will import all functions available as of version 0.24. However it will import &quot;any_u&quot; as &quot;any&quot;, &quot;all_u&quot; as &quot;all&quot;, and &quot;notall_u&quot; as &quot;notall&quot;. It will import &quot;none&quot; as described in the documentation below (true for empty list).</p> <h3>Like version 0.33 (second incompatible change)</h3>
<p>This API was available from 2011 to 2014. It is widely used in several CPAN modules and thus it's closest to the current API. It changed the return values of &quot;any&quot;, &quot;all&quot;, and &quot;notall&quot;. It added the &quot;sort_by&quot; and &quot;nsort_by&quot; functions and the &quot;distinct&quot; alias for &quot;uniq&quot;. It omitted &quot;bsearch&quot;.</p>

<pre>    use List::MoreUtils ':like_0.33';
</pre>
<p>This import tag will import all functions available as of version 0.33. Note: it will not import &quot;bsearch&quot; for consistency with the 0.33 API.</p> <h2>FUNCTIONS</h2> <h3>Junctions</h3>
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
<p>Applies BLOCK to each item in LIST and returns a list of the values after BLOCK has been applied. In scalar context, the last element is returned. This function is similar to &quot;map&quot; but will not modify the elements of the input list:</p>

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
<p><i>zip6</i></p>
<p><i>zip_unflatten</i></p>
<p>Returns a list of arrays consisting of the first elements of each array, then the second, then the third, etc, until all arrays are exhausted.</p>

<pre>  @x = qw/a b c d/;
  @y = qw/1 2 3 4/;
  @z = zip6 @x, @y;         # returns [a, 1], [b, 2], [c, 3], [d, 4]
  @a = ('x');
  @b = ('1', '2');
  @c = qw/zip zap zot/;
  @d = zip6 @a, @b, @c;     # [x, 1, zip], [undef, 2, zap], [undef, undef, zot]
</pre>
<p>&quot;zip_unflatten&quot; is an alias for &quot;zip6&quot;.</p>
<p><i>listcmp ARRAY0 ARRAY1 [ ARRAY2 ... ]</i></p>
<p>Returns an associative list of elements and every <i>id</i> of the list it was found in. Allows easy implementation of @a &amp; @b, @a | @b, @a ^ @b and so on. Undefined entries in any given array are skipped.</p>

<pre>  my @a = qw(one two three four five six seven eight nine ten eleven twelve thirteen);
  my @b = qw(two three five seven eleven thirteen seventeen);
  my @c = qw(one one two three five eight thirteen twentyone);
  my %cmp = listcmp @a, @b, @c; # returns (one =&gt; [0, 2], two =&gt; [0, 1, 2], three =&gt; [0, 1, 2], four =&gt; [0], ...)
  my @seq = (1, 2, 3);
  my @prim = (undef, 2, 3, 5);
  my @fib = (1, 1, 2);
  my %cmp = listcmp @seq, @prim, @fib;
  # returns ( 1 =&gt; [0, 2], 2 =&gt; [0, 1, 2], 3 =&gt; [0, 1], 5 =&gt; [1] )
</pre>
<p><i>arrayify LIST[,LIST[,LIST...]]</i></p>
<p>Returns a list consisting of each element of given arrays. Recursive arrays are flattened, too.</p>

<pre>  @a = (1, [[2], 3], 4, [5], 6, [7], 8, 9);
  @l = arrayify @a;         # returns 1, 2, 3, 4, 5, 6, 7, 8, 9
</pre>
<p><i>uniq LIST</i></p>
<p><i>distinct LIST</i></p>
<p>Returns a new list by stripping duplicate values in LIST by comparing the values as hash keys, except that undef is considered separate from ''. The order of elements in the returned list is the same as in LIST. In scalar context, returns the number of unique elements in LIST.</p>

<pre>  my @x = uniq 1, 1, 2, 2, 3, 5, 3, 4; # returns 1 2 3 5 4
  my $x = uniq 1, 1, 2, 2, 3, 5, 3, 4; # returns 5
  # returns &quot;Mike&quot;, &quot;Michael&quot;, &quot;Richard&quot;, &quot;Rick&quot;
  my @n = distinct &quot;Mike&quot;, &quot;Michael&quot;, &quot;Richard&quot;, &quot;Rick&quot;, &quot;Michael&quot;, &quot;Rick&quot;
  # returns &quot;A8&quot;, &quot;&quot;, undef, &quot;A5&quot;, &quot;S1&quot;
  my @s = distinct &quot;A8&quot;, &quot;&quot;, undef, &quot;A5&quot;, &quot;S1&quot;, &quot;A5&quot;, &quot;A8&quot;
  # returns &quot;Giulia&quot;, &quot;Giulietta&quot;, undef, &quot;&quot;, 156, &quot;GTA&quot;, &quot;GTV&quot;, 159, &quot;Brera&quot;, &quot;4C&quot;
  my @w = uniq &quot;Giulia&quot;, &quot;Giulietta&quot;, undef, &quot;&quot;, 156, &quot;GTA&quot;, &quot;GTV&quot;, 159, &quot;Brera&quot;, &quot;4C&quot;, &quot;Giulietta&quot;, &quot;Giulia&quot;
</pre>
<p>&quot;distinct&quot; is an alias for &quot;uniq&quot;.</p>
<p><b>RT#49800</b> can be used to give feedback about this behavior.</p>
<p><i>singleton LIST</i></p>
<p>Returns a new list by stripping values in LIST occurring more than once by comparing the values as hash keys, except that undef is considered separate from ''. The order of elements in the returned list is the same as in LIST. In scalar context, returns the number of elements occurring only once in LIST.</p>

<pre>  my @x = singleton 1,1,2,2,3,4,5 # returns 3 4 5
</pre>
<p><i>duplicates LIST</i></p>
<p>Returns a new list by stripping values in LIST occurring less than twice by comparing the values as hash keys, except that undef is considered separate from ''. The order of elements in the returned list is the same as in LIST. In scalar context, returns the number of elements occurring more than once in LIST.</p>

<pre>  my @y = duplicates 1,1,2,4,7,2,3,4,6,9; #returns 1,2,4
</pre>
<p><i>frequency LIST</i></p>
<p>Returns an associative list of distinct values and the corresponding frequency.</p>

<pre>  my @f = frequency values %radio_nrw; # returns (
  #  'Deutschlandfunk (DLF)' =&gt; 9, 'WDR 3' =&gt; 10,
  #  'WDR 4' =&gt; 11, 'WDR 5' =&gt; 14, 'WDR Eins Live' =&gt; 14,
  #  'Deutschlandradio Kultur' =&gt; 8,...)
</pre>
<p><i>occurrences LIST</i></p>
<p>Returns a new list of frequencies and the corresponding values from LIST.</p>

<pre>  my @o = occurrences ((1) x 3, (2) x 4, (3) x 2, (4) x 7, (5) x 2, (6) x 4);
  #  @o = (undef, undef, [3, 5], [1], [2, 6], undef, undef, [4]);
</pre>
<p><i>mode LIST</i></p>
<p>Returns the modal value of LIST. In scalar context, just the modal value is returned, in list context all probes occurring <i>modal</i> times are returned, too.</p>

<pre>  my @m = mode ((1) x 3, (2) x 4, (3) x 2, (4) x 7, (5) x 2, (6) x 4, (7) x 3, (8) x 7);
  #  @m = (7, 4, 8) - bimodal LIST
</pre>
<p><i>slide BLOCK LIST</i></p>
<p>The function &quot;slide&quot; operates on pairs of list elements like:</p>

<pre>  my @s = slide { &quot;$a and $b&quot; } (0..3);
  # @s = (&quot;0 and 1&quot;, &quot;1 and 2&quot;, &quot;2 and 3&quot;)
</pre>
<p>The idea behind this function is a kind of magnifying glass that is moved along a list and calls &quot;BLOCK&quot; every time the next list item is reached.</p> <h3>Partitioning</h3>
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
</pre>
<p><i>samples COUNT LIST</i></p>
<p>Returns a new list containing COUNT random samples from LIST. Is similar to &quot;shuffle&quot; in List::Util, but stops after COUNT.</p>

<pre>  @r  = samples 10, 1..10; # same as shuffle
  @r2 = samples 5, 1..10; # gives 5 values from 1..10;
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
</pre>
<p><i>slideatatime STEP, WINDOW, LIST</i></p>
<p>Creates an array iterator, for looping over an array in chunks of &quot;$windows-size&quot; items at a time.</p>
<p>The idea behind this function is a kind of magnifying glass (finer controllable compared to &quot;slide&quot;) that is moved along a list.</p>
<p>Example:</p>

<pre>  my @x = ('a' .. 'g');
  my $it = slideatatime 2, 3, @x;
  while (my @vals = $it-&gt;())
  {
    print &quot;@vals\n&quot;;
  }
</pre>
<p>This prints</p>

<pre>  a b c
  c d e
  e f g
  g
</pre> <h3>Searching</h3>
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
    printf &quot;uniqe index of item 2 in list is %i&quot;, onlyidx { $_ == 2 } @list;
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
<p>Similar to sort_by but compares its key values numerically.</p>
<p><i>qsort BLOCK ARRAY</i></p>
<p>This sorts the given array <b>in place</b> using the given compare code. Except for tiny compare code like &quot;$a &lt;=&gt; $b&quot;, qsort is much faster than Perl's &quot;sort&quot; depending on the version.</p>
<p>Compared 5.8 and 5.26:</p>

<pre>  my @rl;
  for(my $i = 0; $i &lt; 1E6; ++$i) { push @rl, rand(1E5) }
  my $idx;
  sub ext_cmp { $_[0] &lt;=&gt; $_[1] }
  cmpthese( -60, {
      'qsort' =&gt; sub {
          my @qrl = @rl;
          qsort { ext_cmp($a, $b) } @qrl;
          $idx = bsearchidx { ext_cmp($_, $rl[0]) } @qrl
      },
      'reverse qsort' =&gt; sub {
          my @qrl = @rl;
          qsort { ext_cmp($b, $a) } @qrl;
          $idx = bsearchidx { ext_cmp($rl[0], $_) } @qrl
      },
      'sort' =&gt; sub {
          my @srl = @rl;
          @srl = sort { ext_cmp($a, $b) } @srl;
          $idx = bsearchidx { ext_cmp($_, $rl[0]) } @srl
      },
      'reverse sort' =&gt; sub {
          my @srl = @rl;
          @srl = sort { ext_cmp($b, $a) } @srl;
          $idx = bsearchidx { ext_cmp($rl[0], $_) } @srl
      },
  });
</pre>
<p>5.8 results</p>

<pre>                  s/iter  reverse sort          sort reverse qsort         qsort
  reverse sort    6.21            --           -0%           -8%          -10%
  sort            6.19            0%            --           -7%          -10%
  reverse qsort   5.73            8%            8%            --           -2%
  qsort           5.60           11%           11%            2%            --
</pre>
<p>5.26 results</p>

<pre>                s/iter  reverse sort          sort reverse qsort         qsort
  reverse sort    4.54            --           -0%          -96%          -96%
  sort            4.52            0%            --          -96%          -96%
  reverse qsort  0.203         2139%         2131%            --          -19%
  qsort          0.164         2666%         2656%           24%            --
</pre>
<p>Use it where external data sources might have to be compared (think of Unix::Statgrab &quot;tables&quot;).</p>
<p>&quot;qsort&quot; is available from List::MoreUtils::XS only. It's insane to maintain a wrapper around Perl's sort nor having a pure Perl implementation. One could create a flip-book in same speed as PP runs a qsort.</p> <h3>Searching in sorted Lists</h3>
<p><i>bsearch BLOCK LIST</i></p>
<p>Performs a binary search on LIST which must be a sorted list of values. BLOCK must return a negative value if the current element (stored in $_) is smaller, a positive value if it is bigger and zero if it matches.</p>
<p>Returns a boolean value in scalar context. In list context, it returns the element if it was found, otherwise the empty list.</p>
<p><i>bsearchidx BLOCK LIST</i></p>
<p><i>bsearch_index BLOCK LIST</i></p>
<p>Performs a binary search on LIST which must be a sorted list of values. BLOCK must return a negative value if the current element (stored in $_) is smaller, a positive value if it is bigger and zero if it matches.</p>
<p>Returns the index of found element, otherwise &quot;-1&quot;.</p>
<p>&quot;bsearch_index&quot; is an alias for &quot;bsearchidx&quot;.</p>
<p><i>lower_bound BLOCK LIST</i></p>
<p>Returns the index of the first element in LIST which does not compare <i>less than val</i>. Technically it's the first element in LIST which does not return a value below zero when passed to BLOCK.</p>

<pre>  @ids = (1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 6, 7, 7, 7, 8, 8, 9, 9, 9, 9, 9, 11, 13, 13, 13, 17);
  $lb = lower_bound { $_ &lt;=&gt; 2 } @ids; # returns 2
  $lb = lower_bound { $_ &lt;=&gt; 4 } @ids; # returns 10
</pre>
<p>lower_bound has a complexity of O(log n).</p>
<p><i>upper_bound BLOCK LIST</i></p>
<p>Returns the index of the first element in LIST which does not compare <i>greater than val</i>. Technically it's the first element in LIST which does not return a value below or equal to zero when passed to BLOCK.</p>

<pre>  @ids = (1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 4, 5, 5, 6, 7, 7, 7, 8, 8, 9, 9, 9, 9, 9, 11, 13, 13, 13, 17);
  $lb = upper_bound { $_ &lt;=&gt; 2 } @ids; # returns 4
  $lb = upper_bound { $_ &lt;=&gt; 4 } @ids; # returns 14
</pre>
<p>upper_bound has a complexity of O(log n).</p>
<p><i>equal_range BLOCK LIST</i></p>
<p>Returns a pair of indices containing the lower_bound and the upper_bound.</p> <h3>Operations on sorted Lists</h3>
<p><i>binsert BLOCK ITEM LIST</i></p>
<p><i>bsearch_insert BLOCK ITEM LIST</i></p>
<p>Performs a binary search on LIST which must be a sorted list of values. BLOCK must return a negative value if the current element (stored in $_) is smaller, a positive value if it is bigger and zero if it matches.</p>
<p>ITEM is inserted at the index where the ITEM should be placed (based on above search). That means, it's inserted before the next bigger element.</p>

<pre>  @l = (2,3,5,7);
  binsert { $_ &lt;=&gt; 4 }  4, @l; # @l = (2,3,4,5,7)
  binsert { $_ &lt;=&gt; 6 } 42, @l; # @l = (2,3,4,42,7)
</pre>
<p>You take care that the inserted element matches the compare result.</p>
<p><i>bremove BLOCK LIST</i></p>
<p><i>bsearch_remove BLOCK LIST</i></p>
<p>Performs a binary search on LIST which must be a sorted list of values. BLOCK must return a negative value if the current element (stored in $_) is smaller, a positive value if it is bigger and zero if it matches.</p>
<p>The item at the found position is removed and returned.</p>

<pre>  @l = (2,3,4,5,7);
  bremove { $_ &lt;=&gt; 4 }, @l; # @l = (2,3,5,7);
</pre> <h3>Counting and calculation</h3>
<p><i>true BLOCK LIST</i></p>
<p>Counts the number of elements in LIST for which the criterion in BLOCK is true. Sets $_ for each item in LIST in turn:</p>

<pre>  printf &quot;%i item(s) are defined&quot;, true { defined($_) } @list;
</pre>
<p><i>false BLOCK LIST</i></p>
<p>Counts the number of elements in LIST for which the criterion in BLOCK is false. Sets $_ for each item in LIST in turn:</p>

<pre>  printf &quot;%i item(s) are not defined&quot;, false { defined($_) } @list;
</pre>
<p><i>reduce_0 BLOCK LIST</i></p>
<p>Reduce LIST by calling BLOCK in scalar context for each element of LIST. $a contains the progressional result and is initialized with 0. $b contains the current processed element of LIST and $_ contains the index of the element in $b.</p>
<p>The idea behind reduce_0 is <b>summation</b> (addition of a sequence of numbers).</p>
<p><i>reduce_1 BLOCK LIST</i></p>
<p>Reduce LIST by calling BLOCK in scalar context for each element of LIST. $a contains the progressional result and is initialized with 1. $b contains the current processed element of LIST and $_ contains the index of the element in $b.</p>
<p>The idea behind reduce_1 is product of a sequence of numbers.</p>
<p><i>reduce_u BLOCK LIST</i></p>
<p>Reduce LIST by calling BLOCK in scalar context for each element of LIST. $a contains the progressional result and is uninitialized. $b contains the current processed element of LIST and $_ contains the index of the element in $b.</p>
<p>This function has been added if one might need the extra of the index value but need an individual initialization.</p>
<p><b>Use with caution</b>: In most cases &quot;reduce&quot; in List::Util will do the job better.</p>
<p><i>minmax LIST</i></p>
<p>Calculates the minimum and maximum of LIST and returns a two element list with the first element being the minimum and the second the maximum. Returns the empty list if LIST was empty.</p>
<p>The &quot;minmax&quot; algorithm differs from a naive iteration over the list where each element is compared to two values being the so far calculated min and max value in that it only requires 3n/2 - 2 comparisons. Thus it is the most efficient possible algorithm.</p>
<p>However, the Perl implementation of it has some overhead simply due to the fact that there are more lines of Perl code involved. Therefore, LIST needs to be fairly big in order for &quot;minmax&quot; to win over a naive implementation. This limitation does not apply to the XS version.</p>
<p><i>minmaxstr LIST</i></p>
<p>Computes the minimum and maximum of LIST using string compare and returns a two element list with the first element being the minimum and the second the maximum. Returns the empty list if LIST was empty.</p>
<p>The implementation is similar to &quot;minmax&quot;.</p> <h2>ENVIRONMENT</h2>
<p>When &quot;LIST_MOREUTILS_PP&quot; is set, the module will always use the pure-Perl implementation and not the XS one. This environment variable is really just there for the test-suite to force testing the Perl implementation, and possibly for reporting of bugs. I don't see any reason to use it in a production environment.</p> <h2>MAINTENANCE</h2>
<p>The maintenance goal is to preserve the documented semantics of the API; bug fixes that bring actual behavior in line with semantics are allowed. New API functions may be added over time. If a backwards incompatible change is unavoidable, we will attempt to provide support for the legacy API using the same export tag mechanism currently in place.</p>
<p>This module attempts to use few non-core dependencies. Non-core configuration and testing modules will be bundled when reasonable; run-time dependencies will be added only if they deliver substantial benefit.</p> <h2>CONTRIBUTING</h2>
<p>While contributions are appreciated, a contribution should not cause more effort for the maintainer than the contribution itself saves (see Open Source Contribution Etiquette &lt;http://tirania.org/blog/archive/2010/Dec-31.html&gt;).</p>
<p>To get more familiar where help could be needed - see List::MoreUtils::Contributing.</p> <h2>BUGS</h2>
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
<p>When you report bugs, it would be nice if you could additionally give me the output of your program with the environment variable &quot;LIST_MOREUTILS_PP&quot; set to a true value. That way I know where to look for the problem (in XS, pure-Perl or possibly both).</p> <h2>SUPPORT</h2>
<p>Bugs should always be submitted via the CPAN bug tracker.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc List::MoreUtils
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;https://rt.cpan.org/Dist/Display.html?Name=List-MoreUtils&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/List-MoreUtils&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/dist/List-MoreUtils&gt;</p> </li> <li>MetaCPAN <p>&lt;https://metacpan.org/release/List-MoreUtils&gt;</p> </li> <li>CPAN Search <p>&lt;http://search.cpan.org/dist/List-MoreUtils/&gt;</p> </li> <li>Git Repository <p>&lt;https://github.com/perl5-utils/List-MoreUtils&gt;</p> </li>
</ul> <h3>Where can I go for help?</h3>
<p>If you have a bug report, a patch or a suggestion, please open a new report ticket at CPAN (but please check previous reports first in case your issue has already been addressed) or open an issue on GitHub.</p>
<p>Report tickets should contain a detailed description of the bug or enhancement request and at least an easily verifiable way of reproducing the issue or fix. Patches are always welcome, too - and it's cheap to send pull-requests on GitHub. Please keep in mind that code changes are more likely accepted when they're bundled with an approving test.</p>
<p>If you think you've found a bug then please read &quot;How to Report Bugs Effectively&quot; by Simon Tatham: &lt;http://www.chiark.greenend.org.uk/~sgtatham/bugs.html&gt;.</p> <h3>Where can I go for help with a concrete version?</h3>
<p>Bugs and feature requests are accepted against the latest version only. To get patches for earlier versions, you need to get an agreement with a developer of your choice - who may or not report the issue and a suggested fix upstream (depends on the license you have chosen).</p> <h3>Business support and maintenance</h3>
<p>Generally, in volunteered projects, there is no right for support. While every maintainer is happy to improve the provided software, spare time is limited.</p>
<p>For those who have a use case which requires guaranteed support, one of the maintainers should be hired or contracted. For business support you can contact Jens via his CPAN email address rehsackATcpan.org. Please keep in mind that business support is neither available for free nor are you eligible to receive any support based on the license distributed with this package.</p> <h2>THANKS</h2> <h3>Tassilo von Parseval</h3>
<p>Credits go to a number of people: Steve Purkis for giving me namespace advice and James Keenan and Terrence Branno for their effort of keeping the CPAN tidier by making List::Utils obsolete.</p>
<p>Brian McCauley suggested the inclusion of <b>apply()</b> and provided the pure-Perl implementation for it.</p>
<p>Eric J. Roode asked me to add all functions from his module &quot;List::MoreUtil&quot; into this one. With minor modifications, the pure-Perl implementations of those are by him.</p>
<p>The bunch of people who almost immediately pointed out the many problems with the glitchy 0.07 release (Slaven Rezic, Ron Savage, CPAN testers).</p>
<p>A particularly nasty memory leak was spotted by Thomas A. Lowery.</p>
<p>Lars Thegler made me aware of problems with older Perl versions.</p>
<p>Anno Siegel de-orphaned <b>each_arrayref()</b>.</p>
<p>David Filmer made me aware of a problem in each_arrayref that could ultimately lead to a segfault.</p>
<p>Ricardo Signes suggested the inclusion of <b>part()</b> and provided the Perl-implementation.</p>
<p>Robin Huston kindly fixed a bug in perl's MULTICALL API to make the XS-implementation of <b>part()</b> work.</p> <h3>Jens Rehsack</h3>
<p>Credits goes to all people contributing feedback during the v0.400 development releases.</p>
<p>Special thanks goes to David Golden who spent a lot of effort to develop a design to support current state of CPAN as well as ancient software somewhere in the dark. He also contributed a lot of patches to refactor the API frontend to welcome any user of List::MoreUtils - from ancient past to recently last used.</p>
<p>Toby Inkster provided a lot of useful feedback for sane importer code and was a nice sounding board for API discussions.</p>
<p>Peter Rabbitson provided a sane git repository setup containing entire package history.</p> <h2>TODO</h2>
<p>A pile of requests from other people is still pending further processing in my mailbox. This includes:</p>
<ul> <li>delete_index</li> <li>random_item</li> <li>random_item_delete_index</li> <li>list_diff_hash</li> <li>list_diff_inboth</li> <li>list_diff_infirst</li> <li>list_diff_insecond <p>These were all suggested by Dan Muey.</p> </li> <li>listify <p>Always return a flat list when either a simple scalar value was passed or an array-reference. Suggested by Mark Summersault.</p> </li>
</ul> <h2>SEE ALSO</h2>
<p>List::Util, List::AllUtils, List::UtilsBy</p> <h2>AUTHOR</h2>
<p>Jens Rehsack &lt;rehsack AT cpan.org&gt;</p>
<p>Adam Kennedy &lt;adamk@cpan.org&gt;</p>
<p>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Some parts copyright 2011 Aaron Crane.</p>
<p>Copyright 2004 - 2010 by Tassilo von Parseval</p>
<p>Copyright 2013 - 2017 by Jens Rehsack</p>
<p>All code added with 0.417 or later is licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>

<pre> http://www.apache.org/licenses/LICENSE-2.0
</pre>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
<p>All code until 0.416 is licensed under the same terms as Perl itself, either Perl version 5.8.4 or, at your option, any later version of Perl 5 you may have available.</p>
