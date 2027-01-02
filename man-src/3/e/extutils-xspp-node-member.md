---
title: "ExtUtils::XSpp::Node::Member(3)"
name: "extutils-xspp-node-member"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-member/"
description: "ExtUtils::XSpp::Node::Member – Node representing a class member variable"
---

<p>ExtUtils::XSpp::Node::Member – Node representing a class member variable</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node sub-class representing a single member variable in a class such as</p>

<pre>  class FooBar {
    int foo; // &lt;-- this one
  }
</pre>
<p>Member declarations do not produce any XS code unless they are decorated by either %get or %set.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Member&quot;.</p>
<p>Named parameters: &quot;cpp_name&quot; indicating the C++ name of the member, &quot;perl_name&quot; indicating the Perl name of the member (defaults to the same as &quot;cpp_name&quot;), &quot;type&quot; indicates the (C++) type of the member and finally &quot;class&quot;, which is an ExtUtils::XSpp::Node::Class.</p> <h3>resolve_typemaps</h3>
<p>Fetches the ExtUtils::XSpp::Typemap object for the type from the typemap registry and stores a reference to the object.</p> <h2>ACCESSORS</h2> <h3>cpp_name</h3>
<p>Returns the C++ name of the member.</p> <h3>perl_name</h3>
<p>Returns the Perl name of the member (defaults to same as C++).</p> <h3>set_perl_name</h3>
<p>Sets the Perl name of the member.</p> <h3>type</h3>
<p>Returns the C++ type for the member.</p> <h3>class</h3>
<p>Returns the class (ExtUtils::XSpp::Node::Class) that the member belongs to.</p> <h3>access</h3>
<p>Returns 'public', 'protected' or 'private' depending on member access declaration.</p> <h3>typemap</h3>
<p>Returns the typemap for member type.</p> <h3>set_typemap( typemap )</h3>
<p>Sets the typemap for member type.</p>
