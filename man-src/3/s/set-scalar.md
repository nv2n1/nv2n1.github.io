---
title: "Set::Scalar(3)"
name: "set-scalar"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-scalar/"
description: "Set::Scalar – basic set operations"
---

<p>Set::Scalar – basic set operations</p> <h2>SYNOPSIS</h2>
<pre><code>    use Set::Scalar;
    $s = Set::Scalar-&gt;new;
    $s-&gt;insert('a', 'b');
    $s-&gt;delete('b');
    $t = Set::Scalar-&gt;new('x', 'y', $z);</code></pre><h2>DESCRIPTION</h2> <h3>Creating</h3>
<pre>    $s = Set::Scalar-&gt;new;
    $s = Set::Scalar-&gt;new(@members);
    $t = $s-&gt;clone;
    $t = $s-&gt;copy;         # Clone of clone.
    $t = $s-&gt;empty_clone;  # Like clone() but with no members.
</pre> <h3>Modifying</h3>
<pre>    $s-&gt;insert(@members);
    $s-&gt;delete(@members);
    $s-&gt;invert(@members);  # Insert if hasn't, delete if has.
    $s-&gt;clear;  # Removes all the elements.
</pre>
<p>Note that <b>clear()</b> only releases the memory used by the set to be reused by Perl; it will not reduce the overall memory use.</p> <h3>Displaying</h3>
<pre>    print $s, &quot;\n&quot;;
</pre>
<p>The display format of a set is the members of the set separated by spaces and enclosed in parentheses (), for example:</p>

<pre>   my $s = Set::Scalar-&gt;new();
   $s-&gt;insert(&quot;a&quot;..&quot;e&quot;);
   print $s, &quot;\n&quot;;
</pre>
<p>will output</p>

<pre>   a b c d e
</pre>
<p>You can even display recursive sets.</p>
<p>See &quot;Customising Display&quot; for customising the set display.</p> <h3>Querying</h3>
<p>Assuming a set $s:</p>

<pre>    @members  = $s-&gt;members;
    @elements = $s-&gt;elements;  # Alias for members.
    @$s  # Overloaded alias for members.
    $size = $s-&gt;size;  # The number of members.
    $s-&gt;has($m)        # Return true if has that member.
    $s-&gt;contains($m)   # Alias for has().
    if ($s-&gt;has($member)) { ... }
    $s-&gt;member($m)     # Returns the member if has that member.
    $s-&gt;element($m)    # Alias for member.
    $s-&gt;is_null        # Returns true if the set is empty.
    $s-&gt;is_empty       # Alias for is_null.
    $s-&gt;is_universal   # Returns true if the set is universal.
    $s-&gt;null           # The null set.
    $s-&gt;empty          # Alias for null.
    $s-&gt;universe       # The universe of the set.
</pre> <h3>Deriving</h3>
<pre>    $u = $s-&gt;union($t);
    $i = $s-&gt;intersection($t);
    $d = $s-&gt;difference($t);
    $e = $s-&gt;symmetric_difference($t);
    $v = $s-&gt;unique($t);
    $c = $s-&gt;complement;
</pre>
<p>These methods have operator overloads:</p>

<pre>    $u = $s + $t;  # union
    $i = $s * $t;  # intersection
    $d = $s - $t;  # difference
    $e = $s % $t;  # symmetric_difference
    $v = $s / $t;  # unique
    $c = -$s;      # complement
</pre>
<p>Both the &quot;symmetric_difference&quot; and &quot;unique&quot; are symmetric on all their arguments. For two sets they are identical but for more than two sets beware: &quot;symmetric_difference&quot; returns true for elements that are in an odd number (1, 3, 5, ...) of sets, &quot;unique&quot; returns true for elements that are in one set.</p>
<p>Some examples of the various set differences below (the _ is just used to align the elements):</p>

<pre>    set or difference                   value
    $a                                  (a b c d e _ _ _ _)
    $b                                  (_ _ c d e f g _ _)
    $c                                  (_ _ _ _ e f g h i)
    $a-&gt;difference($b)                  (a b _ _ _ _ _ _ _)
    $a-&gt;symmetric_difference($b)        (a b _ _ _ f g _ _)
    $a-&gt;unique($b)                      (a b _ _ _ f g _ _)
    $b-&gt;difference($a)                  (_ _ _ _ _ f g _ _)
    $b-&gt;symmetric_difference($a)        (a b _ _ _ f g _ _)
    $b-&gt;unique($a)                      (a b _ _ _ f g _ _)
    $a-&gt;difference($b, $c)              (a b _ _ _ _ _ _ _)
    $a-&gt;symmetric_difference($b, $c)    (a b _ _ e _ _ h i)
    $a-&gt;unique($b, $c)                  (a b _ _ _ _ _ h i)
