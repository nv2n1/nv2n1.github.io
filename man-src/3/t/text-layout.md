---
title: "Text::Layout(3)"
name: "text-layout"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-layout/"
description: "Text::Layout – Pango style markup formatting"
---

<p>Text::Layout – Pango style markup formatting</p>
<p>This module will cooperate with PDF::API2, PDF::Builder, Cairo, and Pango.</p> <h2>SYNOPSIS</h2>
<p>Text::Layout provides methods for Pango style text formatting. Where possible the methods have identical names and (near) identical behaviour as their Pango counterparts.</p><p>See &lt;https://developer.gnome.org/pango/stable/pango-Layout-Objects.html&gt;.</p><p>The package uses Text::Layout::FontConfig (included) to organize fonts by description.</p><p>If module HarfBuzz::Shaper is installed, Text::Layout can use it for text shaping.</p><p>Example, using PDF::API2 integration:</p><pre><code>    use PDF::API2;              # or PDF::Builder
    use Text::Layout;
    # Create a PDF document.
    my $pdf = PDF::API2-&gt;new;   # or PDF::Builder-&gt;new
    $pdf-&gt;default_page_size("a4")       # ISO A4
    # Set up page and get the text context.
    my $page = $pdf-&gt;page;
    my $ctx  = $page-&gt;text;
    # Create a markup instance.
    my $layout = Text::Layout-&gt;new($pdf);
    # This example uses PDF corefonts only.
    Text::Layout::FontConfig-&gt;register_corefonts;
    $layout-&gt;set_font_description(Text::Layout::FontConfig-&gt;from_string("times 40"));
    $layout-&gt;set_markup( q{The &lt;i&gt;&lt;span foreground="red"&gt;quick&lt;/span&gt; &lt;span size="20"&gt;&lt;b&gt;brown&lt;/b&gt;&lt;/span&gt;&lt;/i&gt; fox} );
    # Center text.
    $layout-&gt;set_width(595);    # width of A4 page
    $layout-&gt;set_alignment("center");
    # Render it.
    $layout-&gt;show( 0, 600, $ctx );
    $pdf-&gt;save("out.pdf");</code></pre><p>All PDF::API2 graphic and text methods can still be used, they won't interfere with the layout methods.</p><h2>NOTES FOR PDF::API2/Builder USERS</h2> <h3>Baselines</h3>
