---
title: "Class::MakeMethods::Standard::Universal(3)"
name: "class-makemethods-standard-universal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-standard-universal/"
description: "Class::MakeMethods::Standard::Universal – Generic Methods"
---

<p>Class::MakeMethods::Standard::Universal – Generic Methods</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Standard::Universal (
    no_op =&gt; 'this',
    abstract =&gt; 'that',
    delegate =&gt; { name=&gt;'play_music', target=&gt;'instrument', method=&gt;'play' },
  );</code></pre><h2>DESCRIPTION</h2>
<p>The Standard::Universal suclass of MakeMethods provides a [INCOMPLETE].</p> <h3>Calling Conventions</h3>
<p>When you &quot;use&quot; this package, the method names you provide as arguments cause subroutines to be generated and installed in your module.</p>
<p>See &quot;Calling Conventions&quot; in Class::MakeMethods::Standard for more information.</p> <h3>Declaration Syntax</h3>
<p>To declare methods, pass in pairs of a method-type name followed by one or more method names.</p>
<p>Valid method-type names for this package are listed in &quot;METHOD GENERATOR TYPES&quot;.</p>
<p>See &quot;Declaration Syntax&quot; in Class::MakeMethods::Standard and &quot;Parameter Syntax&quot; in Class::MakeMethods::Standard for more information.</p> <h2>METHOD GENERATOR TYPES</h2> <h3>no_op - Placeholder</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<dl> 
<dt>•</dt> 
<dd>Does nothing.</dd>
</dl>
<p>You might want to create and use such methods to provide hooks for subclass activity.</p>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Universal (
    no_op =&gt; 'whatever',
  );
  ...
  
  # Doesn't do anything
  MyObject-&gt;whatever();
</pre> <h3>abstract - Placeholder</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<dl> 
<dt>•</dt> 
<dd>Fails with an error message.</dd>
</dl>
<p>This is intended to support the use of abstract methods, that must be overridden in a useful subclass.</p>
<p>If each subclass is expected to provide an implementation of a given method, using this abstract method will replace the generic error message below with the clearer, more explicit error message that follows it:</p>

<pre>  Can't locate object method &quot;foo&quot; via package &quot;My::Subclass&quot;
  The &quot;foo&quot; method is abstract and can not be called on My::Subclass
</pre>
<p>However, note that the existence of this method will be detected by <b>UNIVERSAL::can()</b>, so it is not suitable for use in optional interfaces, for which you may wish to be able to detect whether the method is supported or not.</p>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Universal (
    abstract =&gt; 'whatever',
  );
  ...
  
  package MySubclass;
  sub whatever { ... }
  
  # Failure
  MyObject-&gt;whatever();
  
  # Success
  MySubclass-&gt;whatever();
</pre> <h3>call_methods - Call methods by name</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<dl> 
<dt>•</dt> 
<dd>Accepts a hash of key-value pairs, or a reference to hash of such pairs. For each pair, the key is interpreted as the name of a method to call, and the value is the argument to be passed to that method.</dd>
</dl>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Universal (
    call_methods =&gt; 'init',
  );
  ...
  
  my $object = MyObject-&gt;new()
  $object-&gt;init( foo =&gt; 'Foozle', bar =&gt; 'Barbados' );
  
  # Equivalent to:
  $object-&gt;foo('Foozle');
  $object-&gt;bar('Barbados');
</pre> <h3>join_methods - Concatenate results of other methods</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<ul> <li>Has a list of other methods names as an arrayref in the 'methods' parameter. <b>Required</b>.</li> <li>When called, calls each of the named method on itself, in order, and returns the concatenation of their results.</li> <li>If a 'join' parameter is provided it is included between each method result.</li> <li>If the 'skip_blanks' parameter is omitted, or is provided with a true value, removes all undefined or empty-string values from the results.</li>
</ul> <h3>alias - Call another method</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<dl> 
<dt>•</dt> 
<dd>Calls another method on the same callee.</dd>
</dl>
<p>You might create such a method to extend or adapt your class' interface.</p>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Universal (
    alias =&gt; { name=&gt;'click_here', target=&gt;'complex_machinery' }
  );
  sub complex_machinery { ... }
  ...
  
  $myobj-&gt;click_here(...); # calls $myobj-&gt;complex_machinery(...)
</pre> <h3>delegate - Use another object to provide method</h3>
<p>For each method name passed, returns a subroutine with the following characteristics:</p>
<dl> 
<dt>•</dt> 
<dd>Calls a method on self to retrieve another object, and then calls a method on that object and returns its value.</dd>
</dl>
<p>You might want to create and use such methods to facilitate composition of objects from smaller objects.</p>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Standard::Universal (
    'Standard::Hash:object' =&gt; { name=&gt;'instrument' },
    delegate =&gt; { name=&gt;'play_music', target=&gt;'instrument', method=&gt;'play' }
  );
  ...
  
  my $object = MyObject-&gt;new();
  $object-&gt;instrument( MyInstrument-&gt;new );
  $object-&gt;play_music;
</pre> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Standard for more about this family of subclasses.</p>
