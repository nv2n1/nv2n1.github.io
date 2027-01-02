---
title: "unijohab2html(1)"
name: "unijohab2html"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unijohab2html/"
description: "unijohab2html – Show combined Hangul syllable jamo juxtaposition as a web page"
---

<p>unijohab2html – Show combined Hangul syllable jamo juxtaposition as a web page</p> <h2>SYNOPSIS</h2>
<pre><code>unijohab2html -i hangul-base.hex -o hangul-syllables.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unijohab2html</b> reads glyphs in a Unifont .hex file organized in a Johab 6/3/1 format (6 choseong variations, 3 jungseong variations, and 1 jongseung variation). It then produces an HTML output file showing all Hangul letters in a color-coded output in 16-by-16 cell grids: blue cells show where choseong glyphs appear; green for jungseong; and red for jongseong.</p>
<p>Any overlaps are shown with a combination of the colors. For example, where one or more choseong (blue) letters overlap jungseong (green), the associated cell will be blue + green = cyan. Likewise, jungseong (green) and jongseong (red) overlaps will appear as green + red = yellow, etc. There is a color key at the beginning of the HTML table.</p>
<p>If any overlaps of choseong and jungseong exist, these will then be output in the HTML file identifying the overlapping letters in a combined Unifont .txt file format. From these overlaps, a Hangul font creator can decide whether the overlap is acceptable or should be modified.</p>
<p>If an overlap is with an ancient vowel or diphthong (<i>i.e.,</i> U+1176, HANGUL JUNGSEONG A-O through U+11A7, HANGUL JUNGSEONG O-YAE), it is marked as an &quot;Ancient Vowel&quot; in this ending list of overlaps. If a choseong is ancient (<i>i.e.,</i> U+11C3, HANGUL JONGSEONG KIYEOK-RIEUL, through U+11FF, HANGUL JONGSEONG SSANGNIEUN), it is marked as &quot;Ancient Choseong&quot; in the output. Overlapping choseong and jungseong in the Hangul Jamo Extended-A and Extended-B ranges are listed as &quot;Extended Ancient&quot;. This identification of ancient and extended ancient versus modern Hangul will allow a font designer to optimize modern Hangul when weighing design tradeoffs.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>Option</b></dt> 
<dd><b>Function</b></dd>
</dl>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-i</b> <i>input_file</i></dt> 
<dd>Unifont hangul-base.hex formatted input file.</dd> 
<dt><b>-m, --modern</b></dt> 
<dd>Only examine modern Hangul letters.</dd> 
<dt><b>-o</b> <i>output_file</i></dt> 
<dd>HTML output file, viewable in a web browser.</dd>
</dl> <h2>EXAMPLES</h2>
<p>unijohab2html -i hangul-base.hex -o hangul-overlaps.html</p><p>unijohab2html &lt; hangul-base.hex &gt; hangul-overlaps.html</p> <h2>FILES</h2>
<p>Unifont .hex files in Johab 6/3/1 encoding. See <b>unifont-johab631</b>(5) for a description of the input file structure. This program uses functions contained in the file unihangul-support.c.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unijohab2html</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unijohab2html</b> is Copyright © 2023 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
