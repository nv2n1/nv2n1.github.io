---
title: "Class::MOP::Method(3)"
name: "class-mop-method"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-method/"
description: "Class::MOP::Method – Method Meta Object"
---

<p>Class::MOP::Method – Method Meta Object</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>DESCRIPTION</h2>
<p>The Method Protocol is very small, since methods in Perl 5 are just subroutines in a specific package. We provide a very basic introspection interface.</p> <h2>METHODS</h2>
<dl> 
<dt><b>Class::MOP::Method-&gt;wrap($code, </b><b>%options</b><b>)</b></dt> 
<dd>This is the constructor. It accepts a method body in the form of either a code reference or a Class::MOP::Method instance, followed by a hash of options. <p>The options are:</p> </dd>
</dl> <ul> <li>name <p>The method name (without a package name). This is required if $code is a coderef.</p> </li> <li>package_name <p>The package name for the method. This is required if $code is a coderef.</p> </li> <li>associated_metaclass <p>An optional Class::MOP::Class object. This is the metaclass for the method's class.</p> </li>
</ul> 
<dl> 
<dt><b>$metamethod</b><b>-&gt;clone(%params)</b></dt> 
<dd>This makes a shallow clone of the method object. In particular, subroutine reference itself is shared between all clones of a given method. <p>When a method is cloned, the original method object will be available by calling &quot;original_method&quot; on the clone.</p> </dd> 
<dt><b>$metamethod</b><b>-&gt;body</b></dt> 
<dd>This returns a reference to the method's subroutine.</dd> 
<dt><b>$metamethod</b><b>-&gt;name</b></dt> 
<dd>This returns the method's name.</dd> 
<dt><b>$metamethod</b><b>-&gt;package_name</b></dt> 
<dd>This returns the method's package name.</dd> 
<dt><b>$metamethod</b><b>-&gt;fully_qualified_name</b></dt> 
<dd>This returns the method's fully qualified name (package name and method name).</dd> 
<dt><b>$metamethod</b><b>-&gt;associated_metaclass</b></dt> 
<dd>This returns the Class::MOP::Class object for the method, if one exists.</dd> 
<dt><b>$metamethod</b><b>-&gt;original_method</b></dt> 
<dd>If this method object was created as a clone of some other method object, this returns the object that was cloned.</dd> 
<dt><b>$metamethod</b><b>-&gt;original_name</b></dt> 
<dd>This returns the method's original name, wherever it was first defined. <p>If this method is a clone of a clone (of a clone, etc.), this method returns the name from the <i>first</i> method in the chain of clones.</p> </dd> 
<dt><b>$metamethod</b><b>-&gt;original_package_name</b></dt> 
<dd>This returns the method's original package name, wherever it was first defined. <p>If this method is a clone of a clone (of a clone, etc.), this method returns the package name from the <i>first</i> method in the chain of clones.</p> </dd> 
<dt><b>$metamethod</b><b>-&gt;original_fully_qualified_name</b></dt> 
<dd>This returns the method's original fully qualified name, wherever it was first defined. <p>If this method is a clone of a clone (of a clone, etc.), this method returns the fully qualified name from the <i>first</i> method in the chain of clones.</p> </dd> 
<dt><b>$metamethod</b><b>-&gt;is_stub</b></dt> 
<dd>Returns true if the method is just a stub:  <pre>  sub foo;
    </pre> </dd> 
<dt><b>$metamethod</b><b>-&gt;attach_to_class($metaclass)</b></dt> 
<dd>Given a Class::MOP::Class object, this method sets the associated metaclass for the method. This will overwrite any existing associated metaclass.</dd> 
<dt><b>$metamethod</b><b>-&gt;detach_from_class</b></dt> 
<dd>Removes any associated metaclass object for the method.</dd> 
<dt><b>$metamethod</b><b>-&gt;execute(...)</b></dt> 
<dd>This executes the method. Any arguments provided will be passed on to the method itself.</dd> 
<dt><b>Class::MOP::Method-&gt;meta</b></dt> 
<dd>This will return a Class::MOP::Class instance for this class. <p>It should also be noted that Class::MOP will actually bootstrap this module by installing a number of attribute meta-objects into its metaclass.</p> </dd>
</dl> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
