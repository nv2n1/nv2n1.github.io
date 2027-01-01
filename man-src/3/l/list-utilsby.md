---
title: "List::UtilsBy(3)"
name: "list-utilsby"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-utilsby/"
description: "\"List::UtilsBy\" – higher-order list utility functions"
---

<p>&quot;List::UtilsBy&quot; – higher-order list utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>   use List::UtilsBy qw( nsort_by min_by );
   use File::stat qw( stat );
   my @files_by_age = nsort_by { stat($_)-&gt;mtime } @files;
   my $shortest_name = min_by { length } @names;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a number of list utility functions, all of which take an initial code block to control their behaviour. They are variations on similar core perl or &quot;List::Util&quot; functions of similar names, but which use the block to control their behaviour. For example, the core Perl function &quot;sort&quot; takes a list of values and returns them, sorted into order by their string value. The &quot;sort_by&quot; function sorts them according to the string value returned by the extra function, when given each value.</p>

<pre>   my @names_sorted = sort @names;
   my @people_sorted = sort_by { $_-&gt;name } @people;
</pre> <h2>FUNCTIONS</h2>
<p>All functions added since version 0.04 unless otherwise stated, as the original names for earlier versions were renamed.</p> <h3>sort_by</h3>
<pre>   @vals = sort_by { KEYFUNC } @vals
</pre>
<p>Returns the list of values sorted according to the string values returned by the &quot;KEYFUNC&quot; block or function. A typical use of this may be to sort objects according to the string value of some accessor, such as</p>

<pre>   sort_by { $_-&gt;name } @people
</pre>
<p>The key function is called in scalar context, being passed each value in turn as both $_ and the only argument in the parameters, @_. The values are then sorted according to string comparisons on the values returned.</p>
<p>This is equivalent to</p>

<pre>   sort { $a-&gt;name cmp $b-&gt;name } @people
</pre>
<p>except that it guarantees the &quot;name&quot; accessor will be executed only once per value.</p>
<p>One interesting use-case is to sort strings which may have numbers embedded in them &quot;naturally&quot;, rather than lexically.</p>

<pre>   sort_by { s/(\d+)/sprintf &quot;%09d&quot;, $1/eg; $_ } @strings
</pre>
<p>This sorts strings by generating sort keys which zero-pad the embedded numbers to some level (9 digits in this case), helping to ensure the lexical sort puts them in the correct order.</p> <h3>nsort_by</h3>
<pre>   @vals = nsort_by { KEYFUNC } @vals
</pre>
<p>Similar to &quot;sort_by&quot; but compares its key values numerically.</p> <h3>rev_sort_by</h3> <h3>rev_nsort_by</h3>
<pre>   @vals = rev_sort_by { KEYFUNC } @vals
   @vals = rev_nsort_by { KEYFUNC } @vals
</pre>
<p><i>Since version 0.06.</i></p>
<p>Similar to &quot;sort_by&quot; and &quot;nsort_by&quot; but returns the list in the reverse order. Equivalent to</p>

<pre>   @vals = reverse sort_by { KEYFUNC } @vals
</pre>
<p>except that these functions are slightly more efficient because they avoid the final &quot;reverse&quot; operation.</p> <h3>max_by</h3>
<pre>   $optimal = max_by { KEYFUNC } @vals
   @optimal = max_by { KEYFUNC } @vals
</pre>
<p>Returns the (first) value from @vals that gives the numerically largest result from the key function.</p>

<pre>   my $tallest = max_by { $_-&gt;height } @people
   use File::stat qw( stat );
   my $newest = max_by { stat($_)-&gt;mtime } @files;
</pre>
<p>In scalar context, the first maximal value is returned. In list context, a list of all the maximal values is returned. This may be used to obtain positions other than the first, if order is significant.</p>
<p>If called on an empty list, an empty list is returned.</p>
<p>For symmetry with the &quot;nsort_by&quot; function, this is also provided under the name &quot;nmax_by&quot; since it behaves numerically.</p> <h3>min_by</h3>
<pre>   $optimal = min_by { KEYFUNC } @vals
   @optimal = min_by { KEYFUNC } @vals
</pre>
<p>Similar to &quot;max_by&quot; but returns values which give the numerically smallest result from the key function. Also provided as &quot;nmin_by&quot;</p> <h3>minmax_by</h3>
<pre>   ( $minimal, $maximal ) = minmax_by { KEYFUNC } @vals
</pre>
<p><i>Since version 0.11.</i></p>
<p>Similar to calling both &quot;min_by&quot; and &quot;max_by&quot; with the same key function on the same list. This version is more efficient than calling the two other functions individually, as it has less work to perform overall. In the case of ties, only the first optimal element found in each case is returned. Also provided as &quot;nminmax_by&quot;.</p> <h3>uniq_by</h3>
<pre>   @vals = uniq_by { KEYFUNC } @vals
</pre>
<p>Returns a list of the subset of values for which the key function block returns unique values. The first value yielding a particular key is chosen, subsequent values are rejected.</p>

