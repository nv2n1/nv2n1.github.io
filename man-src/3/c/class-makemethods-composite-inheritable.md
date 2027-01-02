---
title: "Class::MakeMethods::Composite::Inheritable(3)"
name: "class-makemethods-composite-inheritable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-composite-inheritable/"
description: "Class::MakeMethods::Composite::Inheritable – Overridable data"
---

<p>Class::MakeMethods::Composite::Inheritable – Overridable data</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyClass;
  use Class::MakeMethods( 'Composite::Inheritable:scalar' =&gt; 'foo' );
  # We now have an accessor method for an "inheritable" scalar value
  
  MyClass-&gt;foo( 'Foozle' );   # Set a class-wide value
  print MyClass-&gt;foo();       # Retrieve class-wide value
  
  my $obj = MyClass-&gt;new(...);
  print $obj-&gt;foo();          # All instances "inherit" that value...
  
  $obj-&gt;foo( 'Foible' );      # until you set a value for an instance.
  print $obj-&gt;foo();          # This now finds object-specific value.
  ...
  
  package MySubClass;
  @ISA = 'MyClass';
  
  print MySubClass-&gt;foo();    # Initially same as superclass,
  MySubClass-&gt;foo('Foobar');  # but overridable per subclass,
  print $subclass_obj-&gt;foo(); # and shared by its instances
  $subclass_obj-&gt;foo('Fosil');# until you override them... 
  ...
  
  # Similar behaviour for hashes and arrays is currently incomplete
  package MyClass;
  use Class::MakeMethods::Composite::Inheritable (
    array =&gt; 'my_list',
    hash =&gt; 'my_index',
  );
  
  MyClass-&gt;my_list(0 =&gt; 'Foozle', 1 =&gt; 'Bang!');
  print MyClass-&gt;my_list(1);
  
  MyClass-&gt;my_index('broccoli' =&gt; 'Blah!', 'foo' =&gt; 'Fiddle');
  print MyClass-&gt;my_index('foo');</code></pre><h2>DESCRIPTION</h2>
<p>The MakeMethods subclass provides accessor methods that search an inheritance tree to find a value. This allows you to set a shared or default value for a given class, optionally override it in a subclass, and then optionally override it on a per-instance basis.</p>
<p>Note that all MakeMethods methods are inheritable, in the sense that they work as expected for subclasses. These methods are different in that the <i>data</i> accessed by each method can be inherited or overridden in each subclass or instance. See Class::MakeMethods::Utility::Inheritable for more about this type of &quot;inheritable&quot; or overridable&quot; data.</p> <h3>Class::MakeMethods Calling Interface</h3>
<p>When you &quot;use&quot; this package, the method declarations you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Standard for more information.</p> <h3>Class::MakeMethods::Standard Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names.</p>
<p>See the &quot;METHOD GENERATOR TYPES&quot; section below for a list of the supported values of <i>generator_type</i>.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Standard and &quot;Parameter Syntax&quot; in Class::MakeMethods::Standard for more information.</p> <h2>METHOD GENERATOR TYPES</h2> <h3>scalar - Overrideable Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class or instance method, on the declaring class or any subclass.</li> <li>If called without any arguments returns the current value for the callee. If the callee has not had a value defined for this method, searches up from instance to class, and from class to superclass, until a callee with a value is located.</li> <li>If called with an argument, stores that as the value associated with the callee, whether instance or class, and returns it,</li> <li>If called with multiple arguments, stores a reference to a new array with those arguments as contents, and returns that array reference.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Composite::Inheritable (
    scalar =&gt; 'foo',
  );
  ...
  
  # Store value
  MyClass-&gt;foo('Foozle');
  
  # Retrieve value
  print MyClass-&gt;foo;
