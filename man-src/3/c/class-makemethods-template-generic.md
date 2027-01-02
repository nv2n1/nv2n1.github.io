---
title: "Class::MakeMethods::Template::Generic(3)"
name: "class-makemethods-template-generic"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-generic/"
description: "Class::MakeMethods::Template::Generic – Templates for common meta-method types"
---

<p>Class::MakeMethods::Template::Generic – Templates for common meta-method types</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods (
    'Template::Hash:new'       =&gt; [ 'new' ],
    'Template::Hash:scalar'    =&gt; [ 'foo' ]
    'Template::Static:scalar'  =&gt; [ 'bar' ]
  );
  
  package main;
  my $obj = MyObject-&gt;new( foo =&gt; "Foozle", bar =&gt; "Bozzle" );
  print $obj-&gt;foo();
  $obj-&gt;bar("Bamboozle");</code></pre><h2>DESCRIPTION</h2>
<p>This package provides a variety of abstract interfaces for constructors and accessor methods, which form a common foundation for meta-methods provided by the Hash, Scalar, Flyweight, Static, PackageVar, and ClassVar implementations.</p>
<p>Generally speaking, the Generic meta-methods define calling interfaces and behaviors which are bound to differently scoped data by each of those subclasses.</p> <h3>new Constructor</h3>
<p>There are several types of hash-based object constructors to choose from.</p>
<p>Each of these methods creates and returns a reference to a new blessed instance. They differ in how their (optional) arguments are interpreted to set initial values, and in how they operate when called as class or instance methods.</p>
<p><b>Interfaces</b>: The following interfaces are supported.</p>
<dl> 
<dt>-with_values,</dt> 
<dd>Provides the with_values behavior.</dd> 
<dt>-with_init</dt> 
<dd>Provides the with_init behavior.</dd> 
<dt>-with_methods</dt> 
<dd>Provides the with_methods behavior.</dd> 
<dt>-new_and_init</dt> 
<dd>Provides the with_init behavior for <i>*</i>, and the general purpose method_init behavior as an init method.</dd> 
<dt>-copy_with_values</dt> 
<dd>Provides the copy behavior.</dd>
</dl>
<p><b>Behaviors</b>: The following types of constructor methods are available.</p>
<dl> 
<dt>with_values</dt> 
<dd>Creates and blesses a new instance. <p>If arguments are passed they are included in the instance, otherwise it will be empty.</p> <p>Returns the new instance.</p> <p>May be called as a class or instance method.</p> </dd> 
<dt>with_methods</dt> 
<dd>Creates, blesses, and returns a new instance. <p>The arguments are treated as a hash of method-name/argument-value pairs, with each such pair causing a call &quot;$self-&gt;name($value)&quot;.</p> </dd> 
<dt>with_init</dt> 
<dd>Creates and blesses a new instance, then calls a method named &quot;init&quot;, passing along any arguments that were initially given. <p>Returns the new instance.</p> <p>The <i>init</i>() method should be defined in the class declaring these methods.</p> <p>May be called as a class or instance method.</p> </dd> 
<dt>and_then_init</dt> 
<dd>Creates a new instance using method-name/argument-value pairs, like &quot;with_methods&quot;, but then calls a method named &quot;init&quot; before returning the new object. The &quot;init&quot; method does not receive any arguments. <p>The <i>init</i>() method should be defined in the class declaring these methods.</p> </dd> 
<dt>instance_with_methods</dt> 
<dd>If called as a class method, creates, blesses, and returns a new instance. If called as an object method, operates on and returns the existing instance. <p>Accepts name-value pair arguments, or a reference to hash of such pairs, and calls the named method for each with the supplied value as a single argument. (See the Universal method_init behavior for more discussion of this pattern.)</p> </dd> 
<dt>copy_with values</dt> 
<dd>Produce a copy of an instance. Can not be called as a class method. <p>The copy is a *shallow* copy; any references will be shared by the instance upon which the method is called and the returned newborn.</p> <p>If a list of key-value pairs is passed as arguments to the method, they are added to the copy, overwriting any values with the same key that may have been copied from the original.</p> </dd> 
<dt>copy_with_methods</dt> 
<dd>Produce a copy of an instance. Can not be called as a class method. <p>The copy is a *shallow* copy; any references will be shared by the instance upon which the method is called and the returned newborn.</p> <p>Accepts name-value pair arguments, or a reference to hash of such pairs, and calls the named method on the copy for each with the supplied value as a single argument before the copy is returned.</p> </dd> 
<dt>copy_instance_with_values</dt> 
<dd>If called as a class method, creates, blesses, and returns a new instance. If called as an object method, produces and returns a copy of an instance. <p>The copy is a *shallow* copy; any references will be shared by the instance upon which the method is called and the returned newborn.</p> <p>If a list of key-value pairs is passed as arguments to the method, they are added to the copy, overwriting any values with the same key that may have been copied from the original.</p> </dd> 
<dt>copy_instance_with_methods</dt> 
<dd>If called as a class method, creates, blesses, and returns a new instance. If called as an object method, produces and returns a copy of an instance. <p>The copy is a *shallow* copy; any references will be shared by the instance upon which the method is called and the returned newborn.</p> <p>Accepts name-value pair arguments, or a reference to hash of such pairs, and calls the named method on the copy for each with the supplied value as a single argument before the copy is returned.</p> </dd>
</dl>
<p><b>Parameters</b>: The following parameters are supported:</p>
<dl> 
<dt>init_method</dt> 
<dd>The name of the method to call after creating a new instance. Defaults to 'init'.</dd>
</dl> <h3>scalar Accessor</h3>
<p>A generic scalar-value accessor meta-method which serves as an abstraction for basic &quot;get_set&quot; methods and numerous related interfaces</p>

<pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
        scalar =&gt; [ 'foo', 'bar' ];
  ...
  $self-&gt;foo( 'my new foo value' );
  print $self-&gt;foo();
</pre>
<p>(Note that while you can use the scalar methods to store references to various data structures, there are other meta-methods defined below that may be more useful for managing references to arrays, hashes, and objects.)</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>get_set (default)</dt> 
<dd>Provides get_set method for <i>*</i>. <p>Example: Create method foo, which sets the value of 'foo' for this instance if an argument is passed in, and then returns the value whether or not it's been changed:</p>  <pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
    scalar =&gt; [ 'foo' ];
    </pre> </dd> 
<dt>get_protected_set</dt> 
<dd>Provides an get_set accessor for <i>*</i> that croaks if a new value is passed in from a package that is not a subclass of the declaring one.</dd> 
<dt>get_private_set</dt> 
<dd>Provides an get_set accessor for <i>*</i> that croaks if a new value is passed in from a package other than the declaring one.</dd> 
<dt>read_only</dt> 
<dd>Provides an accessor for <i>*</i> that does not modify its value. (Its initial value would have to be set by some other means.)</dd> 
<dt>eiffel</dt> 
<dd>Provides get behavior as <i>*</i>, and set behavior as set_<i>*</i>. <p>Example: Create methods bar which returns the value of 'bar' for this instance (takes no arguments), and set_bar, which sets the value of 'bar' (no return):</p>  <pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
    scalar =&gt; [ --eiffel =&gt; 'bar' ];
    </pre> </dd> 
<dt>java</dt> 
<dd>Provides get behavior as get<i>*</i>, and set behavior as set<i>*</i>. <p>Example: Create methods getBaz which returns the value of 'Baz' for this instance (takes no arguments), and setBaz, which sets the value for this instance (no return):</p>  <pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
    scalar =&gt; [ --java =&gt; 'Baz' ];
    </pre> </dd> 
<dt>init_and_get</dt> 
<dd>Creates methods which cache their results in a hash key. <p>Provides the get_init behavior for <i>*</i>, and an delete behavior for clear_<i>*</i>. Specifies default value for init_method parameter of init_<i>*</i>.</p> </dd> 
<dt>with_clear</dt> 
<dd>Provides get_set behavior for <i>*</i>, and a clear_<i>*</i> method.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get_set</dt> 
<dd>If no argument is provided, returns the value of the current instance. The value defaults to undef. <p>If an argument is provided, it is stored as the value of the current instance (even if the argument is undef), and that value is returned.</p> <p>Also available as get_protected_set and get_private_set, which are available for public read-only access, but have access control limitations.</p> </dd> 
<dt>get</dt> 
<dd>Returns the value from the current instance.</dd> 
<dt>set</dt> 
<dd>Sets the value for the current instance. If called with no arguments, the value is set to undef. Does not return a value.</dd> 
<dt>clear</dt> 
<dd>Sets value to undef.</dd> 
<dt>get_set_chain</dt> 
<dd>Like get_set, but if called with an argument, returns the object it was called on. This allows a series of mutators to be called as follows:  <pre>  package MyObject;
  use Class::MakeMethods (
    'Template::Hash:scalar --get_set_chain' =&gt; 'foo bar baz'
  );
  ...
  
  my $obj = MyObject-&gt;new-&gt;foo('Foozle');
  $obj-&gt;bar(&quot;none&quot;)-&gt;baz(&quot;Brazil&quot;);
  print $obj-&gt;foo, $obj-&gt;bar, $obj-&gt;baz;
    </pre> </dd> 
