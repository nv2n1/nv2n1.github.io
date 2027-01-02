---
title: "PDF::Builder::Resource::Font::CoreFont(3)"
name: "pdf-builder-resource-font-corefont"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pdf-builder-resource-font-corefont/"
description: "PDF::Builder::Resource::Font::CoreFont – Module for using the 14 standard PDF built-in Fonts (plus 15 Windows Fonts)"
---

<p>PDF::Builder::Resource::Font::CoreFont – Module for using the 14 standard PDF built-in Fonts (plus 15 Windows Fonts)</p>
<p>Inherits from PDF::Builder::Resource::Font</p> <h2>SYNOPSIS</h2>
<pre><code>    #
    use PDF::Builder;
    #
    my $pdf = PDF::Builder-&gt;new();
    my $cft = $pdf-&gt;font('Times-Roman');
   #my $cft = $pdf-&gt;corefont('Times-Roman');
    #
    my $page = $pdf-&gt;page();
    my $text = $page-&gt;text();
    $text-&gt;font($cft, 20);
    $text-&gt;translate(200, 700);
    $text-&gt;text("Hello, World!");</code></pre><h2>METHODS</h2> <h3>new</h3>
<pre>    $font = PDF::Builder::Resource::Font::CoreFont-&gt;new($pdf, $fontname, %options)
</pre>

<p>Returns a corefont object.</p> <h3>Supported typefaces</h3>
<p><i>Standard PDF types</i></p>
<p>See examples/020_corefonts for a list of each font's glyphs.</p>
<ul> <li>Helvetica, Helvetica-Oblique, Helvetica-Bold, Helvetia-BoldOblique <p>Sans-serif, may have Arial substituted on some systems (e.g., Windows).</p> </li> <li>Courier, Courier-Oblique, Courier-Bold, Courier-BoldOblique <p>Fixed pitch, may have Courier New substituted on some systems (e.g., Windows).</p> </li> <li>Times-Roman, Times-Italic, Times-Bold, Times-BoldItalic <p>Serif, may have Times New Roman substituted on some systems (e.g., Windows).</p> </li> <li>Symbol, ZapfDingbats <p>Various symbols, including the Greek alphabet (in Symbol).</p> </li>
</ul>
<p><i>Primarily Windows typefaces</i></p>
<p>See examples/022_truefonts /Windows/Fonts/&lt;name&gt;.ttf for a list of each font's glyphs. examples/020_corefonts can also be used.</p>
<ul> <li>Georgia, Georgia-Italic, Georgia-Bold, Georgia-BoldItalic <p>Serif proportional.</p> </li> <li>Trebuchet, Trebuchet-Italic, Trebuchet-Bold, Trebuchet-BoldItalic <p>Sans-serif proportional with simple strokes.</p> </li> <li>Verdana, Verdana-Italic, Verdana-Bold, Verdana-BoldItalic <p>Sans-serif proportional with simple strokes.</p> </li> <li>BankGothic, BankGothic-Italic, BankGothic-Bold, BankGothic-BoldItalic <p>Sans-serif proportional with simple strokes. Free versions of Bank Gothic are often only medium weight Roman (BankGothic), and this is all that usually comes with Windows.</p> </li> <li>Webdings, Wingdings <p>Various symbols, in the vein of Zapf Dingbats.</p> </li>
</ul>
<p>Keep in mind that only font metrics (widths) are provided with PDF::Builder; the fonts themselves are provided by the reader's machine (often packaged with the operating system, or obtained separately by the user). To use a specific font may require you to obtain one or more files from some source.</p>
<p>If a font (typeface and variant) is not available on a given reader's machine, a substitution <i>may</i> be automatically made. For example, Helvetica is usually not shipped with Windows machines, and Arial might be substituted. For most characters, the glyph widths will be the same, but this can not be guaranteed!</p>
<p>PDF::Builder currently uses the [typeface].pm files to map glyph names to code points (single byte encodings only) and to look up the glyph widths for character positioning. There is no guarantee that a given font file includes all the desired glyphs, nor that the widths will be absolutely the same, even in different releases of the same font.</p> <h3>Options</h3>
<dl> 
<dt>encode</dt> 
<dd>Changes the encoding of the font from its default. Notice that the encoding (<i>not</i> the entire font's glyph list) is shown in a PDF object (record), listing 256 glyphs associated with this encoding (<i>and</i> that are available in this font). <p>See <i>Perl's Encode</i> for the supported values. <b>Warning:</b> only single byte encodings are permitted. Multibyte encodings such as 'utf8' are forbidden.</p> </dd> 
<dt>dokern</dt> 
<dd>Enables kerning if data is available. <p>&quot;kerning&quot; is an older name for this option, and is still available as an <b>alternative</b> to &quot;dokern&quot;.</p> </dd> 
<dt>pdfname</dt> 
<dd>Changes the reference-name of the font from its default. The reference-name is normally generated automatically and can be retrieved via $pdfname=$font-&gt;<b>name()</b>.</dd> 
<dt>metrics</dt> 
<dd>If given, it is expected to be an anonymous hash of font file data. This is to be used instead of looking up the <i>$fontname</i><i></i>.pm file for width and other data. You may need to use this option if your installed font happens to be out of sync with the PDF::Builder built-in core font metrics file (e.g., <i>helveticabold.pm</i>).</dd>
</dl> <h3>is_standard</h3>
<pre>    $bool = $class-&gt;is_standard($name)
    $bool = $class-&gt;is_standard($name, $win_flag)
</pre>

<p>Returns true if $name is an exact, case-sensitive match for one of the standard font names shown above. If $win_flag is given, and is true (1), check against not only the basic 14 fonts, but also against the additional 15 Windows core font extensions.</p> <h3>names</h3>
<pre>    my @font_names = PDF::Builder::Resource::Font::CoreFont-&gt;names($flag);
    my $array_ref  = PDF::Builder::Resource::Font::CoreFont-&gt;names($flag);
</pre>
<p>Returns an array or a reference to an array containing the names of the built-in core (standard) fonts.</p>
<p>If called with an optional $flag of &quot;true&quot; value (1), the additional 15 Windows core fonts are included.</p> <h3>loadallfonts</h3>
<pre>    PDF::Builder::Resource::Font::CoreFont-&gt;loadallfonts($flag)
</pre>

<p>&quot;Requires in&quot; all fonts available as corefonts, including Windows extensions if the optional $flag is given and is &quot;true&quot; (1).</p><p><b>Warning:</b> &quot;dies&quot; if any requested font is not found!</p> <h2>AUTHOR</h2>
<p>Alfred Reibenschuh</p>
