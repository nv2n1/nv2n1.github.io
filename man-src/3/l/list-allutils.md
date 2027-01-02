---
title: "List::AllUtils(3)"
name: "list-allutils"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-allutils/"
description: "List::AllUtils – Combines List::Util, List::SomeUtils and List::UtilsBy in one bite-sized package"
---

<p>List::AllUtils – Combines List::Util, List::SomeUtils and List::UtilsBy in one bite-sized package</p> <h2>VERSION</h2>
<p>version 0.19</p> <h2>SYNOPSIS</h2>
<pre><code>    use List::AllUtils qw( first any );
    # _Everything_ from List::Util, List::SomeUtils, and List::UtilsBy
    use List::AllUtils qw( :all );
    my @numbers = ( 1, 2, 3, 5, 7 );
    # or don't import anything
    return List::AllUtils::first { $_ &gt; 5 } @numbers;</code></pre><h2>DESCRIPTION</h2>
<p>Are you sick of trying to remember whether a particular helper is defined in List::Util, List::SomeUtils or List::UtilsBy? I sure am. Now you don't have to remember. This module will export all of the functions that either of those three modules defines.</p>
<p>Note that all function documentation has been shamelessly copied from List::Util, List::SomeUtils and List::UtilsBy.</p> <h3>Which One Wins?</h3>
<p>Recently, List::Util has started including some of the subs that used to only be in List::SomeUtils. Similarly, List::SomeUtils has some small overlap with List::UtilsBy.</p>
<p>&quot;List::AllUtils&quot; use to always favors the subroutine provided by List::Util, List::SomeUtils or List::UtilsBy in that order. However, as of List::Util 1.56, it included some functions, &quot;mesh&quot; and &quot;zip&quot; with the same name as List::SomeUtils functions, but different behavior.</p>
<p>So going forward, we will always prefer backwards compatibility. This means that &quot;mesh&quot; and &quot;zip&quot; will always come from List::SomeUtils. If other incompatible functions are added to List::Util, those will also be skipped in favor of the List::SomeUtils version.</p>
<p>The docs below come from List::Util 1.56, List::SomeUtils 0.58, and List::UtilsBy 0.11.</p> <h2>WHAT IS EXPORTED?</h2>
<p>All this module does is load List::Util, List::SomeUtils, and List::UtilsBy, and then re-export everything that they provide. That means that regardless of the documentation below, you will get any subroutine that your installed version provides.</p> <h2>LIST-REDUCTION FUNCTIONS</h2>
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
<p>A convenient shortcut to operating on even-sized lists of pairs, this function returns a list of the the first values of each of the pairs in the given list. It is a more efficient version of</p>

<pre>    @keys = pairmap { $a } @kvlist
</pre> <h3>pairvalues</h3>
<pre>    my @values = pairvalues @kvlist;
</pre>
<p><i>Since version 1.29.</i></p>
<p>A convenient shortcut to operating on even-sized lists of pairs, this function returns a list of the the second values of each of the pairs in the given list. It is a more efficient version of</p>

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
</pre> <h2>List::SomeUtils FUNCTIONS</h2> <h3>Junctions</h3>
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
<p>This function returns a list in list context. In scalar context it returns a count indicating the number of modes in the list.</p> <h2>List::UtilsBy FUNCTIONS</h2>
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
<p>Returns the list of values shuffled into a random order. The randomisation is not uniform, but weighted by the value returned by the &quot;WEIGHTFUNC&quot;. The probabilty of each item being returned first will be distributed with the distribution of the weights, and so on recursively for the remaining items.</p> <h3>bundle_by</h3>
<pre>   @vals = bundle_by { BLOCKFUNC } $number, @vals
</pre>
<p><i>Since version 0.07.</i></p>
<p>Similar to a regular &quot;map&quot; functional, returns a list of the values returned by &quot;BLOCKFUNC&quot;. Values from the input list are given to the block function in bundles of $number.</p>
<p>If given a list of values whose length does not evenly divide by $number, the final call will be passed fewer elements than the others.</p> <h2>EXPORTS</h2>
<p>This module exports nothing by default. You can import functions by name, or get everything with the &quot;:all&quot; tag.</p> <h2>SEE ALSO</h2>
<p>List::Util, List::SomeUtils and List::UtilsBy, obviously.</p>
<p>Also see &quot;Util::Any&quot;, which unifies many more util modules, and also lets you rename functions as part of the import.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-list-allutils@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/List-AllUtils/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for List-AllUtils can be found at &lt;https://github.com/houseabsolute/List-AllUtils&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andy Jack &lt;github@veracity.ca&gt;</li> <li>Dave Jacoby &lt;jacoby.david@gmail.com&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Olaf Alders &lt;olaf@wundersolutions.com&gt;</li> <li>Ricardo Signes &lt;rjbs@cpan.org&gt;</li> <li>Yanick Champoux &lt;yanick@babyl.dyndns.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software, licensed under:</p>

<pre>  The Artistic License 2.0 (GPL Compatible)
</pre>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