<dt>get_set_prev</dt> 
<dd>Like get_set, but if called with an argument, returns the previous value before it was changed to the new one.</dd> 
<dt>get_init</dt> 
<dd>If the value is currently undefined, calls the init_method. Returns the value.</dd>
</dl>
<p><b>Parameters</b>: The following parameters are supported:</p>
<dl> 
<dt>init_method</dt> 
<dd>The name of a method to be called to initialize this meta-method. <p>Only used by the get_init behavior.</p> </dd>
</dl> <h3>string Accessor</h3>
<p>A generic scalar-value accessor meta-method which serves as an abstraction for basic &quot;get_set&quot; methods and numerous related interfaces</p>

<pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
        string =&gt; [ 'foo', 'bar' ];
  ...
  $self-&gt;foo( 'my new foo value' );
  print $self-&gt;foo();
</pre>
<p>This meta-method extends the scalar meta-method, and supports the same interfaces and parameters.</p>
<p>However, it generally treats values as strings, and can not be used to store references.</p>
<p><b>Interfaces</b>: In addition to those provided by &quot;scalar&quot;, the following calling interfaces are available.</p>
<dl> 
<dt>-get_concat</dt> 
<dd>Provides the get_concat behavior for <i>*</i>, and a clear_<i>*</i> method. <p>Example:</p>  <pre>  use Class::MakeMethods
    get_concat =&gt; { name =&gt; 'words', join =&gt; &quot;, &quot; };
  $obj-&gt;words('foo');
  $obj-&gt;words('bar');
  $obj-&gt;words() eq 'foo, bar';
    </pre> </dd>
</dl>
<p><b>Behaviors</b>: In addition to those provided by &quot;scalar&quot;, the following types of accessor methods are available.</p>
<dl> 
<dt>concat</dt> 
<dd>Concatenates the argument value with the existing value.</dd> 
<dt>get_concat</dt> 
<dd>Like get_set except sets do not clear out the original value, but instead concatenate the new value to the existing one.</dd>
</dl>
<p><b>Parameters</b>: In addition to those provided by &quot;scalar&quot;, the following parameters are supported.</p>
<dl> 
<dt>join</dt> 
<dd>If the join parameter is defined, each time the get_concat behavior is invoked, it will glue its argument onto any existing value with the join string as the separator. The join field is applied <i>between</i> values, not prior to the first or after the last. Defaults to undefined</dd>
</dl> <h3>string_index</h3>
<pre>  string_index =&gt; [ qw / foo bar baz / ]
</pre>
<p>Creates string accessor methods, like string above, but also maintains a static hash index in which each object is stored under the value of the field when the slot is set.</p>
<p>This is a unique index, so only one object can have a given key. If an object has a slot set to a value which another object is already set to the object currently set to that value has that slot set to undef and the new object will be put into the hash under that value.</p>
<p>Objects with undefined values are not stored in the index.</p>
<p>Note that to free items from memory, you must clear these values!</p>
<p><b>Methods</b>:</p>
<dl> 
<dt>•</dt> 
<dd>The method find_x is defined which if called with any arguments returns a list of the objects stored under those values in the hash. Called with no arguments, it returns a reference to the hash.</dd>
</dl>
<p><b>Profiles</b>:</p>
<dl> 
<dt>•</dt> 
<dd>find_or_new  <pre>  'string_index -find_or_new' =&gt; [ qw / foo bar baz / ]
    </pre> <p>Just like string_index except the find_x method is defined to call the new method to create an object if there is no object already stored under any of the keys you give as arguments.</p> </dd>
