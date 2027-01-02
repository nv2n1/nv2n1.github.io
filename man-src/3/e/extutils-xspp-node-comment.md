---
title: "ExtUtils::XSpp::Node::Comment(3)"
name: "extutils-xspp-node-comment"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-comment/"
description: "ExtUtils::XSpp::Node::Comment – Node representing a comment in the source file"
---

<p>ExtUtils::XSpp::Node::Comment – Node representing a comment in the source file</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node::Raw subclass representing a piece of raw data that should be included in the output verbatim, but with comment markers prefixed.</p>

<pre>  // This is a comment!
</pre>
<p>would become something like</p>

<pre>  ## This is a comment!
</pre> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Comment&quot;.</p>
<p>Named parameters: &quot;rows&quot; should be a reference to an array of source code comment lines.</p>
