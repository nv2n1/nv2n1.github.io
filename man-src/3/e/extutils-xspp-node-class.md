---
title: "ExtUtils::XSpp::Node::Class(3)"
name: "extutils-xspp-node-class"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-class/"
description: "ExtUtils::XSpp::Node::Class – A class (inherits from Package)."
---

<p>ExtUtils::XSpp::Node::Class – A class (inherits from Package).</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node::Package sub-class representing a class declaration such as</p>

<pre>  %name{PerlClassName} class MyClass : public BaseClass
  {
    ...
  }
</pre>
<p>The Perl-level class name and the C++ class name attributes are inherited from the ExtUtils::XSpp::Node::Package class.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Class&quot; object.</p>
<p>Optional named parameters: &quot;methods&quot; can be a reference to an array of methods (ExtUtils::XSpp::Node::Method) of the class, and &quot;base_classes&quot;, a reference to an array of base classes (&quot;ExtUtils::XSpp::Node::Class&quot; objects). &quot;catch&quot; may be a list of exception names that all methods in the class handle.</p> <h3>add_methods</h3>
<p>Adds new methods to the class. By default, their scope is &quot;public&quot;. Takes arbitrary number of arguments which are processed in order.</p>
<p>If an argument is an ExtUtils::XSpp::Node::Access, the current method scope is changed accordingly for all following methods.</p>
<p>If an argument is an ExtUtils::XSpp::Node::Method it is added to the list of methods of the class. The method's class name is set to the current class and its scope is set to the current method scope.</p> <h2>ACCESSORS</h2> <h3>methods</h3>
<p>Returns the internal reference to the array of methods in this class. Each of the methods is an &quot;ExtUtils::XSpp::Node::Method&quot;</p> <h3>base_classes</h3>
<p>Returns the internal reference to the array of base classes of this class.</p>
<p>If the base classes have been defined in the same file, these are the complete class objects including method definitions, otherwise only the C++ and Perl name of the class are available as attributes.</p>
