---
title: "unigen-hangul(1)"
name: "unigen-hangul"
section: "1"
letter: "u"
url: "/docs/linux/man/1-unigen-hangul/"
description: "unigen-hangul – Generate Hangul syllables from a Johab 6/3/1 Unifont hex file"
---

<p>unigen-hangul – Generate Hangul syllables from a Johab 6/3/1 Unifont hex file</p> <h2>SYNOPSIS</h2>
<pre><code>unigen-hangul -i hangul-base.hex -o hangul-syllables.hex</code></pre><h2>DESCRIPTION</h2>
<p><b>unigen-hangul</b> generates Hangul syllables from an input Unifont .hex file encoded in Johab 6/3/1 format. By default, the output is the Unicode Hangul Syllables range, U+AC00..U+D7A3. Options allow the user to specify a starting code point for the output Unifont .hex file, and ranges in hexadecimal of the starting and ending Hangul Jamo code points:</p> <dl> 
<dt><b>Range</b></dt> 
<dd><b>Hangul</b></dd>
</dl>
<dl> 
<dt><b>1100-115E</b></dt> 
<dd>Hangul Jamo initial consonants (choseong)</dd> 
<dt><b>A960-A97C</b></dt> 
<dd>Hangul Jamo Extended-A initial consonants (choseong)</dd> 
<dt><b>1161-11A7</b></dt> 
<dd>Hangul Jamo medial vowels and diphthongs (jungseong)</dd> 
<dt><b>D7B0-D7C6</b></dt> 
<dd>Hangul Jamo Extended-B medial vowels and diphthongs (jungseong)</dd> 
<dt><b>11A8-11FF</b></dt> 
<dd>Hangul Jamo final consonants (jongseong).</dd> 
<dt><b>D7CB-D7FB</b></dt> 
<dd>Hangul Jamo Extended-B final consonants (jongseong).</dd>
</dl> <p>A single code point or 0 to omit can be specified instead of a range. A starting code point of one position before a valid starting range for a Hangul jamo series (choseong, jungseong, and/or jongseong) will first use a blank glyph for that jamo, and then cycle through remaining valid code points for the respective choseong, jungseong, or jongseong. A range can span modern and ancient, and even Hangul Jamo Extended-A and Hangul Jamo Extended-B ranges.</p>
<p>For example,</p>
 <dl> 
<dt>-j3 11A7-D7FB</dt> 

</dl> <p>Will first use no jongseong (because U+11A7 is one before the start of Hangul Jamo jongseong code points), then loop through jongseong in the Hangul Jamo range of U+11A8 through U+11FF, and then loop through jongseong in the Hangul Jamo Extended-B range of U+D7CB through U+D7FB.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>Option</b></dt> 
<dd><b>Function</b></dd>
</dl>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print a help message and exit.</dd> 
<dt><b>-all</b></dt> 
<dd>Generate all Hangul syllables, using all modern and ancient Hangul in the Unicode range U+1100..U+11FF, assigned code points in the Extended-A range of U+A960..U+A97C, and assigned code points in the Extended-B range of U+D7B0..U+D7FF. <b>WARNING:</b> this will generate over 1,600,000 syllables in a 115 megabyte Unifont .hex format file. The default is to only output the 11,172 modern Hangul syllables.</dd> 
<dt><b>-c</b> <i>code_point</i></dt> 
<dd>Starting code point in hexadecimal for output file.</dd> 
<dt><b>-j1</b> <i>start-end</i></dt> 
<dd>Choseong (jamo 1) start-end range in hexadecimal.</dd> 
<dt><b>-j2</b> <i>start-end</i></dt> 
<dd>Jungseong (jamo 2) start-end range in hexadecimal.</dd> 
<dt><b>-j3</b> <i>start-end</i></dt> 
<dd>Jongseong (jamo 3) start-end range in hexadecimal.</dd> 
<dt><b>-i</b> <i>input_file</i></dt> 
<dd>Unifont hangul-base.hex formatted input file.</dd> 
<dt><b>-o</b> <i>output_file</i></dt> 
<dd>Unifont .hex format output file.</dd>
</dl> <h2>EXAMPLES</h2>
<p>unigen-hangul -c 1 -j3 11AB-11AB \</p><p> <br/> -i hangul-base.hex -o nieun-only.hex</p> <p>This command generates Hangul syllables using all modern choseong and jungseong, and only the jongseong nieun (Unicode code point U+11AB). The output Unifont .hex file will contain code points starting at 1. Instead of specifying &quot;-j3 11AB-11AB&quot;, simply using &quot;-j3 11AB&quot; will also suffice.</p>
<p>This next example is a series of syllable sets suggested by Ho-Seok Ee for preliminary syllable alignment checking of modern Hangul.</p>
 <dl> 
<dt>•</dt> 
<dd>The first command generates all modern syllables containing no jongseong (final consonant), starting at Unifont hexadecimal glyph location 0x1000; selecting a jongseong value that is out of range (U+1160 in this case) will use a blank filler in place of the jongseong.</dd> 
<dt>•</dt> 
<dd>The second command generates all modern syllables containing jongseong Kiyeok (U+11AB), which has a horizontal line extending across the lower portion of a syllable, starting at Unifont hexadecimal glyph location 0x2000.</dd> 
<dt>•</dt> 
<dd>The third command generates all modern Hangul syllables containing jongseong Rieul (U+11AF), starting at Unifont hexadecimal glyph location 0x3000.</dd> 
<dt>•</dt> 
<dd>The fourth command generates all modern Hangul syllables containing choseong (initial consonant) Rieul (U+1105), starting at Unifont hexadecimal glyph location 0x4000.</dd>
</dl> <p>Here is the command sequence:</p>

<p>unigen-hangul -c 1000 -j1 1100-1112 -j2 1161-1175 -j3 1160 \</p><p> <br/> -i hangul-base.hex &gt; hangul-prep.hex</p>
<p>unigen-hangul -c 2000 -j1 1100-1112 -j2 1161-1175 -j3 11AB \</p>
<p> <br/> -i hangul-base.hex &gt;&gt; hangul-prep.hex</p>
<p>unigen-hangul -c 3000 -j1 1100-1112 -j2 1161-1175 -j3 11AF \</p>
<p> <br/> -i hangul-base.hex &gt;&gt; hangul-prep.hex</p>
<p>unigen-hangul -c 4000 -j1 1105 -j2 1161-1175 -j3 11A8-11C2 \</p>
<p> <br/> -i hangul-base.hex &gt;&gt; hangul-prep.hex</p> <p>The resulting .hex file can then be examined with hexdraw, unihex2bmp, <i>etc.</i></p> <h2>FILES</h2>
<p>Unifont .hex files in Johab 6/3/1 encoding. See <b>unifont-johab631</b>(5) for a description of the input file structure. This program uses functions contained in the file unihangul-support.c.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-johab631</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>unigen-hangul</b> was written by Paul Hardy.</p> <h2>LICENSE</h2>
<p><b>unigen-hangul</b> is Copyright © 2023 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
