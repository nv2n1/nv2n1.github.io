---
title: "Tk::Font(3)"
name: "tk-font"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-font/"
description: "Tk::Font – Create and inspect fonts."
---

<p>Tk::Font – Create and inspect fonts.</p> <h2>SYNOPSIS</h2>
<pre><code>$widget-&gt;Font(option?, arg, arg, ...?)</code></pre><p>$font-&gt;Option?(arg, arg, ...)?</p><h2>DESCRIPTION</h2>
<p>The <b>Font</b> method provides several facilities for dealing with fonts, such as defining named fonts and inspecting the actual attributes of a font. The command has several different forms, determined by the first argument. The following forms are currently supported:</p>
<dl> 
<dt><i>$font</i><i></i>-&gt;<b>actual</b>(<i>-option</i>?)</dt> 
 
<dt><i>$widget</i><i></i>-&gt;<b>fontActual</b>(<i>font</i>?, <i>-option</i>?)</dt> 
<dd>Returns information about the actual attributes that are obtained when <i>font</i> is used on <i>$font</i><i></i>'s display; the actual attributes obtained may differ from the attributes requested due to platform-dependant limitations, such as the availability of font families and pointsizes. <i>font</i> is a font description; see &quot;FONT DESCRIPTION&quot; below. If <i>option</i> is specified, returns the value of that attribute; if it is omitted, the return value is a list of all the attributes and their values. See &quot;FONT OPTIONS&quot; below for a list of the possible attributes.</dd> 
<dt><i>$font</i><i></i>-&gt;<b>configure</b>(<i>-option</i>??=&gt;<i>value</i>, <i>-option</i>=&gt;<i>value</i>, ...?)</dt> 
<dd>Query or modify the desired attributes for <i>$font</i><i></i>. If no <i>-option</i> is specified, returns a list describing all the options and their values for <i>fontname</i>. If a single <i>-option</i> is specified with no <i>value</i>, then returns the current value of that attribute. If one or more <i>option-value</i> pairs are specified, then the method modifies the given named font to have the given values; in this case, all widgets using that font will redisplay themselves using the new attributes for the font. See &quot;FONT OPTIONS&quot; below for a list of the possible attributes. <p>Note: the above behaviour differs in detail to <b>configure</b> on widgets, images etc.</p> </dd> 
<dt><i>$font</i><i></i> = <i></i><i>$widget</i><i></i>-&gt;<b>Font</b>(<i>-option</i>=&gt;<i>value</i>, ...&gt;?)</dt> 
 
<dt><i>$font</i><i></i> = <i></i><i>$widget</i><i></i>-&gt;<b>fontCreate</b>(?<i>fontname</i>??, <i>-option</i>=&gt;<i>value</i>, ...&gt;?)</dt> 
<dd>Creates a new font object and returns a reference to it. <i>fontname</i> specifies the name for the font; if it is omitted, then Tk generates a new name of the form <b>font</b><i>x</i>, where <i>x</i> is an integer. There may be any number of <i>option-value</i> pairs, which provide the desired attributes for the new named font. See &quot;FONT OPTIONS&quot; below for a list of the possible attributes. <p>Note: the created font is <i>not</i> shared between widgets of different MainWindows.</p> </dd> 
<dt><i>$font</i><i></i>-&gt;<b>delete</b></dt> 
 
<dt><i>$widget</i><i></i>-&gt;<b>fontDelete</b>(<i>fontname</i>?, <i>fontname</i>, ...?)</dt> 
<dd>Delete the specified named fonts. If there are widgets using the named font, the named font won't actually be deleted until all the instances are released. Those widgets will continue to display using the last known values for the named font. If a deleted named font is subsequently recreated with another call to <b>fontCreate</b>, the widgets will use the new named font and redisplay themselves using the new attributes of that font.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>fontFamilies</b></dt> 
<dd>The return value is a list of the case-insensitive names of all font families that exist on <i>$widget</i><i></i>'s display.</dd> 
<dt><i>$font</i><i></i>-&gt;<b>measure</b>(<i>text</i>)</dt> 
 
