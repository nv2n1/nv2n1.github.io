---
title: "ExtUtils::XSpp::Node(3)"
name: "extutils-xspp-node"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node/"
description: "ExtUtils::XSpp::Node – Base class for elements of the parser output"
---

<p>ExtUtils::XSpp::Node – Base class for elements of the parser output</p> <h2>DESCRIPTION</h2>
<p>ExtUtils::XSpp::Node is a base class for all elements of the parser's output.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Calls the &quot;$self-&quot;init(@_)&gt; method after construction. Override init() in subclasses.</p> <h3>init</h3>
<p>Called by the constructor. Every sub-class needs to override this.</p> <h3>ExtUtils::XSpp::Node::print</h3>
<p>Return a string to be output in the final XS file. Every sub-class must override this method.</p>
