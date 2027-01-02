---
title: "ExtUtils::XSpp::Node::File(3)"
name: "extutils-xspp-node-file"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-file/"
description: "ExtUtils::XSpp::Node::File – Directive that sets the name of the output file"
---

<p>ExtUtils::XSpp::Node::File – Directive that sets the name of the output file</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing a directive to change the name of the output file:</p>

<pre>  %file{file/to/write/to.xs}
</pre>
<p>A special case is</p>

<pre>  %file{-}
</pre>
<p>which indicates that output should be written to STDOUT.</p> <h2>METHODS</h2> <h3>new</h3>
<p>Creates a new &quot;ExtUtils::XSpp::Node::File&quot;.</p>
<p>Named parameters: &quot;file&quot;, the path to the file that should be written to (or '-').</p> <h2>ACCESSORS</h2> <h3>file</h3>
<p>Returns the path of the file to write to (or &quot;-&quot; for STDOUT).</p>