<dt><i>$widget</i><i></i>-&gt;<b>fontMeasure</b>(<i>font</i>, <i>text</i>)</dt> 
<dd>Measures the amount of space the string <i>text</i> would use in the given <i>font</i> when displayed in <i>$widget</i><i></i>. <i>font</i> is a font description; see &quot;FONT DESCRIPTION&quot; below. The return value is the total width in pixels of <i>text</i>, not including the extra pixels used by highly exagerrated characters such as cursive ``<i>f</i>''. If the string contains newlines or tabs, those characters are not expanded or treated specially when measuring the string.</dd> 
<dt><i>$font</i><i></i>-&gt;<b>metrics</b>(<i>-option</i>?)</dt> 
 
<dt><i>$widget</i><i></i>-&gt;<b>fontMetrics</b>(<i>font</i>?, <i>-option</i>?)</dt> 
<dd>Returns information about the metrics (the font-specific data), for <i>font</i> when it is used on <i>$widget</i><i></i>'s display. <i>font</i> is a font description; see &quot;FONT DESCRIPTION&quot; below. If <i>option</i> is specified, returns the value of that metric; if it is omitted, the return value is a list of all the metrics and their values. See &quot;FONT METRICS&quot; below for a list of the possible metrics.</dd> 
<dt><i>$widget</i><i></i>-&gt;<b>fontNames</b></dt> 
<dd>The return value is a list of all font objects that are currently defined for <i>$widget</i><i></i>'s MainWindow.</dd>
</dl> <h2>FONT DESCRIPTION</h2>
<p>The following formats are accepted as a font description anywhere <i>font</i> is specified as an argument above; these same forms are also permitted when specifying the <b>-font</b> option for widgets.</p>
<dl> 
<dt>[1] <i>fontname</i></dt> 
<dd>The name of a named font, created using the <b>fontCreate</b> method. When a widget uses a named font, it is guaranteed that this will never cause an error, as long as the named font exists, no matter what potentially invalid or meaningless set of attributes the named font has. If the named font cannot be displayed with exactly the specified attributes, some other close font will be substituted automatically.</dd> 
<dt>[1a] <i>$font</i><i></i></dt> 
<dd>A font object created using the <b>Font</b> method. This is essentially the same as using a named font. The object is a reference to the name, and carries additional information e.g. which MainWindow it relates to in an manner peculiar to perl/Tk.</dd> 
<dt>[2] <i>systemfont</i></dt> 
<dd>The platform-specific name of a font, interpreted by the graphics server. This also includes, under X, an XLFD (see [4]) for which a single ``<b>*</b>'' character was used to elide more than one field in the middle of the name. See &quot;PLATFORM-SPECIFIC ISSUES&quot; for a list of the system fonts.</dd> 
<dt>[3] [<i>family</i>,?<i>size</i>,??<i>style</i>,??<i>style ...</i>?]</dt> 
<dd>A properly formed list whose first element is the desired font <i>family</i> and whose optional second element is the desired <i>size</i>. The interpretation of the <i>size</i> attribute follows the same rules described for -size in &quot;FONT OPTIONS&quot; below. Any additional optional arguments following the <i>size</i> are font <i>style</i>s. Possible values for the <i>style</i> arguments are as follows:  <pre>    normal      bold    roman   italic
    underline   overstrike
    </pre> </dd> 
