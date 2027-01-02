---
title: "PostScript::File::Metrics(3)"
name: "postscript-file-metrics"
section: "3"
letter: "p"
url: "/docs/linux/man/3-postscript-file-metrics/"
description: "PostScript::File::Metrics – Metrics for PostScript fonts"
---

<p>PostScript::File::Metrics – Metrics for PostScript fonts</p> <h2>VERSION</h2>
<p>This document describes version 2.11 of PostScript::File::Metrics, released October 10, 2015 as part of PostScript-File version 2.23.</p> <h2>SYNOPSIS</h2>
<pre><code>  use PostScript::File;
  my $ps = PostScript::File-&gt;new(reencode =&gt; 'cp1252');
  my $metrics = $ps-&gt;get_metrics('Helvetica-iso', 9);
  my $upos = $metrics-&gt;underline_position;
  my $width = $metrics-&gt;width('Hello, World!');
  my @lines = $metrics-&gt;wrap( 72, # wrap it into 1 inch lines
    'This is a long string that will not fit on just one line of text.'
  );</code></pre><h2>DESCRIPTION</h2>
<p>PostScript::File::Metrics provides a subset of the metrics available from Font::AFM. Its reason for existence is that it allows you to pre-compile the AFM files into Perl modules. This makes loading them more efficient, but more importantly, it means you don't have to install (or configure) Font::AFM. That's important because the locations and filenames of AFM files are not very standardized, which makes configuring Font::AFM quite difficult.</p>
<p>PostScript::File::Metrics includes pre-compiled metrics for the 13 standard PostScript fonts:</p>

<pre>  Courier              Helvetica              Times-Roman
  Courier-Bold         Helvetica-Bold         Times-Bold
  Courier-BoldOblique  Helvetica-BoldOblique  Times-BoldItalic
  Courier-Oblique      Helvetica-Oblique      Times-Italic
                       Symbol
