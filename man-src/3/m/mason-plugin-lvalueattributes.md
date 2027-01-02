---
title: "Mason::Plugin::LvalueAttributes(3)"
name: "mason-plugin-lvalueattributes"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mason-plugin-lvalueattributes/"
description: "Mason::Plugin::LvalueAttributes – Create lvalue accessors for all rw component attributes"
---

<p>Mason::Plugin::LvalueAttributes – Create lvalue accessors for all rw component attributes</p> <h2>SYNOPSIS</h2>
<pre><code>    &lt;%class&gt;
    has 'a' =&gt; (is =&gt; "rw")
    has 'b' =&gt; (is =&gt; "ro")
    &lt;/%class&gt;
    &lt;%init&gt;
    # set a to 5
    $.a = 5;
    # set a to 6
    $.a(6);
    # error
    $.b = 7;
    &lt;/%init&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This plugins creates an Lvalue accessor for every read/write attribute in the component. Which means that instead of writing:</p>

<pre>    $.name( &quot;Foo&quot; );
</pre>
<p>you can use the more natural syntax</p>

<pre>    $.name = &quot;Foo&quot;;
</pre> <h2>WARNING</h2>
<p>Standard Moose setter features such as type checking, triggers, and coercion will not work on Lvalue attributes. You should only use this plugin when the convenience of the Lvalue attributes outweighs the need for setter features.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Inspired by Christopher Brown's MooseX::Meta::Attribute::Lvalue.</p> <h2>SEE ALSO</h2>
<p>Mason</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