</pre> <h3>Comparing</h3>
<pre>    $eq = $s-&gt;is_equal($t);
    $dj = $s-&gt;is_disjoint($t);
    $pi = $s-&gt;is_properly_intersecting($t);
    $ps = $s-&gt;is_proper_subset($t);
    $pS = $s-&gt;is_proper_superset($t);
    $is = $s-&gt;is_subset($t);
    $iS = $s-&gt;is_superset($t);
    $cmp = $s-&gt;compare($t);
</pre>
<p>The &quot;compare&quot; method returns a string from the following list: &quot;equal&quot;, &quot;disjoint&quot;, &quot;proper subset&quot;, &quot;proper superset&quot;, &quot;proper intersect&quot;, and in future (once I get around implementing it), &quot;disjoint universes&quot;.</p>
<p>These methods have operator overloads:</p>

<pre>    $eq = $s == $t;  # is_equal
    $dj = $s != $t;  # is_disjoint
    # No operator overload for is_properly_intersecting.
    $ps = $s &lt; $t;   # is_proper_subset
    $pS = $s &gt; $t;   # is_proper_superset
    $is = $s &lt;= $t;  # is_subset
    $iS = $s &gt;= $t;  # is_superset
    $cmp = $s &lt;=&gt; $t;
</pre> <h3>Boolean contexts</h3>
<p>In Boolean contexts such as</p>

<pre>    if ($set) { ... }
    while ($set1 &amp;&amp; $set2) { ... }
</pre>
<p>the size of the $set is tested, so empty sets test as false, and non-empty sets as true.</p> <h3>Iterating</h3>
<pre>    while (defined(my $e = $s-&gt;each)) { ... }
</pre>
<p>This is more memory-friendly than</p>

