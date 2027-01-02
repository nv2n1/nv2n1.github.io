---
title: "Set::Infinite(3)"
name: "set-infinite"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set-infinite/"
description: "Set::Infinite – Sets of intervals"
---

<p>Set::Infinite – Sets of intervals</p> <h2>SYNOPSIS</h2>
<pre><code>  use Set::Infinite;
  $set = Set::Infinite-&gt;new(1,2);    # [1..2]
  print $set-&gt;union(5,6);            # [1..2],[5..6]</code></pre><h2>DESCRIPTION</h2>
<p>Set::Infinite is a Set Theory module for infinite sets.</p>
<p>A set is a collection of objects. The objects that belong to a set are called its members, or &quot;elements&quot;.</p>
<p>As objects we allow (almost) anything: reals, integers, and objects (such as dates).</p>
<p>We allow sets to be infinite.</p>
<p>There is no account for the order of elements. For example, {1,2} = {2,1}.</p>
<p>There is no account for repetition of elements. For example, {1,2,2} = {1,1,1,2} = {1,2}.</p> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<p>Creates a new set object:</p>

<pre>    $set = Set::Infinite-&gt;new;             # empty set
    $set = Set::Infinite-&gt;new( 10 );       # single element
    $set = Set::Infinite-&gt;new( 10, 20 );   # single range
    $set = Set::Infinite-&gt;new( 
              [ 10, 20 ], [ 50, 70 ] );    # two ranges
</pre>
<dl> 
<dt>empty set</dt> 
<dd> <pre>    $set = Set::Infinite-&gt;new;
    </pre> </dd> 
<dt>set with a single element</dt> 
<dd> <pre>    $set = Set::Infinite-&gt;new( 10 );
    $set = Set::Infinite-&gt;new( [ 10 ] );
    </pre> </dd> 
<dt>set with a single span</dt> 
<dd> <pre>    $set = Set::Infinite-&gt;new( 10, 20 );
    $set = Set::Infinite-&gt;new( [ 10, 20 ] );
    # 10 &lt;= x &lt;= 20
    </pre> </dd> 
<dt>set with a single, open span</dt> 
<dd> <pre>    $set = Set::Infinite-&gt;new(
        {
            a =&gt; 10, open_begin =&gt; 0,
            b =&gt; 20, open_end =&gt; 1,
        }
    );
    # 10 &lt;= x &lt; 20
    </pre> </dd> 
<dt>set with multiple spans</dt> 
<dd> <pre>    $set = Set::Infinite-&gt;new( 10, 20,  100, 200 );
    $set = Set::Infinite-&gt;new( [ 10, 20 ], [ 100, 200 ] );
    $set = Set::Infinite-&gt;new(
        {
            a =&gt; 10, open_begin =&gt; 0,
            b =&gt; 20, open_end =&gt; 0,
        },
        {
            a =&gt; 100, open_begin =&gt; 0,
            b =&gt; 200, open_end =&gt; 0,
        }
    );
    </pre> </dd>
</dl>
<p>The &quot;new()&quot; method expects <i>ordered</i> parameters.</p>
<p>If you have unordered ranges, you can build the set using &quot;union&quot;:</p>

<pre>    @ranges = ( [ 10, 20 ], [ -10, 1 ] );
    $set = Set::Infinite-&gt;new;
    $set = $set-&gt;union( @$_ ) for @ranges;
</pre>
<p>The data structures passed to &quot;new&quot; must be <i>immutable</i>. So this is not good practice:</p>

<pre>    $set = Set::Infinite-&gt;new( $object_a, $object_b );
    $object_a-&gt;set_value( 10 );
</pre>
<p>This is the recommended way to do it:</p>

<pre>    $set = Set::Infinite-&gt;new( $object_a-&gt;clone, $object_b-&gt;clone );
    $object_a-&gt;set_value( 10 );
</pre> <h3>clone / copy</h3>
<p>Creates a new object, and copy the object data.</p> <h3>empty_set</h3>
<p>Creates an empty set.</p>
<p>If called from an existing set, the empty set inherits the &quot;type&quot; and &quot;density&quot; characteristics.</p> <h3>universal_set</h3>
<p>Creates a set containing &quot;all&quot; possible elements.</p>
<p>If called from an existing set, the universal set inherits the &quot;type&quot; and &quot;density&quot; characteristics.</p> <h2>SET FUNCTIONS</h2> <h3>union</h3>
<pre>    $set = $set-&gt;union($b);
</pre>
<p>Returns the set of all elements from both sets.</p>
<p>This function behaves like an &quot;OR&quot; operation.</p>

