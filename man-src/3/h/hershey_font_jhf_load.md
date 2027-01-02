---
title: "hershey_font_jhf_load(3)"
name: "hershey_font_jhf_load"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hershey_font_jhf_load/"
description: "libhersheyfont – Hershey vector fonts library"
---

<p>libhersheyfont – Hershey vector fonts library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;hersheyfont.h&gt;
struct hershey_font *hershey_font_load(const char *fontname);
struct hershey_font *hershey_jhf_font_load(const char *jhffile);
struct hershey_glyph *hershey_font_glyph(struct hershey_font *hf, unsigned char c);
void hershey_font_free(struct hershey_font *hf);</code></pre><h2>DESCRIPTION</h2>
<p>The Hershey fonts are a collection of vector fonts developed circa 1967 by Dr. A. V. Hershey. <b>libhersheyfont</b> provides C routines to load and process .jhf format Hershey font files.</p>
<p>A Hershey font may be loaded with <b>herhsey_font_load</b>() or <b>herhsey_font_jhf_load</b>(), either of which returns a pointer to a newly allocated <b>struct hershey_font</b>. This structure should be freed after use with a call to <b>herhsey_font_free</b>().</p>
<p>The glyph line segment data for each ASCII character may be accessed with <b>herhsey_font_glyph</b>().</p>
<p>See the <b>hersheyfont.h</b> header file for the details of the structure members.</p>
 <h2>FONTS</h2>
<p><b>hershey_font_load</b>()'s <i>fontname</i> parameter must be the name of a system-installed Hershey font. The Hershey fonts likely to be installed are:</p>
<p><b>astrology</b>, <b>cursive</b>, <b>cyrillic</b>, <b>futural</b>, <b>futuram</b>, <b>gothgbt</b>, <b>gothgrt</b>, <b>gothiceng</b>, <b>gothicger</b>, <b>gothicita</b>, <b>gothitt</b>, <b>greekc</b>, <b>greek</b>, <b>greeks</b>, <b>japanese</b>, <b>markers</b>, <b>mathlow</b>, <b>mathupp</b>, <b>meteorology</b>, <b>music</b>, <b>rowmand</b>, <b>rowmans</b>, <b>rowmant</b>, <b>scriptc</b>, <b>scripts</b>, <b>symbolic</b>, <b>timesg</b>, <b>timesib</b>, <b>timesi</b>, <b>timesrb</b>, <b>timesr</b></p>

<p><b>herhsey_font_jhf_load</b>()'s <i>jhffile</i> parameter must be the filename of a Hershey font <i>.jhf</i> file.</p>
 <h2>ENVIRONMENT VARIABLE</h2>
<dl> 
<dt><b>HERSHEY_FONTS_DIR</b></dt> 
<dd>The directory in which <b>herhsey_font_load</b>() expects to find .jhf font files (The default directory is likely /usr/share/hershey-fonts/ or /usr/local/share/hershey-fonts/ depending on the build configuration).  </dd>
</dl> <h2>EXAMPLE</h2>
<p>See <b>hershey-font-example.c</b> for a complete working example program, including code to parse the glyph data. Likely location: <br/>
</p>
<pre>/usr/share/doc/libhersheyfont/examples/hershey-font-example.c</pre>
 <h2>AUTHOR</h2>
<p><b>libhersheyfont</b> was written by Kamal Mostafa &lt;kamal@whence.com&gt;.</p>
