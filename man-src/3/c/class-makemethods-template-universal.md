---
title: "Class::MakeMethods::Template::Universal(3)"
name: "class-makemethods-template-universal"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-makemethods-template-universal/"
description: "Class::MakeMethods::Template::Universal – Meta-methods for any type of object"
---

<p>Class::MakeMethods::Template::Universal – Meta-methods for any type of object</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyObject;
  use Class::MakeMethods::Template::Universal (
    'no_op' =&gt; [ 'twiddle' ],
    'croak' =&gt; [ 'fail', { croak_msg =&gt; 'Curses!' } ]
  );
  
  package main;
  MyObject-&gt;twiddle;                    # Does nothing
  if ( $foiled ) { MyObject-&gt;fail() }   # Dies with croak_msg</code></pre> <h2>UNIVERSAL META-METHODS</h2>
<p>The following meta-methods and behaviors are applicable across multiple types of classes and objects.</p> <h3>Universal:generic</h3>
<p>This is not a directly-invokable method type, but instead provides code expressions for use in other method-generators.</p>
<p>You can use any of these features in your meta-method interfaces without explicitly importing them.</p>
<p><b>Modifiers</b></p>
<ul> <li>--private <p>Causes the method to croak if it is called from outside of the package which originally declared it.</p> <p>Note that this protection can currently be circumvented if your class provides the method_init behavior, or another subroutine that calls methods by name.</p> </li> <li>--protected <p>Causes the method to croak if it is called from a package other than the declaring package and its inheritors.</p> <p>Note that this protection can currently be circumvented if your class provides the method_init behavior, or another subroutine that calls methods by name.</p> </li> <li>--public <p>Cancels any previous -private or -protected declaration.</p> </li> <li>--self_closure <p>Causes the method to return a function reference which is bound to the arguments provided when it is first called.</p> <p>For examples of usage, see the test scripts in t/*closure.t.</p> </li> <li>--lvalue <p>Adds the &quot;:lvalue&quot; attribute to the subroutine declaration.</p> <p>For examples of usage, see the test scripts in t/*lvalue.t.</p> </li> <li>--warn_calls <p>For diagnostic purposes, call warn with the object reference, method name, and arguments before executing the body of the method.</p> </li>
</ul>
<p><b>Behaviors</b></p>
<ul> <li>attributes <p>Runtime access to method parameters.</p> </li> <li>no_op -- See below.</li> <li>croak -- See below.</li> <li>method_init -- See below.</li>
</ul> <h3>no_op</h3>
<p>For each meta-method, creates a method with an empty body.</p>

<pre>  use Class::MakeMethods::Template::Universal (
    'no_op' =&gt; [ 'foo bar baz' ],
  );
</pre>
<p>You might want to create and use such methods to provide hooks for subclass activity.</p>
<p>No interfaces or parameters supported.</p> <h3>croak</h3>
<p>For each meta-method, creates a method which will croak if called.</p>

<pre>  use Class::MakeMethods::Template::Universal (
    'croak' =&gt; [ 'foo bar baz' ],
  );
</pre>
<p>This is intended to support the use of abstract methods, that must be overridden in a useful subclass.</p>
<p>If each subclass is expected to provide an implementation of a given method, using this abstract method will replace the generic error message below with the clearer, more explicit error message that follows it:</p>

<pre>  Can't locate object method &quot;foo&quot; via package &quot;My::Subclass&quot;
  The &quot;foo&quot; method is abstract and can not be called on My::Subclass
</pre>
<p>However, note that the existence of this method will be detected by <b>UNIVERSAL::can()</b>, so it is not suitable for use in optional interfaces, for which you may wish to be able to detect whether the method is supported or not.</p>
<p>The -unsupported and -prohibited interfaces provide alternate error messages, or a custom error message can be provided using the 'croak_msg' parameter.</p> <h3>method_init</h3>
<p>Creates a method that accepts a hash of key-value pairs, or a reference to hash of such pairs. For each pair, the key is interpreted as the name of a method to call, and the value is the argument to be passed to that method.</p>
<p>Sample declaration and usage:</p>

<pre>  package MyObject;
  use Class::MakeMethods::Template::Universal (
    method_init =&gt; 'init',
  );
  ...
  
  my $object = MyObject-&gt;new()
  $object-&gt;init( foo =&gt; 'Foozle', bar =&gt; 'Barbados' );
  
  # Equivalent to:
  $object-&gt;foo('Foozle');
  $object-&gt;bar('Barbados');
</pre>
<p>You might want to create and use such methods to allow easy initialization of multiple object or class parameters in a single call.</p>
<p><b>Note</b>: including methods of this type will circumvent the protection of &quot;private&quot; and &quot;protected&quot; methods, because it an outside caller can cause an object to call specific methods on itself, bypassing the privacy protection.</p> <h3>forward_methods</h3>
<p>Creates a method which delegates to an object provided by another method.</p>
<p>Example:</p>

<pre>  use Class::MakeMethods::Template::Universal
    forward_methods =&gt; [ 
         --target=&gt; 'whistle', w, 
        [ 'x', 'y' ], { target=&gt; 'xylophone' }, 
        { name=&gt;'z', target=&gt;'zither', target_args=&gt;[123], method_name=&gt;do_zed },
      ];
</pre>
<p>Example: The above defines that method &quot;w&quot; will be handled by the calling &quot;w&quot; on the object returned by &quot;whistle&quot;, whilst methods &quot;x&quot; and &quot;y&quot; will be handled by &quot;xylophone&quot;, and method &quot;z&quot; will be handled by calling &quot;do_zed&quot; on the object returned by calling &quot;zither(123)&quot;.</p>
<p><b>Interfaces</b>:</p>
<dl> 
<dt>forward (default)</dt> 
<dd>Calls the method on the target object. If the target object is missing, croaks at runtime with a message saying &quot;Can't forward bar because bar is empty.&quot;</dd> 
<dt>delegate</dt> 
<dd>Calls the method on the target object, if present. If the target object is missing, returns nothing.</dd>
</dl>
<p><b>Parameters</b>: The following additional parameters are supported:</p>
<dl> 
<dt>target</dt> 
<dd><i>Required</i>. The name of the method that will provide the object that will handle the operation.</dd> 
<dt>target_args</dt> 
<dd>Optional ref to an array of arguments to be passed to the target method.</dd> 
<dt>method_name</dt> 
<dd>The name of the method to call on the handling object. Defaults to the name of the meta-method being created.</dd>
</dl> <h2>SEE ALSO</h2>
<p>See Class::MakeMethods for general information about this distribution.</p>
<p>See Class::MakeMethods::Template for information about this family of subclasses.</p>
