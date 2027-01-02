---
title: "Class::MakeMethods::Standard::Array(3)"
name: "class-makemethods-standard-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-standard-array/"
description: "Class::MakeMethods::Standard::Array – Methods for Array objects"
---

<p>Class::MakeMethods::Standard::Array – Methods for Array objects</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Standard::Array (
    new =&gt; 'new',
    scalar =&gt; [ 'foo', 'bar' ],
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );
  ...
  
  my $obj = MyObject-&gt;new( foo =&gt; 'Foozle' );
  print $obj-&gt;foo();
  
  $obj-&gt;bar('Barbados');
  print $obj-&gt;bar();
  
  $obj-&gt;my_list(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  print $obj-&gt;my_list(1);
  
  $obj-&gt;my_index('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  print $obj-&gt;my_index('foo');</code></pre><h2>DESCRIPTION</h2>
<p>The Standard::Array suclass of MakeMethods provides a basic constructor and accessors for blessed-array object instances.</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method names you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Standard for more information.</p> <h3>Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names.</p>
<p>Valid method-type names for this package are listed in &quot;METHOD GENERATOR TYPES&quot;.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Standard and &quot;Parameter Syntax&quot; in Class::MakeMethods::Standard for more information.</p> <h3>Positional Accessors and %FIELDS</h3>
<p>Each accessor method is assigned the next available array index at which to store its value.</p>
<p>The mapping between method names and array positions is stored in a hash named %FIELDS in the declaring package. When a package declares its first positional accessor, its %FIELDS are initialized by searching its inheritance tree.</p>
<p><b>Warning</b>: Subclassing packages that use positional accessors is somewhat fragile, since you may end up with two distinct methods assigned to the same position. Specific cases to avoid are:</p>
<ul> <li>If you inherit from more than one class with positional accessors, the positions used by the two sets of methods will overlap.</li> <li>If your superclass adds additional positional accessors after you declare your first, they will overlap yours.</li>
</ul> <h2>METHOD GENERATOR TYPES</h2> <h3>new - Constructor</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<ul> <li>Has a reference to a sample item to copy. This defaults to a reference to an empty array, but you may override this with the &quot;'defaults' =&quot; <i>array_ref</i>&gt; method parameter.</li> <li>If called as a class method, makes a new array containing values from the sample item, and blesses it into that class.</li> <li>If called on an array-based instance, makes a copy of it and blesses the copy into the same class as the original instance.</li> <li>If passed a list of method-value pairs, calls each named method with the associated value as an argument.</li> <li>Returns the new instance.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Array (
    new =&gt; 'new',
  );
  ...
  
  # Bare constructor
  my $empty = MyObject-&gt;new();
  
  # Constructor with initial sequence of method calls
  my $obj = MyObject-&gt;new( foo =&gt; 'Foozle', bar =&gt; 'Barbados' );
  
  # Copy with overriding sequence of method calls
  my $copy = $obj-&gt;new( bar =&gt; 'Bob' );
</pre> <h3>scalar - Instance Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value. This defaults to the next available slot in %FIELDS, but you may override this with the &quot;'array_index' =&quot; <i>number</i>&gt; method parameter, or by pre-filling the contents of %FIELDS.</li> <li>If called without any arguments returns the current value (or undef).</li> <li>If called with an argument, stores that as the value, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Array (
    scalar =&gt; 'foo',
  );
  ...
  
  # Store value
  $obj-&gt;foo('Foozle');
  
  # Retrieve value
  print $obj-&gt;foo;
</pre> <h3>array - Instance Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value. This defaults to the next available slot in %FIELDS, but you may override this with the &quot;'array_index' =&quot; <i>number</i>&gt; method parameter, or by pre-filling the contents of %FIELDS.</li> <li>The value for each instance will be a reference to an array (or undef).</li> <li>If called without any arguments, returns the current array-ref value (or undef).</li> <li>If called with a single non-ref argument, uses that argument as an index to retrieve from the referenced array, and returns that value (or undef).</li> <li>If called with a single array ref argument, uses that list to return a slice of the referenced array.</li> <li>If called with a list of argument pairs, each with a non-ref index and an associated value, stores the value at the given index in the referenced array. If the instance's value was previously undefined, a new array is autovivified. The current value in each position will be overwritten, and later arguments with the same index will override earlier ones. Returns the current array-ref value.</li> <li>If called with a list of argument pairs, each with the first item being a reference to an array of up to two numbers, loops over each pair and uses those numbers to splice the value array. <p>The first controlling number is the position at which the splice will begin. Zero will start before the first item in the list. Negative numbers count backwards from the end of the array.</p> <p>The second number is the number of items to be removed from the list. If it is omitted, or undefined, or zero, no items are removed. If it is a positive integer, that many items will be returned.</p> <p>If both numbers are omitted, or are both undefined, they default to containing the entire value array.</p> <p>If the second argument is undef, no values will be inserted; if it is a non-reference value, that one value will be inserted; if it is an array-ref, its values will be copied.</p> <p>The method returns the items that removed from the array, if any.</p> </li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Array (
    array =&gt; 'bar',
  );
  ...
  
  # Clear and set contents of list
  print $obj-&gt;bar([ 'Spume', 'Frost' ] );  
  
  # Set values by position
  $obj-&gt;bar(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  
  # Positions may be overwritten, and in any order
  $obj-&gt;bar(2 =&gt; 'And Mash', 1 =&gt; 'Blah!');
  
  # Retrieve value by position
  print $obj-&gt;bar(1);
  
  # Direct access to referenced array
  print scalar @{ $obj-&gt;bar() };
</pre>
<p>There are also calling conventions for slice and splice operations:</p>

<pre>  # Retrieve slice of values by position
  print join(', ', $obj-&gt;bar( undef, [0, 2] ) );
  
  # Insert an item at position in the array
  $obj-&gt;bar([3], 'Potatoes' );  
  
  # Remove 1 item from position 3 in the array
  $obj-&gt;bar([3, 1], undef );  
  
  # Set a new value at position 2, and return the old value 
  print $obj-&gt;bar([2, 1], 'Froth' );
</pre> <h3>hash - Instance Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value. This defaults to the next available slot in %FIELDS, but you may override this with the &quot;'array_index' =&quot; <i>number</i>&gt; method parameter, or by pre-filling the contents of %FIELDS.</li> <li>The value for each instance will be a reference to a hash (or undef).</li> <li>If called without any arguments, returns the contents of the hash in list context, or a hash reference in scalar context (or undef).</li> <li>If called with one argument, uses that argument as an index to retrieve from the referenced hash, and returns that value (or undef). If the single argument is an array ref, then a slice of the referenced hash is returned.</li> <li>If called with a list of key-value pairs, stores the value under the given key in the referenced hash. If the instance's value was previously undefined, a new hash is autovivified. The current value under each key will be overwritten, and later arguments with the same key will override earlier ones. Returns the contents of the hash in list context, or a hash reference in scalar context.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Array (
    hash =&gt; 'baz',
  );
  ...
  
  # Set values by key
  $obj-&gt;baz('foo' =&gt; 'Foozle', 'bar' =&gt; 'Bang!');
  
  # Values may be overwritten, and in any order
  $obj-&gt;baz('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  
  # Retrieve value by key
  print $obj-&gt;baz('foo');
  
  # Retrieve slice of values by position
  print join(', ', $obj-&gt;baz( ['foo', 'bar'] ) );
  
  # Direct access to referenced hash
  print keys %{ $obj-&gt;baz() };
  
  # Reset the hash contents to empty
  @{ $obj-&gt;baz() } = ();
</pre> <h3>object - Instance Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value. This defaults to the next available slot in %FIELDS, but you may override this with the &quot;'array_index' =&quot; <i>number</i>&gt; method parameter, or by pre-filling the contents of %FIELDS.</li> <li>The value for each instance will be a reference to an object (or undef).</li> <li>If called without any arguments returns the current value.</li> <li>If called with an argument, stores that as the value, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Hash (
    object =&gt; 'foo',
  );
  ...
  
  # Store value
  $obj-&gt;foo( Foozle-&gt;new() );
  
  # Retrieve value
  print $obj-&gt;foo;
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Standard for more about this family of subclasses.</p>
<p>See Class::MakeMethods::Standard::Hash for equivalent functionality based on blessed hashes. If your module will be extensively subclassed, consider switching to Standard::Hash to avoid the subclassing concerns described above.</p>
