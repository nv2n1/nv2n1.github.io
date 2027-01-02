---
title: "Class::MakeMethods::Basic::Global(3)"
name: "class-makemethods-basic-global"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-basic-global/"
description: "Class::MakeMethods::Basic::Global – Basic shared methods"
---

<p>Class::MakeMethods::Basic::Global – Basic shared methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Basic::Global (
    scalar =&gt; [ 'foo', 'bar' ],
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );
  ....
  
  # Store and retrieve global values
  MyObject-&gt;foo('Foobar');
  print MyObject-&gt;foo();
  
  # All instances of your class access the same values
  $my_object-&gt;bar('Barbados'); 
  print $other_one-&gt;bar(); 
  
  # Array accessor
  MyObject-&gt;my_list(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  print MyObject-&gt;my_list(1);
  
  # Hash accessor
  MyObject-&gt;my_index('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  print MyObject-&gt;my_index('foo');</code></pre><h2>DESCRIPTION</h2>
<p>The Basic::Global subclass of MakeMethods provides basic accessors for data shared by an entire class, sometimes called &quot;static&quot; or &quot;class data.&quot;</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method names you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Basic for a summary, or &quot;USAGE&quot; in Class::MakeMethods for full details.</p> <h3>Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names. Valid method-type names for this package are listed in &quot;METHOD GENERATOR TYPES&quot;.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Basic for more syntax information.</p> <h2>METHOD GENERATOR TYPES</h2> <h3>scalar - Shared Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or equivalently, on any object instance.</li> <li>Stores a global value accessible only through this method.</li> <li>If called without any arguments returns the current value.</li> <li>If called with an argument, stores that as the value, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Hash (
    scalar =&gt; 'foo',
  );
  ...
  
  # Store value
  MyObject-&gt;foo('Foozle');
  
  # Retrieve value
  print MyObject-&gt;foo;
</pre> <h3>array - Shared Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or equivalently, on any object instance.</li> <li>Stores a global value accessible only through this method.</li> <li>The value will be a reference to an array (or undef).</li> <li>If called without any arguments, returns the current array-ref value (or undef).</li> <li>If called with one argument, uses that argument as an index to retrieve from the referenced array, and returns that value (or undef). If the single argument is an array ref, then a slice of the referenced array is returned.</li> <li>If called with a list of index-value pairs, stores the value at the given index in the referenced array. If the value was previously undefined, a new array is autovivified. The current value in each position will be overwritten, and later arguments with the same index will override earlier ones. Returns the current array-ref value.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Hash (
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
</pre> <h3>hash - Shared Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or equivalently, on any object instance.</li> <li>Stores a global value accessible only through this method.</li> <li>The value will be a reference to a hash (or undef).</li> <li>If called without any arguments, returns the current hash-ref value (or undef).</li> <li>If called with one argument, uses that argument as an index to retrieve from the referenced hash, and returns that value (or undef). If the single argument is an array ref, then a slice of the referenced hash is returned.</li> <li>If called with a list of key-value pairs, stores the value under the given key in the referenced hash. If the value was previously undefined, a new hash is autovivified. The current value under each key will be overwritten, and later arguments with the same key will override earlier ones. Returns the current hash-ref value.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Basic::Hash (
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