<p>PDF::API2 and PDF::Builder render texts using the font baseline as origin.</p>
<p>This module typesets text in an area of possibly limited width and height. The origin is the top left of this area. Currently this area contains only a single line of text. This will change in the future when line breaking and paragraph formatting is implemented.</p>
<p>PDF::API2 and PDF::Builder coordinates have origin bottom left. This module produces information with respect to top left coordinates.</p> <h2>IMPORTANT NOTES FOR PANGO USERS</h2> <h3>Coordinate system</h3>
<p>Pango, layered upon Cairo, uses a coordinate system that starts off top left. So for western text the direction is increasing <i>x</i> and increasing <i>y</i>.</p>
<p>PDF::API2 uses the coordinate system as defined in the PDF specification. It starts off bottom left. For western text the direction is increasing <i>x</i> and <b>de</b>creasing <i>y</i>.</p> <h2>Pango Conformance Mode</h2>
<p>Text::Layout can operate in one of two modes: <i>convenience mode</i> (enabled by default), and <i>Pango conformance mode</i>. The desired mode can be selected by calling the method <b>set_pango_scaling()</b>.</p> <h3>Pango coordinates</h3>
<p>Pango uses two device coordinates units: Pango units and device units. Pango units are 1024 (&quot;PANGO_SCALE&quot;) times the device units.</p>
<p>Several methods have two variants, e.g. <b>get_size()</b> and <b>get_pixel_size()</b>. The pixel-variant uses device units while the other variant uses Pango units.</p>
<p>In <i>convenience mode</i>, this module assumes no scaling. All units are PDF device units (1/72 inch).</p> <h3>Pango device units</h3>
<p>Device units are used for font rendering. Pango device units are 96dpi while PDF uses 72dpi.</p>
<p>In <i>convenience mode</i> this is ignored. E.g. a &quot;Times 20&quot; font will be of equal size in the two systems,</p>
<p>In <i>Pango conformance mode</i> you would need to specify a font size of 15360 to get a 20pt font.</p> <h2>SUPPORTED MARKUP</h2>
<p>Text::Layout recognizes most of the Pango markup as provided by the Pango library version 1.50 or newer. However, not everything is supported.</p> <h3>Span attributes</h3>
<dl> 
<dt>font=&quot;<i>DESC</i>&quot; font_desc=&quot;<i>DESC</i>&quot;</dt> 
<dd>Specifies a font to be used, e.g. &quot;Serif 20&quot;.</dd> 
<dt>font_face=&quot;<i>FAM</i>&quot; face=&quot;<i>FAM</i>&quot;</dt> 
<dd>Specifies a font family to be used.</dd> 
<dt>font_family=&quot;<i>FAM</i>&quot;</dt> 
<dd>Same as font_face=&quot;<i>FAM</i>&quot;.</dd> 
<dt>size=<i>FNUM</i> size=<i>FNUM</i>pt size=<i>FNUM</i>%</dt> 
<dd>Font size in 1024ths of a point (conformance mode), or in points (e.g. '12.5pt'), or a percentage (e.g. '200%'), or one of the relative sizes 'smaller' or 'larger'. <p>Note that in Pango conformance mode, the actual font size is 96/72 larger. So &quot;45pt&quot; gives a 60pt font.</p> </dd> 
<dt>style=&quot;<i>STYLE</i>&quot; font_style=&quot;<i>STYLE</i>&quot;</dt> 
<dd>Specifes the font style, e.g. &quot;italic&quot;.</dd> 
<dt>weight=&quot;<i>WEIGHT</i>&quot; font_weight=&quot;<i>WEIGHT</i>&quot;</dt> 
<dd>Specifies the font weight, e.g. &quot;bold&quot;.</dd> 
<dt>foreground=&quot;<i>COLOR</i>&quot; fgcolor=&quot;<i>COLOR</i>&quot; color=&quot;<i>COLOR</i>&quot;</dt> 
<dd>Specifies the foreground colour, e.g. &quot;black&quot;.</dd> 
<dt>background=&quot;<i>COLOR</i>&quot; bgcolor=&quot;<i>COLOR</i>&quot;</dt> 
<dd>Specifies the background colour, e.g. &quot;white&quot;.</dd> 
<dt>underline=&quot;<i>TYPE</i>&quot;</dt> 
<dd>Enables underlining. <i>TYPE</i> must be &quot;none&quot;, &quot;single&quot;, or &quot;double&quot;.</dd> 
<dt>underline_color=&quot;<i>COLOR</i>&quot;</dt> 
<dd>The colour to be used for underlining, if enabled.</dd> 
<dt>overline=&quot;<i>TYPE</i>&quot;</dt> 
<dd>Enables overlining. <i>TYPE</i> must be &quot;none&quot;, &quot;single&quot;, or &quot;double&quot;.</dd> 
<dt>overline_color=&quot;<i>COLOR</i>&quot;</dt> 
<dd>The colour to be used for ovderlining, if enabled.</dd> 
<dt>strikethrough=&quot;<i>ARG</i>&quot;</dt> 
<dd>Enables or disables overlining. <i>ARG</i> must be &quot;true&quot; or 1 to enable, and &quot;false&quot; or 0 to disable.</dd> 
<dt>strikethrough_color=&quot;<i>COLOR</i>&quot;</dt> 
<dd>The colour to be used for striking, if enabled.</dd> 
<dt>rise=&quot;NUM&quot;</dt> 
<dd>In convenience mode, lowers the text by <i>NUM</i>/1024 of the font size. May be negative to rise the text. <p>In Pango conformance mode, rises the text by <i>NUM</i> units from the baseline. May be negative to lower the text.</p> <p>Note: In Pango conformance mode, &quot;rise&quot; does <b>not</b> accumulate. <br/> Use &quot;baseline_shift&quot; instead.</p> </dd> 
<dt>rise=&quot;NUM&quot;pt rise=&quot;NUM&quot;% rise=&quot;NUM&quot;em rise=&quot;NUM&quot;ex</dt> 
<dd>Rises the text from the baseline. May be negative to lower the text. <p>Units are points if postfixed by <b>pt</b>, and a percentage of the current font size if postfixed by <b>%</b>.</p> <p><b>em</b> units are equal to the current font size, <b>ex</b> half the font size.</p> <p>Note: This is not (yet?) part of the Pango markup standard.</p> </dd> 
<dt>baseline_shift=&quot;NUM&quot; beseline_shift=&quot;NUM&quot;pt baseline_shift=&quot;NUM&quot;%</dt> 
<dd>Like &quot;rise&quot;, but accumulates.</dd>
</dl>
<p>Also supported but not part of the official Pango Markup specification.</p>
<dl> 
<dt>href=&quot;&quot;TARGET&quot;&quot;</dt> 
<dd>Creates a clickable target that activates the <i>TARGET</i>. <p>The <i>TARGET</i> can be:</p> </dd>
</dl> <ul> <li>The name of an external PDF document, e.g. &quot;that.pdf&quot;.</li> <li>A named destination in the document, e.g. &quot;#there&quot;. See &quot;Strut attributes&quot;.</li> <li>a named destination in an external document, e.g. &quot;that.pdf#there&quot;.</li>
</ul>  <h3>Img (image) attributes</h3>
<p><i>This is an extension to Pango markup.</i></p>
<p>Note that image markup elements may only occur as closed elements, i.e., &quot;&lt;img/&gt;&quot;.</p>
<dl> 
<dt>id=&quot;<i>ID</i>&quot;</dt> 
<dd>Implementation dependent.</dd> 
<dt>src=&quot;<i>URI</i>&quot;</dt> 
<dd>Source filename or url for the image.</dd> 
<dt>width=&quot;<i>WIDTH</i>&quot; (short: w=&quot;<i>WIDTH</i>&quot;)</dt> 
<dd>The width the image should be considered to occupy, regardless its actual dimensions.</dd> 
<dt>height=&quot;<i>HEIGHT</i>&quot; (short: h=&quot;<i>HEIGHT</i>&quot;)</dt> 
<dd>The height the image should be considered to occupy, regardless its actual dimensions.</dd> 
<dt>x=&quot;<i>XDISP</i>&quot;</dt> 
<dd>Horizontal displacement of the image relative to the &quot;&lt;img/&gt;&quot; element.</dd> 
<dt>y=&quot;<i>YDISP</i>&quot;</dt> 
<dd>Vertical displacement of the image relative to the &quot;&lt;img/&gt;&quot; element.</dd> 
<dt>border=&quot;<i>THICK</i>&quot;</dt> 
<dd>Provide a border around the element. <i>THICK</i> denotes its thickness.</dd>
</dl> <h3>Strut attributes</h3>
<p><i>This is an extension to Pango markup.</i></p>
<p>A &quot;strut&quot; is a markup element that has bounding box dimensions but no ink dimensions.</p>
<p>Note that strut markup elements may only occur as closed elements, i.e., &quot;&lt;strut/&gt;&quot;.</p>
<dl> 
<dt>label=&quot;<i>LABEL</i>&quot;</dt> 
<dd>An optional identifying label. <p>When a label is used, this will create a <i>named destination</i>, a symbolic name for a location in the document. See the &quot;span&quot; &quot;href&quot; attribute,</p> </dd> 
<dt>width=&quot;<i>WIDTH</i>&quot; (short w=&quot;<i>WIDTH</i>&quot;)</dt> 
<dd>The width of the strut. Default value is zero. <p>Width may be expressed in points, &quot;em&quot; (font size) or &quot;ex&quot; (half of font size).</p> </dd> 
<dt>ascender=&quot;<i>ASC</i>&quot; (short: a=&quot;<i>ASC</i>&quot;)</dt> 
<dd>The ascender of the strut. Optional. <p>May be expressed in points, &quot;em&quot; (font size) or &quot;ex&quot; (half of font size).</p> </dd> 
<dt>descender=&quot;<i>DESC</i>&quot; (short: d=&quot;<i>DESC</i>&quot;)</dt> 
<dd>The descender of the strut. Optional. <p>May be expressed in points, &quot;em&quot; (font size) or &quot;ex&quot; (half of font size).</p> </dd>
</dl> <h3>Shortcuts</h3>
<p>Equivalent &quot;span&quot; attributes for shortcuts.</p>
<dl> 
<dt>b</dt> 
<dd>weight=bold</dd> 
<dt>big</dt> 
<dd>larger</dd> 
<dt>emp</dt> 
<dd>style=italic</dd> 
<dt>i</dt> 
<dd>style=italic</dd> 
<dt>s</dt> 
<dd>strikethrough=true</dd> 
<dt>small</dt> 
<dd>size=smaller</dd> 
<dt>strong</dt> 
<dd>weight=bold</dd> 
<dt>sub</dt> 
<dd>size=smaller rise=-30%</dd> 
<dt>sup</dt> 
<dd>size=smaller rise=30%</dd> 
<dt>tt</dt> 
<dd>face=monospace</dd> 
<dt>u</dt> 
<dd>underline=single</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>new( $pdf )</dt> 
<dd>Creates a new layout instance for PDF::API2. This is for convenience. It is equivalent to  <pre>    use Text::Layout::PDFAPI2;
    $layout = Text::Layout::PDFAPI2-&gt;new($pdf);
    </pre> <p>For other implementations only the above method can be used.</p> <p>The argument is the <i>context</i> for text formatting. In the case of PDF::API2 this will be a PDF::API2 object.</p> </dd> 
