---
title: "HarfBuzz::Shaper(3)"
name: "harfbuzz-shaper"
section: "3"
letter: "h"
url: "/docs/linux/man/3-harfbuzz-shaper/"
description: "HarfBuzz::Shaper – Use HarfBuzz for text shaping"
---

<p>HarfBuzz::Shaper – Use HarfBuzz for text shaping</p> <h2>SYNOPSIS</h2>
<pre><code>    use HarfBuzz::Shaper;
    my $hb = HarfBuzz::Shaper-&gt;new;
    $hb-&gt;set_font('LiberationSans.ttf');
    $hb-&gt;set_size(36);
    $hb-&gt;set_text("Hello!");
    my $info = $hb-&gt;shaper;</code></pre><p>The result is an array of hashes, one element for each glyph to be typeset.</p><h2>DESCRIPTION</h2>
<p>HarfBuzz::Shaper is a perl module that provides access to a small subset of the native HarfBuzz library.</p>
<p>The subset is suitable for typesetting programs that need to deal with complex languages like Devanagari, Hebrew or Arabic.</p>
<p>This module is intended to be used with module Text::Layout. Feel free to (ab)use it for other purposes.</p>
<p>Following the above example, the returned info is an array of hashes, one element for each glyph to be typeset. The hash contains the following items:</p>

<pre>    ax:   horizontal advance
    ay:   vertical advance
    dx:   horizontal offset
    dy:   vertical offset
    g:    glyph index in font (CId)
    name: glyph name
</pre>
<p>Note that the number of glyphs does not necessarily match the number of input characters!</p> <h2>DISCLAIMER</h2>
<p>This module provides a thin interface layer between Perl and the native HarfBuzz library. It is agnostic with regard to the details of multi-language typesetting. HarfBuzz has a friendly community to help you.</p>
<p>&lt;https://lists.freedesktop.org/mailman/listinfo/harfbuzz&gt;</p> <h2>METHODS</h2> <h3>$hb = HarfBuzz::Shaper-&gt;new( [ options ] )</h3>
<p>Creates a new shaper object.</p>
<p>Options:</p>
<ul> <li><b>font =</b> &gt; <i>font filename</i></li> <li><b>size =</b> &gt; <i>text size</i></li>
</ul> <h3>$hb-&gt;reset( [ <i>full</i> ] )</h3>
<p>Reset (clear) the buffer settings for font, size, language, direction and script. With <i>full</i>, also clears the font cache.</p> <h3>$hb-&gt;set_font( <i>font filename</i> [ , <i>size</i> ] )</h3>
<p>Explicit way to set the font (and, optionally, the size) used for shaping.</p>
<p>The settings persist across <b>shaper()</b> calls. Call without arguments to remove the settings.</p>
<p>The font must be a TrueType or OpenType font. Font information is cached internally, after the first call subsequent calls with the same font filename are very fast.</p> <h3>$hb-&gt;set_size( <i>size</i> )</h3>
<p>Explicit way to set the font size used for shaping.</p>
<p>Note that the font size will in general affect details of the appearance, A 5 point fontsize magnified 10 times is not identical to 50 point font size.</p>
<p>The setting persist across <b>shaper()</b> calls. Call without arguments to remove the setting.</p> <h3>$hb-&gt;set_text( <i>text</i> [ , ... ] )</h3>
<p>Sets the text to shape. Multiple arguments are concatenated.</p>
<p>Note that the text must be Perl strings.</p>
<p>The setting persist across <b>shaper()</b> calls. Call without arguments to remove the setting.</p> <h3>$hb-&gt;set_features( <i>feat</i> [ , ... ] )</h3>
<p>Sets persistent features for shaping. Features are strings as described in &lt;https://harfbuzz.github.io/harfbuzz-hb-common.html#hb-feature-from-string&gt; and &lt;https://css-tricks.com/almanac/properties/f/font-feature-settings/#values&gt;.</p>
<p>Multiple feature strings may be supplied.</p>
<p>Call without arguments to remove the persistent features.</p> <h3>$hb-&gt;add_features( <i>feat</i> [ , ... ] )</h3>
<p>Just like set_features, but the specified features are <i>added</i> to the set of persistent features.</p> <h3>$hb-&gt;set_language( <i>lang</i> )</h3>
<p>Sets the language for shaping. <i>lang</i> must be a string containing a valid BCP-47 language code.</p>
<p>The setting persist across <b>shaper()</b> calls. Call without arguments to remove the setting.</p> <h3>$hb-&gt;get_language</h3>
<p>Returns the language currently set for this shaper, as a string.</p>
<p>When called after a successful <b>shaper()</b> call, it returns the actual value used by <b>shaper()</b>.</p> <h3>$hb-&gt;set_script( <i>script</i> )</h3>
<p>Sets the script (alphabet) for shaping. <i>script</i> must be a string containing a valid ISO-15924 script code. For example, &quot;Latn&quot; for the Latin (Western European) script, or &quot;Arab&quot; for arabic script.</p>
<p>If you don't set a script, <b>shaper()</b> will make a guess based on the text string. This may or may not yield desired results.</p>
<p>The setting persist across <b>shaper()</b> calls. Call without arguments to remove the setting.</p> <h3>$hb-&gt;get_script</h3>
<p>Returns the script currently set for this shaper, as a string.</p>
<p>When called after a successful <b>shaper()</b> call, it returns the actual value used by <b>shaper()</b>.</p> <h3>$hb-&gt;set_direction( <i>dir</i> )</h3>
<p>Sets the direction for shaping. <i>dir</i> must be a string containing a valid direction setting: LTR (left-to-right), RTL (right-to-left), TTB (top-to-bottom), or BTT (bottom-to-top).</p>
<p>If you don't set a direction, <b>shaper()</b> will make a guess based on the text string. This may or may not yield desired results.</p>
<p>The setting persist across <b>shaper()</b> calls. Call without arguments to remove the setting.</p> <h3>$hb-&gt;get_direction</h3>
<p>Returns the direction currently set for this shaper, as a string.</p>
<p>When called after a successful <b>shaper()</b> call, it returns the actual value used by <b>shaper()</b>.</p> <h3>$info = $hb-&gt;shaper( [ <i>ref to features</i> ] )</h3>
<p>Performs the actual shape operation.</p>
<p><i>features</i> is a reference to an array of feature strings. The features will be <i>added</i> to the list of features already set with set_features/add_features. If the first (or only) feature is &quot;none&quot; all current features will be ignored and only subsequent features are taken into account. Changes apply to this call only, the persistent set of featutes is <b>not</b> modified.</p>
<p>Upon completion an array of hashes is returned with one element for each glyph to be rendered.</p>
<p>The hash contains the following items:</p>

