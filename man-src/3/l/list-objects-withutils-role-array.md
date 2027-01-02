---
title: "List::Objects::WithUtils::Role::Array(3)"
name: "list-objects-withutils-role-array"
section: "3"
letter: "l"
url: "/docs/linux/man/3-list-objects-withutils-role-array/"
description: "List::Objects::WithUtils::Role::Array – Array manipulation methods"
---

<p>List::Objects::WithUtils::Role::Array – Array manipulation methods</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Via List::Objects::WithUtils::Array -&gt;
  use List::Objects::WithUtils 'array';
  my $array = array(qw/ a b c /);
  $array-&gt;push(qw/ d e f /);
  my @upper = $array-&gt;map(sub { uc })-&gt;all;
  if ( $array-&gt;has_any(sub { $_ eq 'a' }) ) {
    ...
  }
  my $sum = array(1 .. 10)-&gt;reduce(sub { $a + $b });
  # See below for full list of methods
  ## As a Role -&gt;
  use Role::Tiny::With;
  with 'List::Objects::WithUtils::Role::Array';</code></pre><h2>DESCRIPTION</h2>
<p>A Role::Tiny role defining methods for creating and manipulating ARRAY-type objects.</p>
<p>List::Objects::WithUtils::Array consumes this role (along with List::Objects::WithUtils::Role::Array::WithJunctions) to provide <b>array()</b> object methods.</p>
<p>In addition to the methods documented below, these objects provide a &quot;TO_JSON&quot; method exporting a plain ARRAY-type reference for convenience when feeding JSON::Tiny or similar, as well as a &quot;TO_ZPL&quot; method for compatibility with Text::ZPL.</p> <h3>Basic array methods</h3>
<p><i>new</i></p>
<p>Constructs a new ARRAY-type object.</p>
<p><i>copy</i></p>
<p>Returns a shallow clone of the current object.</p>
<p><i>count</i></p>
<p>Returns the number of elements in the array.</p>
<p><i>defined</i></p>
<p>Returns true if the element at the specified position is defined.</p>
<p>(Available from v2.13.1)</p>
<p><i>end</i></p>
<p>Returns the last index of the array (or -1 if the array is empty).</p>
<p><i>exists</i></p>
<p>Returns true if the specified index exists in the array.</p>
<p>Negative indices work as you might expect:</p>

<pre>  my $arr = array(1, 2, 3);
  $arr-&gt;set(-2 =&gt; 'foo') if $arr-&gt;exists(-2);
  # [ 1, 'foo', 3 ]
</pre>
<p>(Available from v2.13.1)</p>
<p><i>is_empty</i></p>
<p>Returns boolean true if the array is empty.</p>
<p><i>is_mutable</i></p>
<p>Returns boolean true if the hash is mutable; immutable subclasses can override to provide a negative value.</p>
<p><i>is_immutable</i></p>
<p>The opposite of &quot;is_mutable&quot;. (Subclasses do not need to override so long as &quot;is_mutable&quot; returns a correct value.)</p>
<p><i>inflate</i></p>

<pre>  my $hash = $array-&gt;inflate;
  # Same as:
  # my $hash = hash( $array-&gt;all )
</pre>
<p>Inflates an array-type object to a hash-type object.</p>
<p>Returns an object of type &quot;inflated_type&quot;; by default this is a List::Objects::WithUtils::Hash.</p>
<p>Throws an exception if the array contains an odd number of elements.</p>
<p><i>inflated_type</i></p>
<p>The class name that objects are blessed into when calling &quot;inflate&quot;; subclasses can override to provide their own hash-type objects.</p>
<p>Defaults to List::Objects::WithUtils::Hash.</p>
<p>A consumer returning an &quot;inflated_type&quot; that is not a hash-type object will result in undefined behavior.</p>
<p><i>scalar</i></p>
<p>See &quot;count&quot;.</p>
<p><i>unbless</i></p>
<p>Returns a plain &quot;/ARRAY&quot; reference (shallow clone).</p> <h3>Methods that manipulate the list</h3>
<p><i>clear</i></p>
<p>Delete all elements from the array.</p>
<p>Returns the newly-emptied array object.</p>
<p><i>delete</i></p>
<p>Splices a given index out of the array.</p>
<p>Returns the removed value.</p>
<p><i>delete_when</i></p>

