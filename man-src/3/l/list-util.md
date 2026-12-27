---
title: "List::Util(3)"
name: "list-util"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-util/"
description: "List::Util – A selection of general-utility list subroutines"
---

<p>List::Util – A selection of general-utility list subroutines</p> <h2>SYNOPSIS</h2>
<pre><code>    use List::Util qw(
      reduce any all none notall first reductions
      max maxstr min minstr product sum sum0
      pairs unpairs pairkeys pairvalues pairfirst pairgrep pairmap
      shuffle uniq uniqint uniqnum uniqstr head tail zip mesh
    );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;List::Util&quot; contains a selection of subroutines that people have expressed would be nice to have in the perl core, but the usage would not really be high enough to warrant the use of a keyword, and the size so small such that being individual extensions would be wasteful.</p>
<p>By default &quot;List::Util&quot; does not export any subroutines.</p> <h2>LIST-REDUCTION FUNCTIONS</h2>
<p>The following set of functions all apply a given block of code to a list of values.</p> <h3>reduce</h3>
<pre>    $result = reduce { BLOCK } @list
</pre>
<p>Reduces @list by calling &quot;BLOCK&quot; in a scalar context multiple times, setting $a and $b each time. The first call will be with $a and $b set to the first two elements of the list, subsequent calls will be done by setting $a to the result of the previous call and $b to the next element in the list.</p>
<p>Returns the result of the last call to the &quot;BLOCK&quot;. If @list is empty then &quot;undef&quot; is returned. If @list only contains one element then that element is returned and &quot;BLOCK&quot; is not executed.</p>
<p>The following examples all demonstrate how &quot;reduce&quot; could be used to implement the other list-reduction functions in this module. (They are not in fact implemented like this, but instead in a more efficient manner in individual C functions).</p>

<pre>    $foo = reduce { defined($a)            ? $a :
                    $code-&gt;(local $_ = $b) ? $b :
                                             undef } undef, @list # first
    $foo = reduce { $a &gt; $b ? $a : $b } 1..10       # max
    $foo = reduce { $a gt $b ? $a : $b } 'A'..'Z'   # maxstr
    $foo = reduce { $a &lt; $b ? $a : $b } 1..10       # min
    $foo = reduce { $a lt $b ? $a : $b } 'aa'..'zz' # minstr
    $foo = reduce { $a + $b } 1 .. 10               # sum
    $foo = reduce { $a . $b } @bar                  # concat
    $foo = reduce { $a || $code-&gt;(local $_ = $b) } 0, @bar   # any
    $foo = reduce { $a &amp;&amp; $code-&gt;(local $_ = $b) } 1, @bar   # all
    $foo = reduce { $a &amp;&amp; !$code-&gt;(local $_ = $b) } 1, @bar  # none
    $foo = reduce { $a || !$code-&gt;(local $_ = $b) } 0, @bar  # notall
       # Note that these implementations do not fully short-circuit
</pre>
<p>If your algorithm requires that &quot;reduce&quot; produce an identity value, then make sure that you always pass that identity value as the first argument to prevent &quot;undef&quot; being returned</p>

<pre>  $foo = reduce { $a + $b } 0, @values;             # sum with 0 identity value
</pre>
<p>The above example code blocks also suggest how to use &quot;reduce&quot; to build a more efficient combined version of one of these basic functions and a &quot;map&quot; block. For example, to find the total length of all the strings in a list, we could use</p>

<pre>    $total = sum map { length } @strings;
</pre>
<p>However, this produces a list of temporary integer values as long as the original list of strings, only to reduce it down to a single value again. We can compute the same result more efficiently by using &quot;reduce&quot; with a code block that accumulates lengths by writing this instead as:</p>

<pre>    $total = reduce { $a + length $b } 0, @strings
</pre>
<p>The other scalar-returning list reduction functions are all specialisations of this generic idea.</p> <h3>reductions</h3>
<pre>    @results = reductions { BLOCK } @list
</pre>
<p><i>Since version 1.54.</i></p>
<p>Similar to &quot;reduce&quot; except that it also returns the intermediate values along with the final result. As before, $a is set to the first element of the given list, and the &quot;BLOCK&quot; is then called once for remaining item in the list set into $b, with the result being captured for return as well as becoming the new value for $a.</p>
<p>The returned list will begin with the initial value for $a, followed by each return value from the block in order. The final value of the result will be identical to what the &quot;reduce&quot; function would have returned given the same block and list.</p>