</dl> <h3>number Accessor</h3>
<p>A generic scalar-value accessor meta-method which serves as an abstraction for basic &quot;get_set&quot; methods and numerous related interfaces</p>

<pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
        string =&gt; [ 'foo', 'bar' ];
  ...
  $self-&gt;foo( 23 );
  print $self-&gt;foo();
</pre>
<p>This meta-method extends the scalar meta-method, and supports the same interfaces and parameters.</p>
<p>However, it generally treats values as numbers, and can not be used to store strings or references.</p>
<p><b>Interfaces</b>: In addition to those provided by &quot;scalar&quot;, the following calling interfaces are available.</p>
<dl> 
<dt>-counter</dt> 
<dd>Provides the numeric get_set behavior for <i>*</i>, and numeric <i>*</i>_incr and <i>*</i>_reset methods.</dd>
</dl>
<p><b>Behaviors</b>: In addition to those provided by &quot;scalar&quot;, the following types of accessor methods are available.</p>
<dl> 
<dt>get_set</dt> 
<dd>The get_set behavior is similar to the default scalar behavior except that empty values are treated as zero.</dd> 
<dt>increment</dt> 
<dd>If no argument is provided, increments the <i>hash_key</i> value by 1. If an argument is provided, the value is incremented by that amount. Returns the increased value.</dd> 
<dt>clear</dt> 
<dd>Sets the value to zero.</dd>
</dl> <h3>boolean Accessor</h3>
<p>A generic scalar-value accessor meta-method which serves as an abstraction for basic &quot;get_set&quot; methods and numerous related interfaces</p>

<pre>  use Class::MakeMethods -MakerClass =&gt; &quot;...&quot;, 
        string =&gt; [ 'foo', 'bar' ];
  ...
  $self-&gt;foo( 1 );
  print $self-&gt;foo();
  $self-&gt;clear_foo;
