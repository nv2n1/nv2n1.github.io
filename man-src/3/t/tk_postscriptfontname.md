---
title: "tk_postscriptfontname(3)"
name: "tk_postscriptfontname"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_postscriptfontname/"
description: "Tk_FontId, Tk_GetFontMetrics, Tk_PostscriptFontName – accessor functions for fonts"
---

<p>Tk_FontId, Tk_GetFontMetrics, Tk_PostscriptFontName – accessor functions for fonts</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Font
Tk_FontId(tkfont)
Tk_GetFontMetrics(tkfont, fmPtr)
int
Tk_PostscriptFontName(tkfont, dsPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_Font <i>tkfont</i> (in)</dt> 
<dd>Opaque font token being queried. Must have been returned by a previous call to <b>Tk_GetFont</b>.</dd> 
<dt>Tk_FontMetrics <i>*fmPtr</i> (out)</dt> 
<dd>Pointer to structure in which the font metrics for <i>tkfont</i> will be stored. See <b>DATA STRUCTURES</b> below for details.</dd> 
<dt>Tcl_DString <i>*dsPtr</i> (out)</dt> 
<dd>Pointer to an initialized <b>Tcl_DString</b> to which the name of the Postscript font that corresponds to <i>tkfont</i> will be appended.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Given a <i>tkfont</i>, <b>Tk_FontId</b> returns the token that should be selected into an XGCValues structure in order to construct a graphics context that can be used to draw text in the specified font.</p>
<p><b>Tk_GetFontMetrics</b> computes the ascent, descent, and linespace of the <i>tkfont</i> in pixels and stores those values in the structure pointer to by <i>fmPtr</i>. These values can be used in computations such as to space multiple lines of text, to align the baselines of text in different fonts, and to vertically align text in a given region. See the documentation for the <b>font</b> command for definitions of the terms ascent, descent, and linespace, used in font metrics.</p>
<p><b>Tk_PostscriptFontName</b> maps a <i>tkfont</i> to the corresponding Postscript font name that should be used when printing. The return value is the size in points of the <i>tkfont</i> and the Postscript font name is appended to <i>dsPtr</i>. <i>DsPtr</i> must refer to an initialized <b>Tcl_DString</b>. Given a “reasonable” Postscript printer, the following screen font families should print correctly:</p>
<dl> 
 
<dd><b>Avant Garde</b>, <b>Arial</b>, <b>Bookman</b>, <b>Courier</b>, <b>Courier New</b>, <b>Geneva</b>, <b>Helvetica</b>, <b>Monaco</b>, <b>New Century Schoolbook</b>, <b>New York</b>, <b>Palatino</b>, <b>Symbol</b>, <b>Times</b>, <b>Times New Roman</b>, <b>Zapf Chancery</b>, and <b>Zapf Dingbats</b>.</dd>
</dl>
<p>Any other font families may not print correctly because the computed Postscript font name may be incorrect or not exist on the printer.</p> <h2>DATA STRUCTURES</h2>
<p>The <b>Tk_FontMetrics</b> data structure is used by <b>Tk_GetFontMetrics</b> to return information about a font and is defined as follows:</p> <pre>typedef struct Tk_FontMetrics {
    int <i>ascent</i>;
    int <i>descent</i>;
    int <i>linespace</i>;
} <b>Tk_FontMetrics</b>;</pre> <p>The <i>ascent</i> field is the amount in pixels that the tallest letter sticks up above the baseline, plus any extra blank space added by the designer of the font.</p>
<p>The <i>descent</i> is the largest amount in pixels that any letter sticks below the baseline, plus any extra blank space added by the designer of the font.</p>
<p>The <i>linespace</i> is the sum of the ascent and descent. How far apart two lines of text in the same font should be placed so that none of the characters in one line overlap any of the characters in the other line.</p> <h2>SEE ALSO</h2>
<p>font(3tk), MeasureChar(3tk)</p> <h2>KEYWORDS</h2>
<p>font, measurement, Postscript</p>
