---
title: "Text::Layout::FontConfig(3)"
name: "text-layout-fontconfig"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-layout-fontconfig/"
description: "Text::Layout::FontConfig – Pango style font description for Text::Layout"
---

<p>Text::Layout::FontConfig – Pango style font description for Text::Layout</p> <h2>SYNOPSIS</h2>
<p>Font descriptors are strings that identify the characteristics of the desired font. For example, "Sans Italic 20".</p><p>The PDF context deals with physical fonts, e.g. built-in fonts like "Times-Bold" and fonts loaded from font files like "/usr/share/fonts/dejavu/DejaVuSans.ttf".</p><p>To map font descriptions to physical fonts, these fonts must be registered. This defines a font family, style, and weight for the font.</p><p>Note that Text::Layout::FontConfig is a singleton. Creating objects with new() will always return the same object.</p><h3>METHODS</h3><dl> 
<dt>new( [ atts... ] )</dt> 
<dd>For convenience only. Text::Layout::FontConfig is a singleton. Creating objects with <b>new()</b> will always return the same object. <p>Attributes:</p> </dd>
</dl><dl> 
<dt>corefonts</dt> 
<dd>If true, a predefined set of font names (the PDF corefonts) is registered.</dd>
</dl><dl> 
<dt>register_fonts( $font, $family, $style [ , $weight ] [ , $props ] )</dt> 
<dd>Registers a font fmaily, style and weight for the given font. <p>$font can be the name of a built-in font, or the name of a TrueType or OpenType font file.</p> <p>$family is a font family name such as &quot;normal&quot;, &quot;sans&quot;, &quot;serif&quot;, or &quot;monospace&quot;. It is possible to specify multiple family names, e.g., &quot;times, serif&quot;.</p> <p>$style is the slant style, one of &quot;normal&quot;, &quot;oblique&quot;, or &quot;italic&quot;.</p> <p>$weight is the font weight, like &quot;normal&quot;, or &quot;bold&quot;.</p> <p>For convenience, style combinations like &quot;bolditalic&quot; are allowed.</p> <p>A final hash reference can be passed to specify additional properties for this font. Recognized properties are:</p> </dd>
</dl><ul> <li>&quot;shaping&quot; - If set to a true value, this font will require text shaping. This is required for fonts that deal with complex glyph rendering and ligature handling like Devanagari. <p>Text shaping requires module HarfBuzz::Shaper.</p> </li> <li>&quot;ascender&quot; - If set overrides the font ascender. This may be necessary to improve results for some fonts. The value is expressed in 1/1000th of an em. <p>&quot;descender&quot; - If set overrides the font descender. This may be necessary to improve results for some fonts. The value is expressed in 1/1000th of an em.</p> </li> <li>&quot;underline_thickness&quot;, &quot;underline_position&quot; - Overrides the font specified or calculated values for underline thickness and/or position. This may improve results for some fonts.</li> <li>&quot;strikeline_thickness&quot;, &quot;strikeline_position&quot; - Overrides the font specified or calculated values for strikeline thickness and/or position. This may improve results for some fonts. <p>Note that strikeline thickness will default to underline thickness, if set.</p> </li> <li>&quot;overline_thickness&quot;, &quot;overline_position&quot; - Overrides the font specified or calculated values for overline thickness and/or position. <p>This may improve results for some fonts.</p> <p>Note that overline thickness will default to underline thickness, if set.</p> </li>
</ul><dl> 
<dt>add_fontdirs( @dirs )</dt> 
<dd>Adds one or more file paths to be searched for font files.</dd> 
<dt>register_aliases( $family, $aliases, ... )</dt> 
<dd>Adds aliases for existing font families. <p>Multiple aliases can be specified, e.g.</p>  <pre>    $layout-&gt;register_aliases( &quot;times&quot;, &quot;serif, default&quot; );
    </pre> <p>or</p>  <pre>    $layout-&gt;register_aliases( &quot;times&quot;, &quot;serif&quot;, &quot;default&quot; );
    </pre> </dd> 
<dt>register_corefonts( %options )</dt> 
<dd>This is a convenience method that registers all built-in corefonts. <p>Aliases for families &quot;serif&quot;, &quot;sans&quot;, and &quot;monospace&quot; are added unless $noaliases is specified.</p> <p>You do not need to call this method if you provide your own font registrations.</p> <p>Options:</p> </dd>
</dl><dl> 
<dt>aliases</dt> 
<dd>If true, register Serif, Sans and Mono as aliases for Times, Helvetica and Courier. <p>This is enabled by default and can be cancelled with &quot;noaliases&quot;.</p> </dd> 
<dt>noaliases</dt> 
<dd>If true, do not register Serif, Sans and Mono as aliases for Times, Helvetica and Courier.</dd> 
<dt>remap</dt> 
<dd>Remap the core fonts to real TrueType or OpenType font files. <p>Supported values are &quot;GNU_Free_Fonts&quot; or &quot;free&quot; to use the GNU Free Fonts (http://ftp.gnu.org/gnu/freefont/) and &quot;tex&quot; or &quot;tex-gyre&quot; for the TeX Gyre fonts (https://www.gust.org.pl/projects/e-foundry/tex-gyre/).</p> </dd>
</dl><dl> 
<dt>remap($font)</dt> 
 
<dt>remap( $src =&gt; $dst, ... )</dt> 
<dd>Handles font remapping. The main purpose is to remap corefonts to real fonts. <p>With a single argument, returns the remapped value, or undef if none.</p> <p>With a hash argument, maps each of the targets (keys) to a font file (value). This file must be present in one of the font directories.</p> <p>Alternatively, the key may be one of &quot;Times&quot;, &quot;Helvetica&quot; and &quot;Courier&quot; and the value an already registered family.</p> </dd> 
<dt>find_font( $family, $style, $weight )</dt> 
<dd>Returns a font descriptor based on the given family, style and weight. <p>On Linux, fallback using fontconfig.</p> </dd> 
<dt>from_string( $description )</dt> 
<dd>Returns a font descriptor using a Pango-style font description, e.g. &quot;Sans Italic 14&quot;. <p>On Linux, fallback using fontconfig.</p> </dd> 
<dt>parse( $description )</dt> 
<dd>Parses a Pango-style font description and returns a hash ref with keys &quot;family&quot;, &quot;style&quot;, &quot;weight&quot;, and &quot;size&quot;. <p>Unspecified items are returned as empty strings or, in the case of &quot;size&quot;, zero.</p> </dd> 
<dt>from_filename( $filename )</dt> 
<dd>Returns a font descriptor from a filename. Tries to infer Pango data from the name.</dd>
</dl><h2>SEE ALSO</h2>
<p>Text::Layout, Text::Layout::FontDescriptor.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at CPAN dot org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>This module is part of &lt;Text::Layout&gt;.</p>
<p>Development takes place on GitHub: &lt;https://github.com/sciurius/perl-Text-Layout&gt;.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Text::Layout::FontConfig
</pre>
<p>Please report any bugs or feature requests using the issue tracker for Text::Layout on GitHub.</p> <h2>LICENSE</h2>
<p>See Text::Layout, Text::Layout::FontDescriptor, HarfBuzz::Shaper.</p>