</pre>
<p>This meta-method extends the scalar meta-method, and supports the same interfaces and parameters. However, it generally treats values as true-or-false flags, and can not be used to store strings, numbers, or references.</p>
<p><b>Interfaces</b>:</p>
<dl> 
<dt>flag_set_clear (default)</dt> 
<dd>Provides the get_set behavior for <i>*</i>, and set_<i>*</i> and clear_<i>*</i> methods to set the value to true or false.</dd>
</dl>
<p><b>Behaviors</b>: In addition to those provided by &quot;scalar&quot;, the following types of accessor methods are available.</p>
<dl> 
<dt>get_set</dt> 
<dd>The get_set behavior is similar to the get_set scalar behavior except that empty or false values are treated as zero, and true values are treated as zero.</dd> 
<dt>set_true</dt> 
<dd>Sets the value to one.</dd> 
<dt>set_false</dt> 
<dd>Sets the value to zero.</dd>
</dl> <h3>bits Accessor</h3>
<p>A generic accessor for bit-field values.</p>
<p>The difference between 'Template::Generic:bits' and 'Template::Generic:boolean' is that all flags created with this meta-method are stored in a single vector for space efficiency.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides get_set behavior for <i>*</i>, a set_<i>*</i> method which sets the value to true and a clear_<i>*</i> method which sets the value to false. <p>Also defines methods named bits, bit_fields, and bit_dump with the behaviors below. These methods are shared across all of the boolean meta-methods defined by a single class.</p> </dd> 
<dt>class_methods</dt> 
<dd>.</dd>
</dl>
<p><b>Basic Behaviors</b>: The following types of bit-level accessor methods are available.</p>
<dl> 
<dt>get_set</dt> 
<dd>Returns the value of the named flag. If called with an argument, it first sets the named flag to the truth-value of the argument.</dd> 
<dt>set_true</dt> 
<dd>Sets the value to true.</dd> 
<dt>set_false</dt> 
<dd>Sets the value to false.</dd>
</dl>
<p><b>Group Methods</b>: The following types of methods manipulate the overall vector value.</p>
<dl> 
<dt>bits</dt> 
<dd>Returns the vector containing all of the bit fields (remember however that a vector containing all 0 bits is still true).</dd> 
<dt>bit_dump</dt> 
<dd>Returns a hash of the flag-name/flag-value pairs.</dd> 
<dt>bits_size</dt> 
<dd>Returns the number of bits that can fit into the current vector.</dd> 
<dt>bits_complement</dt> 
<dd>Returns the twos-complement of the vector.</dd> 
<dt>bit_pos_get</dt> 
<dd>Takes a single argument and returns the value of the bit stored in that position.</dd> 
<dt>bit_pos_set</dt> 
<dd>Takes two arguments and sets the bit stored in the position of the first argument to the value of the second argument.</dd>
</dl>
<p><b>Class Methods</b>: The following types of class methods are available.</p>
<dl> 
<dt>bit_names</dt> 
<dd>Returns a list of all the flags by name.</dd>
</dl> <h3>array Accessor</h3>
<p>Creates accessor methods for manipulating arrays of values.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides get_set behavior for <i>*</i>, and <i>verb</i>_<i>*</i> methods for the non-get behaviors below.</dd> 
<dt>minimal</dt> 
<dd>Provides get_set behavior for <i>*</i>, and <i>*</i>_<i>verb</i> methods for clear behavior.</dd> 
<dt>get_set_items</dt> 
<dd>Provides the get_set_items for <i>*</i>.</dd> 
<dt>x_verb</dt> 
<dd>Provides get_push behavior for <i>*</i>, and <i>*</i>_<i>verb</i> methods for the non-get behaviors below.</dd> 
<dt>get_set_ref</dt> 
<dd>Provides the get_set_ref for <i>*</i>.</dd> 
<dt>get_set_ref_help</dt> 
<dd>Provides the get_set_ref for <i>*</i>, and <i>verb</i>_<i>*</i> methods for the non-get behaviors below.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get_set_items</dt> 
<dd>Called with no arguments returns a reference to the array stored in the slot. <p>Called with one simple scalar argument it treats the argument as an index and returns the value stored under that index.</p> <p>Called with more than one argument, treats them as a series of index/value pairs and adds them to the array.</p> </dd> 
<dt>get_push</dt> 
<dd>If arguments are passed, these values are pushed on to the list; if a single array ref is passed, its values are used as the arguments. <p>This method returns the list of values stored in the slot. In an array context it returns them as an array and in a scalar context as a reference to the array.</p> </dd> 
<dt>get_set_ref</dt> 
<dd>If arguments are passed, these values are placed on the list, replacing the current contents; if a single array ref is passed, its values are used as the arguments. <p>This method returns the list of values stored in the slot. In an array context it returns them as an array and in a scalar context as a reference to the array.</p> </dd> 
<dt>get_set</dt> 
<dd>If arguments are passed, these values are placed on the list, replacing the current contents. <p>This method returns the list of values stored in the slot. In an array context it returns them as an array and in a scalar context as a reference to the array.</p> </dd> 
<dt>push</dt> 
<dd>Append items to tail.</dd> 
<dt>pop</dt> 
<dd>Remove an item from the tail.</dd> 
<dt>shift</dt> 
<dd>Remove an item from the front.</dd> 
<dt>unshift</dt> 
<dd>Prepend items to front.</dd> 
<dt>splice</dt> 
<dd>Remove or replace items.</dd> 
<dt>clear</dt> 
<dd>Remove all items.</dd> 
<dt>count</dt> 
<dd>Returns the number of item in the list.</dd>
</dl> <h3>hash Accessor</h3>
<p>Creates accessor methods for manipulating hashes of key-value pairs.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides get_set behavior for <i>*</i>, and <i>*</i>_<i>verb</i> methods for most of the other behaviors below.</dd> 
<dt>get_set_items</dt> 
<dd>Provides the get_set_items for <i>*</i>.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get_set_items</dt> 
<dd>Called with no arguments returns a reference to the hash stored. <p>Called with one simple scalar argument it treats the argument as a key and returns the value stored under that key.</p> <p>Called with more than one argument, treats them as a series of key/value pairs and adds them to the hash.</p> </dd> 
<dt>get_push</dt> 
<dd>Called with no arguments returns the hash stored, as a hash in a list context or as a reference in a scalar context. <p>Called with one simple scalar argument it treats the argument as a key and returns the value stored under that key.</p> <p>Called with one array reference argument, the array elements are considered to be be keys of the hash. x returns the list of values stored under those keys (also known as a <i>hash slice</i>.)</p> <p>Called with one hash reference argument, the keys and values of the hash are added to the hash.</p> <p>Called with more than one argument, treats them as a series of key/value pairs and adds them to the hash.</p> </dd> 
<dt>get_set</dt> 
<dd>Like get_push, except if called with more then one argument, empties the current hash items before adding those arguments to the hash.</dd> 
<dt>push</dt> 
<dd>Called with one hash reference argument, the keys and values of the hash are added to the hash. <p>Called with more than one argument, treats them as a series of key/value pairs and adds them to the hash.</p> </dd> 
<dt>keys</dt> 
<dd>Returns a list of the keys of the hash.</dd> 
<dt>values</dt> 
<dd>Returns a list of the values in the hash.</dd> 
<dt>tally</dt> 
<dd>Takes a list of arguments and for each scalar in the list increments the value stored in the hash and returns a list of the current (after the increment) values.</dd> 
<dt>exists</dt> 
<dd>Takes a single key, returns whether that key exists in the hash.</dd> 
<dt>delete</dt> 
<dd>Takes a list, deletes each key from the hash, and returns the corresponding values.</dd> 
<dt>clear</dt> 
<dd>Resets hash to empty.</dd>
</dl> <h3>tiedhash Accessor</h3>
<p>A variant of Generic:hash which initializes the hash by tieing it to a caller-specified package.</p>
<p>See the documentation on &quot;Generic:hash&quot; for interfaces and behaviors.</p>
<p><b>Parameters</b>: The following parameters <i>must</i> be provided:</p>
<dl> 
<dt>tie</dt> 
<dd><i>Required</i>. The name of the class to tie to. <i>Make sure you have </i><i>&quot;use&quot;</i><i>d the required class</i>.</dd> 
<dt>args</dt> 
<dd><i>Required</i>. Additional arguments for the tie, as an array ref.</dd>
</dl>
<p>Example:</p>

