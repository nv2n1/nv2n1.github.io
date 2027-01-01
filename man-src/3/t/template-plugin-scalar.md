---
title: "Template::Plugin::Scalar(3)"
name: "template-plugin-scalar"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-scalar/"
description: "Template::Plugin::Scalar – call object methods in scalar context"
---

<p>Template::Plugin::Scalar – call object methods in scalar context</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE scalar %]
    # TT2 calls object methods in array context by default
    [% object.method %]
    # force it to use scalar context
    [% object.scalar.method %]
    # also works with subroutine references
    [% scalar.my_sub_ref %]</code></pre><h2>DESCRIPTION</h2>
<p>The Template Toolkit calls user-defined subroutines and object methods using Perl's array context by default. This plugin module provides a way for you to call subroutines and methods in scalar context.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2008-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
