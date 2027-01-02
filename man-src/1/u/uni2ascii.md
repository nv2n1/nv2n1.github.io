---
title: "uni2ascii(1)"
name: "uni2ascii"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uni2ascii/"
description: "uni2ascii – convert UTF-8 Unicode to various 7-bit ASCII representations"
---

<p>uni2ascii – convert UTF-8 Unicode to various 7-bit ASCII representations</p> <h2>SYNOPSIS</h2>
<pre><code>uni2ascii [options] (&lt;input file name&gt;)</code></pre><h2>DESCRIPTION</h2>
<p><i>uni2ascii</i> converts UTF-8 Unicode to various 7-bit ASCII representations. If no format is specified, standard hexadecimal format (e.g. 0x00e9) is used. It reads from the standard input and writes to the standard output.</p>
<p>Command line options are:</p>

<dl> 
<dt><b>-A</b></dt> 
<dd>List the single character approximations carried out by the -y flag.</dd> 
<dt><b>-a &lt;format&gt;</b></dt> 
<dd>Convert to the specified format. Formats may be specified by means of the following arbitrary single character codes, by means of names such as &quot;SGML_decimal&quot;, and by examples of the desired format.</dd>
<dd><b>A</b> Generate hexadecimal numbers with prefix U in angle-brackets (&lt;U00E9&gt;).</dd> 
 
<dd><b>B</b> Generate \x-escaped hex (e.g. \x00E9)</dd> 
 
<dd><b>C</b> Generate \x escaped hexadecimal numbers in braces (e.g. \x{00E9}).</dd> 
 