<pre>  use Class::MakeMethods
    tie_hash =&gt; [ hits =&gt; { tie =&gt; q/Tie::RefHash/, args =&gt; [] } ];
  use Class::MakeMethods
    tie_hash =&gt; [ [qw(hits errors)] =&gt; { tie =&gt; q/Tie::RefHash/, args =&gt; [] } ];
  use Class::MakeMethods
    tie_hash =&gt; [ { name =&gt; hits, tie =&gt; q/Tie::RefHash/, args =&gt; [] } ];
</pre> <h3>hash_of_arrays Accessor</h3>
<p>Creates accessor methods for manipulating hashes of array-refs.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides get behavior for <i>*</i>, and <i>*</i>_<i>verb</i> methods for the other behaviors below.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get</dt> 
<dd>Returns all the values for all the given keys, in order. If no keys are given, returns all the values (in an unspecified key order). <p>The result is returned as an arrayref in scalar context. This arrayref is <i>not</i> part of the data structure; messing with it will not affect the contents directly (even if a single key was provided as argument.)</p> <p>If any argument is provided which is an arrayref, then the members of that array are used as keys. Thus, the trivial empty-key case may be utilized with an argument of [].</p> </dd> 
<dt>keys</dt> 
<dd>Returns the keys of the hash. As an arrayref in scalar context.</dd> 
<dt>exists</dt> 
<dd>Takes a list of keys, and returns whether all of the key exists in the hash (i.e., the &quot;and&quot; of whether the individual keys exist).</dd> 
<dt>delete</dt> 
<dd>Takes a list, deletes each key from the hash.</dd> 
<dt>push</dt> 
<dd>Takes a key, and some values. Pushes the values onto the list denoted by the key. If the first argument is an arrayref, then each element of that arrayref is treated as a key and the elements pushed onto each appropriate list.</dd> 
<dt>pop</dt> 
<dd>Takes a list of keys, and pops each one. Returns the list of popped elements. undef is returned in the list for each key that is has an empty list.</dd> 
<dt>unshift</dt> 
<dd>Like push, only the from the other end of the lists.</dd> 
<dt>shift</dt> 
<dd>Like pop, only the from the other end of the lists.</dd> 
<dt>splice</dt> 
<dd>Takes a key, offset, length, and a values list. Splices the list named by the key. Anything from the offset argument (inclusive) may be omitted. See &quot;splice&quot; in perlfunc.</dd> 
<dt>clear</dt> 
<dd>Takes a list of keys. Resets each named list to empty (but does not delete the keys.)</dd> 
<dt>count</dt> 
<dd>Takes a list of keys. Returns the sum of the number of elements for each named list.</dd> 
<dt>index</dt> 
<dd>Takes a key, and a list of indices. Returns a list of each item at the corresponding index in the list of the given key. Uses undef for indices beyond range.</dd> 
<dt>remove</dt> 
<dd>Takes a key, and a list of indices. Removes each corresponding item from the named list. The indices are effectively looked up at the point of call -- thus removing indices 3, 1 from list (a, b, c, d) will remove (d) and (b).</dd> 
<dt>sift</dt> 
<dd>Takes a key, and a set of named arguments, which may be a list or a hash ref. Removes list members based on a grep-like approach.</dd>
</dl> <dl> 
<dt>filter</dt> 
<dd>The filter function used (as a coderef). Is passed two arguments, the value compared against, and the value in the list that is potential for grepping out. If returns true, the value is removed. Default is &quot;sub { $_[0] == $_[1] }&quot;.</dd> 
<dt>keys</dt> 
<dd>The list keys to sift through (as an arrayref). Unknown keys are ignored. Default: all the known keys.</dd> 
<dt>values</dt> 
<dd>The values to sift out (as an arrayref). Default: &quot;[undef]&quot;</dd>
</dl>  <h3>object Accessor</h3>
<p>Creates accessor methods for manipulating references to objects.</p>
<p>In addition to creating a method to get and set the object reference, the meta-method can also define forwarded methods that automatically pass calls onto the object stored in that slot; see the description of the 'delegate' parameter below.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides get_set behavior for <i>*</i>, clear behavior for 'delete_*', and forwarding methods for any values in the method's 'delegate' or 'soft_delegate' parameters.</dd> 
<dt>get_and_set</dt> 
<dd>Provides named get method, set_<i>x</i> and clear_<i>x</i> methods.</dd> 
<dt>get_init_and_set</dt> 
<dd>Provides named get_init method, set_<i>x</i> and clear_<i>x</i> methods.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get_set</dt> 
<dd>The get_set method, if called with a reference to an object of the given class as the first argument, stores it. <p>If called with any other arguments, creates and stores a new object, passing the arguemnts to the <b>new()</b> method for the object.</p> <p>If called without arguments, returns the current value, which may be undefined if one has not been stored yet.</p> </dd> 
<dt>get_set_init</dt> 
<dd>The get_set_init method, if called with a reference to an object of the given class as the first argument, stores it. <p>If the slot is not filled yet it creates an object by calling the given new method of the given class. Any arguments passed to the get_set_init method are passed on to new.</p> <p>In all cases the object now stored is returned.</p> </dd> 
<dt>get_init</dt> 
<dd>If the instance is empty, creates and stores a new one. Returns the instance.</dd> 
<dt>get</dt> 
<dd>Returns the current value, which may be undefined if one has not been stored yet.</dd> 
<dt>set</dt> 
<dd>If called with a reference to an object of the given class as the first argument, stores it. <p>If called with any other arguments, creates and stores a new object, passing the arguments to the <b>new()</b> method.</p> <p>If called without arguments, creates and stores a new object, without any arguments to the <b>new()</b> method.</p> </dd> 
<dt>clear</dt> 
<dd>Removes the reference value.</dd> 
<dt><i>forwarding</i></dt> 
<dd>If a 'delegate' or 'soft_delegate' parameter is provided, methods with those names are created that are forwarded directly to the object in the slot, as described below.</dd>
</dl>
<p><b>Parameters</b>: The following parameters are supported:</p>
<dl> 
<dt>class</dt> 
<dd><i>Required</i>. The type of object that will be stored.</dd> 
<dt>new_method</dt> 
<dd>The name of the method to call on the above class to create a new instance. Defaults to 'new'.</dd> 
<dt>delegate</dt> 
<dd>The methods to forward to the object. Can contain a method name, a string of space-spearated method names, or an array of method names. This type of method will croak if it is called when the target object is not defined.</dd> 
<dt>soft_delegate</dt> 
<dd>The methods to forward to the object, if it is present. Can contain a method name, a string of space-spearated method names, or an array of method names. This type of method will return nothing if it is called when the target object is not defined.</dd>
</dl> <h3>instance Accessor</h3>
<p>Creates methods to handle an instance of the calling class.</p>
<p>PROFILES</p>
<dl> 
<dt>default</dt> 
<dd>Provides named get method, and <i>verb</i>_<i>x</i> set, new, and clear methods.</dd> 
<dt>-implicit_new</dt> 
<dd>Provides named get_init method, and <i>verb</i>_<i>x</i> set, and clear methods.</dd> 
<dt>-x_verb</dt> 
<dd>Provides named get method, and <i>x</i>_<i>verb</i> set, new, and clear methods.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get</dt> 
<dd>Returns the value of the instance parameter, which may be undefined if one has not been stored yet.</dd> 
<dt>get_init</dt> 
<dd>If the instance is empty, creates and stores a new one. Returns the instance.</dd> 
<dt>set</dt> 
<dd>Takes a single argument and sets the instance to that value.</dd> 
<dt>new</dt> 
<dd>Creates and stores a new instance.</dd> 
<dt>clear</dt> 
<dd>Sets the instance parameter to undef.</dd>
</dl>
<p><b>Parameters</b>: The following parameters are supported:</p>
<dl> 
<dt>instance</dt> 
<dd>Holds the instance reference. Defaults to undef</dd> 
<dt>new_method</dt> 
<dd>The name of the method to call when creating a new instance. Defaults to 'new'.</dd>
</dl> <h3>array_of_objects Accessor</h3>
<p>Creates accessor methods for manipulating references to arrays of object references.</p>
<p>Operates like &quot;Generic:array&quot;, but prior to adding any item to the array, it first checks to see if it is an instance of the designated class, and if not passes it as an argument to that class's new method and stores the result instead.</p>
<p>Forwarded methods return a list of the results returned by &quot;map&quot;ing the method over each object in the array.</p>
<p>See the documentation on &quot;Generic:array&quot; for interfaces and behaviors.</p>
<p><b>Parameters</b>: The following parameters are supported:</p>
<dl> 
<dt>class</dt> 
<dd><i>Required</i>. The type of object that will be stored.</dd> 
<dt>delegate</dt> 
<dd>The methods to forward to the object. Can contain a method name, a string of space-spearated method names, or an array of method names.</dd> 
<dt>new_method</dt> 
<dd>The name of the method to call on the above class to create a new instance. Defaults to 'new'.</dd>
</dl> <h3>code Accessor</h3>
<p>Creates accessor methods for manipulating references to subroutines.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides the call_set functionality.</dd> 
<dt>method</dt> 
<dd>Provides the call_method functionality.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>call_set</dt> 
<dd>If called with one argument which is a CODE reference, it installs that code in the slot. Otherwise it runs the code stored in the slot with whatever arguments (including none) were passed in.</dd> 
<dt>call_method</dt> 
<dd>Just like <b>call_set</b>, except the code is called like a method, with $self as its first argument. Basically, you are creating a method which can be different for each object.</dd>
</dl> <h3>code_or_scalar Accessor</h3>
<p>Creates accessor methods for manipulating either strings or references to subroutines.</p>
<p>You can store any scalar value; code refs are executed when you retrieve the value, while other scalars are returned as-is.</p>
<p><b>Interfaces</b>: The following calling interfaces are available.</p>
<dl> 
<dt>default</dt> 
<dd>Provides the call_set functionality.</dd> 
<dt>method</dt> 
<dd>Provides the call_method functionality.</dd> 
<dt>eiffel</dt> 
<dd>Provides the named get_method, and a helper set_* method.</dd>
</dl>
<p><b>Behaviors</b>: The following types of accessor methods are available.</p>
<dl> 
<dt>get_set_call</dt> 
<dd>If called with an argument, either a CODE reference or some other scalar, it installs that code in the slot. Otherwise, if the current value runs the code stored in the slot with whatever arguments (including none) were passed in.</dd> 
<dt>get_set_method</dt> 
<dd>Just like <b>call_set</b>, except the code is called like a method, with $self as its first argument. Basically, you are creating a method which can be different for each object.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for information about this family of subclasses.</p>
