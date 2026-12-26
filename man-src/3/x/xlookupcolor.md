---
title: "xlookupcolor(3)"
name: "xlookupcolor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xlookupcolor/"
description: "XQueryColor, XQueryColors, XLookupColor, XParseColor – obtain color values"
---

<p>XQueryColor, XQueryColors, XLookupColor, XParseColor – obtain color values</p> <h2>SYNTAX</h2>
<p>int XQueryColor(Display *<i>display</i>, Colormap <i>colormap</i>, XColor *<i>def_in_out</i>);</p>
<p>int XQueryColors(Display *<i>display</i>, Colormap <i>colormap</i>, XColor <i>defs_in_out</i>[], int <i>ncolors</i>);</p>
<p>Status XLookupColor(Display *<i>display</i>, Colormap <i>colormap</i>, _Xconst char *<i>color_name</i>, XColor *<i>exact_def_return</i>, XColor *<i>screen_def_return</i>);</p>
<p>Status XParseColor(Display *<i>display</i>, Colormap <i>colormap</i>, _Xconst char *<i>spec</i>, XColor *<i>exact_def_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>colormap</i></dt> 
<dd>Specifies the colormap.</dd> 
<dt><i>color_name</i></dt> 
<dd>Specifies the color name string (for example, red) whose color definition structure you want returned.</dd> 
<dt><i>def_in_out</i></dt> 
<dd>Specifies and returns the RGB values for the pixel specified in the structure.</dd> 
<dt><i>defs_in_out</i></dt> 
<dd>Specifies and returns an array of color definition structures for the pixel specified in the structure.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>exact_def_return</i></dt> 
<dd>Returns the exact RGB values.</dd> 
<dt><i>ncolors</i></dt> 
<dd>Specifies the number of <b>XColor</b> structures in the color definition array.</dd> 
<dt><i>screen_def_return</i></dt> 
<dd>Returns the closest RGB values provided by the hardware.</dd> 
<dt><i>spec</i></dt> 
<dd>Specifies the color name string; case is ignored.</dd> 
<dt><i>exact_def_return</i></dt> 
<dd>Returns the exact color value for later use and sets the <b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b> flags.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XQueryColor</b> function returns the current RGB value for the pixel in the <b>XColor</b> structure and sets the <b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b> flags. The <b>XQueryColors</b> function returns the RGB value for each pixel in each <b>XColor</b> structure and sets the <b>DoRed</b>, <b>DoGreen</b>, and <b>DoBlue</b> flags in each structure.</p>

<p><b>XQueryColor</b> and <b>XQueryColors</b> can generate <b>BadColor</b> and <b>BadValue</b> errors.</p>
<p>The <b>XLookupColor</b> function looks up the string name of a color with respect to the screen associated with the specified colormap. It returns both the exact color values and the closest values provided by the screen with respect to the visual type of the specified colormap. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. <b>XLookupColor</b> returns nonzero if the name is resolved; otherwise, it returns zero.</p>
<p>The <b>XParseColor</b> function looks up the string name of a color with respect to the screen associated with the specified colormap. It returns the exact color value. If the color name is not in the Host Portable Character Encoding, the result is implementation-dependent. Use of uppercase or lowercase does not matter. <b>XParseColor</b> returns nonzero if the name is resolved; otherwise, it returns zero.</p>
<p><b>XLookupColor</b> and <b>XParseColor</b> can generate <b>BadColor</b> error.</p> <h2>COLOR NAMES</h2>
<p>An RGB Device specification is identified by the prefix “rgb:” and conforms to the following syntax:</p>

<pre>rgb:<i>&lt;red&gt;/&lt;green&gt;/&lt;blue&gt;</i>
    <i>&lt;red&gt;</i>, <i>&lt;green&gt;</i>, <i>&lt;blue&gt;</i> := <i>h</i> | <i>hh</i> | <i>hhh</i> | <i>hhhh</i>
    <i>h</i> := single hexadecimal digits (case insignificant)
</pre>
<p>Note that <i>h</i> indicates the value scaled in 4 bits, <i>hh</i> the value scaled in 8 bits, <i>hhh</i> the value scaled in 12 bits, and <i>hhhh</i> the value scaled in 16 bits, respectively.</p>
<p>For backward compatibility, an older syntax for RGB Device is supported, but its continued use is not encouraged. The syntax is an initial sharp sign character followed by a numeric specification, in one of the following formats:</p>

<table> <tr> <td>#RGB</td> <td>(4 bits each)</td> </tr> <tr> <td>#RRGGBB</td> <td>(8 bits each)</td> </tr> <tr> <td>#RRRGGGBBB</td> <td>(12 bits each)</td> </tr> <tr> <td>#RRRRGGGGBBBB</td> <td>(16 bits each)</td> </tr>
</table>
<p>The R, G, and B represent single hexadecimal digits. When fewer than 16 bits each are specified, they represent the most significant bits of the value (unlike the “rgb:” syntax, in which values are scaled). For example, the string “#3a7” is the same as “#3000a0007000”.</p>
<p>An RGB intensity specification is identified by the prefix “rgbi:” and conforms to the following syntax:</p>

<pre>rgbi:<i>&lt;red&gt;/&lt;green&gt;/&lt;blue&gt;</i>
</pre>
<p>Note that red, green, and blue are floating-point values between 0.0 and 1.0, inclusive. The input format for these values is an optional sign, a string of numbers possibly containing a decimal point, and an optional exponent field containing an E or e followed by a possibly signed integer string.</p>
<p>The standard device-independent string specifications have the following syntax:</p>

<pre>CIEXYZ:<i>&lt;X&gt;/&lt;Y&gt;/&lt;Z&gt;</i>
CIEuvY:<i>&lt;u&gt;/&lt;v&gt;/&lt;Y&gt;</i>
CIExyY:<i>&lt;x&gt;/&lt;y&gt;/&lt;Y&gt;</i>
CIELab:<i>&lt;L&gt;/&lt;a&gt;/&lt;b&gt;</i>
CIELuv:<i>&lt;L&gt;/&lt;u&gt;/&lt;v&gt;</i>
TekHVC:<i>&lt;H&gt;/&lt;V&gt;/&lt;C&gt;</i>
</pre>
<p>All of the values (C, H, V, X, Y, Z, a, b, u, v, y, x) are floating-point values. The syntax for these values is an optional plus or minus sign, a string of digits possibly containing a decimal point, and an optional exponent field consisting of an “E” or “e” followed by an optional plus or minus followed by a string of digits.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadColor</b></dt> 
<dd>A value for a Colormap argument does not name a defined Colormap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xalloccolor/">XAllocColor</a></b>(3), <b><a href="/docs/linux/man/3-xcreatecolormap/">XCreateColormap</a></b>(3), <b><a href="/docs/linux/man/3-xstorecolors/">XStoreColors</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
