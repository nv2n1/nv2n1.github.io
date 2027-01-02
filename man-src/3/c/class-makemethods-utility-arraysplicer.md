---
title: "Class::MakeMethods::Utility::ArraySplicer(3)"
name: "class-makemethods-utility-arraysplicer"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-utility-arraysplicer/"
description: "Class::MakeMethods::Utility::ArraySplicer – Common array ops"
---

<p>Class::MakeMethods::Utility::ArraySplicer – Common array ops</p> <h2>SYNOPSIS</h2>
<pre><code>  use Class::MakeMethods::Utility::ArraySplicer;
  
  # Get one or more values
  $value = array_splicer( $array_ref, $index );
  @values = array_splicer( $array_ref, $index_array_ref );
  
  # Set one or more values
  array_splicer( $array_ref, $index =&gt; $new_value, ... );
  
  # Splice selected values in or out
  array_splicer( $array_ref, [ $start_index, $end_index], [ @values ]);</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a utility function and several associated constants which support a general purpose array-splicer interface, used by several of the Standard and Composite method generators.</p> <h3>array_splicer</h3>
<p>This is a general-purpose array accessor function. Depending on the arguments passed to it, it will get, set, slice, splice, or otherwise modify your array.</p>
<ul> <li>If called without any arguments, returns the contents of the array in list context, or an array reference in scalar context (or undef).  <pre>  # Get all values
  $value_ref = array_splicer( $array_ref );
  @values = array_splicer( $array_ref );
    </pre> </li> <li>If called with a single numeric argument, uses that argument as an index to retrieve from the referenced array, and returns that value (or undef).  <pre>  # Get one value
  $value = array_splicer( $array_ref, $index );
    </pre> </li> <li>If called with a single array ref argument, sets the contents of the array to match the contents of the provided one.  <pre>  # Set contents of array
  array_splicer( $array_ref, [ $value1, $value2, ... ] );
  # Reset the array contents to empty
  array_splicer( $array_ref, [] );
    </pre> </li> <li>If called with a two arguments, the first undefined and the second an array ref argument, uses that array's contents as a list of indexes to return a slice of the referenced array.  <pre>  # Get slice of values
  @values = array_splicer( $array_ref, undef, [ $index1, $index2, ... ] );
    </pre> </li> <li>If called with a list of argument pairs, each with a numeric index and an associated value, stores the value at the given index in the referenced array. The current value in each position will be overwritten, and later arguments with the same index will override earlier ones. Returns the current array-ref value.  <pre>  # Set one or more values by index
  array_splicer( $array_ref, $index1 =&gt; $value1, $index2 =&gt; $value2, ... );
    </pre> </li> <li>If called with a list of argument pairs, each with the first item being a reference to an array of up to two numbers, loops over each pair and uses those numbers to splice the value array.  <pre>  # Splice selected values in or out
  array_splicer( $array_ref, [ $start_index, $count], [ @values ]);
    </pre> <p>The first controlling number is the position at which the splice will begin. Zero will start before the first item in the list. Negative numbers count backwards from the end of the array.</p> <p>The second number is the number of items to be removed from the list. If it is omitted, or undefined, or zero, no items are removed. If it is a positive integer, that many items will be returned.</p> <p>If both numbers are omitted, or are both undefined, they default to containing the entire value array.</p> <p>If the second argument is undef, no values will be inserted; if it is a non-reference value, that one value will be inserted; if it is an array-ref, its values will be copied.</p> <p>The method returns the items that removed from the array, if any.</p> <p>Here are some examples of common splicing operations.</p>  <pre>  # Insert an item at position in the array
  $obj-&gt;bar([3], 'Potatoes' );  
  
  # Remove 1 item from position 3 in the array
  $obj-&gt;bar([3, 1], undef );  
  
  # Set a new value at position 2, and return the old value 
  print $obj-&gt;bar([2, 1], 'Froth' );
  # Unshift an item onto the front of the list
  array_splicer( $array_ref, [0], 'Bubbles' );
  # Shift the first item off of the front of the list
  print array_splicer( $array_ref, [0, 1], undef );
  # Push an item onto the end of the list
  array_splicer( $array_ref, [undef], 'Bubbles' );
  # Pop the last item off of the end of the list
  print array_splicer( $array_ref, [undef, 1], undef );
    </pre> </li>
</ul> <h3>Constants</h3>
<p>There are also constants symbols to facilitate some common combinations of splicing arguments:</p>

<pre>  # Reset the array contents to empty
  array_splicer( $array_ref, array_clear );
  
  # Set the array contents to provided values
  array_splicer( $array_ref, array_splice, [ 2, 3 ] );
  
  # Unshift an item onto the front of the list
  array_splicer( $array_ref, array_unshift, 'Bubbles' );
  
  # Shift it back off again
  print array_splicer( $array_ref, array_shift );
  
  # Push an item onto the end of the list
  array_splicer( $array_ref, array_push, 'Bubbles' );
  
  # Pop it back off again
  print array_splicer( $array_ref, array_pop );
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Standard::Hash and numerous other classes for examples of usage.</p>