<pre>    reduce     { &quot;$a-$b&quot; }  &quot;a&quot;..&quot;d&quot;    # &quot;a-b-c-d&quot;
    reductions { &quot;$a-$b&quot; }  &quot;a&quot;..&quot;d&quot;    # &quot;a&quot;, &quot;a-b&quot;, &quot;a-b-c&quot;, &quot;a-b-c-d&quot;
</pre> <h3>any</h3>
<pre>    my $bool = any { BLOCK } @list;
</pre>
<p><i>Since version 1.33.</i></p>
<p>Similar to &quot;grep&quot; in that it evaluates &quot;BLOCK&quot; setting $_ to each element of @list in turn. &quot;any&quot; returns true if any element makes the &quot;BLOCK&quot; return a true value. If &quot;BLOCK&quot; never returns true or @list was empty then it returns false.</p>
<p>Many cases of using &quot;grep&quot; in a conditional can be written using &quot;any&quot; instead, as it can short-circuit after the first true result.</p>

<pre>    if( any { length &gt; 10 } @strings ) {
        # at least one string has more than 10 characters
    }
</pre>
<p>Note: Due to XS issues the block passed may be able to access the outer @_ directly. This is not intentional and will break under debugger.</p> <h3>all</h3>
<pre>    my $bool = all { BLOCK } @list;
</pre>
<p><i>Since version 1.33.</i></p>
<p>Similar to &quot;any&quot;, except that it requires all elements of the @list to make the &quot;BLOCK&quot; return true. If any element returns false, then it returns false. If the &quot;BLOCK&quot; never returns false or the @list was empty then it returns true.</p>
<p>Note: Due to XS issues the block passed may be able to access the outer @_ directly. This is not intentional and will break under debugger.</p> <h3>none</h3> <h3>notall</h3>
<pre>    my $bool = none { BLOCK } @list;
    my $bool = notall { BLOCK } @list;
</pre>
<p><i>Since version 1.33.</i></p>
<p>Similar to &quot;any&quot; and &quot;all&quot;, but with the return sense inverted. &quot;none&quot; returns true only if no value in the @list causes the &quot;BLOCK&quot; to return true, and &quot;notall&quot; returns true only if not all of the values do.</p>
<p>Note: Due to XS issues the block passed may be able to access the outer @_ directly. This is not intentional and will break under debugger.</p> <h3>first</h3>
<pre>    my $val = first { BLOCK } @list;
</pre>
<p>Similar to &quot;grep&quot; in that it evaluates &quot;BLOCK&quot; setting $_ to each element of @list in turn. &quot;first&quot; returns the first element where the result from &quot;BLOCK&quot; is a true value. If &quot;BLOCK&quot; never returns true or @list was empty then &quot;undef&quot; is returned.</p>

<pre>    $foo = first { defined($_) } @list    # first defined value in @list
    $foo = first { $_ &gt; $value } @list    # first value in @list which
                                          # is greater than $value
</pre> <h3>max</h3>
<pre>    my $num = max @list;
</pre>
<p>Returns the entry in the list with the highest numerical value. If the list is empty then &quot;undef&quot; is returned.</p>

<pre>    $foo = max 1..10                # 10
    $foo = max 3,9,12               # 12
    $foo = max @bar, @baz           # whatever
</pre> <h3>maxstr</h3>
<pre>    my $str = maxstr @list;
</pre>
<p>Similar to &quot;max&quot;, but treats all the entries in the list as strings and returns the highest string as defined by the &quot;gt&quot; operator. If the list is empty then &quot;undef&quot; is returned.</p>

<pre>    $foo = maxstr 'A'..'Z'          # 'Z'
    $foo = maxstr &quot;hello&quot;,&quot;world&quot;   # &quot;world&quot;
    $foo = maxstr @bar, @baz        # whatever
