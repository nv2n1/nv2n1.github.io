---
title: "ExtUtils::XSpp::Node::Module(3)"
name: "extutils-xspp-node-module"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-module/"
description: "ExtUtils::XSpp::Node::Module – Node representing an XS++/XS MODULE declaration"
---

<p>ExtUtils::XSpp::Node::Module – Node representing an XS++/XS MODULE declaration</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing a module declaration. For example, this XS++</p>

<pre>  %module{Some::Perl::Namespace}
</pre>
<p>would turn into this XS:</p>
<p>MODULE=Some::Perl::Namespace</p>
<p>See also: ExtUtils::XSpp::Node::Package.</p>
<p>In a nutshell, the module that your XS++/XS code belongs to is the main Perl package of your wrapper. A single module can (and usually does) have several packages (respectively C++ classes).</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Module&quot;.</p>
<p>Named parameters: &quot;module&quot; indicating the name of the module.</p> <h2>ACCESSORS</h2> <h3>module</h3>
<p>Returns the name of the module.</p>
