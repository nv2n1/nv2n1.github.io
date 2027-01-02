---
title: "ExtUtils::XSpp::Node::Constructor(3)"
name: "extutils-xspp-node-constructor"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-constructor/"
description: "ExtUtils::XSpp::Node::Constructor – Node representing a constructor method"
---

<p>ExtUtils::XSpp::Node::Constructor – Node representing a constructor method</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node::Method subclass representing a constructor such as:</p>

<pre>  class FooBar {
    FooBar(); // &lt;-- this one
  };
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Constructor&quot;.</p>
<p>Most of the functionality of this class is inherited. This means that all named parameters of ExtUtils::XSpp::Node::Method and its base class are also valid for this class' constructor.</p>
<p>Additionally, this class requires that no return type has been specified as constructors do not have return types.</p> <h3>ret_type</h3>
<p>Unlike the &quot;ret_type&quot; method of the ExtUtils::XSpp::Node::Method class, &quot;ret_type&quot; will return the type &quot;pointer to object of this class&quot; as return type of the constructor.</p>