<pre>   my @some_fruit = uniq_by { $_-&gt;colour } @fruit;
</pre>
<p>To select instead the last value per key, reverse the input list. If the order of the results is significant, don't forget to reverse the result as well:</p>

<pre>   my @some_fruit = reverse uniq_by { $_-&gt;colour } reverse @fruit;
</pre>
<p>Because the values returned by the key function are used as hash keys, they ought to either be strings, or at least well-behaved as strings (such as numbers, or object references which overload stringification in a suitable manner).</p> <h3>partition_by</h3>
<pre>   %parts = partition_by { KEYFUNC } @vals
</pre>
<p>Returns a key/value list of ARRAY refs containing all the original values distributed according to the result of the key function block. Each value will be an ARRAY ref containing all the values which returned the string from the key function, in their original order.</p>

<pre>   my %balls_by_colour = partition_by { $_-&gt;colour } @balls;
</pre>
<p>Because the values returned by the key function are used as hash keys, they ought to either be strings, or at least well-behaved as strings (such as numbers, or object references which overload stringification in a suitable manner).</p> <h3>count_by</h3>
<pre>   %counts = count_by { KEYFUNC } @vals
</pre>
<p><i>Since version 0.07.</i></p>
<p>Returns a key/value list of integers, giving the number of times the key function block returned the key, for each value in the list.</p>

<pre>   my %count_of_balls = count_by { $_-&gt;colour } @balls;
</pre>
<p>Because the values returned by the key function are used as hash keys, they ought to either be strings, or at least well-behaved as strings (such as numbers, or object references which overload stringification in a suitable manner).</p> <h3>zip_by</h3>
<pre>   @vals = zip_by { ITEMFUNC } \@arr0, \@arr1, \@arr2,...
</pre>
<p>Returns a list of each of the values returned by the function block, when invoked with values from across each each of the given ARRAY references. Each value in the returned list will be the result of the function having been invoked with arguments at that position, from across each of the arrays given.</p>

<pre>   my @transposition = zip_by { [ @_ ] } @matrix;
   my @names = zip_by { &quot;$_[1], $_[0]&quot; } \@firstnames, \@surnames;
   print zip_by { &quot;$_[0] =&gt; $_[1]\n&quot; } [ keys %hash ], [ values %hash ];
</pre>
<p>If some of the arrays are shorter than others, the function will behave as if they had &quot;undef&quot; in the trailing positions. The following two lines are equivalent:</p>

<pre>   zip_by { f(@_) } [ 1, 2, 3 ], [ &quot;a&quot;, &quot;b&quot; ]
   f( 1, &quot;a&quot; ), f( 2, &quot;b&quot; ), f( 3, undef )
</pre>
<p>The item function is called by &quot;map&quot;, so if it returns a list, the entire list is included in the result. This can be useful for example, for generating a hash from two separate lists of keys and values</p>

<pre>   my %nums = zip_by { @_ } [qw( one two three )], [ 1, 2, 3 ];
   # %nums = ( one =&gt; 1, two =&gt; 2, three =&gt; 3 )
</pre>
<p>(A function having this behaviour is sometimes called &quot;zipWith&quot;, e.g. in Haskell, but that name would not fit the naming scheme used by this module).</p> <h3>unzip_by</h3>
<pre>   $arr0, $arr1, $arr2, ... = unzip_by { ITEMFUNC } @vals
</pre>
<p><i>Since version 0.09.</i></p>
<p>Returns a list of ARRAY references containing the values returned by the function block, when invoked for each of the values given in the input list. Each of the returned ARRAY references will contain the values returned at that corresponding position by the function block. That is, the first returned ARRAY reference will contain all the values returned in the first position by the function block, the second will contain all the values from the second position, and so on.</p>

<pre>   my ( $firstnames, $lastnames ) = unzip_by { m/^(.*?) (.*)$/ } @names;
</pre>
<p>If the function returns lists of differing lengths, the result will be padded with &quot;undef&quot; in the missing elements.</p>
<p>This function is an inverse of &quot;zip_by&quot;, if given a corresponding inverse function.</p> <h3>extract_by</h3>
<pre>   @vals = extract_by { SELECTFUNC } @arr
</pre>
<p><i>Since version 0.05.</i></p>
<p>Removes elements from the referenced array on which the selection function returns true, and returns a list containing those elements. This function is similar to &quot;grep&quot;, except that it modifies the referenced array to remove the selected values from it, leaving only the unselected ones.</p>

