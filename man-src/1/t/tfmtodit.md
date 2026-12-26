---

title: "tfmtodit(1)"
name: "tfmtodit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tfmtodit/"
description: "tfmtodit – adapt TeX Font Metrics files for use with groff and grodvi"
---

<p>tfmtodit - adapt TeX Font Metrics files for use with <i>groff</i> and <i>grodvi</i></p> <h2>Synopsis</h2>
<table> <tr> <td><code>tfmtodit</code></td> <td>[<b>-s</b>] [<b>-g </b><i>gf-file</i>] [<b>-k </b><i>skew-char</i>] <i>tfm-file</i> <i>map-file</i> <i>font-description</i></td> </tr>
</table><table> <tr> <td><code>tfmtodit</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>tfmtodit</code></td> <td><b>-v</b></td> </tr>
</table><table> <tr> <td><code>tfmtodit</code></td> <td><b>--version</b></td> </tr>
</table><h2>Description</h2>
<p><i>tfmtodit</i> creates a font description file for use with <i><a href="/docs/linux/man/1-groff/">groff</a></i>(1)'s <b>dvi</b> output device. <i>tfm-file</i> is the name of the TeX font metric file for the font. <i>map-file</i> assigns <i>groff</i> ordinary or special character identifiers to glyph indices in the font; it should consist of a sequence of lines of the form</p>
<p><i>i c1</i> ... <i>cn</i></p><p>where <i>i</i> is a position of the glyph in the font in decimal, and <i>c1</i> through <i>cn</i> are glyph identifiers in the form used by <i>groff</i> font descriptions. If a glyph has no <i>groff</i> names but exists in <i>tfm-file,</i> it is put in the <i>groff</i> font description file as an unnamed glyph. Output is written in <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5) format to <i>font-description,</i> a file named for the intended <i>groff</i> font name.</p><p>If the font is “special”, meaning that <i>groff</i> should search it whenever a glyph is not found in the current font, use the <b>-s</b> option and name <i>font-description</i> in the <b>fonts</b> directive in the output device's <i>DESC</i> file.</p>
<p>To do a good job of math typesetting, <i>groff</i> requires font metric information not present in <i>tfm-file.</i> This is because TeX has separate math italic fonts, whereas <i>groff</i> uses normal italic fonts for math. The additional information required by <i>groff</i> is given by the two arguments to the <b>math_fit</b> macro in the Metafont programs for the Computer Modern fonts. In a text font (a font for which <b>math_fit</b> is false), Metafont normally ignores these two arguments. Metafont can be made to put this information into the GF (“generic font”) files it produces by loading the following definition after <b>cmbase</b> when creating <i>cm.base</i>.</p> <pre>def ignore_math_fit(expr left_adjustment,right_adjustment) =
    special &quot;adjustment&quot;;
    numspecial left_adjustment*16/designsize;
    numspecial right_adjustment*16/designsize;
    enddef;
</pre><p>For the EC font family, load the following definition after <b>exbase</b>; consider patching <i>exbase.mf</i> locally.</p><pre>def ignore_math_fit(expr left_adjustment,right_adjustment) =
    ori_special &quot;adjustment&quot;;
    ori_numspecial left_adjustment*16/designsize;
    ori_numspecial right_adjustment*16/designsize;
    enddef;
</pre><p>The only difference from the previous example is the “ori_” prefix to “special” and “numspecial”. The GF file created using this modified <i>cm.base</i> or <i>exbase.mf</i> should be specified with the <b>-g</b> option, which should <i>not</i> be given for a font for which <b>math_fit</b> is true.</p><h2>Options</h2>
<p><b>--help</b> displays a usage message, while <b>-v</b> and <b>--version</b> show version information; all exit afterward.</p>
<dl> 
<dt><b>-g</b><i> gf-file</i></dt> 
<dd>Use the <i>gf-file</i> produced by Metafont containing “<b>special</b>” and “<b>numspecial</b>” commands to obtain additional font metric information.</dd> 
<dt><b>-k</b><i> skew-char</i></dt> 
<dd>The skew character of this font is at position <i>skew-char.</i> <i>skew-char</i> should be an integer; it may be given in decimal, with a leading 0 in octal, or with a leading 0x in hexadecimal. Any kerns whose second component is <i>skew-char</i> are ignored.</dd> 
<dt><b>-s</b></dt> 
<dd>Add the <b>special</b> directive to the font description file.</dd>
</dl> <h2>Exit status</h2>
<p><i>tfmtodit</i> exits with status <b>0</b> on successful operation, status <b>2</b> if the program cannot interpret its command-line arguments, and status <b>1</b> if it encounters an error during operation.</p> <h2>Files</h2>
<dl> 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/DESC</i></dt> 
<dd>describes the <b>dvi</b> output device.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/</i>F</dt> 
<dd>describes the font known as <i>F</i> on device <b>dvi</b>.</dd> 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/ec.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/msam.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/msbm.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/tc.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texb.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texex.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texi.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texitt.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texmi.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texr.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/texsy.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/textex.map</i></dt> 
 
<dt><i>/usr/share/groff/1.24.1/font/devdvi/generate/textt.map</i></dt> 
<dd>map glyph indices in TeX fonts to <i>groff</i> ordinary and special character identifiers. <i>ec.map</i> is used for <b>TREC</b>, <b>TIEC</b>, <b>TBEC</b>, <b>TBIEC</b>, <b>HREC</b>, <b>HIEC</b>, <b>HBEC</b>, <b>HBIEC</b>, <b>CWEC</b>, and <b>CWIEC</b>; <i>msam.map</i> for <b>SA</b>; <i>msbm.map</i> for <b>SB</b>; <i>tc.map</i> for <b>TRTC</b>, <b>TITC</b>, <b>TBTC</b>, <b>TBITC</b>, <b>HRTC</b>, <b>HITC</b>, <b>HBTC</b>, <b>HBITC</b>, <b>CWTC</b>, and <b>CWITC</b>; <i>texb.map</i> for <b>TB</b>, <b>HR</b>, <b>HI</b>, <b>HB</b>, and <b>HBI</b>; <i>texex.map</i> for <b>EX</b>; <i>texi.map</i> for <b>TI</b> and <b>TBI</b>; <i>texitt.map</i> for <b>CWI</b>; <i>texmi.map</i> for <b>MI</b>; <i>texr.map</i> for <b>TR</b>; <i>texsy.map</i> for <b>S</b>; <i>textex.map</i> for <b>SC</b>; and <i>textt.map</i> for <b>CW</b>.</dd>
</dl> <h2>See also</h2>
<p><i><a href="/docs/linux/man/1-groff/">groff</a></i>(1), <i><a href="/docs/linux/man/1-grodvi/">grodvi</a></i>(1), <i><a href="/docs/linux/man/5-groff_font/">groff_font</a></i>(5)</p>
