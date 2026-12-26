---

title: "addftinfo(1)"
name: "addftinfo"
section: "1"
letter: "a"
url: "/docs/linux/man/1-addftinfo/"
description: "addftinfo – add font metrics to troff fonts for use with groff"
---

<p>addftinfo - add font metrics to <i>troff</i> fonts for use with <i>groff</i></p> <h2>Synopsis</h2>
<table> <tr> <td><code>addftinfo</code></td> <td>[<b>-asc-height </b><i>n</i>] [<b>-body-depth </b><i>n</i>] [<b>-body-height </b><i>n</i>] [<b>-cap-height </b><i>n</i>] [<b>-comma-depth </b><i>n</i>] [<b>-desc-depth </b><i>n</i>] [<b>-fig-height </b><i>n</i>] [<b>-x-height </b><i>n</i>] <i>resolution</i> <i>unit-width</i> <i>font</i></td> </tr>
</table><table> <tr> <td><code>addftinfo</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>addftinfo</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>addftinfo</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>addftinfo</i> reads an AT&amp;T<i> troff</i> font description file <i>font</i>, adds further font metric information required by GNU <i><a href="/docs/linux/man/1-troff/">troff</a></i>(1), and writes the combined result to the standard output stream. The information added is derived from the font's existing parameters and assumptions about traditional <i>troff</i> names for characters. Among the font metrics added are the heights and depths of characters (how far each extends vertically above and below the baseline). The <i>resolution</i> and <i>unit-width</i> arguments should be the same as the corresponding parameters in the <i>DESC</i> file. <i>font</i> is the name of the file describing the font; if <i>font</i> ends with “<b>I</b>”, the font is assumed to be oblique (or italic).</p> <h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<p>All other options change parameters that are used to derive the heights and depths. Like the existing quantities in the font description file, each value <i>n</i> is in <i>scaled points,</i> inches/<i>resolution</i> for a font whose type size is <i>unit-width</i>; see <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5).</p>
<dl> 
<dt><b>-asc-height</b><i> n</i></dt> 
<dd>height of characters with ascenders, such as “b”, “d”, or “l”</dd> 
<dt><b>-body-depth</b><i> n</i></dt> 
<dd>depth of characters such as parentheses</dd> 
<dt><b>-body-height</b><i> n</i></dt> 
<dd>height of characters such as parentheses</dd> 
<dt><b>-cap-height</b><i> n</i></dt> 
<dd>height of uppercase letters such as “A”</dd> 
<dt><b>-comma-depth</b><i> n</i></dt> 
<dd>depth of a comma</dd> 
<dt><b>-desc-depth</b><i> n</i></dt> 
<dd>depth of characters with descenders, such as “p”, “q”, or “y”</dd> 
<dt><b>-fig-height</b></dt> 
<dd>height of figures (numerals)</dd> 
<dt><b>-x-height</b><i> n</i></dt> 
<dd>height of lowercase letters without ascenders such as “x”</dd>
</dl>
<p><i>addftinfo</i> makes no attempt to use the specified parameters to infer unspecified parameters. If a parameter is not specified, the default will be used. The defaults are chosen to produce reasonable values for a Times font.</p> <h2>Exit status</h2>
<p><i>addftinfo</i> exits with status <b>0</b> on successful operation, and status <b>2</b> if the program cannot interpret its command-line arguments.</p> <h2>See also</h2>
<p><i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5), <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/7-groff_char/">groff_char</a></i>(7)</p>
