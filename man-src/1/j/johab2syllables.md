---
title: "johab2syllables(1)"
name: "johab2syllables"
section: "1"
letter: "j"
url: "/docs/linux/man/1-johab2syllables/"
description: "johab2syllables – Convert Unifont Johab 6/3/1 file to Hangul Syllables"
---

<p>johab2syllables – Convert Unifont Johab 6/3/1 file to Hangul Syllables</p> <h2>SYNOPSIS</h2>
<pre><code>johab2syllables -i hangul-base.hex -o hangul-syllables.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>johab2syllables</b> generates the modern Hangul Syllables Unicode range, U+AC00..U+D7A3, from an input Unifont .hex file encoded in Johab 6/3/1 format. This program demonstrates how to use functions in the unihangul-support.c file to map a Hangul Syllables code point to the choseong, jungseong, and jongseong Hangul Jamo that comprise each syllable.</p>
<p>This program is specifically designed to generate the Unicode Hangul Syllables range only, and does <i>not</i> shift final consonants (jongseong) if the vowel contains two long vertical strokes. For a more general program that uses the entire Hangul Jamo modern, ancient, and extended ancient ranges of U+1100..U+11FF, U+A960..U+A97F, and U+D7B0..D7FF, and which <i>does</i> shift jongseong right one column for vowels with two long vertical strokes on the right, see <b>unigen-hangul</b>(1). That program is used to generate the distributed Unifont Hangul Syllables range.</p> <dl> 
<dt><b>Range</b></dt> 
<dd><b>Hangul</b></dd>
</dl>
<dl> 
<dt><b>1100-1112</b></dt> 
<dd>Modern initial consonants (choseong)</dd> 
<dt><b>1161-1175</b></dt> 
<dd>Modern medial vowels and diphthongs (jungseong)</dd> 
<dt><b>11A8-11C2</b></dt> 
<dd>Modern final consonants (jongseong).</dd>
</dl> <h2>OPTIONS</h2> <dl> 
<dt><b>Option</b></dt> 
<dd><b>Function</b></dd>
</dl>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-i</b> <i>input_file</i></dt> 
<dd>Unifont hangul-base.hex formatted input file.</dd> 
<dt><b>-o</b> <i>output_file</i></dt> 
<dd>Unifont .hex format output file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>johab2syllables -i hangul-base.hex -o hangul-syllables.hex</p><p>johab2syllables &lt; hangul-base.hex &gt; hangul-syllables.hex</p> <h2>FILES</h2>
<p>Unifont .hex files in Johab 6/3/1 encoding. See <b>unifont-johab631</b>(5) for a description of the input file structure. This program uses functions contained in the file unihangul-support.c.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>johab2syllables</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>johab2syllables</b> is Copyright © 2023 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
