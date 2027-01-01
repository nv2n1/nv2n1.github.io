---
title: "PDF::API2::Resource::Font::CoreFont(3)"
name: "pdf-api2-resource-font-corefont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-api2-resource-font-corefont/"
description: "PDF::API2::Resource::Font::CoreFont – Module for using the 14 standard PDF fonts."
---

<p>PDF::API2::Resource::Font::CoreFont – Module for using the 14 standard PDF fonts.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $pdf = PDF::API2-&gt;new();
    my $font = $pdf-&gt;font('Times-Roman');
    my $page = $pdf-&gt;page();
    my $text = $page-&gt;text();
    $text-&gt;font($font, 20);
    $text-&gt;translate(200, 700);
    $text-&gt;text('Hello world!');
    $pdf-&gt;save('/path/to/new.pdf');</code></pre><h2>STANDARD FONTS</h2>
<p>The following fourteen fonts are available in all PDF readers that conform to the PDF specification:</p>
<ul> <li>Courier</li> <li>Courier-Bold</li> <li>Courier-BoldOblique</li> <li>Courier-Oblique</li> <li>Helvetica</li> <li>Helvetica-Bold</li> <li>Helvetica-BoldOblique</li> <li>Helvetica-Oblique</li> <li>Symbol</li> <li>Times-Bold</li> <li>Times-BoldItalic</li> <li>Times-Italic</li> <li>Times-Roman</li> <li>ZapfDingbats</li>
</ul>
<p>These fonts (except Symbol and ZapfDingbats) include glyphs for ASCII and certain Latin characters only. If other characters are needed, you will need to embed a font file.</p> <h2>METHODS</h2> <h3>is_standard</h3>
<pre>    my $boolean = PDF::API2::Resource::Font::CoreFont-&gt;is_standard($name);
</pre>
<p>Returns true if $name is an exact, case-sensitive match for one of the standard font names shown above.</p> <h3>names</h3>
<pre>    my @font_names = PDF::API2::Resource::Font::CoreFont-&gt;list();
    my $array_ref  = PDF::API2::Resource::Font::CoreFont-&gt;list();
</pre>
<p>Returns an array or a reference to an array containing the names of the built-in core (standard) fonts.</p>