</pre> <h3>min</h3>
<pre>    my $num = min @list;
</pre>
<p>Similar to &quot;max&quot; but returns the entry in the list with the lowest numerical value. If the list is empty then &quot;undef&quot; is returned.</p>

<pre>    $foo = min 1..10                # 1
    $foo = min 3,9,12               # 3
    $foo = min @bar, @baz           # whatever
</pre> <h3>minstr</h3>
<pre>    my $str = minstr @list;
</pre>
<p>Similar to &quot;min&quot;, but treats all the entries in the list as strings and returns the lowest string as defined by the &quot;lt&quot; operator. If the list is empty then &quot;undef&quot; is returned.</p>

<pre>    $foo = minstr 'A'..'Z'          # 'A'
    $foo = minstr &quot;hello&quot;,&quot;world&quot;   # &quot;hello&quot;
    $foo = minstr @bar, @baz        # whatever
</pre> <h3>product</h3>
<pre>    my $num = product @list;
</pre>
<p><i>Since version 1.35.</i></p>
<p>Returns the numerical product of all the elements in @list. If @list is empty then 1 is returned.</p>

<pre>    $foo = product 1..10            # 3628800
    $foo = product 3,9,12           # 324
</pre> <h3>sum</h3>
<pre>    my $num_or_undef = sum @list;
</pre>
<p>Returns the numerical sum of all the elements in @list. For backwards compatibility, if @list is empty then &quot;undef&quot; is returned.</p>

<pre>    $foo = sum 1..10                # 55
    $foo = sum 3,9,12               # 24
    $foo = sum @bar, @baz           # whatever
</pre> <h3>sum0</h3>
<pre>    my $num = sum0 @list;
</pre>
<p><i>Since version 1.26.</i></p>
<p>Similar to &quot;sum&quot;, except this returns 0 when given an empty list, rather than &quot;undef&quot;.</p> <h2>KEY/VALUE PAIR LIST FUNCTIONS</h2>
<p>The following set of functions, all inspired by List::Pairwise, consume an even-sized list of pairs. The pairs may be key/value associations from a hash, or just a list of values. The functions will all preserve the original ordering of the pairs, and will not be confused by multiple pairs having the same &quot;key&quot; value - nor even do they require that the first of each pair be a plain string.</p>
<p><b>NOTE</b>: At the time of writing, the following &quot;pair*&quot; functions that take a block do not modify the value of $_ within the block, and instead operate using the $a and $b globals instead. This has turned out to be a poor design, as it precludes the ability to provide a &quot;pairsort&quot; function. Better would be to pass pair-like objects as 2-element array references in $_, in a style similar to the return value of the &quot;pairs&quot; function. At some future version this behaviour may be added.</p>
<p>Until then, users are alerted <b>NOT</b> to rely on the value of $_ remaining unmodified between the outside and the inside of the control block. In particular, the following example is <b>UNSAFE</b>:</p>

<pre> my @kvlist = ...
 foreach (qw( some keys here )) {
    my @items = pairgrep { $a eq $_ } @kvlist;
    ...
 }
</pre>
<p>Instead, write this using a lexical variable:</p>

<pre> foreach my $key (qw( some keys here )) {
    my @items = pairgrep { $a eq $key } @kvlist;
    ...
 }
</pre> <h3>pairs</h3>
<pre>    my @pairs = pairs @kvlist;
</pre>
<p><i>Since version 1.29.</i></p>
<p>A convenient shortcut to operating on even-sized lists of pairs, this function returns a list of &quot;ARRAY&quot; references, each containing two items from the given list. It is a more efficient version of</p>

<pre>    @pairs = pairmap { [ $a, $b ] } @kvlist
</pre>
<p>It is most convenient to use in a &quot;foreach&quot; loop, for example:</p>

<pre>    foreach my $pair ( pairs @kvlist ) {
       my ( $key, $value ) = @$pair;
       ...
    }
</pre>
<p>Since version 1.39 these &quot;ARRAY&quot; references are blessed objects, recognising the two methods &quot;key&quot; and &quot;value&quot;. The following code is equivalent:</p>

<pre>    foreach my $pair ( pairs @kvlist ) {
       my $key   = $pair-&gt;key;
       my $value = $pair-&gt;value;
       ...
    }
