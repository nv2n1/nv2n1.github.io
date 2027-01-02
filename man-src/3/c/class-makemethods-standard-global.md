---
title: "Class::MakeMethods::Standard::Global(3)"
name: "class-makemethods-standard-global"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-standard-global/"
description: "Class::MakeMethods::Standard::Global – Global data"
---

<p>Class::MakeMethods::Standard::Global – Global data</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MakeMethods::Standard::Global (
    scalar =&gt; [ 'foo' ],
    array  =&gt; [ 'my_list' ],
    hash   =&gt; [ 'my_index' ],
  );
  ...
  
  MyClass-&gt;foo( 'Foozle' );
  print MyClass-&gt;foo();
  print MyClass-&gt;new(...)-&gt;foo(); # same value for any instance
  print MySubclass-&gt;foo();        # ... and for any subclass
  
  MyClass-&gt;my_list(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  print MyClass-&gt;my_list(1);
  
  MyClass-&gt;my_index('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  print MyClass-&gt;my_index('foo');</code></pre><h2>DESCRIPTION</h2>
<p>The Standard::Global suclass of MakeMethods provides basic accessors for shared data.</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method names you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Standard for more information.</p> <h3>Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names.</p>
<p>Valid method-type names for this package are listed in &quot;METHOD GENERATOR TYPES&quot;.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Standard and &quot;Parameter Syntax&quot; in Class::MakeMethods::Standard for more information.</p> <h2>METHOD GENERATOR TYPES</h2> <h3>scalar - Global Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, and behaves identically regardless of what it was called on.</li> <li>If called without any arguments returns the current value.</li> <li>If called with an argument, stores that as the value, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Standard::Global (
    scalar =&gt; 'foo',
  );
  ...
  
  # Store value
  MyClass-&gt;foo('Foozle');
  
  # Retrieve value
  print MyClass-&gt;foo;
</pre> <h3>array - Global Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, and behaves identically regardless of what it was called on.</li> <li>The global value will be a reference to an array (or undef).</li> <li>If called without any arguments, returns the current array-ref value (or undef).</li> <li>If called with a single non-ref argument, uses that argument as an index to retrieve from the referenced array, and returns that value (or undef).</li> <li>If called with a single array ref argument, uses that list to return a slice of the referenced array.</li> <li>If called with a list of argument pairs, each with a non-ref index and an associated value, stores the value at the given index in the referenced array. If the global value was previously undefined, a new array is autovivified. The current value in each position will be overwritten, and later arguments with the same index will override earlier ones. Returns the current array-ref value.</li> <li>If called with a list of argument pairs, each with the first item being a reference to an array of up to two numbers, loops over each pair and uses those numbers to splice the value array. <p>The first controlling number is the position at which the splice will begin. Zero will start before the first item in the list. Negative numbers count backwards from the end of the array.</p> <p>The second number is the number of items to be removed from the list. If it is omitted, or undefined, or zero, no items are removed. If it is a positive integer, that many items will be returned.</p> <p>If both numbers are omitted, or are both undefined, they default to containing the entire value array.</p> <p>If the second argument is undef, no values will be inserted; if it is a non-reference value, that one value will be inserted; if it is an array-ref, its values will be copied.</p> <p>The method returns the items that removed from the array, if any.</p> </li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Standard::Global (
    array =&gt; 'bar',
  );
  ...
  
  # Clear and set contents of list
  print MyClass-&gt;bar([ 'Spume', 'Frost' ] );  
  
  # Set values by position
  MyClass-&gt;bar(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  
  # Positions may be overwritten, and in any order
  MyClass-&gt;bar(2 =&gt; 'And Mash', 1 =&gt; 'Blah!');
  
  # Retrieve value by position
  print MyClass-&gt;bar(1);
  
  # Direct access to referenced array
  print scalar @{ MyClass-&gt;bar() };
</pre>
<p>There are also calling conventions for slice and splice operations:</p>

<pre>  # Retrieve slice of values by position
  print join(', ', MyClass-&gt;bar( undef, [0, 2] ) );
  
  # Insert an item at position in the array
  MyClass-&gt;bar([3], 'Potatoes' );  
  
  # Remove 1 item from position 3 in the array
  MyClass-&gt;bar([3, 1], undef );  
  
  # Set a new value at position 2, and return the old value 
  print MyClass-&gt;bar([2, 1], 'Froth' );
</pre> <h3>hash - Global Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, and behaves identically regardless of what it was called on.</li> <li>The global value will be a reference to a hash (or undef).</li> <li>If called without any arguments, returns the contents of the hash in list context, or a hash reference in scalar context (or undef).</li> <li>If called with one non-ref argument, uses that argument as an index to retrieve from the referenced hash, and returns that value (or undef).</li> <li>If called with one array-ref argument, uses the contents of that array to retrieve a slice of the referenced hash.</li> <li>If called with one hash-ref argument, sets the contents of the referenced hash to match that provided.</li> <li>If called with a list of key-value pairs, stores the value under the given key in the referenced hash. If the global value was previously undefined, a new hash is autovivified. The current value under each key will be overwritten, and later arguments with the same key will override earlier ones. Returns the contents of the hash in list context, or a hash reference in scalar context.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Standard::Global (
    hash =&gt; 'baz',
  );
  ...
  
  # Set values by key
  MyClass-&gt;baz('foo' =&gt; 'Foozle', 'bar' =&gt; 'Bang!');
  
  # Values may be overwritten, and in any order
  MyClass-&gt;baz('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  
  # Retrieve value by key
  print MyClass-&gt;baz('foo');
  
  # Retrieve slice of values by position
  print join(', ', MyClass-&gt;baz( ['foo', 'bar'] ) );
  
  # Direct access to referenced hash
  print keys %{ MyClass-&gt;baz() };
  
  # Reset the hash contents to empty
  @{ MyClass-&gt;baz() } = ();
</pre> <h3>object - Global Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, and behaves identically regardless of what it was called on.</li> <li>The global value will be a reference to an object (or undef).</li> <li>If called without any arguments returns the current value.</li> <li>If called with an argument, stores that as the value, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Standard::Global (
    object =&gt; 'foo',
  );
  ...
  
  # Store value
  MyClass-&gt;foo( Foozle-&gt;new() );
  
  # Retrieve value
  print MyClass-&gt;foo;
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Standard for more about this family of subclasses.</p>