<pre>  $array-&gt;delete_when( sub { $_ eq 'foo' } );
</pre>
<p>Splices all items out of the array for which the given subroutine evaluates to true.</p>
<p>Returns a new array object containing the deleted values (possibly none).</p>
<p><i>insert</i></p>

<pre>  $array-&gt;insert( $position, $value );
  $array-&gt;insert( $position, @values );
</pre>
<p>Inserts values at a given position, moving the rest of the array rightwards.</p>
<p>The array will be &quot;backfilled&quot; (with undefs) if $position is past the end of the array.</p>
<p>Returns the array object.</p>
<p>(Available from v2.12.1)</p>
<p><i>pop</i></p>
<p>Pops the last element off the array and returns it.</p>
<p><i>push</i></p>
<p>Pushes elements to the end of the array.</p>
<p>Returns the array object.</p>
<p><i>rotate_in_place</i></p>

<pre>  array(1 .. 3)-&gt;rotate_in_place;             # 2, 3, 1
  array(1 .. 3)-&gt;rotate_in_place(right =&gt; 1); # 3, 1, 2
</pre>
<p>Rotates the array in-place. A direction can be given.</p>
<p>Also see &quot;rotate&quot;, &quot;rotator&quot;.</p>
<p><i>set</i></p>

<pre>  $array-&gt;set( $index, $value );
</pre>
<p>Takes an array element and a new value to set.</p>
<p>Returns the array object.</p>
<p><i>shift</i></p>
<p>Shifts the first element off the beginning of the array and returns it.</p>
<p><i>unshift</i></p>
<p>Adds elements to the beginning of the array.</p>
<p>Returns the array object.</p>
<p><i>splice</i></p>

<pre>  # 1- or 2-arg splice (remove elements):
  my $spliced = $array-&gt;splice(0, 2)
  # 3-arg splice (replace):
  $array-&gt;splice(0, 1, 'abc');
</pre>
<p>Performs a splice() on the current list and returns a new array object consisting of the items returned from the splice.</p>
<p>The existing array is modified in-place.</p>
<p><i>validated</i></p>

<pre>  use Types::Standard -all;
  my $valid = array(qw/foo bar baz/)-&gt;validated(Str);
</pre>
<p>Accepts a Type::Tiny type, against which each element of the current array will be checked before being added to a new array. Returns the new array.</p>
<p>If the element fails the type check but can be coerced, the coerced value will be added to the new array.</p>
<p>Dies with a stack trace if the value fails type checks and can't be coerced.</p>
<p>(You probably want an <b>array_of</b> object from List::Objects::WithUtils::Array::Typed instead.)</p>
<p>See: Types::Standard, List::Objects::Types</p> <h3>Methods that retrieve items</h3>
<p><i>all</i></p>
<p>Returns all elements in the array as a plain list.</p>
<p><i>bisect</i></p>

<pre>  my ($true, $false) = array( 1 .. 10 )
    -&gt;bisect(sub { $_ &gt;= 5 })
    -&gt;all;
  my @bigger  = $true-&gt;all;   # ( 5 .. 10 )
  my @smaller = $false-&gt;all;  # ( 1 .. 4 )
</pre>
<p>Like &quot;part&quot;, but creates an array-type object containing two partitions; the first contains all items for which the subroutine evaluates to true, the second contains items for which the subroutine evaluates to false.</p>
<p><i>nsect</i></p>

<pre>  my ($first, $second) = array( 1 .. 10 )-&gt;nsect(2)-&gt;all;
  # array( 1 .. 5 ), array( 6 .. 10 )
</pre>
<p>Like &quot;part&quot; and &quot;bisect&quot;, but takes an (integer) number of sets to create.</p>
<p>If there are no items in the list (or no sections are requested), an empty array-type object is returned.</p>
<p>If the list divides unevenly, the first set will be the largest.</p>
<p>Inspired by List::NSect.</p>
<p>(Available from v2.11.1)</p>
<p><i>ssect</i></p>

<pre>  my ($first, $second) = array( 1 .. 10 )-&gt;ssect(5)-&gt;all;
  # array( 1 .. 5 ), array( 6 .. 10 );
