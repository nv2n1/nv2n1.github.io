---
title: "PDF::Font(3)"
name: "pdf-font"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-font/"
description: "PDF::Font – Base font class for PDF::Create."
---

<p>PDF::Font – Base font class for PDF::Create.</p> <h2>VERSION</h2>
<p>Version 1.46</p> <h2>DESCRIPTION</h2>
<p>Base font class to support font families approved by PDF::Create. This is used in the method init_widths() inside the package PDF::Create::Page.</p> <h2>SYNOPSIS</h2>
<pre><code>    use strict; use warnings;
    use PDF::Font;
    my $font = PDF::Font-&gt;new('Helvetica');
    my $char_widths = $font-&gt;char_width;
    print "Character width: ", $font-&gt;get_char_width(ord('A')), "\n";
    print "Character  name: ", $font-&gt;get_char_name(ord('A')) , "\n";</code></pre><h2>CONSTRUCTOR</h2>
<p>Expects &quot;font_name&quot; as the only parameter. It can be one of the following names:</p>
<ul> <li>Courier</li> <li>Courier-Bold</li> <li>Courier-BoldOblique</li> <li>Courier-Oblique</li> <li>Helvetica</li> <li>Helvetica-Bold</li> <li>Helvetica-BoldOblique</li> <li>Helvetica-Oblique</li> <li>Times-Bold</li> <li>Times-BoldItalic</li> <li>Times-Italic</li> <li>Times-Roman</li> <li>Symbol</li>
</ul> <h2>METHODS</h2> <h3><b>char_width()</b></h3>
<p>Returns arrayref of all characters width (0..255).</p> <h3>get_char_width($codepoint)</h3>
<p>Returns the character width for the given $codepoint.</p> <h3>get_char_name($codepoint)</h3>
<p>Returns the character name for the given $codepoint.</p> <h2>AUTHORS</h2>
<p>Mohammad S Anwar (MANWAR) &quot;&lt;mohammad.anwar at yahoo.com&gt;&quot;</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/manwar/pdf-create&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 1999-2001,Fabien Tassin.All rights reserved.It may be used and modified freely, but I do request that this copyright notice remain attached to the file. You may modify this module as you wish,but if you redistribute a modified version , please attach a note listing the modifications you have made.</p>
<p>Copyright 2007 Markus Baertschi</p>
<p>Copyright 2010 Gary Lieberman</p> <h2>LICENSE</h2>
<p>This is free software; you can redistribute it and / or modify it under the same terms as Perl 5.6.0.</p>