<dt>copy</dt> 
<dd>Copies (clones) a layout instance. <p>The content is copied deeply, the context and fonts are copied by reference.</p> </dd> 
<dt>get_context</dt> 
<dd>Gets the context of this layout.</dd> 
<dt>context_changed</dt> 
<dd>Not supported.</dd> 
<dt>get_serial</dt> 
<dd>Not supported.</dd> 
<dt>set_text( $text )</dt> 
<dd>Puts a string in this layout instance. No markup is processed. <p>Note that if you have used <b>set_markup()</b> on this layout before, you may want to call <b>set_attributes()</b> to clear the attributes set on the layout from the markup as this function does not clear all attributes.</p> </dd> 
<dt>get_text</dt> 
<dd>Gets the content of this layout instance as a single string. Markup is ignored. <p>Returns undef if no text has been set.</p> </dd> 
<dt>get_character_count</dt> 
<dd>Returns the number of characters in the text of this layout. <p>Basically the same as length of <b>get_text()</b>.</p> <p>Returns undef if no text has been set.</p> </dd> 
<dt>set_markup( $string )</dt> 
<dd>Puts a string in this layout instance. <p>The string can contain Pango-compatible markup. See &lt;https://developer.gnome.org/pygtk/stable/pango-markup-language.html&gt;.</p> <p>Implementation note: Although all markup is parsed, not all is implemented.</p> </dd> 
<dt>set_markup_with_accel</dt> 
<dd>Not supported.</dd> 
<dt>set_attributes</dt> 
 