</pre>
<p>Like &quot;nsect&quot; and &quot;bisect&quot;, but takes an (integer) target number of items per set.</p>
<p>If the list divides unevenly, the last set will be smaller than the specified target.</p>
<p>Inspired by List::NSect.</p>
<p>(Available from v2.11.1)</p>
<p><i>elements</i></p>
<p>Same as &quot;all&quot;; included for consistency with similar array-type object classes.</p>
<p><i>export</i></p>
<p>Same as &quot;all&quot;; included for consistency with hash-type objects.</p>
<p><i>flatten</i></p>
<p>Flatten array objects to plain lists, possibly recursively.</p>
<p>&quot;flatten&quot; without arguments is the same as &quot;all&quot;:</p>

<pre>  my @flat = array( 1, 2, [ 3, 4 ] )-&gt;flatten;
  #  @flat = ( 1, 2, [ 3, 4 ] );
</pre>
<p>If a depth is specified, sub-arrays are recursively flattened until the specified depth is reached:</p>

<pre>  my @flat = array( 1, 2, [ 3, 4 ] )-&gt;flatten(1);
  #  @flat = ( 1, 2, 3, 4 );
  my @flat = array( 1, 2, [ 3, 4, [ 5, 6 ] ] )-&gt;flatten(1);
  #  @flat = ( 1, 2, 3, 4, [ 5, 6 ] );
</pre>
<p>This works with both ARRAY-type references and array objects:</p>

<pre>  my @flat = array( 1, 2, [ 3, 4, array( 5, 6 ) ] )-&gt;flatten(2);
  #  @flat = ( 1, 2, 3, 4, 5, 6 );
</pre>
<p>(Specifically, consumers of this role and plain ARRAYs are flattened; other ARRAY-type objects are left alone.)</p>
<p>See &quot;flatten_all&quot; for flattening to an unlimited depth.</p>
<p><i>flatten_all</i></p>
<p>Returns a plain list consisting of all sub-arrays recursively flattened. Also see &quot;flatten&quot;.</p>
<p><i>get</i></p>
<p>Returns the array element corresponding to a specified index.</p>
<p><i>get_or_else</i></p>

<pre>  # Expect to find an object at $pos in $array,
  # or return an empty one if $pos is undef:
  my @keys = $array-&gt;get_or_else($pos =&gt; hash)-&gt;keys-&gt;all;
  # Or pass a coderef that provides a default return value;
  # First arg is the object being operated on:
  my $item_or_first = $array-&gt;get_or_else($pos =&gt; sub { shift-&gt;get(0) });
  # Second arg is the requested index:
  my $item  = $array-&gt;get_or_else(3 =&gt; sub {
    my (undef, $pos) = @_;
    my $created = make_value_for( $pos );
    $array-&gt;set($pos =&gt; $created);
    $created
  });
</pre>
<p>Returns the element corresponding to a specified index; optionally takes a second argument that is used as a default return value if the given index is undef (the array remains unmodified).</p>
<p>If the second argument is a coderef, it is invoked on the object (with the requested index as an argument) and its return value is taken as the default.</p>
<p><i>head</i></p>

<pre>  my ($first, $rest) = $array-&gt;head;
</pre>
<p>In list context, returns the first element of the list, and a new array-type object containing the remaining list. The original object's list is untouched.</p>
<p>In scalar context, returns just the first element of the array:</p>

<pre>  my $first = $array-&gt;head;
</pre>
<p><i>tail</i></p>
<p>Similar to &quot;head&quot;, but returns either the last element and a new array-type object containing the remaining list (in list context), or just the last element of the list (in scalar context).</p>
<p><i>join</i></p>

<pre>  my $str = $array-&gt;join(' ');
</pre>
<p>Joins the array's elements and returns the joined string.</p>
<p>Defaults to ',' if no delimiter is specified.</p>
<p><i>kv</i></p>
<p>Returns an array-type object containing index/value pairs as (unblessed) ARRAYs; this is much like &quot;kv&quot; in List::Objects::WithUtils::Role::Hash, except the array index is the &quot;key.&quot;</p>
<p><i>zip</i></p>
<p><i>mesh</i></p>

<pre>  my $meshed = array(qw/ a b c /)-&gt;mesh(
    array( 1 .. 3 )
  );
  $meshed-&gt;all;  # 'a', 1, 'b', 2, 'c', 3
</pre>
<p>Takes array references or objects and returns a new array object consisting of one element from each array, in turn, until all arrays have been traversed fully.</p>
<p>You can mix and match references and objects freely:</p>

<pre>  my $meshed = array(qw/ a b c /)-&gt;mesh(
    array( 1 .. 3 ),
    [ qw/ foo bar baz / ],
  );