<dt>[4] X-font names (XLFD)</dt> 
<dd>A Unix-centric font name of the form <i>-foundry-family-weight-slant-setwidth-addstyle-pixel-point-resx-resy-spacing-width-charset-encoding</i>. The ``<b>*</b>'' character may be used to skip individual fields that the user does not care about. There must be exactly one ``<b>*</b>'' for each field skipped, except that a ``<b>*</b>'' at the end of the XLFD skips any remaining fields; the shortest valid XLFD is simply ``<b>*</b>'', signifying all fields as defaults. Any fields that were skipped are given default values. For compatibility, an XLFD always chooses a font of the specified pixel size (not point size); although this interpretation is not strictly correct, all existing applications using XLFDs assumed that one ``point'' was in fact one pixel and would display incorrectly (generally larger) if the correct size font were actually used.</dd> 
<dt>[5] <i>option value </i>?<i>option value ...</i>?</dt> 
<dd>A properly formed list of <i>option-value</i> pairs that specify the desired attributes of the font, in the same format used when defining a named font; see &quot;FONT OPTIONS&quot; below.</dd>
</dl>
<p>When font description <i>font</i> is used, the system attempts to parse the description according to each of the above five rules, in the order specified. Cases [1] and [2] must match the name of an existing named font or of a system font. Cases [3], [4], and [5] are accepted on all platforms and the closest available font will be used. In some situations it may not be possible to find any close font (e.g., the font family was a garbage value); in that case, some system-dependant default font is chosen. If the font description does not match any of the above patterns, an error is generated.</p> <h2>FONT METRICS</h2>
<p>The following options are used by the <b>metrics</b>/<b>fontMetrics</b> method to query font-specific data determined when the font was created. These properties are for the whole font itself and not for individual characters drawn in that font. In the following definitions, the ``baseline'' of a font is the horizontal line where the bottom of most letters line up; certain letters, such as lower-case ``g'' stick below the baseline.</p>
<dl> 
<dt><b>-ascent</b></dt> 
<dd>The amount in pixels that the tallest letter sticks up above the baseline of the font, plus any extra blank space added by the designer of the font. (<i>$font</i><i></i>-&gt;<b>ascent</b> is provided for compatibility.)</dd> 
<dt><b>-descent</b></dt> 
<dd>The largest amount in pixels that any letter sticks down below the baseline of the font, plus any extra blank space added by the designer of the font. (<i>$font</i><i></i>-&gt;<b>descent</b> is provided for compatibility.)</dd> 
<dt><b>-linespace</b></dt> 
<dd>Returns how far apart vertically in pixels two lines of text using the same font should be placed so that none of the characters in one line overlap any of the characters in the other line. This is generally the sum of the ascent above the baseline line plus the descent below the baseline.</dd> 
<dt><b>-fixed</b></dt> 
<dd>Returns a boolean flag that is ``<b>1</b>'' if this is a fixed-width font, where each normal character is the the same width as all the other characters, or is ``<b>0</b>'' if this is a proportionally-spaced font, where individual characters have different widths. The widths of control characters, tab characters, and other non-printing characters are not included when calculating this value.</dd>
</dl> <h2>FONT OPTIONS</h2>
<p>The following options are supported on all platforms, and are used when constructing a named font or when specifying a font using style [5] as above:</p>
<dl> 
<dt><b>-family</b> =&gt; <i>name</i></dt> 
<dd>The case-insensitive font family name. Tk guarantees to support the font families named <b>Courier</b> (a monospaced ``typewriter'' font), <b>Times</b> (a serifed ``newspaper'' font), and <b>Helvetica</b> (a sans-serif ``European'' font). The most closely matching native font family will automatically be substituted when one of the above font families is used. The <i>name</i> may also be the name of a native, platform-specific font family; in that case it will work as desired on one platform but may not display correctly on other platforms. If the family is unspecified or unrecognized, a platform-specific default font will be chosen.</dd> 
<dt><b>-size</b> =&gt; <i>size</i></dt> 
<dd>The desired size of the font. If the <i>size</i> argument is a positive number, it is interpreted as a size in points. If <i>size</i> is a negative number, its absolute value is interpreted as a size in pixels. If a font cannot be displayed at the specified size, a nearby size will be chosen. If <i>size</i> is unspecified or zero, a platform-dependent default size will be chosen. <p>The original Tcl/Tk authors believe sizes should normally be specified in points so the application will remain the same ruler size on the screen, even when changing screen resolutions or moving scripts across platforms. While this is an admirable goal it does not work as well in practice as they hoped. The mapping between points and pixels is set when the application starts, based on alleged properties of the installed monitor, but it can be overridden by calling the scaling command. However this can be problematic when system has no way of telling if (say) an 11&quot; or 22&quot; monitor is attached, also if it <i>can</i> tell then some monitor sizes may result in poorer quality scaled fonts being used rather than a &quot;tuned&quot; bitmap font. In addition specifying pixels is useful in certain circumstances such as when a piece of text must line up with respect to a fixed-size bitmap.</p> <p>At present the Tcl/Tk scheme is used unchanged, with &quot;point&quot; size being returned by <i>actual</i> (as an integer), and used internally. Suggestions for work-rounds to undesirable behaviour welcome.</p> </dd> 
<dt><b>-weight</b> =&gt; <i>weight</i></dt> 
<dd>The nominal thickness of the characters in the font. The value <b>normal</b> specifies a normal weight font, while <b>bold</b> specifies a bold font. The closest available weight to the one specified will be chosen. The default weight is <b>normal</b>.</dd> 
<dt><b>-slant</b> =&gt; <i>slant</i></dt> 
<dd>The amount the characters in the font are slanted away from the vertical. Valid values for slant are <b>roman</b> and <b>italic</b>. A roman font is the normal, upright appearance of a font, while an italic font is one that is tilted some number of degrees from upright. The closest available slant to the one specified will be chosen. The default slant is <b>roman</b>.</dd> 
<dt><b>-underline</b> =&gt; <i>boolean</i></dt> 
<dd>The value is a boolean flag that specifies whether characters in this font should be underlined. The default value for underline is <b>false</b>.</dd> 
<dt><b>-overstrike</b> =&gt; <i>boolean</i></dt> 
<dd>The value is a boolean flag that specifies whether a horizontal line should be drawn through the middle of characters in this font. The default value for overstrike is <b>false</b>.</dd>
</dl> <h2>PLATFORM-SPECIFIC ISSUES</h2>
<p>The following named system fonts are supported:</p>
<dl> 
<dt>X Windows:</dt> 
<dd>All valid X font names, including those listed by <b><a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a></b>(1), are available.</dd> 
<dt>MS Windows:</dt> 
<dd> <pre> system       ansi       device
 systemfixed  ansifixed  oemfixed
    </pre> </dd> 