<dt>get_attributes</dt> 
<dd>Not yet implemented.</dd> 
<dt>set_font_description( $description )</dt> 
<dd>Sets the default font description for the layout. If no font description is set on the layout, the font description from the layout's context is used. <p>$description is a Text::Layout::FontConfig object.</p> </dd> 
<dt>get_font_description</dt> 
<dd>Gets the font description for the layout. <p>Returns undef if no font has been set yet.</p> </dd> 
<dt>set_width( $width )</dt> 
<dd>Sets the width to which the lines of the layout should align, wrap or ellipsized. A value of zero or less means unlimited width. The width is in Pango units. <p>Implementation note: Only alignment is implemented.</p> </dd> 
<dt>get_width</dt> 
<dd>Gets the width in Pango units for for this instance, or zero if unlimited.</dd> 
<dt>set_height( $height )</dt> 
<dd>Sets the height in Pango units for this instance. <p>Implementation note: Height restrictions are not yet implemented.</p> </dd> 
<dt>get_height</dt> 
<dd>Gets the height in Pango units for this instance, or zero if no height restrictions apply.</dd> 
<dt>set_wrap( $mode )</dt> 
<dd>Sets the wrap mode; the wrap mode only has effect if a width is set on the layout with <b>set_width()</b>. To turn off wrapping, set the width to zero or less. <p>Not yet implemented.</p> </dd> 
<dt>get_wrap</dt> 
<dd>Returns the current wrap mode. <p>Not yet implemented.</p> </dd> 
<dt>is_wrapped</dt> 
<dd>Queries whether the layout had to wrap any paragraphs.</dd> 
<dt>set_ellipsize( $mode )</dt> 
<dd>Sets the type of ellipsization being performed for the layout. <p>Not yet implemented.</p> </dd> 
<dt>get_ellipsize</dt> 
<dd>Gets the type of ellipsization being performed for the layout.</dd> 
<dt>is_ellipsized</dt> 
<dd>Queries whether the layout had to ellipsize any paragraphs. <p>Not yet implemented.</p> </dd> 
<dt>set_indent( $value )</dt> 
<dd>Sets the width in Pango units to indent for each paragraph. <p>A negative value of indent will produce a hanging indentation. That is, the first line will have the full width, and subsequent lines will be indented by the absolute value of indent.</p> <p>The indent setting is ignored if layout alignment is set to &quot;center&quot;.</p> <p>Not yet implemented.</p> </dd> 
<dt>get_indent</dt> 
<dd>Gets the current indent value in Pango units.</dd> 
<dt>set_spacing( $value )</dt> 
<dd>Sets the amount of spacing, in Pango units, between lines of the layout. <p>When placing lines with spacing, things are arranged so that</p>  <pre>    line2.top = line1.bottom + spacing
    </pre> <p>Note: By default the line height (as determined by the font) for placing lines is used. The spacing set with this function is only taken into account when the line-height factor is set to zero with <b>set_line_spacing()</b>.</p> <p>Not yet implemented.</p> </dd> 