</pre>
<p>Since version 1.51 they also have a &quot;TO_JSON&quot; method to ease serialisation.</p> <h3>unpairs</h3>
<pre>    my @kvlist = unpairs @pairs
</pre>
<p><i>Since version 1.42.</i></p>
<p>The inverse function to &quot;pairs&quot;; this function takes a list of &quot;ARRAY&quot; references containing two elements each, and returns a flattened list of the two values from each of the pairs, in order. This is notionally equivalent to</p>

<pre>    my @kvlist = map { @{$_}[0,1] } @pairs
</pre>
<p>except that it is implemented more efficiently internally. Specifically, for any input item it will extract exactly two values for the output list; using &quot;undef&quot; if the input array references are short.</p>
<p>Between &quot;pairs&quot; and &quot;unpairs&quot;, a higher-order list function can be used to operate on the pairs as single scalars; such as the following near-equivalents of the other &quot;pair*&quot; higher-order functions:</p>

<pre>    @kvlist = unpairs grep { FUNC } pairs @kvlist
    # Like pairgrep, but takes $_ instead of $a and $b
    @kvlist = unpairs map { FUNC } pairs @kvlist
    # Like pairmap, but takes $_ instead of $a and $b
</pre>
<p>Note however that these versions will not behave as nicely in scalar context.</p>
<p>Finally, this technique can be used to implement a sort on a keyvalue pair list; e.g.:</p>

<pre>    @kvlist = unpairs sort { $a-&gt;key cmp $b-&gt;key } pairs @kvlist
</pre> <h3>pairkeys</h3>
<pre>    my @keys = pairkeys @kvlist;
</pre>
<p><i>Since version 1.29.</i></p>
<p>A convenient shortcut to operating on even-sized lists of pairs, this function returns a list of the first values of each of the pairs in the given list. It is a more efficient version of</p>

<pre>    @keys = pairmap { $a } @kvlist
</pre> <h3>pairvalues</h3>
<pre>    my @values = pairvalues @kvlist;
</pre>
<p><i>Since version 1.29.</i></p>
<p>A convenient shortcut to operating on even-sized lists of pairs, this function returns a list of the second values of each of the pairs in the given list. It is a more efficient version of</p>

<pre>    @values = pairmap { $b } @kvlist
</pre> <h3>pairgrep</h3>
<pre>    my @kvlist = pairgrep { BLOCK } @kvlist;
    my $count = pairgrep { BLOCK } @kvlist;
</pre>
<p><i>Since version 1.29.</i></p>
<p>Similar to perl's &quot;grep&quot; keyword, but interprets the given list as an even-sized list of pairs. It invokes the &quot;BLOCK&quot; multiple times, in scalar context, with $a and $b set to successive pairs of values from the @kvlist.</p>
<p>Returns an even-sized list of those pairs for which the &quot;BLOCK&quot; returned true in list context, or the count of the <b>number of pairs</b> in scalar context. (Note, therefore, in scalar context that it returns a number half the size of the count of items it would have returned in list context).</p>

<pre>    @subset = pairgrep { $a =~ m/^[[:upper:]]+$/ } @kvlist
</pre>
<p>As with &quot;grep&quot; aliasing $_ to list elements, &quot;pairgrep&quot; aliases $a and $b to elements of the given list. Any modifications of it by the code block will be visible to the caller.</p> <h3>pairfirst</h3>
<pre>    my ( $key, $val ) = pairfirst { BLOCK } @kvlist;
    my $found = pairfirst { BLOCK } @kvlist;
</pre>
<p><i>Since version 1.30.</i></p>
<p>Similar to the &quot;first&quot; function, but interprets the given list as an even-sized list of pairs. It invokes the &quot;BLOCK&quot; multiple times, in scalar context, with $a and $b set to successive pairs of values from the @kvlist.</p>
<p>Returns the first pair of values from the list for which the &quot;BLOCK&quot; returned true in list context, or an empty list of no such pair was found. In scalar context it returns a simple boolean value, rather than either the key or the value found.</p>

