---
title: "ExtUtils::XSpp::Node::Destructor(3)"
name: "extutils-xspp-node-destructor"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-destructor/"
description: "ExtUtils::XSpp::Node::Destructor – Node representing a destructor method"
---

<p>ExtUtils::XSpp::Node::Destructor – Node representing a destructor method</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node::Method subclass representing a destructor such as:</p>

<pre>  class FooBar {
    ~FooBar(); // &lt;-- this one
  };
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Destructor&quot;.</p>
<p>Most of the functionality of this class is inherited. This means that all named parameters of ExtUtils::XSpp::Node::Method and its base class are also valid for this class' destructor.</p>
<p>Additionally, this class requires that no return type has been specified as destructors do not have return types.</p> <h3>perl_function_name</h3>
<p>Returns the name of the class with &quot;::DESTROY&quot; appended.</p>