<dd><b>D</b> Generate decimal HTML numeric character references (e.g. &amp;#0233;)</dd> 
 
<dd><b>E</b> Generate hexadecimal with prefix U (U00E9).</dd> 
 
<dd><b>F</b> Generate hexadecimal with prefix u (u00E9).</dd> 
 
<dd><b>G</b> Convert hexadecimal in single quotes with prefix X (e.g. X'00E9').</dd> 
 
<dd><b>H</b> Generate hexadecimal HTML numeric character references (e.g. &amp;#x00E9;)</dd> 
 
<dd><b>I</b> Generate hexadecimal UTF-8 with each byte's hex preceded by an =-sign (e.g. =C3=A9) . This is the Quoted Printable format defined by RFC 2045.</dd> 
 
<dd><b>J</b> Generate hexadecimal UTF-8 with each byte's hex preceded by a %-sign (e.g. %C3%A9). This is the URI escape format defined by RFC 2396.</dd> 
 
<dd><b>K</b> Generate octal UTF-8 with each byte escaped by a backslash (e.g. \303\251)</dd> 
 
<dd><b>L</b> Generate \U-escaped hex outside the BMP, \u-escaped hex within the BMP (U+0000-U+FFFF).</dd> 
 
<dd><b>M</b> Generate hexadecimal SGML numeric character references (e.g. \#xE9;)</dd> 
 
<dd><b>N</b> Generate decimal SGML numeric character references (e.g. \#233;)</dd> 
 
<dd><b>O</b> Generate octal escapes for the three low bytes in big-endian order(e.g. \000\000\351))</dd> 
 
<dd><b>P</b> Generate hexadecimal numbers with prefix U+ (e.g. U+00E9)</dd> 
 
<dd><b>Q</b> Generate character entities (e.g. &amp;eacute;) where possible, otherwise hexadecimal numeric character references.</dd> 
 
<dd><b>R</b> Generate raw hexadecimal numbers (e.g. 00E9)</dd> 
 
<dd><b>S</b> Generate hexadecimal escapes for the three low bytes in big-endian order (e.g. \x00\x00\xE9)</dd> 
 
<dd><b>T</b> Generate decimal escapes for the three low bytes in big-endian order (e.g. \d000\d000\d233)</dd> 
 
<dd><b>U</b> Generate \u-escaped hexadecimal numbers (e.g. \u00E9).</dd> 
 
<dd><b>V</b> Generate \u-escaped decimal numbers (e.g. \u00233).</dd> 
 
<dd><b>X</b> Generate standard hexadecimal numbers (e.g. 0x00E9).</dd> 
 
<dd><b>0</b> Generate hexadecimal UTF-8 with each byte's hex enclosed within angle brackets (e.g. &lt;C3&gt;&lt;A9&gt;).</dd> 
 
<dd><b>1</b> Generate Common Lisp format hexadecimal numbers (e.g. #x00E9).</dd> 
 
<dd><b>2</b> Generate Perl format decimal numbers with prefix v (e.g. v233).</dd> 
 
<dd><b>3</b> Generate hexadecimal numbers with prefix $ (e.g. $00E9).</dd> 
 
<dd><b>4</b> Generate Postscript format hexadecimal numbers with prefix 16# (e.g. 16#00E9).</dd> 
 
<dd><b>5</b> Generate Common Lisp format hexadecimal numbers with prefix #16r (e.g. #16r00E9).</dd> 
 
<dd><b>6</b> Generate ADA format hexadecimal numbers with prefix 16# and suffix # (e.g. 16#00E9#).</dd> 
 
<dd><b>7</b> Generate Apache log format hexadecimal UTF-8 with each byte's hex preceded by a backslash-x (e.g. \xC3\xA9).</dd> 
 
<dd><b>8</b> Generate Microsoft OOXML format hexadecimal numbers with prefix _x and suffix _ (e.g. _x00E9_).</dd> 
 
<dd><b>9</b> Generate %\u-escaped hexadecimal numbers (e.g. %\u00E9).</dd></dl>
<dl> 
<dt><b>-B</b></dt> 
<dd>Transform to ASCII if possible. This option is equivalent to the combination cdefx.</dd> 
<dt><b>-c</b></dt> 
<dd>Convert circled and parenthesized characters to their unenclosed counterparts.</dd> 
<dt><b>-d</b></dt> 
<dd>Strip diacritics. This converts single codepoints representing characters with diacritics to the corresponding ASCII character and deletes separately encoded diacritics.</dd> 
<dt><b>-e</b></dt> 
<dd>Convert characters to their approximate ASCII equivalents, as follows: <br/> U+0085 next line 0x0A newline <br/> U+00A0 no break space 0x20 space <br/> U+00AB left-pointing double angle quotation mark 0x22 double quote <br/> U+00AD soft hyphen 0x2D minus <br/> U+00AF macron 0x2D minus <br/> U+00B7 middle dot 0x2E period <br/> U+00BB right-pointing double angle quotation mark 0x22 double quote <br/> U+1361 ethiopic word space 0x20 space <br/> U+1680 ogham space 0x20 space <br/> U+2000 en quad 0x20 space <br/> U+2001 em quad 0x20 space <br/> U+2002 en space 0x20 space <br/> U+2003 em space 0x20 space <br/> U+2004 three-per-em space 0x20 space <br/> U+2005 four-per-em space 0x20 space <br/> U+2006 six-per-em space 0x20 space <br/> U+2007 figure space 0x20 space <br/> U+2008 punctuation space 0x20 space <br/> U+2009 thin space 0x20 space <br/> U+200A hair space 0x20 space <br/> U+200B zero-width space 0x20 space <br/> U+2010 hyphen 0x2D minus <br/> U+2011 non-breaking hyphen 0x2D minus <br/> U+2012 figure dash 0x2D minus <br/> U+2013 en dash 0x2D minus <br/> U+2014 em dash 0x2D minus <br/> U+2018 left single quotation mark 0x60 left single quote <br/> U+2019 right single quotation mark 0x27 right or neutral single quote <br/> U+201A single low-9 quotation mark 0x60 left single quote <br/> U+201B single high-reversed-9 quotation mark 0x60 left single quote <br/> U+201C left double quotation mark 0x22 double quote <br/> U+201D right double quotation mark 0x22 double quote <br/> U+201E double low-9 quotation mark 0x22 double quote <br/> U+201F double high-reversed-9 quotation mark 0x22 double quote <br/> U+2022 bullet 0x6F small letter o <br/> U+2028 line separator 0x0A newline <br/> U+2032 prime 0x27 right or neutral single quote <br/> U+2033 double prime 0x22 double quote <br/> U+2039 single left-pointing angle quotation mark 0x60 left single quote <br/> U+203A single right-pointing angle quotation mark 0x27 right or neutral single quote <br/> U+204E low asterisk 0x2A asterisk <br/> U+2212 minus sign 0x2D minus <br/> U+2216 set minus 0x5C backslash <br/> U+2217 asterisk operator 0x2A asterisk <br/> U+2223 divides 0x7C vertical line <br/> U+2500 box drawing light horizontal 0x2D minus <br/> U+2501 box drawing heavy horizontal 0x2D minus <br/> U+2502 box drawing light vertical 0x7C vertical line <br/> U+2503 box drawing heavy vertical 0x7C vertical line <br/> U+2731 heavy asterisk 0x2A asterisk <br/> U+275D heavy double turned comma quotation mark 0x22 double quote <br/> U+275E heavy double comma quotation mark 0x22 double quote <br/> U+3000 ideographic space 0x20 space <br/> U+FE60 small ampersand 0x26 ampersand <br/> U+FE61 small asterisk 0x2A asterisk <br/> U+FE62 small plus sign 0x2B plus sign</dd> 
<dt><b>-E</b></dt> 
<dd>List the expansions performed by the -x flag.</dd> 
<dt><b>-f</b></dt> 
<dd>Convert stylistic variants to plain ASCII. Stylistic equivalents include: superscript and subscript forms, small capitals (e.g. U+1D04), script forms (e.g. U+212C), black letter forms (e.g. U+212D), fullwidth forms (e.g. U+FF01), halfwidth forms (e.g. U+FF7B), and the mathematical alphanumeric symbols (e.g. U+1D400).</dd> 
<dt><b>-h</b></dt> 
<dd>Help. Print the usage message and exit.</dd> 
<dt><b>-l</b></dt> 
<dd>Use lowercase a-f when generating hexadecimal numbers.</dd> 
<dt><b>-n</b></dt> 
<dd>Convert newlines too. By default, they are left alone.</dd> 
<dt><b>-P</b></dt> 
<dd>Pass through Unicode rather than converting to ASCII escapes if the character is not converted to an ASCII character by a transformation such as diacritic stripping. Note that if this option is used the output may not be pure ASCII.</dd> 
<dt><b>-p</b></dt> 
<dd>Pure. Convert characters within the ASCII range except for space and newline as well as those above.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet. Do not chat unnecessarily while working.</dd> 
<dt><b>-s</b></dt> 
<dd>Convert space characters too. By default, they are left alone.</dd> 
<dt><b>-S &lt;Unicode:ASCII&gt;</b></dt> 
<dd>Define a custom substitution. The argument should consist of the Unicode codepoint to be replaced followed by the ASCII code of the character to be used as replacement, separated by a colon. If no ASCII code follows the colon, the specified Unicode character will be deleted. The code values may be in hexadecimal, octal, or decimal following the usual conventions (to be precise,those of <a href="/docs/linux/man/3-strtoul/">strtoul</a>(3)). This option may be repeated as many times as desired to define multiple substitutions.</dd> 
<dt><b>-v</b></dt> 
<dd>Print program version information and exit.</dd> 
<dt><b>-w</b></dt> 
<dd>Add a space after each converted item.</dd> 
<dt><b>-x</b></dt> 
<dd>Expand certain characters to multicharacter sequences. The characters affected are the same as those affected by the -y option. <br/> U+00A2 CENT SIGN -&gt; cent <br/> U+00A3 POUND SIGN -&gt; pound <br/> U+00A5 YEN SIGN -&gt; yen <br/> U+00A9 COPYRIGHT SYMBOL -&gt; (c) <br/> U+00AE REGISTERED SYMBOL -&gt; (R) <br/> U+00BC ONE QUARTER -&gt; 1/4 <br/> U+00BD ONE HALF -&gt; 1/2 <br/> U+00BE THREE QUARTERS -&gt; 3/4 <br/> U+00C6 CAPITAL LETTER ASH -&gt; AE <br/> U+00DF SMALL LETTER SHARP S -&gt; ss <br/> U+00E6 SMALL LETTER ASH -&gt; ae <br/> U+0132 LIGATURE IJ -&gt; IJ <br/> U+0133 LIGATURE ij -&gt; ij <br/> U+0152 LIGATURE OE -&gt; OE <br/> U+0153 LIGATURE oe -&gt; oe <br/> U+01F1 CAPITAL LETTER DZ -&gt; DZ <br/> U+01F2 MIXED LETTER Dz -&gt; Dz <br/> U+01F3 SMALL LETTER DZ -&gt; dz <br/> U+02A6 SMALL LETTER TS DIGRAPH -&gt; ts <br/> U+2026 HORIZONTAL ELLIPSIS -&gt; ... <br/> U+20AC EURO SIGN -&gt; euro <br/> U+2122 TRADEMARK SIGN -&gt; (tm) br U+22EF MIDLINE HORIZONTAL ELLIPSIS -&gt; ... <br/> U+2190 LEFTWARDS ARROW -&gt; &lt;- <br/> U+2192 RIGHTWARDS ARROW -&gt; -&gt; <br/> U+21D0 LEFTWARDS DOUBLE ARROW -&gt; &lt;= <br/> U+21D2 RIGHTWARDS DOUBLE ARROW -&gt; =&gt; <br/> U+FB00 LATIN SMALL LIGATURE FF -&gt; ff <br/> U+FB01 LATIN SMALL LIGATURE FI -&gt; fi <br/> U+FB02 LATIN SMALL LIGATURE FL -&gt; fl <br/> U+FB03 LATIN SMALL LIGATURE FFI -&gt; ffi <br/> U+FB04 LATIN SMALL LIGATURE FFL -&gt; ffl <br/> U+FB06 LATIN SMALL LIGATURE ST -&gt; st</dd> 
<dt><b>-y</b></dt> 
<dd>Convert certain characters having multi-character expansions to single-character ascii approximations instead (e.g. to maintain character-positioning). The characters affected are the same as those affected by the -x option. <br/> U+00A2 CENT SIGN -&gt; c <br/> U+00A3 POUND SIGN -&gt; # <br/> U+00A5 YEN SIGN -&gt; Y <br/> U+00A9 COPYRIGHT SYMBOL -&gt; C <br/> U+00AE REGISTERED SYMBOL -&gt; R <br/> U+00BC ONE QUARTER -&gt; - <br/> U+00BD ONE HALF -&gt; - <br/> U+00BE THREE QUARTERS -&gt; - <br/> U+00C6 CAPITAL LETTER ASH -&gt; A <br/> U+00DF SMALL LETTER SHARP S -&gt; s <br/> U+00E6 SMALL LETTER ASH -&gt; a <br/> U+0132 LIGATURE IJ -&gt; I <br/> U+0133 LIGATURE ij -&gt; i <br/> U+0152 LIGATURE OE -&gt; O <br/> U+0153 LIGATURE oe -&gt; o <br/> U+01F1 CAPITAL LETTER DZ -&gt; D <br/> U+01F2 MIXED LETTER Dz -&gt; D <br/> U+01F3 SMALL LETTER DZ -&gt; d <br/> U+02A6 SMALL LETTER TS DIGRAPH -&gt; t <br/> U+2026 HORIZONTAL ELLIPSIS -&gt; . <br/> U+20AC EURO SIGN -&gt; E <br/> U+22EF MIDLINE HORIZONTAL ELLIPSIS -&gt; . <br/> U+2190 LEFTWARDS ARROW -&gt; &lt; <br/> U+2192 RIGHTWARDS ARROW -&gt; &gt; <br/> U+21D0 LEFTWARDS DOUBLE ARROW -&gt; &lt; <br/> U+21D2 RIGHTWARDS DOUBLE ARROW -&gt; &gt;</dd> 
<dt><b>-Z &lt;format&gt;</b></dt> 
<dd>Generate output using the supplied format. The format specified will be used as the format string in a call to <a href="/docs/linux/man/3-printf/">printf</a>(3) with a single argument consisting of an unsigned long integer. For example, to obtain the same output as with the -U flag, the format would be: \u%04X.</dd>
</dl>
<p>If conversion of spaces is disabled (as it is by default), if space characters outside the ASCII range are encountered (U+3000 ideographic space, U+1351 Ethiopic word space, and U+1680 ogham space mark), they are replaced with the ASCII space character (0x20) so as to keep the output pure 7-bit ASCII.</p>
<p>Note that XML and XHTML numeric character entities are like those of HTML with two restrictions. First, in X(HT)ML the terminating semi-colon may not be omitted. Second, in X(HT)ML the &quot;x&quot; must be lower-case, while in HTML it may be either upper- or lower-case. We always generate the terminating semi-colon and use a lower-case &quot;x&quot;, so the option dubbed &quot;HTML&quot; produces valid XML and XHTML as well.</p>
 <h2>EXIT STATUS</h2>
<p>The following values are returned on exit:</p>

<dl> 
<dt>0 SUCCESS</dt> 
<dd>The input was successfully converted.  </dd> 
<dt>2 I/O ERROR</dt> 
<dd>A system error ocurred during input or output.  </dd> 
<dt>3 INFO</dt> 
<dd>The user requested information such as the version number or usage synopsis and this has been provided.  </dd> 
<dt>5 BAD OPTION</dt> 
<dd>An incorrect option flag was given on the command line.   </dd> 
<dt>8 BAD RECORD</dt> 
<dd>Ill-formed UTF-8 was detected in the input.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ascii2uni(1), Text::Unidecode</p>
 <h2>AUTHOR</h2>
<p>Bill Poser &lt;billposer@alum.mit.edu&gt;</p> <h2>LICENSE</h2>
<p>GNU General Public License</p>