<pre>    for my $e ($s-&gt;elements) { ... }
</pre>
<p>which would first construct the full list of elements and then walk through it: the &quot;$s-&gt;each&quot; handles one element at a time.</p>
<p>Analogously to using normal &quot;each(%hash)&quot; in scalar context, using &quot;$s-&gt;each&quot; has the following caveats:</p>
<ul> <li>The elements are returned in (apparently) random order. So don't expect any particular order.</li> <li>When no more elements remain &quot;undef&quot; is returned. Since you may one day have elements named 0 don't test just like this  <pre>    while (my $e = $s-&gt;each) { ... }           # WRONG!
    </pre> <p>but instead like this</p>  <pre>    while (defined(my $e = $s-&gt;each)) { ... }  # Right.
    </pre> <p>(An &quot;undef&quot; as a set element doesn't really work, you get &quot;&quot;.)</p> </li> <li>There is one iterator per one set which is shared by many element-accessing interfaces-- using the following will reset the iterator: &quot;elements()&quot;, &quot;insert()&quot;, &quot;members()&quot;, &quot;size()&quot;, &quot;unique()&quot;. &quot;insert()&quot; causes the iterator of the set being inserted (not the set being the target of insertion) becoming reset. &quot;unique()&quot; causes the iterators of all the participant sets becoming reset. <b>The iterator getting reset most probably causes an endless</b> <b>loop.</b> So avoid doing that. <p>For &quot;delete()&quot; the story is a little bit more complex: it depends on what element you are deleting and on the version of Perl. On modern Perls you can safely delete the element you just deleted. But deleting random elements can affect the iterator, so beware.</p> </li> <li>Modifying the set during the iteration may cause elements to be missed or duplicated, or in the worst case, an endless loop; so don't do that, either.</li>
</ul> <h3>Cartesian Product and Power Set</h3>
<ul> <li>Cartesian product is a product of two or more sets. For two sets, it is the set consisting of <b>ordered pairs</b> of members from each set. For example for the sets  <pre>  (a b)
  (c d e)
    </pre> <p>The Cartesian product of the above is the set</p>  <pre>  ([a, c] [a, d] [a, e] [b, c] [b, d] [b, e])
    </pre> <p>The [,] notation is for the ordered pairs, which sets are not. This means two things: firstly, that [e, b] is <b>not</b> in the above Cartesian product, and secondly, [b, b] is a possibility:</p>  <pre>  (a b)
  (b c e)
  ([a, b] [a, c] [a, e] [b, b] [b, c] [b, d])
    </pre> <p>For example:</p>  <pre>  my $a = Set::Scalar-&gt;new(1..2);
  my $b = Set::Scalar-&gt;new(3..5);
  my $c = $a-&gt;cartesian_product($b);  # As an object method.
  my $d = Set::Scalar-&gt;cartesian_product($a, $b);  # As a class method.
    </pre> <p>The $c and $d will be of the same class as $a. The members of $c and $c in the above will be anonymous arrays (array references), not sets, since sets wouldn't be able to represent the ordering or that a member can be present more than once. Also note that since the members of the input sets are unordered, the ordered pairs themselves are unlikely to be in any particular order.</p> <p>If you don't want to construct the Cartesian product set, you can construct an iterator and call it while it returns more members:</p>  <pre>   my $iter = Set::Scalar-&gt;cartesian_product_iterator($a, $b, $c);
   while (my @m = $iter-&gt;()) {
     process(@m);
   }
    </pre> </li> <li>Power set is the set of all the subsets of a set. If the set has N members, its power set has 2**N members. For example for the set  <pre>    (a b c)
    </pre> <p>size 3, its power set is</p>  <pre>    (() (a) (b) (c) (a b) (a c) (b c) (a b c))
    </pre> <p>size 8. Note that since the elements of the power set are sets, they are unordered, and therefore (b c) is equal to (c b). For example:</p>  <pre>    my $a = Set::Scalar-&gt;new(1..3);
    my $b = $a-&gt;power_set;               # As an object method.
    my $c = Set::Scalar-&gt;power_set($a);  # As a class method.
    </pre> <p>Even the empty set has a power set, of size one.</p> <p>If you don't want to construct the power set, you can construct an iterator and call it until it returns no more members:</p>  <pre>   my $iter = Set::Scalar-&gt;power_set_iterator($a);
   my @m;
   do {
     @m = $iter-&gt;();
     process(@m);
   } while (@m);
    </pre> </li>
</ul> <h3>Customising Display</h3>
<p>If you want to customise the display routine you will have to modify the &quot;as_string&quot; callback. You can modify it either for all sets by using &quot;as_string_callback()&quot; as a class method:</p>

<pre>    my $class_callback = sub { ... };
    Set::Scalar-&gt;as_string_callback($class_callback);
</pre>
<p>or for specific sets by using &quot;as_string_callback()&quot; as an object method:</p>

<pre>    my $callback = sub  { ... };
    $s1-&gt;as_string_callback($callback);
    $s2-&gt;as_string_callback($callback);
</pre>
<p>The anonymous subroutine gets as its first (and only) argument the set to display as a string. For example to display the set $s as &quot;a-b-c-d-e&quot; instead of &quot;(a b c d e)&quot;</p>

<pre>    $s-&gt;as_string_callback(sub{join(&quot;-&quot;,sort $_[0]-&gt;elements)});
</pre>
<p>If called without an argument, the current callback is returned.</p>
<p>If called as a class method with undef as the only argument, the original callback (the one returning &quot;(a b c d e)&quot;) for all the sets is restored, or if called for a single set the callback is removed (and the callback for all the sets will be used).</p> <h2>CAVEATS</h2>
<p>The first priority of Set::Scalar is to be a convenient interface to sets. While not designed to be slow or big, neither has it been designed to be fast or compact.</p>
<p>Using references (or objects) as set members has not been extensively tested. The desired semantics are not always clear: what should happen when the elements behind the references change? Especially unclear is what should happen when the objects start having their own stringification overloads.</p> <h2>SEE ALSO</h2>
<p>Set::Bag for bags (multisets, counted sets), and Bit::Vector for fast set operations (you have to take care of the element name to bit number and back mappings yourself), or Set::Infinite for sets of intervals, and many more. CPAN is your friend.</p> <h2>AUTHOR</h2>
<p>Jarkko Hietaniemi &lt;jhi@iki.fi&gt; David Oswald &lt;davido@cpan.org&gt; is the current maintainer. The GitHub repo is at &lt;https://github.com/daoswald/Set-Scalar&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2001,2002,2003,2004,2005,2007,2009,2013 by Jarkko Hietaniemi</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
