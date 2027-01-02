---
title: "unifont-johab631(5)"
name: "unifont-johab631"
section: "5"
letter: "u"
url: "/docs/linux/man/5-unifont-johab631/"
description: "unifont-johab631 – Unifont Johab 6/3/1 file format"
---

<p>unifont-johab631 – Unifont Johab 6/3/1 file format</p> <h2>SYNOPSIS</h2>
<pre><code>hangul-base.hex</code></pre><h2>DESCRIPTION</h2>
<p>This document describes the structure of the Unifont Johab 6/3/1 file format used as input to Hangul syllable generation programs. Currently, three programs in the Unifont package utilize files in this format: <b>unigen-hangul</b>(1), <b>johab2html</b>(1), and <b>johab2syllabes</b>(1). The easiest way to visualize the two-dimensional organization of all these Hangul letter variations is by examining the HTML output of <b>johab2html</b>(1) in a web browser.</p>
<p>The &quot;hangul-base.hex&quot; file distributed with Unifont begins at hexadecimal code point 0xE000, which is the start of the Uniocde Plane 0 Private Use Area (PUA).</p>
<p>The Johab 6/3/1 file format is divided into these ranges, in hexadecimal:</p> <dl> 
<dt><b>Range</b></dt> 
<dd><b>Hangul</b></dd>
</dl>
<dl> 
<dt><b>E000</b></dt> 
<dd>Blank (filler) glyph.</dd> 
<dt><b>E001-E2FA</b></dt> 
<dd>Initial consonants (choseong), 6 variations each for the Unicode Hangul Jamo choseong range of U+1100..U+115E and then the Unicode Jamo Extended-A choseong range of U+A960..U+A97C.</dd> 
<dt><b>E2FB-E420</b></dt> 
<dd>Vowels and diphthongs (jungseong), 3 variations each for the Unicode Hangul Jamo jungseong range of U+1161..U+11A7 and then the Unicode Jamo Extended-B jungseong range of U+D7B0..U+D7C6.</dd> 
<dt><b>E421-E479</b></dt> 
<dd>Final consonants (jongseong), 1 variation each for the Unicode Hangul Jamo jongseong range of U+11A8..U+11FF and then the Unicode Jamo Extended-B jongseong range of U+D7CB..U+D7FB.</dd> 
<dt><b>E500-E5FF</b></dt> 
<dd>Individual Hangul Jamo letters, 1 variation each for the Unicode Hangul Jamo range of U+1100..U+11FF.</dd> 
<dt><b>E600-E61F</b></dt> 
<dd>Individual Hangul Jamo Extended-A letters, 1 variation each for the Unicode Hangul Jamo Extended-A range of U+A960..U+A97F.</dd> 
<dt><b>E620-E66F</b></dt> 
<dd>Individual Hangul Jamo Extended-B letters, 1 variation each for the Unicode Hangul Jamo Extended-B range of U+D7B0..D7FF.</dd>
</dl> <p>This johab scheme is much easier to use than the original Unifont 10/3 or 4/4 johab encoding. That original format was adopted from Hanterm.</p> <h3>FILLER GLYPH</h3>
<p>The first glyph in the file is a filler, with hexadecimal values of 64 zeroes. This is used as a filler for Hangul syllable combinations that do not contain one or two of the three parts of a Hangul syllable.</p> <h3>CHOSEONG</h3>
<p>These are the initial consonants in a syllable. Each choseong has six variations:</p>
 <dl> 
<dt>•</dt> 
<dd>Combination with a vertical vowel</dd> 
<dt>•</dt> 
<dd>Combination with a horizontal vowel</dd> 
<dt>•</dt> 
<dd>Combination with a vertical plus horizontal diphthong</dd> 
<dt>•</dt> 
<dd>Combination with a vertical vowel and final consonant</dd> 
<dt>•</dt> 
<dd>Combination with a horizontal vowel and final consonant</dd> 
<dt>•</dt> 
<dd>Combination with a vertical plus horizontal diphthong, and a final consonant.</dd>
</dl> <p>All six variations are created in order for the first consonant (U+1100, HANGUL CHOSEONG KIYEOK) in the file entries E001-E006, then all six for the second consonant (U+1101, HANGUL CHOSEONG SSANGKIYEOK) in the file entries E007-E00C, etc.</p> <h3>JUNGSEONG</h3>
<p>These are the medial vowels and diphthongs in a syllable. Each jungseong has three variations:</p>
 <dl> 