<pre>    $set1 = new Set::Infinite( [ 1, 4 ], [ 8, 12 ] );
    $set2 = new Set::Infinite( [ 7, 20 ] );
    print $set1-&gt;union( $set2 );
    # output: [1..4],[7..20]
</pre> <h3>intersection</h3>
<pre>    $set = $set-&gt;intersection($b);
</pre>
<p>Returns the set of elements common to both sets.</p>
<p>This function behaves like an &quot;AND&quot; operation.</p>

<pre>    $set1 = new Set::Infinite( [ 1, 4 ], [ 8, 12 ] );
    $set2 = new Set::Infinite( [ 7, 20 ] );
    print $set1-&gt;intersection( $set2 );
    # output: [8..12]
</pre> <h3>complement</h3> <h3>minus</h3> <h3>difference</h3>
<pre>    $set = $set-&gt;complement;
</pre>
<p>Returns the set of all elements that don't belong to the set.</p>

<pre>    $set1 = new Set::Infinite( [ 1, 4 ], [ 8, 12 ] );
    print $set1-&gt;complement;
    # output: (-inf..1),(4..8),(12..inf)
</pre>
<p>The complement function might take a parameter:</p>

<pre>    $set = $set-&gt;minus($b);
</pre>
<p>Returns the set-difference, that is, the elements that don't belong to the given set.</p>

<pre>    $set1 = new Set::Infinite( [ 1, 4 ], [ 8, 12 ] );
    $set2 = new Set::Infinite( [ 7, 20 ] );
    print $set1-&gt;minus( $set2 );
    # output: [1..4]
</pre> <h3>symmetric_difference</h3>
<p>Returns a set containing elements that are in either set, but not in both. This is the &quot;set&quot; version of &quot;XOR&quot;.</p> <h2>DENSITY METHODS</h2> <h3>real</h3>
<pre>    $set1 = $set-&gt;real;
</pre>
<p>Returns a set with density &quot;0&quot;.</p> <h3>integer</h3>
<pre>    $set1 = $set-&gt;integer;
</pre>
<p>Returns a set with density &quot;1&quot;.</p> <h2>LOGIC FUNCTIONS</h2> <h3>intersects</h3>
<pre>    $logic = $set-&gt;intersects($b);
</pre> <h3>contains</h3>
<pre>    $logic = $set-&gt;contains($b);
</pre> <h3>is_empty</h3> <h3>is_null</h3>
<pre>    $logic = $set-&gt;is_null;
</pre> <h3>is_nonempty</h3>
<p>This set that has at least 1 element.</p> <h3>is_span</h3>
<p>This set that has a single span or interval.</p> <h3>is_singleton</h3>
<p>This set that has a single element.</p> <h3>is_subset( $set )</h3>
<p>Every element of this set is a member of the given set.</p> <h3>is_proper_subset( $set )</h3>
<p>Every element of this set is a member of the given set. Some members of the given set are not elements of this set.</p> <h3>is_disjoint( $set )</h3>
<p>The given set has no elements in common with this set.</p> <h3>is_too_complex</h3>
<p>Sometimes a set might be too complex to enumerate or print.</p>
<p>This happens with sets that represent infinite recurrences, such as when you ask for a quantization on a set bounded by -inf or inf.</p>
<p>See also: &quot;count&quot; method.</p> <h2>SCALAR FUNCTIONS</h2> <h3>min</h3>
<pre>    $i = $set-&gt;min;
</pre> <h3>max</h3>
<pre>    $i = $set-&gt;max;
</pre> <h3>size</h3>
<pre>    $i = $set-&gt;size;
</pre> <h3>count</h3>
<pre>    $i = $set-&gt;count;
</pre> <h2>OVERLOADED OPERATORS</h2> <h3>stringification</h3>
<pre>    print $set;
    $str = &quot;$set&quot;;
</pre>
<p>See also: &quot;as_string&quot;.</p> <h3>comparison</h3>
<pre>    sort
    &gt; &lt; == &gt;= &lt;= &lt;=&gt;
</pre>
<p>See also: &quot;spaceship&quot; method.</p> <h2>CLASS METHODS</h2>
<pre>    Set::Infinite-&gt;separators(@i)
        chooses the interval separators for stringification. 
        default are [ ] ( ) '..' ','.
    inf
        returns an 'Infinity' number.
    minus_inf
        returns '-Infinity' number.
