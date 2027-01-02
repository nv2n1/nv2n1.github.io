---
title: "ExtUtils::XSpp::Node::Package(3)"
name: "extutils-xspp-node-package"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-package/"
description: "ExtUtils::XSpp::Node::Package – Node representing a Perl package"
---

<p>ExtUtils::XSpp::Node::Package – Node representing a Perl package</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing a Perl package and thus acting as a container for methods (cf. sub-class ExtUtils::XSpp::Node::Class) or functions.</p>
<p>A literal &quot;ExtUtils::XSpp::Node::Package&quot; would, for example, be created from:</p>

<pre>  %package{Some::Perl::Namespace}
</pre>
<p>This would be compiled to a new XS line a la</p>
<p>MODULE=$WhateverCurrentModule PACKAGE=Some::Perl::Namespace</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Package&quot;.</p>
<p>Named parameters: &quot;cpp_name&quot; indicating the C++ class name (if any), and &quot;perl_name&quot; indicating the name of the Perl package. If &quot;perl_name&quot; is not specified but &quot;cpp_name&quot; is, &quot;perl_name&quot; defaults to &quot;cpp_name&quot;.</p> <h2>ACCESSORS</h2> <h3>cpp_name</h3>
<p>Returns the C++ name for the package (will be used for namespaces).</p> <h3>perl_name</h3>
<p>Returns the Perl name for the package.</p> <h3>set_perl_name</h3>
<p>Setter for the Perl package name.</p>
