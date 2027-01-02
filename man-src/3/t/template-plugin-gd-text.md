---
title: "Template::Plugin::GD::Text(3)"
name: "template-plugin-gd-text"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-text/"
description: "Template::Plugin::GD::Text – Text utilities for use with GD"
---

<p>Template::Plugin::GD::Text – Text utilities for use with GD</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE gd_text = GD.Text %]</code></pre><h2>EXAMPLES</h2>
<pre>    [%
        USE gd_c = GD.Constants;
        USE t = GD.Text;
        x = t.set_text('Some text');
        r = t.get('width', 'height', 'char_up', 'char_down');
        r.join(&quot;:&quot;); &quot;\n&quot;;     # returns 54:13:13:0.
    -%]
    [%
        USE gd_c = GD.Constants;
        USE t = GD.Text(text =&gt; 'FooBar Banana', font =&gt; gd_c.gdGiantFont);
        t.get('width'); &quot;\n&quot;;  # returns 117.
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Text plugin provides an interface to the GD::Text module. It allows attributes of strings such as width and height in pixels to be computed.</p>
<p>See GD::Text for more details. See Template::Plugin::GD::Text::Align and Template::Plugin::GD::Text::Wrap for plugins that allow you to render aligned or wrapped text in GD images.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it and Martien Verbruggen wrote the GD::Text module.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>GD::Text is copyright 1999 Martien Verbruggen.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Text::Wrap, Template::Plugin::GD::Text::Align, GD</p>