</pre>
<p>(&quot;zip&quot; is an alias for &quot;mesh&quot;.)</p>
<p><i>part</i></p>

<pre>  my $parts = array( 1 .. 8 )-&gt;part(sub { $i++ % 2 });
  # Returns array objects:
  $parts-&gt;get(0)-&gt;all;  # 1, 3, 5, 7
  $parts-&gt;get(1)-&gt;all;  # 2, 4, 6, 8
</pre>
<p>Takes a subroutine that indicates into which partition each value should be placed.</p>
<p>Returns an array-type object containing partitions represented as array-type objects, as seen above.</p>
<p>Skipped partitions are empty array objects:</p>

<pre>  my $parts = array(qw/ foo bar /)-&gt;part(sub { 1 });
  $parts-&gt;get(0)-&gt;is_empty;  # true
  $parts-&gt;get(1)-&gt;is_empty;  # false
</pre>
<p>The subroutine is passed the value we are operating on, or you can use the topicalizer $_:</p>

<pre>  array(qw/foo bar baz 1 2 3/)
    -&gt;part(sub { m/^[0-9]+$/ ? 0 : 1 })
    -&gt;get(1)
    -&gt;all;   # 'foo', 'bar', 'baz'
</pre>
<p><i>part_to_hash</i></p>

<pre>  my $people = array(qw/ann andy bob fred frankie/);
  my $parts  = $people-&gt;part_to_hash(sub { ucfirst substr $_, 0, 1 });
  $parts-&gt;get('A')-&gt;all;  # 'ann', 'andy'
</pre>
<p>Like &quot;part&quot;, but partitions values into a hash-type object using the result of the given subroutine as the hash key; the values are array-type objects.</p>
<p>The returned object is of type &quot;inflated_type&quot;; by default this is a List::Objects::WithUtils::Hash.</p>
<p>(Available from v2.23.1)</p>
<p><i>pick</i></p>

<pre>  my $picked = array('a' .. 'f')-&gt;pick(3);
</pre>
<p>Returns a new array object containing the specified number of elements chosen randomly and without repetition.</p>
<p>If the given number is equal to or greater than the number of elements in the list, &quot;pick&quot; will return a shuffled list (same as calling &quot;shuffle&quot;).</p>
<p>(Available from v2.26.1)</p>
<p><i>random</i></p>
<p>Returns a random element from the array.</p>
<p><i>reverse</i></p>
<p>Returns a new array object consisting of the reversed list of elements.</p>
<p><i>roll</i></p>
<p>Much like &quot;pick&quot;, but repeated entries in the resultant list are allowed, and the number of entries to return may be larger than the size of the array.</p>
<p>If the number of elements to return is not specified, the size of the original array is used.</p>
<p>(Available from v2.26.1)</p>
<p><i>rotate</i></p>

<pre>  my $leftwards  = $array-&gt;rotate;
  my $rightwards = $array-&gt;rotate(right =&gt; 1);
</pre>
<p>Returns a new array object containing the rotated list.</p>
<p>Also see &quot;rotate_in_place&quot;, &quot;rotator&quot;.</p>
<p><i>shuffle</i></p>

<pre>  my $shuffled = $array-&gt;shuffle;
</pre>
<p>Returns a new array object containing the shuffled list.</p>
<p><i>sliced</i></p>

<pre>  my $slice = $array-&gt;sliced(1, 3, 5);
</pre>
<p>Returns a new array object consisting of the elements retrived from the specified indexes.</p>
<p><i>tuples</i></p>

<pre>  my $tuples = array(1 .. 7)-&gt;tuples(2);
  # Returns:
  #  array(
  #    [ 1, 2 ], 
  #    [ 3, 4 ],
  #    [ 5, 6 ],
  #    [ 7 ],
  #  )
</pre>
<p>Returns a new array object consisting of tuples (unblessed ARRAY references) of the specified size (defaults to 2).</p>
<p>&quot;tuples&quot; accepts Type::Tiny types as an optional second parameter; if specified, items in tuples are checked against the type and a coercion is attempted (if available for the given type) if the initial type-check fails:</p>

<pre>  use Types::Standard -all;
  my $tuples = array(1 .. 7)-&gt;tuples(2 =&gt; Int);