<pre>    ( $key, $value ) = pairfirst { $a =~ m/^[[:upper:]]+$/ } @kvlist
</pre>
<p>As with &quot;grep&quot; aliasing $_ to list elements, &quot;pairfirst&quot; aliases $a and $b to elements of the given list. Any modifications of it by the code block will be visible to the caller.</p> <h3>pairmap</h3>
<pre>    my @list = pairmap { BLOCK } @kvlist;
    my $count = pairmap { BLOCK } @kvlist;
</pre>
<p><i>Since version 1.29.</i></p>
<p>Similar to perl's &quot;map&quot; keyword, but interprets the given list as an even-sized list of pairs. It invokes the &quot;BLOCK&quot; multiple times, in list context, with $a and $b set to successive pairs of values from the @kvlist.</p>
<p>Returns the concatenation of all the values returned by the &quot;BLOCK&quot; in list context, or the count of the number of items that would have been returned in scalar context.</p>

<pre>    @result = pairmap { &quot;The key $a has value $b&quot; } @kvlist
</pre>
<p>As with &quot;map&quot; aliasing $_ to list elements, &quot;pairmap&quot; aliases $a and $b to elements of the given list. Any modifications of it by the code block will be visible to the caller.</p>
<p>See &quot;KNOWN BUGS&quot; for a known-bug with &quot;pairmap&quot;, and a workaround.</p> <h2>OTHER FUNCTIONS</h2> <h3>shuffle</h3>
<pre>    my @values = shuffle @values;
</pre>
<p>Returns the values of the input in a random order</p>

<pre>    @cards = shuffle 0..51      # 0..51 in a random order
</pre>
<p>This function is affected by the $RAND variable.</p> <h3>sample</h3>
<pre>    my @items = sample $count, @values
</pre>
<p><i>Since version 1.54.</i></p>
<p>Randomly select the given number of elements from the input list. Any given position in the input list will be selected at most once.</p>
<p>If there are fewer than $count items in the list then the function will return once all of them have been randomly selected; effectively the function behaves similarly to &quot;shuffle&quot;.</p>
<p>This function is affected by the $RAND variable.</p> <h3>uniq</h3>
<pre>    my @subset = uniq @values
</pre>
<p><i>Since version 1.45.</i></p>
<p>Filters a list of values to remove subsequent duplicates, as judged by a DWIM-ish string equality or &quot;undef&quot; test. Preserves the order of unique elements, and retains the first value of any duplicate set.</p>

<pre>    my $count = uniq @values
</pre>
<p>In scalar context, returns the number of elements that would have been returned as a list.</p>
<p>The &quot;undef&quot; value is treated by this function as distinct from the empty string, and no warning will be produced. It is left as-is in the returned list. Subsequent &quot;undef&quot; values are still considered identical to the first, and will be removed.</p> <h3>uniqint</h3>
<pre>    my @subset = uniqint @values
</pre>
<p><i>Since version 1.55.</i></p>
<p>Filters a list of values to remove subsequent duplicates, as judged by an integer numerical equality test. Preserves the order of unique elements, and retains the first value of any duplicate set. Values in the returned list will be coerced into integers.</p>

<pre>    my $count = uniqint @values
</pre>
<p>In scalar context, returns the number of elements that would have been returned as a list.</p>
<p>Note that &quot;undef&quot; is treated much as other numerical operations treat it; it compares equal to zero but additionally produces a warning if such warnings are enabled (&quot;use warnings 'uninitialized';&quot;). In addition, an &quot;undef&quot; in the returned list is coerced into a numerical zero, so that the entire list of values returned by &quot;uniqint&quot; are well-behaved as integers.</p> <h3>uniqnum</h3>
<pre>    my @subset = uniqnum @values
</pre>
<p><i>Since version 1.44.</i></p>
<p>Filters a list of values to remove subsequent duplicates, as judged by a numerical equality test. Preserves the order of unique elements, and retains the first value of any duplicate set.</p>