</pre> <h3>type</h3>
<pre>    type( &quot;My::Class::Name&quot; )
</pre>
<p>Chooses a default object data type.</p>
<p>Default is none (a normal Perl SCALAR).</p> <h2>SPECIAL SET FUNCTIONS</h2> <h3>span</h3>
<pre>    $set1 = $set-&gt;span;
</pre>
<p>Returns the set span.</p> <h3>until</h3>
<p>Extends a set until another:</p>

<pre>    0,5,7 -&gt; until 2,6,10
</pre>
<p>gives</p>

<pre>    [0..2), [5..6), [7..10)
</pre> <h3>start_set</h3> <h3>end_set</h3>
<p>These methods do the inverse of the &quot;until&quot; method.</p>
<p>Given:</p>

<pre>    [0..2), [5..6), [7..10)
</pre>
<p>start_set is:</p>

<pre>    0,5,7
</pre>
<p>end_set is:</p>

<pre>    2,6,10
</pre> <h3>intersected_spans</h3>
<pre>    $set = $set1-&gt;intersected_spans( $set2 );
</pre>
<p>The method returns a new set, containing all spans that are intersected by the given set.</p>
<p>Unlike the &quot;intersection&quot; method, the spans are not modified. See diagram below:</p>

<pre>               set1   [....]   [....]   [....]   [....]
               set2      [................]
       intersection      [.]   [....]   [.]
  intersected_spans   [....]   [....]   [....]
</pre> <h3>quantize</h3>
<pre>    quantize( parameters )
        Makes equal-sized subsets.
        Returns an ordered set of equal-sized subsets.
        Example: 
            $set = Set::Infinite-&gt;new([1,3]);
            print join (&quot; &quot;, $set-&gt;quantize( quant =&gt; 1 ) );
        Gives: 
            [1..2) [2..3) [3..4)
</pre> <h3>select</h3>
<pre>    select( parameters )
</pre>
<p>Selects set spans based on their ordered positions</p>
<p>&quot;select&quot; has a behaviour similar to an array &quot;slice&quot;.</p>

<pre>            by       - default=All
            count    - default=Infinity
 0  1  2  3  4  5  6  7  8      # original set
 0  1  2                        # count =&gt; 3 
    1              6            # by =&gt; [ -2, 1 ]
</pre> <h3>offset</h3>
<pre>    offset ( parameters )
</pre>
<p>Offsets the subsets. Parameters:</p>

<pre>    value   - default=[0,0]
    mode    - default='offset'. Possible values are: 'offset', 'begin', 'end'.
    unit    - type of value. Can be 'days', 'weeks', 'hours', 'minutes', 'seconds'.
</pre> <h3>iterate</h3>
<pre>    iterate ( sub { } , @args )
</pre>
<p>Iterates on the set spans, over a callback subroutine. Returns the union of all partial results.</p>
<p>The callback argument $_[0] is a span. If there are additional arguments they are passed to the callback.</p>
<p>The callback can return a span, a hashref (see &quot;Set::Infinite::Basic&quot;), a scalar, an object, or &quot;undef&quot;.</p>
<p>[EXPERIMENTAL] &quot;iterate&quot; accepts an optional &quot;backtrack_callback&quot; argument. The purpose of the &quot;backtrack_callback&quot; is to <i>reverse</i> the <b>iterate()</b> function, overcoming the limitations of the internal backtracking algorithm. The syntax is:</p>

<pre>    iterate ( sub { } , backtrack_callback =&gt; sub { }, @args )
</pre>
<p>The &quot;backtrack_callback&quot; can return a span, a hashref, a scalar, an object, or &quot;undef&quot;.</p>
<p>For example, the following snippet adds a constant to each element of an unbounded set:</p>

<pre>    $set1 = $set-&gt;iterate( 
                 sub { $_[0]-&gt;min + 54, $_[0]-&gt;max + 54 }, 
              backtrack_callback =&gt;  
                 sub { $_[0]-&gt;min - 54, $_[0]-&gt;max - 54 }, 
              );
