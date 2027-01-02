---
title: "ExtUtils::XSpp::Node::Argument(3)"
name: "extutils-xspp-node-argument"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-argument/"
description: "ExtUtils::XSpp::Node::Argument – Node representing a method/function argument"
---

<p>ExtUtils::XSpp::Node::Argument – Node representing a method/function argument</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing a single function or method argument such as</p>

<pre>  int foo = 0.
</pre>
<p>which would translate to an &quot;ExtUtils::XSpp::Node::Argument&quot; which has its &quot;type&quot; set to &quot;int&quot;, its &quot;name&quot; set to &quot;foo&quot; and its &quot;default&quot; set to 0..</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Argument&quot;.</p>
<p>Named parameters: &quot;type&quot; indicating the C++ argument type, &quot;name&quot; indicating the variable name, and optionally &quot;default&quot; indicating the default value of the argument.</p> <h3>uses_length</h3>
<p>Returns true if the argument uses the XS length feature, false otherwise.</p> <h3>implementation_name</h3>
<p>Returns the same as the &quot;name&quot; method unless the argument is of the %length(something) variant. In that case, &quot;implementation_name&quot; returns a munged version of the name that addresses the name mangling done by <i>xsubpp</i>: &quot;XSauto_length_of_somthing&quot;.</p> <h3>fix_name_in_code</h3>
<p>Given a code string, replaces any occurrances of the name of this &quot;Argument&quot; with its implementation name. If the implementation name is the same as the name, which is the most likely case, the code remains completely untouched.</p>
<p>Returns the potentially modified code.</p> <h2>ACCESSORS</h2> <h3>type</h3>
<p>Returns the type of the argument.</p> <h3>name</h3>
<p>Returns the variable name of the argument variable.</p> <h3>default</h3>
<p>Returns the default for the function parameter if any.</p> <h3>has_default</h3>
<p>Returns whether there is a default for the function parameter.</p> <h3>function</h3>
<p>Returns a reference to the containing function/method.</p> <h3>index</h3>
<p>Returns the 0-based index of the argument in the argument list.</p>