<pre>    my $count = uniqnum @values
</pre>
<p>In scalar context, returns the number of elements that would have been returned as a list.</p>
<p>Note that &quot;undef&quot; is treated much as other numerical operations treat it; it compares equal to zero but additionally produces a warning if such warnings are enabled (&quot;use warnings 'uninitialized';&quot;). In addition, an &quot;undef&quot; in the returned list is coerced into a numerical zero, so that the entire list of values returned by &quot;uniqnum&quot; are well-behaved as numbers.</p>
<p>Note also that multiple IEEE &quot;NaN&quot; values are treated as duplicates of each other, regardless of any differences in their payloads, and despite the fact that &quot;0+'NaN' == 0+'NaN'&quot; yields false.</p> <h3>uniqstr</h3>
<pre>    my @subset = uniqstr @values
</pre>
<p><i>Since version 1.45.</i></p>
<p>Filters a list of values to remove subsequent duplicates, as judged by a string equality test. Preserves the order of unique elements, and retains the first value of any duplicate set.</p>

<pre>    my $count = uniqstr @values
</pre>
<p>In scalar context, returns the number of elements that would have been returned as a list.</p>
<p>Note that &quot;undef&quot; is treated much as other string operations treat it; it compares equal to the empty string but additionally produces a warning if such warnings are enabled (&quot;use warnings 'uninitialized';&quot;). In addition, an &quot;undef&quot; in the returned list is coerced into an empty string, so that the entire list of values returned by &quot;uniqstr&quot; are well-behaved as strings.</p> <h3>head</h3>
<pre>    my @values = head $size, @list;
</pre>
<p><i>Since version 1.50.</i></p>
<p>Returns the first $size elements from @list. If $size is negative, returns all but the last $size elements from @list.</p>

<pre>    @result = head 2, qw( foo bar baz );
    # foo, bar
    @result = head -2, qw( foo bar baz );
    # foo
</pre> <h3>tail</h3>
<pre>    my @values = tail $size, @list;
</pre>
<p><i>Since version 1.50.</i></p>
<p>Returns the last $size elements from @list. If $size is negative, returns all but the first $size elements from @list.</p>

<pre>    @result = tail 2, qw( foo bar baz );
    # bar, baz
    @result = tail -2, qw( foo bar baz );
    # baz
</pre> <h3>zip</h3>
<pre>    my @result = zip [1..3], ['a'..'c'];
    # [1, 'a'], [2, 'b'], [3, 'c']
</pre>
<p><i>Since version 1.56.</i></p>
<p>Returns a list of array references, composed of elements from the given list of array references. Each array in the returned list is composed of elements at that corresponding position from each of the given input arrays. If any input arrays run out of elements before others, then &quot;undef&quot; will be inserted into the result to fill in the gaps.</p>
<p>The &quot;zip&quot; function is particularly handy for iterating over multiple arrays at the same time with a &quot;foreach&quot; loop, taking one element from each:</p>

<pre>    foreach ( zip \@xs, \@ys, \@zs ) {
        my ($x, $y, $z) = @$_;
        ...
    }
</pre>
<p><b>NOTE</b> to users of List::MoreUtils: This function does not behave the same as &quot;List::MoreUtils::zip&quot;, but is actually a non-prototyped equivalent to &quot;List::MoreUtils::zip_unflatten&quot;. This function does not apply a prototype, so make sure to invoke it with references to arrays.</p>
<p>For a function similar to the &quot;zip&quot; function from &quot;List::MoreUtils&quot;, see mesh.</p>

<pre>    my @result = zip_shortest ...
</pre>
<p>A variation of the function that differs in how it behaves when given input arrays of differing lengths. &quot;zip_shortest&quot; will stop as soon as any one of the input arrays run out of elements, discarding any remaining unused values from the others.</p>

<pre>    my @result = zip_longest ...
</pre>
<p>&quot;zip_longest&quot; is an alias to the &quot;zip&quot; function, provided simply to be explicit about that behaviour as compared to &quot;zip_shortest&quot;.</p> <h3>mesh</h3>
<pre>    my @result = mesh [1..3], ['a'..'c'];
    # (1, 'a', 2, 'b', 3, 'c')
</pre>
<p><i>Since version 1.56.</i></p>
<p>Returns a list of items collected from elements of the given list of array references. Each section of items in the returned list is composed of elements at the corresponding position from each of the given input arrays. If any input arrays run out of elements before others, then &quot;undef&quot; will be inserted into the result to fill in the gaps.</p>
<p>This is similar to zip, except that all of the ranges in the result are returned in one long flattened list, instead of being bundled into separate arrays.</p>
<p>Because it returns a flat list of items, the &quot;mesh&quot; function is particularly useful for building a hash out of two separate arrays of keys and values:</p>

