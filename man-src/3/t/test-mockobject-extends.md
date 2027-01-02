---
title: "Test::MockObject::Extends(3)"
name: "test-mockobject-extends"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-mockobject-extends/"
description: "Test::MockObject::Extends – mock part of an object or class"
---

<p>Test::MockObject::Extends – mock part of an object or class</p> <h2>SYNOPSIS</h2>
<pre><code>  use Some::Class;
  use Test::MockObject::Extends;
  # create an object to mock
  my $object      = Some::Class-&gt;new();
  # wrap that same object with a mocking wrapper
  $object         = Test::MockObject::Extends-&gt;new( $object );
  # now chain mock and control calls
  $object-&gt;set_true( 'parent_method' )
         -&gt;set_always( -grandparent_method =&gt; 1 )
         -&gt;clear();</code></pre><h2>DESCRIPTION</h2>
<p>Test::MockObject::Extends lets you mock one or more methods of an existing object or class. This can be very handy when you're testing a well-factored module that does almost exactly what you want. Wouldn't it be handy to take control of a method or two to make sure you receive testable results? Now you can.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new( $object | $class )&quot;</dt> 
<dd>&quot;new()&quot; takes one optional argument, the object or class to mock. If you're mocking a method for an object that holds internal state, create an appropriate object, then pass it to this constructor. <b>NOTE:</b> this will modify the object in place. <p>If you're mocking an object that does not need state, as in the cases where there's no internal data or you'll only be calling class methods, or where you'll be mocking all of the access to internal data, you can pass in the name of the class to mock partially.</p> <p>If you've not yet loaded the class, this method will try to load it for you. This may fail, so beware.</p> <p>If you pass no arguments, it will assume you really meant to create a normal &quot;Test::MockObject&quot; object and will oblige you.</p> <p>Note that if you pass a class, the object returned will appear to be an instance of that class; <i>this does not mock the class itself</i>.</p> </dd> 
<dt>&quot;mock( $methodname, $sub_ref )&quot;</dt> 
<dd>See the documentation for Test::MockObject for all of the ways to mock methods and to retrieve method logging information. These methods return the invocant, so you can chain them.</dd> 
<dt>&quot;unmock( $methodname )&quot;</dt> 
<dd>Removes any active mocking of the named method. This means any calls to that method will hit the method of that name in the class being mocked, if it exists. This method returns the invocant, you can chain it.</dd> 
<dt>&quot;isa( $class )&quot;</dt> 
<dd>As you'd expect from a mocked object, this will return true for the class it's mocking.</dd>
</dl> <h2>INTERNAL METHODS</h2>
<p>To do its magic, this module uses several internal methods:</p>
<ul> <li>&quot;check_class_loaded( $parent_class )&quot; <p>This verifies that you have the mockee defined. If not, it attempts to load the corresponding module for you.</p> </li> <li>&quot;gen_autoload( $extended )&quot; <p>Returns an AUTOLOAD subroutine for the mock object that checks that the extended object (or class) can perform the requested method, that Test::MockObject can perform it, or that the parent has an appropriate AUTOLOAD of its own. (It should have its own &quot;can()&quot; in that case too though.)</p> </li> <li>&quot;gen_can( $extended )&quot; <p>Returns a &quot;can()&quot; method for the mock object that respects the same execution order as &quot;gen_autoload()&quot;.</p> </li> <li>&quot;gen_isa( $extended )&quot; <p>Returns an &quot;isa()&quot; method for the mock object that claims to be the $extended object appropriately.</p> </li> <li>&quot;gen_get_parents( $extended )&quot; <p>Returns a &quot;__get_parents()&quot; method for the mock object that claims to be the $extended object appropriately.</p> </li> <li>&quot;gen_package( $extended )&quot; <p>Creates a new unique package for the mock object with the appropriate methods already installed.</p> </li> <li>&quot;get_class( $invocant )&quot; <p>Returns the class name of the invocant, whether it's an object or a class name.</p> </li>
</ul> <h2>CAVEATS</h2>
<p>There may be some weird corner cases with dynamically generated methods in the mocked class. You really should use subroutine declarations though, or at least set &quot;can()&quot; appropriately.</p>
<p>There are also potential name collisions with methods in this module or &quot;Test::MockObject&quot;, though this should be rare.</p> <h2>AUTHOR</h2>
<p>chromatic, &lt;chromatic at wgz dot org&gt;</p>
<p>Documentation bug fixed by Stevan Little. Additional AUTOLOAD approach suggested by Adam Kennedy. Field-based objects supported by Gavin Mogan. Other bugs reported by Paul the Nomad and Praveen Ray. Thank you all!</p> <h2>BUGS</h2>
<p>No known bugs.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 - 2014, chromatic. All rights reserved. You may use, modify, and distribute this module under the same terms as Perl 5.10</p>