</pre> <h3>array - Overrideable Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, Must be called on a hash-based instance.</li> <li>The class value will be a reference to an array (or undef).</li> <li>If called without any arguments, returns the current array-ref value (or undef).</li> <li>If called with a single non-ref argument, uses that argument as an index to retrieve from the referenced array, and returns that value (or undef).</li> <li>If called with a single array ref argument, uses that list to return a slice of the referenced array.</li> <li>If called with a list of argument pairs, each with a non-ref index and an associated value, stores the value at the given index in the referenced array. If the class value was previously undefined, a new array is autovivified. The current value in each position will be overwritten, and later arguments with the same index will override earlier ones. Returns the current array-ref value.</li> <li>If called with a list of argument pairs, each with the first item being a reference to an array of up to two numbers, loops over each pair and uses those numbers to splice the value array. <p>The first controlling number is the position at which the splice will begin. Zero will start before the first item in the list. Negative numbers count backwards from the end of the array.</p> <p>The second number is the number of items to be removed from the list. If it is omitted, or undefined, or zero, no items are removed. If it is a positive integer, that many items will be returned.</p> <p>If both numbers are omitted, or are both undefined, they default to containing the entire value array.</p> <p>If the second argument is undef, no values will be inserted; if it is a non-reference value, that one value will be inserted; if it is an array-ref, its values will be copied.</p> <p>The method returns the items that removed from the array, if any.</p> </li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Composite::Inheritable (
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
</pre>
<p><b>NOTE: THIS METHOD GENERATOR HAS NOT BEEN WRITTEN YET.</b></p> <h3>hash - Overrideable Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, Must be called on a hash-based instance.</li> <li>The class value will be a reference to a hash (or undef).</li> <li>If called without any arguments returns the contents of the hash in list context, or a hash reference in scalar context for the callee. If the callee has not had a value defined for this method, searches up from instance to class, and from class to superclass, until a callee with a value is located.</li> <li>If called with one non-ref argument, uses that argument as an index to retrieve from the referenced hash, and returns that value (or undef). If the callee has not had a value defined for this method, searches up from instance to class, and from class to superclass, until a callee with a value is located.</li> <li>If called with one array-ref argument, uses the contents of that array to retrieve a slice of the referenced hash. If the callee has not had a value defined for this method, searches up from instance to class, and from class to superclass, until a callee with a value is located.</li> <li>If called with one hash-ref argument, sets the contents of the referenced hash to match that provided.</li> <li>If called with a list of key-value pairs, stores the value under the given key in the hash associated with the callee, whether instance or class. If the callee did not previously have a hash-ref value associated with it, searches up instance to class, and from class to superclass, until a callee with a value is located, and copies that hash before making the assignments. The current value under each key will be overwritten, and later arguments with the same key will override earlier ones. Returns the contents of the hash in list context, or a hash reference in scalar context.</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Composite::Inheritable (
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
</pre>
<p><b>NOTE: THIS METHOD GENERATOR IS INCOMPLETE.</b></p> <h3>hook - Overrideable array of subroutines</h3>
<p>A hook method is called from the outside as a normal method. However, internally, it contains an array of subroutine references, each of which are called in turn to produce the method's results.</p>
<p>Subroutines may be added to the hook's array by calling it with a blessed subroutine reference, as shown below. Subroutines may be added on a class-wide basis or on an individual object.</p>
<p>You might want to use this type of method to provide an easy way for callbacks to be registered.</p>

<pre>  package MyClass;
  use Class::MakeMethods::Composite::Inheritable ( 'hook' =&gt; 'init' );
  
  MyClass-&gt;init( Class::MakeMethods::Composite::Inheritable-&gt;Hook( sub { 
      my $callee = shift;
      warn &quot;Init...&quot;;
  } );
  
  my $obj = MyClass-&gt;new;
  $obj-&gt;init();
</pre> <h3>object - Overrideable Ref Accessor</h3>
<p>For each method name passed, uses a closure to generate a subroutine with the following characteristics:</p>
<ul> <li>May be called as a class method, or on any instance or subclass, Must be called on a hash-based instance.</li> <li>The class value will be a reference to an object (or undef).</li> <li>If called without any arguments returns the current value for the callee. If the callee has not had a value defined for this method, searches up from instance to class, and from class to superclass, until a callee with a value is located.</li> <li>If called with an argument, stores that as the value associated with the callee, whether instance or class, and returns it,</li>
</ul>
<p>Sample declaration and usage:</p>

<pre>  package MyClass;
  use Class::MakeMethods::Composite::Inheritable (
    object =&gt; 'foo',
  );
  ...
  
  # Store value
  MyClass-&gt;foo( Foozle-&gt;new() );
  
  # Retrieve value
  print MyClass-&gt;foo;
</pre>
<p><b>NOTE: THIS METHOD GENERATOR HAS NOT BEEN WRITTEN YET.</b></p> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Composite for more about this family of subclasses.</p>
