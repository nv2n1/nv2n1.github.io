---
title: "ExtUtils::XSpp::Node::Raw(3)"
name: "extutils-xspp-node-raw"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-raw/"
description: "ExtUtils::XSpp::Node::Raw – Node for data that should be included in XS verbatim"
---

<p>ExtUtils::XSpp::Node::Raw – Node for data that should be included in XS verbatim</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing code that should be included in the output XS code verbatim.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Raw&quot;.</p>
<p>Named parameters: &quot;rows&quot; should be a reference to an array of source code lines. A trailing newline is automatically appended.</p> <h2>ACCESSORS</h2> <h3>rows</h3>
<p>Returns an array reference holding the rows to be output in the final file.</p>