</pre>
<p>If you need metrics for a font not in that list, you'll need to have Font::AFM installed and configured. (You can modify <i>examples/generate_metrics.pl</i> to create additional pre-compiled modules, but you'll still have to get Font::AFM working on one system.)</p> <h2>ATTRIBUTES</h2>
<p>All attributes are read-only, except for &quot;auto_hyphen&quot; and &quot;size&quot;, which can be set using the corresponding &quot;set_&quot; methods.</p> <h3>size</h3>
<p>The current font size in points. This is not an attribute of the font, but of this Metrics object. The attributes that describe the font's dimensions are adjusted according to this value.</p> <h3>auto_hyphen</h3>
<p>If true, the &quot;width&quot; and &quot;wrap&quot; methods will do hyphen-minus processing as described in &quot;Hyphens and Minus Signs&quot; in PostScript::File, but only if the encoding is &quot;cp1252&quot; or &quot;iso-8859-1&quot;.</p> <h3>full_name</h3>
<p>Unique, human-readable name for an individual font, for instance &quot;Times Roman&quot;.</p> <h3>family</h3>
<p>Human-readable name for a group of fonts that are stylistic variants of a single design. All fonts that are members of such a group should have exactly the same &quot;family&quot;. Example of a family name is &quot;Times&quot;.</p> <h3>weight</h3>
<p>Human-readable name for the weight, or &quot;boldness&quot;, attribute of a font. Examples are &quot;Roman&quot;, &quot;Bold&quot;, &quot;Medium&quot;.</p> <h3>italic_angle</h3>
<p>Angle in degrees counterclockwise from the vertical of the dominant vertical strokes of the font. (This is normally &lt;= 0.)</p> <h3>fixed_pitch</h3>
<p>1 if the font is a fixed-pitch (monospaced) font. 0 otherwise.</p> <h3>font_bbox</h3>
<p>An arrayref of four numbers giving the lower-left x, lower-left y, upper-right x, and upper-right y of the font bounding box. The font bounding box is the smallest rectangle enclosing the shape that would result if all the characters of the font were placed with their origins coincident at (0,0), and then painted. You must not modify the returned arrayref.</p> <h3>cap_height</h3>
<p>Usually the y-value of the top of the capital H. Some fonts, like Symbol, may not define this attribute.</p> <h3>x_height</h3>
<p>Typically the y-value of the top of the lowercase x. Some fonts, like Symbol, may not define this attribute.</p> <h3>ascender</h3>
<p>Typically the y-value of the top of the lowercase d. Some fonts, like Symbol, may not define this attribute.</p> <h3>descender</h3>
<p>Typically the y-value of the bottom of the lowercase p. Some fonts, like Symbol, may not define this attribute.</p> <h3>underline_position</h3>
<p>Recommended distance from the baseline for positioning underline strokes. This number is the y coordinate of the center of the stroke.</p> <h3>underline_thickness</h3>
<p>Recommended stroke width for underlining.</p> <h3>version</h3>
<p>Version number of the font.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>  $metrics = PostScript::File::Metrics-&gt;new($font, [$size, [$encoding]])
</pre>
<p>You would normally use &quot;get_metrics&quot; in PostScript::File to construct a Metrics object (because it can get the $encoding from the document), but it is possible to construct one directly.</p>
<p>$size is the font size in points, and defaults to 1000.</p>
<p>$encoding is the character encoding used by &quot;width&quot; and &quot;wrap&quot;. Valid choices are &quot;std&quot;, &quot;sym&quot;, &quot;cp1252&quot;, and &quot;iso-8859-1&quot;. The default is &quot;std&quot;, meaning PostScript's StandardEncoding (unless the $font is Symbol, which uses &quot;sym&quot;, meaning PostScript's SymbolEncoding). Neither &quot;std&quot; nor &quot;sym&quot; does any character set translation.</p>
<p>The &quot;auto_hyphen&quot; attribute is always set to true when character translation is enabled.</p> <h3>set_auto_hyphen( translate )</h3>
<p>If translate is a true value, then &quot;width&quot; and &quot;wrap&quot; will do automatic hyphen-minus translation as described in &quot;Hyphens and Minus Signs&quot; in PostScript::File.</p> <h3>set_size</h3>
<pre>  $metrics-&gt;set_size($new_size)
</pre>
<p>This method sets the font size (in points). This influences the attributes that concern dimensions and the string width calculations. It returns the Metrics object, so you can chain to the next method.</p> <h3>set_wrap_chars</h3>
<pre>  $metrics-&gt;set_wrap_chars($new_chars)
</pre>
<p>This method (introduced in version 2.11) sets the characters after which a word can be wrapped. A line can wrap after any character in $new_chars, which <i>should not</i> include whitespace. Whitespace is always a valid breakpoint. If $new_chars is omitted or &quot;undef&quot;, restores the default wrap characters, which means &quot;-/&quot; and (if using cp1252) both en and em dashes. It returns the Metrics object, so you can chain to the next method.</p> <h3>width</h3>
<pre>  $width = $metrics-&gt;width($string, [$already_encoded])
</pre>
<p>This calculates the width of $string (in points) when displayed in this font at the current size. If $string has the UTF8 flag set, it is translated into the font's encoding. Otherwise, the $string is expected to be in the correct character set already. $string should not contain newlines.</p>
<p>If optional parameter $already_encoded is true, then $string is assumed to be already encoded in the document's character set. This also prevents any hyphen-minus processing.</p> <h3>wrap</h3>
<pre>  @lines = $metrics-&gt;wrap($width, $text, [\%param])
</pre>
<p>This wraps $text into lines of no more than $width points. If $text contains newlines, they will also cause line breaks. If $text has the UTF8 flag set, it is translated into the font's encoding. Otherwise, the $text is expected to be in the correct character set already.</p>
<p>If the &quot;auto_hyphen&quot; attribute is true, then any HYPHEN-MINUS (U+002D) characters in $text will be converted to either HYPHEN (U+2010) or MINUS SIGN (U+2212) in the returned strings.</p>
<p>The characters after which a line can wrap (other than space and tab, which are always valid line breaks) can be set with the &quot;set_wrap_chars&quot; method. In addition, $text may contain ZERO WIDTH SPACE (U+200B) characters to indicate potential line breaks. All ZWSP characters and CRs will be removed from the returned strings. $text may also contain NO-BREAK SPACE (U+00A0) characters, which indicate whitespace without a potential line break.</p>
<p>The optional &quot;\%param&quot; (introduced in version 2.11) allows additional control over the wrapping. It may contain the following keys:</p>
<dl> 
<dt>chars</dt> 
<dd>This overrides the line-breaking characters normally set by the &quot;set_wrap_chars&quot; method. The value has the same meaning as for &quot;set_wrap_chars&quot;.</dd> 
<dt>maxlines</dt> 
<dd>The maximum number of lines to return. The final line will contain all the remaining text, even if that exceeds $width or contains newline characters.</dd> 
<dt>quiet</dt> 
<dd>If true, do not warn about words that are too wide to fit in the specified $width.</dd> 
<dt>warnings</dt> 
<dd>If present, must be an arrayref. Warning messages about words that are too wide to fit in the specified $width will be pushed onto the array. You should also pass &quot;quiet =&gt; 1&quot; if you don't want the warnings printed to STDERR.</dd>
</dl> <h2>CONFIGURATION AND ENVIRONMENT</h2>
<p>PostScript::File::Metrics requires no configuration files or environment variables.</p> <h2>INCOMPATIBILITIES</h2>
<p>None reported.</p> <h2>BUGS AND LIMITATIONS</h2>
<p>No bugs have been reported.</p> <h2>AUTHOR</h2>
<p>Christopher J. Madsen &quot;&lt;perl AT cjmweb.net&gt;&quot;</p>
<p>Please report any bugs or feature requests to &quot;&lt;bug-PostScript-File AT rt.cpan.org&gt;&quot; or through the web interface at &lt;http://rt.cpan.org/Public/Bug/Report.html?Queue=PostScript-File&gt;.</p>
<p>You can follow or contribute to PostScript-File's development at &lt;https://github.com/madsen/postscript-file&gt;.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Christopher J. Madsen.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENSE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
