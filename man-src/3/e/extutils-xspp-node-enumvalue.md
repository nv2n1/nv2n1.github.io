---
title: "ExtUtils::XSpp::Node::EnumValue(3)"
name: "extutils-xspp-node-enumvalue"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-xspp-node-enumvalue/"
description: "ExtUtils::XSpp::Node::EnumValue – Node representing an enum element"
---

<p>ExtUtils::XSpp::Node::EnumValue – Node representing an enum element</p> <h2>DESCRIPTION</h2>
<p>An ExtUtils::XSpp::Node subclass representing an &quot;enum&quot; declaration. As an example</p>

<pre>    enum Bool
    {
        FALSE = 0,
        TRUE
    };
</pre>
<p>Will create two &quot;ExtUtils::XSpp::Node::EnumValue&quot; objects, the first with &quot;name&quot; &quot;FALSE&quot; and &quot;value&quot; 0, the second with &quot;name&quot; &quot;TRUE&quot; and no value.</p>
<p>Enumerations do not affect the generated code.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    my $e = ExtUtils::XSpp::Node::EnumValue-&gt;new( name  =&gt; 'FALSE',
                                                  value =&gt; '0x1 | 0x4',
                                                  );
</pre>
<p>Creates a new &quot;ExtUtils::XSpp::Node::EnumValue&quot;.</p>
<p>&quot;value&quot; is optional.</p> <h2>ACCESSORS</h2> <h3>name</h3>
<p>Returns the name of the enumeration element.</p> <h3>value</h3>
<p>Returns the initializer of the enumeration element, or &quot;undef&quot;.</p>
