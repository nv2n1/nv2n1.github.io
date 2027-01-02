---
title: "Template::Plugin::GD::Text::Align(3)"
name: "template-plugin-gd-text-align"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-text-align/"
description: "Template::Plugin::GD::Text::Align – Draw aligned strings in GD images"
---

<p>Template::Plugin::GD::Text::Align – Draw aligned strings in GD images</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE align = GD.Text.Align(gd_image); %]</code></pre><h2>EXAMPLES</h2>
<pre>    [% FILTER null;
        USE im  = GD.Image(100,100);
        USE gdc = GD.Constants;
        # allocate some colors
        black = im.colorAllocate(0,   0, 0);
        red   = im.colorAllocate(255,0,  0);
        blue  = im.colorAllocate(0,  0,  255);
        # Draw a blue oval
        im.arc(50,50,95,75,0,360,blue);
        USE a = GD.Text.Align(im);
        a.set_font(gdc.gdLargeFont);
        a.set_text(&quot;Hello&quot;);
        a.set(colour =&gt; red, halign =&gt; &quot;center&quot;);
        a.draw(50,70,0);
        # Output image in PNG format
        im.png | stdout(1);
       END;
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Text.Align plugin provides an interface to the GD::Text::Align module. It allows text to be drawn in GD images with various alignments and orientations.</p>
<p>See GD::Text::Align for more details. See Template::Plugin::GD::Text::Wrap for a plugin that allow you to render wrapped text in GD images.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it and Martien Verbruggen wrote the GD::Text module.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p>
<p>These modules are looking for a new maintainer. Please contact Andy Wardley if you are willing to help out.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>GD::Text is copyright 1999 Martien Verbruggen.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Text, Template::Plugin::GD::Text::Wrap, GD</p>