</pre>
<p>A stack-trace is thrown if a value in a tuple cannot be made to validate.</p>
<p>As of v2.24.1, it's possible to make the returned tuples blessed array-type objects (of the type of the original class) by passing a boolean true third parameter:</p>

<pre>  # bless()'d tuples, no type validation or coercion:
  my $tuples = array(1 .. 7)-&gt;tuples(2, undef, 'bless');
</pre>
<p>See: Types::Standard, List::Objects::Types</p> <h3>Methods that find items</h3>
<p><i>grep</i></p>

<pre>  my $matched = $array-&gt;grep(sub { /foo/ });
</pre>
<p>Returns a new array object consisting of the list of elements for which the given subroutine evaluates to true. $_[0] is the element being operated on; you can also use the topicalizer $_.</p>
<p><i>indexes</i></p>

<pre>  my $matched = $array-&gt;indexes(sub { /foo/ });
</pre>
<p>If passed a reference to a subroutine, &quot;indexes&quot; behaves like &quot;grep&quot;, but returns a new array object consisting of the list of array indexes for which the given subroutine evaluates to true.</p>
<p>If no subroutine is provided, returns a new array object consisting of the full list of indexes (like &quot;keys&quot; on an array in perl-5.12+). This feature was added in &quot;v2.022&quot;.</p>
<p><i>first_where</i></p>

<pre>  my $arr = array( qw/ ab bc bd de / );
  my $first = $arr-&gt;first_where(sub { /^b/ });  ## 'bc'
</pre>
<p>Returns the first element of the list for which the given sub evaluates to true. $_ is set to each element, in turn, until a match is found (or we run out of possibles).</p>
<p><i>first_index</i></p>
<p>Like &quot;first_where&quot;, but return the index of the first successful match.</p>
<p>Returns -1 if no match is found.</p>
<p><i>firstidx</i></p>
<p>An alias for &quot;first_index&quot;.</p>
<p><i>last_where</i></p>
<p>Like &quot;first_where&quot;, but returns the <b>last</b> successful match.</p>
<p><i>last_index</i></p>
<p>Like &quot;first_index&quot;, but returns the index of the <b>last</b> successful match.</p>
<p><i>lastidx</i></p>
<p>An alias for &quot;last_index&quot;.</p>
<p><i>has_any</i></p>

<pre>  if ( $array-&gt;has_any(sub { $_ eq 'foo' }) ) {
    ...
  }
</pre>
<p>If passed no arguments, returns boolean true if the array has any elements.</p>
<p>If passed a sub, returns boolean true if the sub is true for any element of the array.</p>
<p>$_ is set to the element being operated upon.</p>
<p><i>intersection</i></p>

<pre>  my $first  = array(qw/ a b c /);
  my $second = array(qw/ b c d /);
  my $intersection = $first-&gt;intersection($second);
</pre>
<p>Returns a new array object containing the list of values common between all given array-type objects (including the invocant).</p>
<p>The new array object is not sorted in any predictable order.</p>
<p>(It may be worth noting that an intermediate hash is used; objects that stringify to the same value will be taken to be the same.)</p>
<p><i>diff</i></p>

<pre>  my $first  = array(qw/ a b c d /);
  my $second = array(qw/ b c x /);
  my @diff = $first-&gt;diff($second)-&gt;sort-&gt;all;  # (a, d, x)
</pre>
<p>The opposite of &quot;intersection&quot;; returns a new array object containing the list of values that are not common between all given array-type objects (including the invocant).</p>
<p>The same constraints as &quot;intersection&quot; apply.</p>
<p><i>items_after</i></p>

<pre>  my $after = array( 1 .. 10 )-&gt;items_after(sub { $_ == 5 });
  ## $after contains [ 6, 7, 8, 9, 10 ]
</pre>
<p>Returns a new array object consisting of the elements of the original list that occur after the first position for which the given sub evaluates to true.</p>
<p><i>items_after_incl</i></p>
<p>Like &quot;items_after&quot;, but include the item that evaluated to true.</p>
<p><i>items_before</i></p>
<p>The opposite of &quot;items_after&quot;.</p>
<p><i>items_before_incl</i></p>
<p>The opposite of &quot;items_after_incl&quot;.</p> <h3>Methods that iterate the list</h3>
<p><i>map</i></p>

<pre>  my $lowercased = $array-&gt;map(sub { lc });
  # Same as:
  my $lowercased = $array-&gt;map(sub { lc $_[0] });
