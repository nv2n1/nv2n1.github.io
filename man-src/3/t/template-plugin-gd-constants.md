---
title: "Template::Plugin::GD::Constants(3)"
name: "template-plugin-gd-constants"
section: "3"
letter: "t"
url: "/docs/linux/man/3-template-plugin-gd-constants/"
description: "Template::Plugin::GD::Constants – Interface to GD module constants"
---

<p>Template::Plugin::GD::Constants – Interface to GD module constants</p> <h2>SYNOPSIS</h2>
<pre><code>    [% USE gdc = GD.Constants %]
    # --&gt; the constants gdc.gdBrushed, gdc.gdSmallFont, gdc.GD_CMP_IMAGE
    #     are now available</code></pre><h2>EXAMPLES</h2>
<pre>    [% FILTER null;
        USE gdc = GD.Constants;
        USE im  = GD.Image(200,100);
        black = im.colorAllocate(0  ,0,  0);
        red   = im.colorAllocate(255,0,  0);
        r = im.string(gdc.gdLargeFont, 10, 10, &quot;Large Red Text&quot;, red);
        im.png | stdout(1);
       END;
    -%]
</pre> <h2>DESCRIPTION</h2>
<p>The GD.Constants plugin provides access to the various GD module's constants (such as gdBrushed, gdSmallFont, gdTransparent, GD_CMP_IMAGE etc). When GD.pm is used in perl it exports various contstants into the caller's namespace. This plugin makes those exported constants available as template variables.</p>
<p>See Template::Plugin::GD::Image and GD for further examples and details.</p> <h2>AUTHOR</h2>
<p>Thomas Boutell wrote the GD graphics library.</p>
<p>Lincoln D. Stein wrote the Perl GD modules that interface to it.</p>
<p>Craig Barratt &lt;craig@arraycomm.com&gt; wrote the original GD plugins for the Template Toolkit (2001).</p>
<p>Andy Wardley &lt;abw@cpan.org&gt; extracted them from the TT core into a separate distribution for TT version 2.15.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Craig Barratt &lt;craig@arraycomm.com&gt;, 2006 Andy Wardley &lt;abw@cpan.org&gt;.</p>
<p>The GD.pm interface is copyright 1995-2000, Lincoln D. Stein.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Template::Plugin::GD, Template::Plugin::GD::Image, GD</p>