<dt>Macintosh:</dt> 
<dd> <pre> system       application
    </pre> </dd>
</dl> <h2>COMPATIBILITY WITH PREVIOUS VERSIONS</h2>
<p>In prior versions of perl/Tk the <i>$widget</i><i></i>-&gt;<b>Font</b> method was a perl wrapper on the original &quot;[4] X-font names (XLFD)&quot; style as described above (which was the only form supported by versions of core tk prior to version tk8.0). This module is provided in its original form (it has just been renamed) via:</p>

<pre> use Tk::X11Font;
 I&lt;$widget&gt;-E&lt;gt&gt;B&lt;X11Font&gt;(...)
</pre>
<p>However the methods of the old scheme have been mimiced as closely as possible with the new scheme. It is intended that code should work without modification, except for the case of using :</p>

<pre>  @names = $font-&gt;Name;
</pre>
<p>i.e. the <i>Name</i> method in an array/list context. This now returns one element on all platforms (as it did on Win32), while previously on X systems it returned a list of fonts that matched an under-specified pattern.</p>
<p>Briefly the methods supported for compatibility are as follows:</p>
<dl> 
<dt>$newfont = <i>$font</i><i></i>-&gt;<b>Clone</b>(<i>-option</i>=&gt;<i>value</i>, ...&gt;?)</dt> 
<dd>Returns a new font object <i>$newfont</i><i></i> related to the original <i></i><i>$font</i><i></i> by changing the values of the specified <i>-option</i>s.</dd> 
<dt><i>$font</i><i></i>-&gt;Family - maps to -family</dt> 
 
<dt><i>$font</i><i></i>-&gt;Weight - maps to -weight</dt> 
 
<dt><i>$font</i><i></i>-&gt;Slant - maps to -slant</dt> 
 
<dt><i>$font</i><i></i>-&gt;Pixel and Point - map to -size</dt> 

</dl>
<p>New code should use <i>$font</i><i></i>-&gt;<b>configure</b> to achieve same effect as last four items above.</p>
<dl> 
<dt>Foundry, Swidth, Adstyle, Xres, Yres, Space, Avgwidth, Registry, Encoding</dt> 
<dd>Are all ignored if set, and return '*' if queried.</dd> 
<dt><i>$font</i><i></i>-&gt;<b>Name</b></dt> 
<dd>Returns the name of a named font, or a string representation of an unnamed font. Using <i>$font</i><i></i> in a scalar context does the same. Note this is distinctly different from behaviour of X11Font's Name in a list context.</dd> 
<dt><i>$font</i><i></i>-&gt;<b>Pattern</b></dt> 
<dd>Returns a XLFD string for the font based on <i>actual</i> values, and some heuristics to map Tk's forms to the &quot;standard&quot; X conventions.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Tk::options</p>
<p>Tk::X11Font</p> <h2>KEYWORDS</h2>
<p>font</p>