<pre>    ax:   horizontal advance
    ay:   vertical advance
    dx:   horizontal offset
    dy:   vertical offset
    g:    glyph index in font (CId)
    name: glyph name
</pre>
<p>Note that the number of glyphs does not necessarily match the number of input characters!</p> <h3>$info = $hb-&gt;get_extents</h3>
<p>Get the extents of the (shaped) buffer.</p>
<p>Upon completion an array of hashes is returned with one element for each glyph.</p>
<p>The hash contains the following items:</p>

<pre>    x_bearing  Distance from the x-origin to the left extremum of the glyph.
    y_bearing  Distance from the top extremum of the glyph to the y-origin.
    width;     Distance from the left extremum of the glyph to the right extremum.
    height     Distance from the top extremum of the glyph to the bottom extremum.
    g          Glyph index in font (CId)
</pre>
<p>The values are scaled to the font size as set with <b>set_size()</b>.</p>
<p>Note that the number of glyphs does not necessarily match the number of input characters!</p> <h3>$info = $hb-&gt;get_font_extents(dir)</h3>
<p>Get the extents of the font in the given direction.</p>
<p><i>dir</i> may be omitted, it defaults to the direction currently set, or 'ltr' if no direction was set.</p>
<p>Upon completion returns a hash with the following items:</p>

<pre>    ascend     The height of typographic ascenders.
    descend    The height of typographic ascenders.
    line_gap   The suggested line-spacing gap.
</pre>
<p>The values are scaled to the font size as set with <b>set_size()</b>.</p>
<p>Note that typically ascender is positive and descender negative, in coordinate systems that grow up.</p> <h2>SEE ALSO</h2>
<p>Text::Layout</p>
<p>HarfBuzz website and documentation: &lt;https://harfbuzz.github.io/index.html&gt;.</p> <h2>BUGS AND DEFICIENCIES</h2>
<p>It probably leaks memory. We'll see.</p> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>Development of this module takes place on GitHub: https://github.com/sciurius/perl-HarfBuzz-Shaper.</p>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc HarfBuzz::Shaper
</pre>
<p>Please report any bugs or feature requests using the issue tracker on GitHub.</p>
<p>HarfBuzz website and documentation: &lt;https://harfbuzz.github.io/index.html&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>Copyright (C) 2020,2025 by Johan Vromans</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
