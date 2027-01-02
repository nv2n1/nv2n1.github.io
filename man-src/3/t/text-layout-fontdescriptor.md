---
title: "Text::Layout::FontDescriptor(3)"
name: "text-layout-fontdescriptor"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-layout-fontdescriptor/"
description: "Text::Layout::FontDescriptor – font description for Text::Layout"
---

<p>Text::Layout::FontDescriptor – font description for Text::Layout</p> <h2>SYNOPSIS</h2>
<pre><code>Font descriptors are used internally by Text::Layout and Text::Layout::FontConfig.</code></pre><h2>METHODS</h2>
<dl> 
<dt>new( [ %atts ] )</dt> 
<dd>Creates a new FontDescriptor object. <p>Attributes:</p> </dd>
</dl> <dl> 
<dt>family</dt> 
 
<dt>style</dt> 
 
<dt>weight</dt> 
<dd>The Family, style, and weight of this font. There are mandatory. For defaults, use an empty string.</dd> 
<dt>size</dt> 
<dd>Optional, font size.</dd> 
<dt>font</dt> 
<dd>The actual font data.</dd> 
<dt>loader</dt> 
<dd>A code reference to call to actually create/load the font if necessary. <p>Loading will store the font data in the &quot;font&quot; property.</p> </dd>
</dl> 
<dl> 
<dt>get_font</dt> 
<dd>Returns the actual font data for the font this descriptor describes. <p>If necessary, the backend will be called to create/load the font.</p> </dd> 
<dt>get_family</dt> 
 
<dt>get_style</dt> 
 
<dt>get_weight</dt> 
<dd>Accessors to the font family, style, and weight. <p>Readonly.</p> </dd> 
<dt>set_size</dt> 
 
<dt>get_size</dt> 
<dd>Sets/gets the size property of the font.</dd> 
<dt>set_direction</dt> 
 
<dt>get_direction</dt> 
<dd>Sets/gets the direction property of the font.</dd> 
<dt>to_string</dt> 
<dd>Returns a Pango-style font string, &quot;Sans Italic 14&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Text::Layout::FontConfig, Text::Layout.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at CPAN dot org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>This module is part of Text::Layout.</p>
<p>Development takes place on GitHub: &lt;https://github.com/sciurius/perl-Text-Layout&gt;.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Text::Layout::FontDescriptor
</pre>
<p>Please report any bugs or feature requests using the issue tracker for Text::Layout on GitHub.</p> <h2>LICENSE</h2>
<p>See Text::Layout.</p>