<dt>get_spacing</dt> 
<dd>Gets the current amount of spacing, in Pango units.</dd> 
<dt>set_line_spacing( $factor )</dt> 
<dd>Sets a factor for line spacing. Typical values are: 0, 1, 1.5, 2. The default value is 0. <p>If factor is non-zero, lines are placed so that</p>  <pre>    baseline2 = baseline1 + factor * height2
    </pre> <p>where height2 is the line height of the second line (as determined by the font(s)). In this case, the spacing set with <b>set_spacing()</b> is ignored.</p> <p>If factor is zero, spacing is applied as before.</p> <p>Not yet implemented.</p> </dd> 
<dt>get_line_spacing</dt> 
<dd>Gets the current line spacing factor.</dd> 
<dt>set_justify( $state )</dt> 
<dd>Sets whether each complete line should be stretched to fill the entire width of the layout. This stretching is typically done by adding whitespace. <p>Not yet implemented.</p> </dd> 
<dt>get_justify</dt> 
<dd>Gets whether each complete line should be stretched to fill the entire width of the layout.</dd> 
<dt>set_auto_dir( $state )</dt> 
 
<dt>get_auto_dir</dt> 
<dd>Not supported.</dd> 
<dt>set_alignment( $align )</dt> 
<dd>Sets the alignment for the layout: how partial lines are positioned within the horizontal space available. <p>$align must be one of &quot;left&quot;, &quot;center&quot;, or &quot;right&quot;,</p> </dd> 
<dt>get_alignment</dt> 
<dd>Gets the alignment for this instance.</dd> 
<dt>set_tabs( $stops )</dt> 
 
<dt>get_tabs</dt> 
<dd>Not yet implemented.</dd> 
<dt>set_single_paragraph_mode( $state )</dt> 
 
