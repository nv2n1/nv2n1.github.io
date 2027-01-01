---
title: "r.what.color(1)"
name: "r-what-color"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r-what-color/"
description: "r.what.color – Queries colors for a raster map layer."
---

<p><i></i><b>r.what.color</b> - Queries colors for a raster map layer.</p> <h2>KEYWORDS</h2>
<p>raster, querying, color table</p> <h2>SYNOPSIS</h2>
<p>r.what.color r.what.color --help r.what.color [-i] input=name [value=float[,float,...]] [format=string] color_format=name [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-i</b></dt> 
<dd>Read values from stdin</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>input</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of input raster map</dd> 
<dt><b>value</b>=<i>float[,</i><i>float</i>,...]</dt> 
<dd>Values to query colors for</dd> 
<dt><b>format</b>=<i>string</i></dt> 
<dd>Output format (’plain’, ’json’, or printf-style string) <br/> Output format printf-style is deprecated, use ’color_format’ option instead. <br/> Default: <i>%d:%d:%d</i></dd> 
<dt><b>color_format</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Color format <br/> Color format for output values. Applies only when format is set to ’plain’ or ’json’. <br/> Options: <i>rgb, hex, hsv, triplet</i> <br/> Default: <i>hex</i> <br/> <b>rgb</b>: output color in RGB format <br/> <b>hex</b>: output color in HEX format <br/> <b>hsv</b>: output color in HSV format (experimental) <br/> <b>triplet</b>: output color in colon-separated RGB format</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>r.what.color</i> outputs the color associated with user-specified category values in a raster input map.</p>
<p>Values may be specified either using the <b>values=</b> option, or by specifying the <b>-i</b> flag and passing the values on stdin, one per line.</p>
<p>For each value which is specified, a line of output will be generated consisting of the category value followed by the color, e.g.: <br/>
</p>
<pre>r.what.color input=elevation.dem value=1500
1500: 223:127:31
</pre>
<p>If the input map is an integer (CELL) map, the category will be written as an integer (no decimal point), otherwise it will be written in floating point format (<i>printf(&quot;%.15g&quot;)</i> format).</p>
<p>If the lookup fails for a value, the color will be output as an asterisk, e.g.: <br/>
</p>
<pre>r.what.color input=elevation.dem value=9999
9999: *
</pre>
<p>If a value cannot be parsed, both the value and the color will be output as an asterisk, e.g.: <br/>
</p>
<pre>r.what.color input=elevation.dem value=bogus
*: *
</pre>
<p>The format can be changed using the <b>format=</b> option. The value should be a <i>printf()</i>-style format string containing three conversion specifiers for the red, green and blue values respectively, e.g.: <br/>
</p>
<pre>r.what.color input=elevation.dem value=1500 format=’%02x:%02x:%02x’
1500: df:7f:1f
</pre>
<p>If your system supports the <i>%m$</i> syntax, you can change the ordering of the components, e.g.: <br/>
</p>
<pre>r.what.color input=elevation.dem value=1500 format=’%3$02x:%2$02x:%1$02x’
1500: 1f:7f:df
</pre>
<p>Common formats: <br/>
</p> <ul> <li>Tcl/Tk: format=&quot;#%02x%02x%02x&quot;</li> <li>WxPython: format=’&quot;#%02x%02x%02x&quot;’ or format=’&quot;(%d,%d,%d)&quot;’</li>
</ul> <h2>SEE ALSO</h2>
<p><i></i> <i>r.what</i> <i></i></p> <h2>AUTHOR</h2>
<p>Glynn Clements</p> <h2>SOURCE CODE</h2>
<p>Available at: r.what.color source code (history)</p>
<p>Latest change: Thursday Oct 02 14:39:13 2025 in commit: 1850489bf42c72d8dcfe2e4db1738441b4a7dc43</p>
<p>Main index | Raster index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
