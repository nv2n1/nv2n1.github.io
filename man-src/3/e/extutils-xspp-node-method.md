---
title: "ExtUtils::XSpp::Node::Method(3)"
name: "extutils-xspp-node-method"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-method/"
description: "ExtUtils::XSpp::Node::Method – Node representing a method"
---

<p>ExtUtils::XSpp::Node::Method – Node representing a method</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node::Function sub-class representing a single method declaration in a class such as</p>

<pre>  class FooBar {
    int foo(double someArgument); // &lt;-- this one
  }
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Method&quot;.</p>
<p>Most of the functionality of this class is inherited. This means that all named parameters of ExtUtils::XSpp::Node::Function are also valid for this class.</p>
<p>Additional named parameters accepted by the constructor: &quot;class&quot;, which can be an ExtUtils::XSpp::Node::Class object, &quot;const&quot; and &quot;virtual&quot; that are true if the method has been declared &quot;const&quot; or &quot;virtual&quot;.</p> <h3>perl_function_name</h3>
<p>Returns the name of the Perl function (method) that this method represents. It is constructed from the method's class's name and the &quot;perl_name&quot; attribute.</p> <h3>is_method</h3>
<p>Returns true, since all objects of this class are methods.</p> <h3>ACCESSORS</h3> <h3>class</h3>
<p>Returns the class (ExtUtils::XSpp::Node::Class) that the method belongs to.</p> <h3>virtual</h3>
<p>Returns whether the method was declared virtual.</p> <h3>set_virtual</h3>
<p>Set whether the method is to be considered virtual.</p> <h3>const</h3>
<p>Returns whether the method was declared const.</p> <h3>access</h3>
<p>Returns 'public', 'protected' or 'private' depending on method access declaration. By default, only public methods are generated.</p>
