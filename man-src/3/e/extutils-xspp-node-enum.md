---
title: "ExtUtils::XSpp::Node::Enum(3)"
name: "extutils-xspp-node-enum"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-enum/"
description: "ExtUtils::XSpp::Node::Enum – Node representing an enum declaration"
---

<p>ExtUtils::XSpp::Node::Enum – Node representing an enum declaration</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing an &quot;enum&quot; declaration. As an example</p>

<pre>    enum Bool
    {
        FALSE = 0,
        TRUE
    };
</pre>
<p>will create an &quot;ExtUtils::XSpp::Node::Enum&quot; object with &quot;name&quot; &quot;Bool&quot; and two ExtUtils::XSpp::Node::EnumValue values in the &quot;arguments&quot; array.</p>
<p>Enumerations do not affect the generated code.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $e = ExtUtils::XSpp::Node::Enum-&gt;new( name     =&gt; 'Bool',
                                             elements =&gt; [ ... ],
                                             );
</pre>
<p>Creates a new &quot;ExtUtils::XSpp::Node::Enum&quot;.</p>
<p>&quot;name&quot; gives the name of the enumeration, &quot;undef&quot; for anonymous enumerations. &quot;elements&quot; should only contain ExtUtils::XSpp::Node::EnumValue or ExtUtils::XSpp::Node::Raw objects.</p> <h2>ACCESSORS</h2> <h3>name</h3>
<p>Returns the name of the enumeration, or &quot;undef&quot; for anonymous enumerations.</p> <h3>elements</h3>
<p>An array reference containing mostly ExtUtils::XSpp::Node::EnumValue (it can contain other kinds of nodes).</p>