<dt>get_single_paragraph_mode</dt> 
<dd>Not yet implemented.</dd> 
<dt>get_unknown_glyphs_count</dt> 
<dd>Counts the number unknown glyphs in the layout. <p>Not yet implemented.</p> </dd> 
<dt>get_log_attrs</dt> 
 
<dt>get_log_attrs_readonly</dt> 
<dd>Not implemented.</dd> 
<dt>index_to_pos( $index )</dt> 
<dd>Converts from a character index within the layout to the onscreen position corresponding to the grapheme at that index, which is represented as rectangle. <p>Not yet implemented.</p> </dd> 
<dt>index_to_line_x ( $index )</dt> 
<dd>Converts from a character index within the layout to line and X position. <p>Not yet implemented.</p> </dd> 
<dt>xy_to_index ( $x, $y )</dt> 
<dd>Converts from $x,$y position to a character index within the layout. <p>Not yet implemented.</p> </dd> 
<dt>get_extents</dt> 
<dd>Computes the logical and ink extents of the layout. <p>Logical extents are usually what you want for positioning things.</p> <p>Return value in scalar context is a hash ref with 4 values: <br/> &quot;x&quot;, &quot;y&quot;, &quot;width&quot;, and &quot;height&quot; describing the logical extents of the layout. In list context an array of two hashrefs is returned. The first reflects the ink extents, the second the logical extents.</p> <p>In the extents, &quot;x&quot; will reflect the offset when text is centered or right aligned. It will be zero for left aligned text. For right aligned text, it will be the width of the layout.</p> <p>&quot;y&quot; will reflect the offset when text is centered vertically or bottom aligned. It will be zero for top aligned text.</p> <p>See also get_pixel_extents below.</p> <p>Implementation note: If the PDF::API support layer cannot calculate ink, this function returns two identical extents.</p> </dd> 
<dt>get_pixel_extents</dt> 
<dd>Same as get_extents, but using device units. <p>The returned values are suitable for (assuming $pdf_text and $pdf_gfx are the PDF text and graphics contexts):</p>  <pre>    $layout-&gt;render( $x, $y, $pdf_text );
    $box = $layout-&gt;get_pixel_extents;
    $pdf_gfx-&gt;translate( $x, $y );
    $pdf_gfx-&gt;rect( @$box{ qw( x y width height ) } );
    $pdf_gfx-&gt;stroke;
    </pre> </dd> 
<dt>get_size</dt> 
<dd>Returns the width and height of this layout. <p>In list context, width and height are returned as an two-element list. In scalar context a hashref with keys &quot;width&quot; and &quot;height&quot; is returned.</p> </dd> 
<dt>get_pixel_size</dt> 
<dd>Same as <b>get_size()</b>.</dd> 
<dt>get_iter</dt> 
<dd>Returns the layout for the first line. <p>Implementation note: This is a dummy, it returns the layout. It is provided so you can write $layout-&gt;<b>get_iter()</b>-&gt;<b>get_baseline()</b> to be compatible with the official Pango API.</p> </dd> 
<dt>get_baseline</dt> 
<dd>Gets the Y position of the baseline of the first line in this layout. <p>Implementation note: Position is relative to top left, so due to the PDF coordinate system this is a negative number.</p> <p>Note: The Python API only supports this method on iteration objects. See <b>get_iter()</b>.</p> </dd>
</dl> <h2>METHODS NOT IMPLEMENTED</h2>
<dl> 
<dt>get_line_count</dt> 
 
<dt>get_line( $index )</dt> 
 
<dt>get_line_readonly( $index )</dt> 
 
<dt>get_lines</dt> 
 
<dt>get_lines_readonly</dt> 
 
<dt>line_get_extents</dt> 
 
<dt>line_get_pixel_entents</dt> 
 
<dt>line_index_to_x</dt> 
 
<dt>line_x_to_index</dt> 
 
<dt>line_get_x_ranges</dt> 
 
<dt>line_get_height</dt> 
 
<dt>get_cursor_pos</dt> 
 