<pre>    my %hash = mesh \@keys, \@values;
    my $href = { mesh \@keys, \@values };
</pre>
<p><b>NOTE</b> to users of List::MoreUtils: This function is a non-prototyped equivalent to &quot;List::MoreUtils::mesh&quot; or &quot;List::MoreUtils::zip&quot; (themselves aliases of each other). This function does not apply a prototype, so make sure to invoke it with references to arrays.</p>

<pre>    my @result = mesh_shortest ...
    my @result = mesh_longest ...
</pre>
<p>These variations are similar to those of zip, in that they differ in behaviour when one of the input lists runs out of elements before the others.</p> <h2>CONFIGURATION VARIABLES</h2> <h3>$RAND</h3>
<pre>    local $List::Util::RAND = sub { ... };
</pre>
<p><i>Since version 1.54.</i></p>
<p>This package variable is used by code which needs to generate random numbers (such as the &quot;shuffle&quot; and &quot;sample&quot; functions). If set to a CODE reference it provides an alternative to perl's builtin rand() function. When a new random number is needed this function will be invoked with no arguments and is expected to return a floating-point value, of which only the fractional part will be used.</p> <h2>KNOWN BUGS</h2> <h3>RT #95409</h3>
<p>&lt;https://rt.cpan.org/Ticket/Display.html?id=95409&gt;</p>
<p>If the block of code given to &quot;pairmap&quot; contains lexical variables that are captured by a returned closure, and the closure is executed after the block has been re-used for the next iteration, these lexicals will not see the correct values. For example:</p>

<pre> my @subs = pairmap {
    my $var = &quot;$a is $b&quot;;
    sub { print &quot;$var\n&quot; };
 } one =&gt; 1, two =&gt; 2, three =&gt; 3;
 $_-&gt;() for @subs;
</pre>
<p>Will incorrectly print</p>

<pre> three is 3
 three is 3
 three is 3
</pre>
<p>This is due to the performance optimisation of using &quot;MULTICALL&quot; for the code block, which means that fresh SVs do not get allocated for each call to the block. Instead, the same SV is re-assigned for each iteration, and all the closures will share the value seen on the final iteration.</p>
<p>To work around this bug, surround the code with a second set of braces. This creates an inner block that defeats the &quot;MULTICALL&quot; logic, and does get fresh SVs allocated each time:</p>

<pre> my @subs = pairmap {
    {
       my $var = &quot;$a is $b&quot;;
       sub { print &quot;$var\n&quot;; }
    }
 } one =&gt; 1, two =&gt; 2, three =&gt; 3;
</pre>
<p>This bug only affects closures that are generated by the block but used afterwards. Lexical variables that are only used during the lifetime of the block's execution will take their individual values for each invocation, as normal.</p> <h3><b>uniqnum()</b> on oversized bignums</h3>
<p>Due to the way that uniqnum() compares numbers, it cannot distinguish differences between bignums (especially bigints) that are too large to fit in the native platform types. For example,</p>

<pre> my $x = Math::BigInt-&gt;new( &quot;1&quot; x 100 );
 my $y = $x + 1;
 say for uniqnum( $x, $y );
</pre>
<p>Will print just the value of $x, believing that $y is a numerically- equivalent value. This bug does not affect uniqstr(), which will correctly observe that the two values stringify to different strings.</p> <h2>SUGGESTED ADDITIONS</h2>
<p>The following are additions that have been requested, but I have been reluctant to add due to them being very simple to implement in perl</p>

<pre>  # How many elements are true
  sub true { scalar grep { $_ } @_ }
  # How many elements are false
  sub false { scalar grep { !$_ } @_ }
</pre> <h2>SEE ALSO</h2>
<p>Scalar::Util, List::MoreUtils</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1997-2007 Graham Barr &lt;gbarr@pobox.com&gt;. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Recent additions and current maintenance by Paul Evans, &lt;leonerd@leonerd.org.uk&gt;.</p>