</pre>
<p>Evaluates a given subroutine for each element of the array, and returns a new array object. $_[0] is the element being operated on; you can also use the topicalizer $_.</p>
<p>Also see &quot;mapval&quot;.</p>
<p><i>mapval</i></p>

<pre>  my $orig = array(1, 2, 3);
  my $incr = $orig-&gt;mapval(sub { ++$_ });
  $incr-&gt;all;  # (2, 3, 4)
  $orig-&gt;all;  # Still untouched
</pre>
<p>An alternative to &quot;map&quot;. $_ is a copy, rather than an alias to the current element, and the result is retrieved from the altered $_ rather than the return value of the block.</p>
<p>This feature is borrowed from Data::Munge by Lukas Mai (CPAN: MAUKE).</p>
<p><i>natatime</i></p>

<pre>  my $iter = array( 1 .. 7 )-&gt;natatime(3);
  $iter-&gt;();  ##  ( 1, 2, 3 )
  $iter-&gt;();  ##  ( 4, 5, 6 )
  $iter-&gt;();  ##  ( 7 )
  array( 1 .. 7 )-&gt;natatime(3, sub { my @vals = @_; ... });
</pre>
<p>Returns an iterator that, when called, produces a list containing the next 'n' items.</p>
<p>If given a coderef as a second argument, it will be called against each bundled group.</p>
<p><i>rotator</i></p>

<pre>  my $rot = array(qw/cat sheep mouse/);
  $rot-&gt;();  ## 'cat'
  $rot-&gt;();  ## 'sheep'
  $rot-&gt;();  ## 'mouse'
  $rot-&gt;();  ## 'cat'
</pre>
<p>Returns an iterator that, when called, produces the next element in the array; when there are no elements left, the iterator returns to the start of the array.</p>
<p>See also &quot;rotate&quot;, &quot;rotate_in_place&quot;.</p>
<p>(Available from v2.7.1)</p>
<p><i>reduce</i></p>

<pre>  my $sum = array(1,2,3)-&gt;reduce(sub { $a + $b });
</pre>
<p>Reduces the array by calling the given subroutine for each element of the list. $a is the accumulated value; $b is the current element. See &quot;reduce&quot; in List::Util.</p>
<p>Prior to &quot;v2.18.1&quot;, $_[0] and $_[1] must be used in place of $a and $b, respectively. Using positional arguments may make for cleaner syntax in some cases:</p>

<pre>  my $divide = sub {
    my ($acc, $next) = @_;
    $acc / $next
  };
  my $q = $array-&gt;reduce($divide);
</pre>
<p>An empty list reduces to &quot;undef&quot;.</p>
<p>This is a &quot;left fold&quot; -- <b>foldl</b> is an alias for &quot;reduce&quot; (as of v2.17.1).</p>
<p>See also: &quot;foldr&quot;</p>
<p><i>foldr</i></p>

<pre>  my $result = array(2,3,6)-&gt;foldr(sub { $_[1] / $_[0] });  # 1
</pre>
<p>Reduces the array by calling the given subroutine for each element of the list starting at the end (the opposite of &quot;reduce&quot;).</p>
<p>Unlike &quot;reduce&quot; (foldl), the first argument passed to the subroutine is the current element; the second argument is the accumulated value.</p>
<p>An empty list reduces to &quot;undef&quot;.</p>
<p>(Available from v2.17.1)</p>
<p><i>visit</i></p>

<pre>  $arr-&gt;visit(sub { warn &quot;array contains: $_&quot; });
</pre>
<p>Executes the given subroutine against each element sequentially; in practice this is much like &quot;map&quot;, except the return value is thrown away.</p>
<p>Returns the original array object.</p>
<p>(Available from v2.7.1)</p> <h3>Methods that sort the list</h3>
<p><i>sort</i></p>

<pre>  my $sorted = $array-&gt;sort(sub { $a cmp $b });
</pre>
<p>Returns a new array object consisting of the list sorted by the given subroutine.</p>
<p>Prior to version 2.18.1, positional arguments ($_[0] and $_[1]) must be used in place of $a and $b, respectively.</p>
<p><i>sort_by</i></p>

<pre>  my $array = array(
    { id =&gt; 'a' },
    { id =&gt; 'c' },
    { id =&gt; 'b' },
  );
  my $sorted = $array-&gt;sort_by(sub { $_-&gt;{id} });
