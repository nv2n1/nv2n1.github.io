---
title: "Template::Plugin::Format(3)"
name: "template-plugin-format"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-format/"
description: "Template::Plugin::Format – Plugin to create formatting functions"
---

<p>Template::Plugin::Format – Plugin to create formatting functions</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE format %]
    [% commented = format('# %s') %]
    [% commented('The cat sat on the mat') %]
    [% USE bold = format('&lt;b&gt;%s&lt;/b&gt;') %]
    [% bold('Hello') %]</code></pre><h2>DESCRIPTION</h2>
<p>The format plugin constructs sub-routines which format text according to a printf()-like format string.</p> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;abw@wardley.org&gt; &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 1996-2022 Andy Wardley. All Rights Reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin</p>
