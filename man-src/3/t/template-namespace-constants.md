---
title: "Template::Namespace::Constants(3)"
name: "template-namespace-constants"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-namespace-constants/"
description: "Template::Namespace::Constants – Compile time constant folding"
---

<p>Template::Namespace::Constants – Compile time constant folding</p> <h2>SYNOPSIS</h2>
<pre><code>    # easy way to define constants
    use Template;
    my $tt = Template-&gt;new({
        CONSTANTS =&gt; {
            pi =&gt; 3.14,
            e  =&gt; 2.718,
        },
    });
    # nitty-gritty, hands-dirty way
    use Template::Namespace::Constants;
    my $tt = Template-&gt;new({
        NAMESPACE =&gt; {
            constants =&gt; Template::Namespace::Constants-&gt;new({
                pi =&gt; 3.14,
                e  =&gt; 2.718,
            },
        },
    });</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;Template::Namespace::Constants&quot; module implements a namespace handler which is plugged into the &quot;Template::Directive&quot; compiler module. This then performs compile time constant folding of variables in a particular namespace.</p> <h2>METHODS</h2> <h3>new(\%constants)</h3>
<p>The <b>new()</b> constructor method creates and returns a reference to a new Template::Namespace::Constants object. This creates an internal stash to store the constant variable definitions passed as arguments.</p>

<pre>    my $handler = Template::Namespace::Constants-&gt;new({
        pi =&gt; 3.14,
        e  =&gt; 2.718,
    });
</pre> <h3>ident(\@ident)</h3>
<p>Method called to resolve a variable identifier into a compiled form. In this case, the method fetches the corresponding constant value from its internal stash and returns it.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Directive</p>