<pre>   my @red_balls = extract_by { $_-&gt;color eq &quot;red&quot; } @balls;
   # Now there are no red balls in the @balls array
</pre>
<p>This function modifies a real array, unlike most of the other functions in this module. Because of this, it requires a real array, not just a list.</p>
<p>This function is implemented by invoking &quot;splice&quot; on the array, not by constructing a new list and assigning it. One result of this is that weak references will not be disturbed.</p>

<pre>   extract_by { !defined $_ } @refs;
</pre>
<p>will leave weak references weakened in the @refs array, whereas</p>

<pre>   @refs = grep { defined $_ } @refs;
</pre>
<p>will strengthen them all again.</p> <h3>extract_first_by</h3>
<pre>   $val = extract_first_by { SELECTFUNC } @arr
</pre>
<p><i>Since version 0.10.</i></p>
<p>A hybrid between &quot;extract_by&quot; and &quot;List::Util::first&quot;. Removes the first element from the referenced array on which the selection function returns true, returning it.</p>
<p>As with &quot;extract_by&quot;, this function requires a real array and not just a list, and is also implemented using &quot;splice&quot; so that weak references are not disturbed.</p>
<p>If this function fails to find a matching element, it will return an empty list in list context. This allows a caller to distinguish the case between no matching element, and the first matching element being &quot;undef&quot;.</p> <h3>weighted_shuffle_by</h3>
<pre>   @vals = weighted_shuffle_by { WEIGHTFUNC } @vals
</pre>
<p><i>Since version 0.07.</i></p>
<p>Returns the list of values shuffled into a random order. The randomisation is not uniform, but weighted by the value returned by the &quot;WEIGHTFUNC&quot;. The probability of each item being returned first will be distributed with the distribution of the weights, and so on recursively for the remaining items.</p> <h3>bundle_by</h3>
<pre>   @vals = bundle_by { BLOCKFUNC } $number, @vals
</pre>
<p><i>Since version 0.07.</i></p>
<p>Similar to a regular &quot;map&quot; functional, returns a list of the values returned by &quot;BLOCKFUNC&quot;. Values from the input list are given to the block function in bundles of $number.</p>
<p>If given a list of values whose length does not evenly divide by $number, the final call will be passed fewer elements than the others.</p> <h2>EXAMPLES</h2>
<p>As many of these functions both take and return lists of values, more useful behaviours can be created by combining them together.</p> <h3>Modal Value</h3>
<p>To pick the modal value in a list (i.e. the value that appears most frequently according to some key function) combine &quot;count_by&quot; and &quot;max_by&quot;:</p>

<pre>   my %counts = count_by { KEYFUNC } ITEMS;
   my $modal = max_by { $counts{$_} } keys %counts;
</pre>
<p>This can be performed in a single step by use of the &quot;pairs&quot; function from List::Util:</p>

<pre>   use List::Util qw( pairs );
   my $modal = ( max_by { $_-&gt;value } pairs count_by { KEYFUNC } ITEMS )-&gt;key;
</pre> <h2>TODO</h2>
<ul> <li>XS implementations <p>These functions are currently all written in pure perl. Some at least, may benefit from having XS implementations to speed up their logic.</p> </li> <li>Merge into List::Util or List::MoreUtils <p>This module shouldn't really exist. The functions should instead be part of one of the existing modules that already contain many list utility functions. Having Yet Another List Utilty Module just worsens the problem.</p> <p>I have attempted to contact the authors of both of the above modules, to no avail; therefore I decided it best to write and release this code here anyway so that it is at least on CPAN. Once there, we can then see how best to merge it into an existing module.</p> <p><i>Updated 2015/07/16</i>: As I am now the maintainer of List::Util, some amount of merging/copying should be possible. However, given the latter's key position in the core <i>perl</i> distribution and head of the &quot;CPAN River&quot; I am keen not to do this wholesale, but a selected pick of what seems best, by a popular consensus.</p> </li> <li>&quot;head&quot; and &quot;tail&quot;-like functions <p>Consider perhaps</p>  <pre>   head_before { COND } LIST  # excludes terminating element
   head_upto   { COND } LIST  # includes terminating element
   tail_since  { COND } LIST  # includes initiating element
   tail_after  { COND } LIST  # excludes initiating element
    </pre> <p>(See also &lt;https://rt.cpan.org/Ticket/Display.html?id=105907&gt;).</p> </li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
