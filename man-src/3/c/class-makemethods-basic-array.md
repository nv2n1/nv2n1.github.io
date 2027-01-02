---
title: "Class::MakeMethods::Basic::Array(3)"
name: "class-makemethods-basic-array"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-basic-array/"
description: "Class::MakeMethods::Basic::Array – Basic array methods"
---

<p>Class::MakeMethods::Basic::Array – Basic array methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Basic::Array (
    new =&gt; 'new',
    scalar =&gt; [ 'foo', 'bar' ],
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );
  ...
  
  # Constructor
  my $obj = MyObject-&gt;new( foo =&gt; 'Foozle' );
  
  # Scalar Accessor
  print $obj-&gt;foo();
  
  $obj-&gt;bar('Barbados');
  print $obj-&gt;bar();
  
  # Array accessor
  $obj-&gt;my_list(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  print $obj-&gt;my_list(1);
  
  # Hash accessor
  $obj-&gt;my_index('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  print $obj-&gt;my_index('foo');</code></pre><h2>DESCRIPTION</h2>
<p>The Basic::Array subclass of MakeMethods provides a basic constructor and accessors for blessed-array object instances.</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method names you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Basic for a summary, or &quot;USAGE&quot; in Class::MakeMethods for full details.</p> <h3>Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names. Valid method-type names for this package are listed in &quot;METHOD GENERATOR TYPES&quot;.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Basic for more syntax information.</p> <h3>About Positional Accessors</h3>
<p>Each accessor method claims the next available spot in the array to store its value in.</p>
<p>The mapping between method names and array positions is stored in a hash named %FIELDS in the target package. When the first positional accessor is defined for a package, its %FIELDS are initialized by searching its inheritance tree.</p>
<p><b>Caution</b>: Subclassing packages that use positional accessors is somewhat fragile, since you may end up with two distinct methods assigned to the same position. Specific cases to avoid are:</p>
<ul> <li>If you inherit from more than one class with positional accessors, the positions used by the two sets of methods will overlap.</li> <li>If your superclass adds additional positional accessors after you declare your first, they will overlap yours.</li>
</ul> <h2>METHOD GENERATOR TYPES</h2> <h3>new - Constructor</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<ul> <li>If called as a class method, makes a new array and blesses it into that class.</li> <li>If called on an array-based instance, makes a copy of it and blesses the copy into the same class as the original instance.</li> <li>If passed a list of method-value pairs, calls each named method with the associated value as an argument.</li> <li>Returns the new instance.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Array (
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
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value.</li> <li>If called without any arguments returns the current value (or undef).</li> <li>If called with an argument, stores that as the value, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Array (
    scalar =&gt; 'foo',
  );
  ...
  
  # Store value
  $obj-&gt;foo('Foozle');
  
  # Retrieve value
  print $obj-&gt;foo;
</pre> <h3>array - Instance Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value.</li> <li>The value for each instance will be a reference to an array (or undef).</li> <li>If called without any arguments, returns the current array-ref value (or undef).</li> <li>If called with one argument, uses that argument as an index to retrieve from the referenced array, and returns that value (or undef). If the single argument is an array ref, then a slice of the referenced array is returned.</li> <li>If called with a list of index-value pairs, stores the value at the given index in the referenced array. If the instance's value was previously undefined, a new array is autovivified. The current value in each position will be overwritten, and later arguments with the same index will override earlier ones. Returns the current array-ref value.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Array (
    array =&gt; 'bar',
  );
  ...
  
  # Set values by position
  $obj-&gt;bar(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  
  # Positions may be overwritten, and in any order
  $obj-&gt;bar(2 =&gt; 'And Mash', 1 =&gt; 'Blah!');
  
  # Retrieve value by position
  print $obj-&gt;bar(1);
  
  # Retrieve slice of values by position
  print join(', ', $obj-&gt;bar( [0, 2] ) );
  
  # Direct access to referenced array
  print scalar @{ $obj-&gt;bar() };
  
  # Reset the array contents to empty
  @{ $obj-&gt;bar() } = ();
</pre> <h3>hash - Instance Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>Must be called on an array-based instance.</li> <li>Determines the array position associated with the method name, and uses that as an index into each instance to access the related value.</li> <li>The value for each instance will be a reference to a hash (or undef).</li> <li>If called without any arguments, returns the current hash-ref value (or undef).</li> <li>If called with one argument, uses that argument as an index to retrieve from the referenced hash, and returns that value (or undef). If the single argument is an array ref, then a slice of the referenced hash is returned.</li> <li>If called with a list of key-value pairs, stores the value under the given key in the referenced hash. If the instance's value was previously undefined, a new hash is autovivified. The current value under each key will be overwritten, and later arguments with the same key will override earlier ones. Returns the current hash-ref value.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Array (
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
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Basic for more about this family of subclasses.</p>
