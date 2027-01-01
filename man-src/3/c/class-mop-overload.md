---
title: "Class::MOP::Overload(3)"
name: "class-mop-overload"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-mop-overload/"
description: "Class::MOP::Overload – Overload Meta Object"
---

<p>Class::MOP::Overload – Overload Meta Object</p> <h2>VERSION</h2>
<p>version 2.4000</p> <h2>SYNOPSIS</h2>
<pre><code>    my $meta     = Class-&gt;meta;
    my $overload = $meta-&gt;get_overloaded_operator('+');
    if ( $overload-&gt;has_method_name ) {
        print 'Method for + is ', $overload-&gt;method_name, "\n";
    }
    else {
        print 'Overloading for + is implemented by ',
            $overload-&gt;coderef_name, " sub\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class provides meta information for overloading in classes and roles.</p> <h2>INHERITANCE</h2>
<p>&quot;Class::MOP::Overload&quot; is a subclass of Class::MOP::Object.</p> <h2>METHODS</h2> <h3>Class::MOP::Overload-&gt;new(%options)</h3>
<p>This method creates a new &quot;Class::MOP::Overload&quot; object. It accepts a number of options:</p>
<ul> <li>operator <p>This is a string that matches an operator known by the overload module, such as &quot;&quot; or &quot;+&quot;. This is required.</p> </li> <li>method_name <p>The name of the method which implements the overloading. Note that this does not need to actually correspond to a real method, since it's okay to declare a not-yet-implemented overloading.</p> <p>Either this or the &quot;coderef&quot; option must be passed.</p> </li> <li>method <p>A Class::MOP::Method object for the method which implements the overloading.</p> <p>This is optional.</p> </li> <li>coderef <p>A coderef which implements the overloading.</p> <p>Either this or the &quot;method_name&quot; option must be passed.</p> </li> <li>coderef_package <p>The package where the coderef was defined.</p> <p>This is required if &quot;coderef&quot; is passed.</p> </li> <li>coderef_name <p>The name of the coderef. This can be &quot;__ANON__&quot;.</p> <p>This is required if &quot;coderef&quot; is passed.</p> </li> <li>associated_metaclass <p>A Class::MOP::Module object for the associated class or role.</p> <p>This is optional.</p> </li>
</ul> <h3>$overload-&gt;operator</h3>
<p>Returns the operator for this overload object.</p> <h3>$overload-&gt;method_name</h3>
<p>Returns the method name that implements overloading, if it has one.</p> <h3>$overload-&gt;has_method_name</h3>
<p>Returns true if the object has a method name.</p> <h3>$overload-&gt;method</h3>
<p>Returns the Class::MOP::Method that implements overloading, if it has one.</p> <h3>$overload-&gt;has_method</h3>
<p>Returns true if the object has a method.</p> <h3>$overload-&gt;coderef</h3>
<p>Returns the coderef that implements overloading, if it has one.</p> <h3>$overload-&gt;has_coderef</h3>
<p>Returns true if the object has a coderef.</p> <h3>$overload-&gt;coderef_package</h3>
<p>Returns the package for the coderef that implements overloading, if it has one.</p> <h3>$overload-&gt;has_coderef</h3>
<p>Returns true if the object has a coderef package.</p> <h3>$overload-&gt;coderef_name</h3>
<p>Returns the sub name for the coderef that implements overloading, if it has one.</p> <h3>$overload-&gt;has_coderef_name</h3>
<p>Returns true if the object has a coderef name.</p> <h3>$overload-&gt;is_anonymous</h3>
<p>Returns true if the overloading is implemented by an anonymous coderef.</p> <h3>$overload-&gt;associated_metaclass</h3>
<p>Returns the Class::MOP::Module (class or role) that is associated with the overload object.</p> <h3>$overload-&gt;clone</h3>
<p>Clones the overloading object, setting &quot;original_overload&quot; in the process.</p> <h3>$overload-&gt;original_overload</h3>
<p>For cloned objects, this returns the Class::MOP::Overload object from which they were cloned. This can be used to determine the source of an overloading in a class that came from a role, for example.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li> <li>Jesse Luehrs &lt;doy@cpan.org&gt;</li> <li>Shawn M Moore &lt;sartak@cpan.org&gt;</li> <li>יובל קוג'מן (Yuval Kogman) &lt;nothingmuch@woobling.org&gt;</li> <li>Karen Etheridge &lt;ether@cpan.org&gt;</li> <li>Florian Ragwitz &lt;rafl@debian.org&gt;</li> <li>Hans Dieter Pearcey &lt;hdp@cpan.org&gt;</li> <li>Chris Prather &lt;chris@prather.org&gt;</li> <li>Matt S Trout &lt;mstrout@cpan.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2006 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