</pre>
<p>Returns a new array object consisting of the list of elements sorted via a stringy comparison using the given sub. See List::UtilsBy.</p>
<p>Uses List::UtilsBy::XS if available.</p>
<p><i>nsort_by</i></p>
<p>Like &quot;sort_by&quot;, but using numerical comparison.</p>
<p><i>repeated</i></p>

<pre>  my $repeats = $array-&gt;repeated;
</pre>
<p>The opposite of &quot;uniq&quot;; returns a new array object containing only repeated elements.</p>
<p>(The same constraints apply with regards to stringification; see &quot;uniq&quot;)</p>
<p>(Available from v2.26.1)</p>
<p><i>squished</i></p>

<pre>  my $squished = array(qw/a a b a b b/)-&gt;squished;
  # $squished = array( 'a', 'b', 'a', 'b' );
</pre>
<p>Similar to &quot;uniq&quot;, but only consecutively repeated values are removed from the returned (new) array object.</p>
<p>The same constraints as &quot;uniq&quot; apply with regards to stringification, but multiple &quot;undef&quot;s in a row will also be squished.</p>
<p>(Available from v2.27.1)</p>
<p><i>uniq</i></p>

<pre>  my $unique = $array-&gt;uniq;
</pre>
<p>Returns a new array object containing only unique elements from the original array.</p>
<p>(It may be worth noting that this takes place via an intermediate hash; objects that stringify to the same value are not unique, even if they are different objects. &quot;uniq_by&quot; plus &quot;refaddr&quot; in Scalar::Util may help you there.)</p>
<p><i>uniq_by</i></p>

<pre>  my $array = array(
    { id =&gt; 'a' },
    { id =&gt; 'a' },
    { id =&gt; 'b' },
  );
  my $unique = $array-&gt;uniq_by(sub { $_-&gt;{id} });
</pre>
<p>Returns a new array object consisting of the list of elements for which the given sub returns unique values.</p>
<p>Uses List::UtilsBy::XS if available; falls back to List::UtilsBy if not.</p> <h2>NOTES FOR CONSUMERS</h2>
<p>If creating your own consumer of this role, some extra effort is required to make $a and $b work in sort statements without warnings; an example with a custom exported constructor (and junction support) might look something like:</p>

<pre>  package My::Custom::Array;
  use strictures 2;
  require Role::Tiny;
  Role::Tiny-&gt;apply_roles_to_package( __PACKAGE__,
    qw/
      List::Objects::WithUtils::Role::Array
      List::Objects::WithUtils::Role::Array::WithJunctions
      My::Custom::Array::Role
     /
  );
  use Exporter ();
  our @EXPORT = 'myarray';
  sub import {
    # touch $a/$b in caller to avoid 'used only once' warnings:
    my $pkg = caller;
    { no strict 'refs';
      ${&quot;${pkg}::a&quot;} = ${&quot;${pkg}::a&quot;};
      ${&quot;${pkg}::b&quot;} = ${&quot;${pkg}::b&quot;};
    }
    goto &amp;Exporter::import
  }
  sub myarray { __PACKAGE__-&gt;new(@_) }
</pre> <h2>SEE ALSO</h2>
<p>List::Objects::WithUtils</p>
<p>List::Objects::WithUtils::Array</p>
<p>List::Objects::WithUtils::Array::Immutable</p>
<p>List::Objects::WithUtils::Array::Typed</p>
<p>List::Objects::WithUtils::Role::Array::WithJunctions</p>
<p>Data::Perl</p>
<p>List::Util</p>
<p>List::UtilsBy</p> <h2>AUTHOR</h2>
<p>Jon Portnoy &lt;avenj@cobaltirc.org&gt;</p>
<p>Portions of this code were contributed by Toby Inkster (CPAN: TOBYINK).</p>
<p>Portions of this code are derived from Data::Perl by Matthew Phillips (MATTP), Graham Knop (HAARG) et al.</p>
<p>Portions of this code are inspired by List::MoreUtils-0.33 by Adam Kennedy (ADAMK), Tassilo von Parseval, and Aaron Crane.</p>
<p>&quot;part_to_hash&quot; was inspired by Yanick Champoux in &lt;https://github.com/perl5-utils/List-MoreUtils/pull/15&gt;</p>
<p>Licensed under the same terms as Perl.</p>