<dt>move_cursor_visually</dt> 

</dl> <h3>ADDITIONAL METHODS</h3>
<p>The following methods are not part of the Pango API.</p>
<dl> 
<dt>set_font_size( $size )</dt> 
<dd>Sets the size for the current font.</dd> 
<dt>get_font_size</dt> 
<dd>Returns the size of the current font.</dd> 
<dt>get_bbox</dt> 
<dd>Returns the bounding box of the text, w.r.t. the (top-left) origin. <p>bb = ( bl, x, y, width, height )</p> <p>bb[0] = baseline distance from the top.</p> <p>bb[1] = displacement from the left, nonzero for centered and right aligned text</p> <p>bb[2] = displacement from the top, usually zero</p> <p>bb[3] = advancewidth</p> <p>bb[4] = height</p> <p>Note that the bounding box will in general be equal to the font bounding box except for the advancewidth.</p> <p>NOTE: Some fonts do not include accents on capital letters in the ascend.</p> <p>If an argument is supplied and true, <b>get_bbox()</b> will attempt to calculate the ink extents as well, and add these as another set of 4 elements,</p> <p>In list context returns the array of values, in scalar context an array ref.</p> </dd> 
<dt>get_struts</dt> 
<dd>Returns the list of the struts in the layout, if any. <p>Each element of the list is a hash, with key/value pairs for all the attributes of the corresponding &quot;&lt;strut/&gt;&quot; markup item.</p> <p>Additionally, in each element there's a key &quot;_x&quot; that contains the horizontal displacement of the strut relative to the star of the layout.</p> <p>In list context returns the array of values, in scalar context an array ref.</p> </dd> 
<dt>align_struts( $other )</dt> 
<dd>Aligns the fragments in both layouts to each other, based on the struts. <p>This will adjust the widths of the struts of both participants.</p> </dd> 
<dt>spread_struts</dt> 
<dd>Evenly distributes the available space over the struts, if any.</dd> 
<dt>show( $x, $y, $text )</dt> 
<dd>Transfers the content of this layout instance to the designated graphics environment. <p>Use this instead of <b>Pango::Cairo::show_layout()</b>.</p> <p>For PDF::API2, $text must be an object created by the $page-&gt;text method.</p> </dd> 
<dt>set_pango_mode( $enable )</dt> 
<dd>Enable/disable Pango conformance mode. See &quot;Pango Conformance Mode&quot;. <p>Returns the internal Pango scaling factor if enabled.</p> </dd> 
<dt>get_pango</dt> 
<dd>See &quot;Pango Conformance Mode&quot;. <p>Returns the internal Pango scaling factor if conformance mode is enabled, otherwise it returns 1 (one).</p> </dd> 
<dt>register_shortcode( $code, $span, %flags )</dt> 
<dd>Add user-defined shortcodes. This is just a replacement of &lt;$code&gt; -&gt; &lt;span $span&gt;. <p>When used as a class method, the shortcodes are accessible to all layout instances,</p> <p>Flags:</p> <p>remove =&gt; 1 -- remove this shortcode</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Description of the Pango Markup Language: &lt;https://docs.gtk.org/Pango/pango_markup.html#pango-markup&gt;.</p>
<p>Documentation of the Pango Layout class: &lt;https://docs.gtk.org/Pango/class.Layout.html&gt;.</p>
<p>PDF::API2, PDF::Builder, HarfBuzz::Shaper, Font::TTF.</p> <h2>AUTHOR</h2>
<p>Johan Vromans, &quot;&lt;JV at CPAN dot org&gt;&quot;</p> <h2>SUPPORT</h2>
<p>Development of this module takes place on GitHub: &lt;https://github.com/sciurius/perl-Text-Layout&gt;.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Text::Layout
</pre>
<p>Please report any bugs or feature requests using the issue tracker on GitHub.</p> <h2>LICENSE</h2>
<p>Copyright (C) 2019,2024 Johan Vromans</p>
<p>This module is free software. You can redistribute it and/or modify it under the terms of the Artistic License 2.0.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