<dt>•</dt> 
<dd>With initial consonant but no final consonant</dd> 
<dt>•</dt> 
<dd>With initial consonant and final consonant, except final consonant neiun</dd> 
<dt>•</dt> 
<dd>With intial consonant, and with final consonant nieun.</dd>
</dl> <p>Similarly as with choseong, all three variations are created in order for the first vowel (U+1161, HANGUL JUNGSEONG A) in the file entries E2FB-E2FD, then all three for the second vowel (U+1162, HANGUL JUNGSEONG AE), etc.</p> <h3>JONGSEONG</h3>
<p>These are the final consonants. Each has only one variation. The program <b>unigen-hangul</b>(1) additionally shifts these final consonants one column to the right when the vowel in the syllable has two long vertical strokes along the right edge, as in U+1162 (HANGUL JUNGSEONG AE). The other two programs in the Unifont package that form syllables, <b>johab2syllables</b>(1) and <b>unijohab2html</b>(1), overlay all jongseong exactly as they are encoded, with no shifting or extending.</p> <h3>HANGUL JAMO</h3>
<p>The entire Unicode Hangul Jamo range, U+1100..U+11FF, appears in entries E500-E5FF.</p> <h3>HANGUL EXTENDED-A JAMO</h3>
<p>The Hangul Jamo Extended-A range, U+A960..U+A97F in E600-E61F.</p> <h3>HANGUL EXTENDED-B JAMO</h3>
<p>The Hangul Jamo Extended-B range, U+D7B0..U+D7FF in E620-E66F.</p> <h2>FILES</h2>
<p>Unifont .hex files in Johab 6/3/1 encoding. Programs wishing to interact with this johab encoding can use functions contained in the file unihangul-support.c. The programs <b>johab2syllables</b>(1), <b>unigen-hangul</b>(1), and <b>unijohab2html</b>(1) all use various functions in unihangul-support.c to generate their output.</p> <h2>SEE ALSO</h2>
<p><b>bdfimplode</b>(1), <b>hex2bdf</b>(1), <b>hex2otf</b>(1), <b>hex2sfd</b>(1), <b>hexbraille</b>(1), <b>hexdraw</b>(1), <b>hexkinya</b>(1), <b>hexmerge</b>(1), <b>johab2syllables</b>(1), <b>johab2ucs2</b>(1), <b>unibdf2hex</b>(1), <b>unibmp2hex</b>(1), <b>unibmpbump</b>(1), <b>unicoverage</b>(1), <b>unidup</b>(1), <b>unifont</b>(5), <b>unifont-viewer</b>(1), <b>unifont1per</b>(1), <b>unifontchojung</b>(1), <b>unifontksx</b>(1), <b>unifontpic</b>(1), <b>unigen-hangul</b>(1), <b>unigencircles</b>(1), <b>unigenwidth</b>(1), <b>unihex2bmp</b>(1), <b>unihex2png</b>(1), <b>unihexfill</b>(1), <b>unihexgen</b>(1), <b>unihexpose</b>(1), <b>unihexrotate</b>(1), <b>unijohab2html</b>(1), <b>unipagecount</b>(1), <b>unipng2hex</b>(1)</p> <h2>AUTHOR</h2>
<p><b>Ho-Seok Ee</b> created the original Johab 6/2/1 format and drew the modern Hangul letters. <b>Paul Hardy</b> drew the ancient vowels and suggested adding a third vowel variation, for combining with final consonant (jongseong) niuen, resulting in a Johab 6/3/1 encoding. Ho-Seok Ee suggested shifting final consonants one position to the right for combination with vowels having two long vertical strokes on the right edge of a syllable. <b>Minseo Lee</b> provided feedback on letter design details.</p> <h2>LICENSE</h2>
<p>The hangul-base.hex johab glyphs are Copyright © 2023 Ho-Seok Ee and Paul Hardy. Some Hangul Jamo ancient glyphs are Copyright © 2023 Minseo Lee.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>No known bugs exist.</p>