</pre> <h3>first / last</h3>
<pre>    first / last
</pre>
<p>In scalar context returns the first or last interval of a set.</p>
<p>In list context returns the first or last interval of a set, and the remaining set (the 'tail').</p>
<p>See also: &quot;min&quot;, &quot;max&quot;, &quot;min_a&quot;, &quot;max_a&quot; methods.</p> <h3>type</h3>
<pre>    type( &quot;My::Class::Name&quot; )
</pre>
<p>Chooses a default object data type.</p>
<p>default is none (a normal perl SCALAR).</p> <h2>INTERNAL FUNCTIONS</h2> <h3>_backtrack</h3>
<pre>    $set-&gt;_backtrack( 'intersection', $b );
</pre>
<p>Internal function to evaluate recurrences.</p> <h3>numeric</h3>
<pre>    $set-&gt;numeric;
</pre>
<p>Internal function to ignore the set &quot;type&quot;. It is used in some internal optimizations, when it is possible to use scalar values instead of objects.</p> <h3>fixtype</h3>
<pre>    $set-&gt;fixtype;
</pre>
<p>Internal function to fix the result of operations that use the <b>numeric()</b> function.</p> <h3>tolerance</h3>
<pre>    $set = $set-&gt;tolerance(0)    # defaults to real sets (default)
    $set = $set-&gt;tolerance(1)    # defaults to integer sets
</pre>
<p>Internal function for changing the set &quot;density&quot;.</p> <h3>min_a</h3>
<pre>    ($min, $min_is_open) = $set-&gt;min_a;
</pre> <h3>max_a</h3>
<pre>    ($max, $max_is_open) = $set-&gt;max_a;
</pre> <h3>as_string</h3>
<p>Implements the &quot;stringification&quot; operator.</p>
<p>Stringification of unbounded recurrences is not implemented.</p>
<p>Unbounded recurrences are stringified as &quot;function descriptions&quot;, if the class variable $PRETTY_PRINT is set.</p> <h3>spaceship</h3>
<p>Implements the &quot;comparison&quot; operator.</p>
<p>Comparison of unbounded recurrences is not implemented.</p> <h2>CAVEATS</h2>
<ul> <li>constructor &quot;span&quot; notation  <pre>    $set = Set::Infinite-&gt;new(10,1);
    </pre> <p>Will be interpreted as [1..10]</p> </li> <li>constructor &quot;multiple-span&quot; notation  <pre>    $set = Set::Infinite-&gt;new(1,2,3,4);
    </pre> <p>Will be interpreted as [1..2],[3..4] instead of [1,2,3,4]. You probably want -&gt;new([1],[2],[3],[4]) instead, or maybe -&gt;new(1,4)</p> </li> <li>&quot;range operator&quot;  <pre>    $set = Set::Infinite-&gt;new(1..3);
    </pre> <p>Will be interpreted as [1..2],3 instead of [1,2,3]. You probably want -&gt;new(1,3) instead.</p> </li>
</ul> <h2>INTERNALS</h2>
<p>The base <i>set</i> object, without recurrences, is a &quot;Set::Infinite::Basic&quot;.</p>
<p>A <i>recurrence-set</i> is represented by a <i>method name</i>, one or two <i>parent objects</i>, and extra arguments. The &quot;list&quot; key is set to an empty array, and the &quot;too_complex&quot; key is set to 1.</p>
<p>This is a structure that holds the union of two &quot;complex sets&quot;:</p>

<pre>  {
    too_complex =&gt; 1,             # &quot;this is a recurrence&quot;
    list   =&gt; [ ],                # not used
    method =&gt; 'union',            # function name
    parent =&gt; [ $set1, $set2 ],   # &quot;leaves&quot; in the syntax-tree
    param  =&gt; [ ]                 # optional arguments for the function
  }
</pre>
<p>This is a structure that holds the complement of a &quot;complex set&quot;:</p>

<pre>  {
    too_complex =&gt; 1,             # &quot;this is a recurrence&quot;
    list   =&gt; [ ],                # not used
    method =&gt; 'complement',       # function name
    parent =&gt; $set,               # &quot;leaf&quot; in the syntax-tree
    param  =&gt; [ ]                 # optional arguments for the function
  }
</pre> <h2>SEE ALSO</h2>
<p>See modules DateTime::Set, DateTime::Event::Recurrence, DateTime::Event::ICal, DateTime::Event::Cron for up-to-date information on date-sets.</p>
<p>The perl-date-time project &lt;http://datetime.perl.org&gt;</p> <h2>AUTHOR</h2>
<p>Flavio S. Glock &lt;fglock@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2003 Flavio Soibelmann Glock. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>The full text of the license can be found in the LICENSE file included with this module.</p>
