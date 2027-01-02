---
title: "unibetacode(5)"
name: "unibetacode"
section: "5"
letter: "u"
url: "/docs/linux/man/5-unibetacode/"
description: "unibetacode – Format for polytonic Beta Code files"
---

<p>unibetacode – Format for polytonic Beta Code files</p> <h2>SYNOPSIS</h2>
<pre><code>source_file.beta</code></pre><h2>DESCRIPTION</h2>
<p><b>Unibetacode</b> is an implementation of Beta Code, as adopted by the University of California, Irvine Thesaurus Linguae Graecae (TLG) Program and the Tufts University Perseus Project, among others. Beta Code provides a way of encoding polytonic Greek characters using plain ASCII characters. The <b>unibetacode</b> package contains three utility programs: <b>unibetaprep</b>(1) converts TLG-unique numeric codes to Unicode code points, <b>beta2uni</b>(1) converts a Beta Code file to UTF-8 Unicode, and <b>uni2beta</b>(1) converts a UTF-8 Unicode file to Beta Code. These programs can also process Coptic and some Hebrew, but historically the focus of Beta Code documents has been classical Greek. The package also contains <b>libunibetacode</b>, which provides functions for conversion between Beta Code and UTF-8 Unicode.</p>
<p>A Unicode <i>code point</i> is an assignment to a specific numeric value for glyphs and other entities in Unicode fonts. Throughout this document, Unicode code points are given by their Unicode numeric values in the form U+xxxx, where &quot;xxxx&quot; is a string of four hexadecimal digits representing a glyph in the Unicode Basic Multilingual Plane. This is the notational convention in The Unicode Standard and elsewhere.</p>
<p>Note: Thesaurus Linguae Graecae and TLG are registered trademarks of the University of California.</p> <h2>GENERAL PUNCTUATION</h2> <h3>PUNCTUATION COMMON TO ALL MODES</h3>
<p>Regardless of the language mode (Greek, Latin, Coptic, or Hebrew), several punctuation marks are retained as is between the input file and the output file. They are as follows:</p> <dl> 
<dt> <br/> .</dt> 
<dd>Full Stop (Period)</dd> 
<dt> <br/> ,</dt> 
<dd>Comma</dd> 
<dt> <br/> ?</dt> 
<dd>Question Mark (except in Greek mode, where it becomes a Combining Dot Below)</dd> 
<dt> <br/> !</dt> 
<dd>Exclamation Mark</dd> 
<dt> <br/> ;</dt> 
<dd>Semicolon / Greek Question Mark (see the Greek section below)</dd> 
<dt> <br/> [ ]</dt> 
<dd>Square Brackets</dd>
</dl> <h3>QUOTATION MARK STYLES</h3>
<p>The TLG Beta Code specification supports nine different styles of quotation mark. While support of different styles is beneficial, this complicates round-trip conversion from Beta Code to Unicode and back. This is further complicated by the same Unicode character being used as an opening quotation mark in one style and as a closing quotation mark in another style.</p>
<p><b>Double quotes</b> in the <b>unibetacode</b> package just use ASCII quotation marks in a Beta Code source file; the quotation style is determined by the language mode. This greatly simplifies round-trip conversion between Beta Code and a Unicode UTF-8 document. Double quotation marks must be balanced. The first quotation mark encountered will be interpreted as a left quotation mark for the chosen style, the second will be interpreted as a right quotation mark, and so on. Double quotation marks are converted as follows:</p> <dl> 
<dt> <br/> Greek, Coptic</dt> 
<dd>The opening double quotation mark is rendered as U+00AB, LEFT-POINTING DOUBLE ANGLE QUOTATION MARK. The closing double quotation mark is rendered as U+00BB, RIGHT-POINTING DOUBLE ANGLE QUOTATION MARK.</dd> 
<dt> <br/> Hebrew</dt> 
<dd>The opening double quotation mark is rendered as U+201E, DOUBLE LOW-9 QUOTATION MARK. The closing double quotation mark is rendered as U+201D, RIGHT DOUBLE QUOTATION MARK.</dd> 
<dt> <br/> Latin</dt> 
<dd>The opening double quotation mark is rendered as U+201C, LEFT DOUBLE QUOTATION MARK. The closing double quotation mark is rendered as U+201D, RIGHT DOUBLE QUOTATION MARK.</dd>
</dl> <p><b>Single quotes</b> are specified explicitly. For Latin and Hebrew, they are specified with a grave accent (U+0060) for an opening single quote and an apostrophe (U+0027) for a closing single quote. For Greek and Coptic, they are specified with a &quot;&lt;&quot; for an opening single quote and a &quot;&gt;&quot; for a closing single quote. The use of &quot;&lt;&quot; and &quot;&gt;&quot; for Greek and Coptic was a compromise so that an ASCII apostrophe in Greek mode would render as U+02BC, MODIFIER LETTER APOSTROPHE. As with double quotation marks, the rendering of these characters is dependent on the language mode. Single quotation marks are converted as follows:</p> <dl> 
<dt> <br/> Greek, Coptic</dt> 
<dd>The opening single quotation mark is rendered as U+2039, SINGLE LEFT-POINTING ANGLE QUOTATION MARK. The closing single quotation mark is rendered as U+203A, SINGLE RIGHT-POINTING ANGLE QUOTATION MARK.</dd> 
<dt> <br/> Hebrew</dt> 
<dd>The opening single quotation mark is rendered as U+201A, SINGLE LOW-9 QUOTATION MARK. The closing single quotation mark is rendered as U+2018, LEFT SINGLE QUOTATION MARK.</dd> 
<dt> <br/> Latin</dt> 
<dd>The opening single quotation mark is rendered as U+2018, LEFT SINGLE QUOTATION MARK. The closing single quotation mark is rendered as U+2019, RIGHT SINGLE QUOTATION MARK.</dd>
</dl> <h2>EXTENSIONS FOR ASCII AND UNICODE</h2>
<p>The <b>unibetacode</b> package includes two extensions to TLG Beta Code: one for efficiently inserting an ASCII string into text when not in Latin mode, and the other for inserting a Unicode code point in any language mode. These are described in the following two sub-sections.</p> <h3>ASCII STRING INSERTION</h3>
<p>An ASCII string can be enclosed in curly brackets when in a non-Latin language mode. The string will be output verbatim. This can be useful if a Greek text uses ASCII symbols, in order to produce a Greek document with an ASCII colon (':') rather than a Unicode &quot;GREEK ANO TELEIA&quot; character, U+0387. The format is as follows:</p> <dl> 
<dt> <br/> {<i>ASCII-string</i>}</dt> 

</dl> <p><i>This is an extension to standard Beta Code;</i> <i>the TLG specification assigns a different use to '{'.</i> By itself, the use of '{' not followed by a decimal number is deprecated in the TLG specification, so this should avoid some conflict. Curly brackets are not allowed in the string.</p> <h3>SPECIAL UNICODE CHARACTER INSERTION</h3>
<p>The original Beta Code specification lists many numeric codes for producing special symbols that today have become part of The Unicode Standard. In the future, it will likely be most beneficial if any specialized numeric codes for characters use Unicode code points rather than the historical TLG Beta Code numeric assignments.</p>
<p>The <b>unibetacode</b> package allows any Unicode code point to be specified in hexadecimal (which is how The Unicode Standard provides them) as a string inside an ASCII '{'...'}' escape sequence. The Unicode hexadecimal code point of one to six digits is preceded by &quot;\u&quot;, taking the form &quot;\u<i>x...x</i>&quot;. For example, strings such as</p> <dl> 
<dt> <br/> {\u3d8} or {\u3D8} or {\u03D8}</dt> 

</dl> <p>can be used to insert the Unicode character U+03D8, GREEK LETTER ARCHAIC KOPPA, which does not have an associated Beta Code letter assignment. Such Unicode code point strings can be mixed with other characters in the same string, as long as any character that follows the Unicode code point is not a hexadecimal digit of '0'-'9', 'A'-'F', or 'a'-'f'.</p> <h3>NUMERIC DIGITS</h3>
<p>The numeric digits '0' through '9' are simply entered as '0' through '9', respectively, in any language mode. The language modes are Coptic, Greek, Hebrew, and Latin. They are described in the following sections.</p> <h2>GREEK</h2> <h3>LETTERS</h3>
<p>Capital and small letters can take the same set of accent marks, but the order in which these are specified differs between capital and small.</p>
<p>Small letters are given in Beta Code in this order: (1) letter, (2) breathing marks, (3) accents, and (4) iota subscript. This follows the traditional typed appearance of small polytonic Greek letters, where breathing marks and then accent marks appear on top of the small letter, and iota subscripts appear below small long vowels.</p>
<p>Capital letters are given in Beta Code in this order: (1) asterisk (which denotes a Capital letter), (2) breathing marks, (3) accents, (4) letter, and (5) iota subscript. This follows the traditional typed appearance of capital polytonic Greek letters, where breathing marks and then accent marks appear to the left of the capital letter, and iota subscripts appear to the right of capital long vowels.</p>
<p>The letter mapping is as follows, in Greek alphabetical order. Letters can be capital or small; generally speaking, small is easier to read, so it is the default output from <b>uni2beta</b>(1):</p> <dl> 
<dt> <br/> *a or a</dt> 
<dd>Capital or Small Alpha, respectively</dd> 
<dt> <br/> *b or b</dt> 
<dd>Capital or Small Beta, resp.</dd> 
<dt> <br/> *g or g</dt> 
<dd>Capital or Small Gamma, resp.</dd> 
<dt> <br/> *d or d</dt> 
<dd>Capital or Small Delta, resp.</dd> 
<dt> <br/> *e or e</dt> 
<dd>Capital or Small Epsilon, resp.</dd> 
<dt> <br/> *z or z</dt> 
<dd>Capital or Small Zeta, resp.</dd> 
<dt> <br/> *h or h</dt> 
<dd>Capital or Small Eta, resp.</dd> 
<dt> <br/> *q or q</dt> 
<dd>Capital or Small Theta, resp.</dd> 
<dt> <br/> *i or i</dt> 
<dd>Capital or Small Iota, resp.</dd> 
<dt> <br/> *k or k</dt> 
<dd>Capital or Small Kappa, resp.</dd> 
<dt> <br/> *l or l</dt> 
<dd>Capital or Small Lambda, resp.</dd> 
<dt> <br/> *m or m</dt> 
<dd>Capital or Small Mu, resp.</dd> 
<dt> <br/> *n or n</dt> 
<dd>Capital or Small Nu, resp.</dd> 
<dt> <br/> *c or c</dt> 
<dd>Capital or Small Xi, resp.</dd> 
<dt> <br/> *o or o</dt> 
<dd>Capital or Small Omicron, resp.</dd> 
<dt> <br/> *p or p</dt> 
<dd>Capital or Small Pi, resp.</dd> 
<dt> <br/> *r or r</dt> 
<dd>Capital or Small Rho, resp.</dd> 
<dt> <br/> *s or s</dt> 
<dd>Capital or Small Sigma, resp. Note: a small &quot;s&quot; is interpreted as middle (medial) sigma or final sigma depending upon the context. To force one or the other, see the following two entries.</dd> 
<dt> <br/> s1</dt> 
<dd>Small Middle (Medial) Sigma</dd> 
<dt> <br/> s2 or j</dt> 
<dd>Small Final Sigma</dd> 
<dt> <br/> *s3 or s3</dt> 
<dd>Capital or Small Lunate Sigma, resp.</dd> 
<dt> <br/> *t or t</dt> 
<dd>Capital or Small Tau, resp.</dd> 
<dt> <br/> *u or u</dt> 
<dd>Capital or Small Upsilon, resp.</dd> 
<dt> <br/> *f or f</dt> 
<dd>Capital or Small Phi, resp.</dd> 
<dt> <br/> *x or x</dt> 
<dd>Capital or Small Chi, resp.</dd> 
<dt> <br/> *y or y</dt> 
<dd>Capital or Small Psi, resp.</dd> 
<dt> <br/> *w or w</dt> 
<dd>Capital or Small Omega, resp.</dd> 
<dt> <br/> *v or v</dt> 
<dd>Capital or Small Digamma, resp.</dd>
</dl> <p>Example: &quot;*to fws&quot;, &quot;the light&quot; (without accent marks). This could also be written as &quot;*TO FWS&quot;; both capital and small letters give the same conversion into UTF-8.</p> <h3>BREATHING MARKS AND ACCENTS</h3>
<p>These are the encodings of breathing marks and accents. In Beta Code (as in written Greek), breathing marks appear before accents.</p> <dl> 
<dt> <br/> )</dt> 
<dd>Smooth Breathing</dd> 
<dt> <br/> (</dt> 
<dd>Rough Breathing</dd> 
<dt> <br/> \</dt> 
<dd>Grave accent</dd> 
<dt> <br/> /</dt> 
<dd>Acute accent</dd> 
<dt> <br/> =</dt> 
<dd>Circumflex</dd> 
<dt> <br/> +</dt> 
<dd>Diaresis</dd> 
<dt> <br/> &amp;</dt> 
<dd>Macron</dd> 
<dt> <br/> ´</dt> 
<dd>Breve</dd> 
<dt> <br/> ?</dt> 
<dd>Combining Dot Below</dd>
</dl> <p>Example: &quot;*to\ fw=s&quot;, &quot;the light&quot;, with a grave accent, or <i>varia,</i> over the omicron and a circumflex accent, or <i>perispomeni,</i> over the omega. This could also be written as &quot;*TO\ FW=S&quot;. <b>N.B.:</b> Note that the case of the Latin letter does not matter for accent placement; it is only the case of the Greek letter that matters. Greek capital letters are encoded with a preceding asterisk, so in this example, &quot;O\&quot; and &quot;W=&quot; will appear as small UTF-8.</p> <h3>IOTA SUBSCRIPT</h3>
<p>The iota subscript is the last character written after a long vowel with which it appears, whether the letter is capital or small. It is denoted by a vertical bar:</p> <dl> 
<dt> <br/> |</dt> 
<dd>Iota subscript</dd>
</dl> <h3>GREEK PUNCTUATION</h3>
<p>These are the punctuation symbols that the <b>unibetacode</b> package supports:</p> <dl> 
<dt> <br/> .</dt> 
<dd>Period (<i>Teleia</i>)</dd> 
<dt> <br/> ,</dt> 
<dd>Comma</dd> 
<dt> <br/> :</dt> 
<dd>Middle Dot (<i>Ano Teleia</i>)</dd> 
<dt> <br/> ;</dt> 
<dd>Question Mark (<i>Epotematiko</i>)</dd> 
<dt> <br/> ´</dt> 
<dd>Apostrophe (<i>Apostrophos</i>)</dd> 
<dt> <br/> - (hyphen)</dt> 
<dd>Hyphen (<i>Pavla</i>)</dd> 
<dt> <br/> _ (underscore)</dt> 
<dd>Em Dash</dd> 
<dt> <br/> #</dt> 
<dd>Greek Number Sign</dd>
</dl> <h3>UNICODE GREEK</h3>
<p>The Greek Extended range of The Unicode Standard, U+1F00 - U+1FFF, contains 16 small and capital vowels that have identical representation in the Greek and Coptic range, U+0370 - U+03FF. These are vowels with an &quot;oxia&quot; (acute) accent in the Greek Extended range; they have equivalent glyphs with a &quot;tonos&quot; (acute) accent in the Greek and Coptic range. Because of this duplication, the use of these 16 Greek Extended glyphs is deprecated. <b>uni2beta</b>(1) will convert those 16 characters to Beta Code, but <b>beta2uni</b>(1) will convert the resulting Beta Code into characters in the Greek and Coptic range (U+0370 - U+03FF); it will <i>not</i> convert them back into Greek Extended glyphs. The default settings in the <b>libunibetacode</b> library <i>is</i> to employ these 16 deprecated Unicode code points, but that can be modified; see the <b>libunibetacode</b>(3) man page for details.</p>
<p>Also in the Greek Extended Unicode range, the TLG Project considers U+1FBF to be the equivalent of a smooth breathing mark, and <b>uni2beta</b>(1) will convert it as such.</p> <h2>LATIN (ASCII)</h2>
<p>To display ASCII characters, including the Latin letters 'A' through 'Z' and 'a' through 'z', begin with an ampersand ('&amp;') character. Switch back to Greek mode with a dollar sign ('$') character.</p>
<p>ASCII characters can also be surrounded with curly brackets; for example, &quot;{Here is some ASCII!}&quot;. This is non-standard though; the TLG specification uses '&amp;' and '$' to enter Latin and then switch back to Greek.</p>
<p>For efficiency, <b>beta2uni</b>(1) is conditioned to interpret sequences that look like accented Greek as accented Greek. Curly brackets can also be useful for overriding such interpretations. For example, if a document contained the text</p>

<p><br/> ...(this is an example)</p>
<p>The &quot;e)&quot; could be interpreted as a small epsilon with a smooth breathing mark above it. To break this behavior, type</p>

<p><br/> ...(this is an example{}) <i>or</i> ...(this is an example{)}</p>
<p>and the Unicode output from <b>beta2uni</b>(1) will appear as intended. This technique will appear familiar to TeX users.</p> <h2>COPTIC</h2>
<p>To display Coptic letters, begin with the character sequence &quot;&amp;100&quot;. Switch back to Greek mode with a dollar sign ('$') character. As with Greek Beta Code, capital Coptic letters in Beta Code begin with an asterisk ('*') and small Coptic letters do not.</p>
<p><i>Note that unlike in Greek mode, the Coptic Beta Code letters</i> <i>are case-sensitive.</i> In general, Coptic letters derived from Demotic use lowercase Beta Codes and map to the Greek and Coptic Unicode script in the range U+03E2 - U+03EF; the rest of the Coptic letters use uppercase Beta Codes and map to the separate Coptic Unicode script in the range U+2C80 - U+2C8D.</p>
<p>The encoding is as follows:</p> <dl> 
<dt> <br/> *A or A</dt> 
<dd>Capital or Small Alfa, respectively</dd> 
<dt> <br/> *B or B</dt> 
<dd>Capital or Small Vida, resp.</dd> 
<dt> <br/> *G or G</dt> 
<dd>Capital or Small Gamma, resp.</dd> 
<dt> <br/> *D or D</dt> 
<dd>Capital or Small Dalda, resp.</dd> 
<dt> <br/> *E or E</dt> 
<dd>Capital or Small Eie, resp.</dd> 
<dt> <br/> *V or V</dt> 
<dd>Capital or Small Sou, resp.</dd> 
<dt> <br/> *Z or Z</dt> 
<dd>Capital or Small Zata, resp.</dd> 
<dt> <br/> *H or H</dt> 
<dd>Capital or Small Hate, resp.</dd> 
<dt> <br/> *Q or Q</dt> 
<dd>Capital or Small Tethe, resp.</dd> 
<dt> <br/> *I or I</dt> 
<dd>Capital or Small Iauda, resp.</dd> 
<dt> <br/> *K or K</dt> 
<dd>Capital or Small Kapa, resp.</dd> 
<dt> <br/> *L or L</dt> 
<dd>Capital or Small Laula, resp.</dd> 
<dt> <br/> *M or M</dt> 
<dd>Capital or Small Mi, resp.</dd> 
<dt> <br/> *N or N</dt> 
<dd>Capital or Small Ni, resp.</dd> 
<dt> <br/> *C or C</dt> 
<dd>Capital or Small Ksi, resp.</dd> 
<dt> <br/> *O or O</dt> 
<dd>Capital or Small O, resp.</dd> 
<dt> <br/> *P or P</dt> 
<dd>Capital or Small Pi, resp.</dd> 
<dt> <br/> *R or R</dt> 
<dd>Capital or Small Ro, resp.</dd> 
<dt> <br/> *S or S</dt> 
<dd>Capital or Small Sima, resp.</dd> 
<dt> <br/> *T or T</dt> 
<dd>Capital or Small Tau, resp.</dd> 
<dt> <br/> *U or U</dt> 
<dd>Capital or Small Ua, resp.</dd> 
<dt> <br/> *F or F</dt> 
<dd>Capital or Small Fi, resp.</dd> 
<dt> <br/> *X or X</dt> 
<dd>Capital or Small Khi, resp.</dd> 
<dt> <br/> *Y or Y</dt> 
<dd>Capital or Small Psi, resp.</dd> 
<dt> <br/> *W or W</dt> 
<dd>Capital or Small Oou, resp.</dd> 
<dt> <br/> *s or s</dt> 
<dd>Capital or Small Shei, resp.</dd> 
<dt> <br/> *f or f</dt> 
<dd>Capital or Small Fei, resp.</dd> 
<dt> <br/> *k or k</dt> 
<dd>Capital or Small Khei, resp.</dd> 
<dt> <br/> *h or h</dt> 
<dd>Capital or Small Hori, resp.</dd> 
<dt> <br/> *j or j</dt> 
<dd>Capital or Small Gangia, resp.</dd> 
<dt> <br/> *g or g</dt> 
<dd>Capital or Small Shima, resp.</dd> 
<dt> <br/> *t or t</dt> 
<dd>Capital or Small Dei, resp.</dd> 
<dt> <br/> \</dt> 
<dd>Jinma (Grave) Accent</dd>
</dl> <p>Switch back to Greek mode by ending with a dollar sign ('$') character.</p> <h2>HEBREW</h2>
<p>The TLG specification only covers the basic Hebrew letters aleph through tav. These letters map to the Hebrew Unicode script in the range U+05D0 - U+05EA. Beta Codes are not defined in the specification for cantillation marks, Yiddish digraphs, etc.</p>
<p>To display Hebrew letters, begin with the character sequence &quot;&amp;300&quot;.</p>
<p><i>Note that unlike in Greek mode, the Hebrew Beta Codes are</i> <i>case-sensitive and they <b>never </b><i>begin with an</i></i> <i>asterisk ('*').</i></p>
<p>The encoding is as follows:</p> <dl> 
<dt>A</dt> 
<dd>Alef</dd> 
<dt>b</dt> 
<dd>Bet</dd> 
<dt>g</dt> 
<dd>Gimel</dd> 
<dt>d</dt> 
<dd>Dalet</dd> 
<dt>h</dt> 
<dd>He</dd> 
<dt>v</dt> 
<dd>Vav</dd> 
<dt>z</dt> 
<dd>Zayin</dd> 
<dt>H</dt> 
<dd>Het</dd> 
<dt>Q</dt> 
<dd>Tet</dd> 
<dt>y</dt> 
<dd>Yod</dd> 
<dt>k1</dt> 
<dd>Middle Kaf</dd> 
<dt>k2</dt> 
<dd>Final Kaf</dd> 
<dt>l</dt> 
<dd>Lamed</dd> 
<dt>m1</dt> 
<dd>Middle Mem</dd> 
<dt>m2</dt> 
<dd>Final Mem</dd> 
<dt>n1</dt> 
<dd>Middle Nun</dd> 
<dt>n2</dt> 
<dd>Final Nun</dd> 
<dt>S</dt> 
<dd>Samekh</dd> 
<dt>a</dt> 
<dd>Ayin</dd> 
<dt>p1</dt> 
<dd>Middle Pe</dd> 
<dt>p2</dt> 
<dd>Final Pe</dd> 
<dt>T1</dt> 
<dd>Middle Tsadi</dd> 
<dt>T2</dt> 
<dd>Final Tsadi</dd> 
<dt>q</dt> 
<dd>Qof</dd> 
<dt>r</dt> 
<dd>Resh</dd> 
<dt>s</dt> 
<dd>Shin</dd> 
<dt>t</dt> 
<dd>Tav</dd>
</dl> <p>Switch back to Greek mode with a dollar sign ('$') character.</p> <h2>SAMPLES</h2>
<p>The directory &quot;examples<i>&quot; in the source distribution contains</i> <i>samples with mappings from Beta Code to UTF-8 and vice versa.</i> <i>The &quot;genesis-1-1.beta</i>&quot; and &quot;genesis-1-1.utf8<i>&quot; files</i> <i>show the verse Genesis 1:1 in Koine Greek (from the</i> <i>Septuagint), Hebrew, and Bohairic Coptic in Beta Code</i> <i>and UTF-8, respectively.</i></p> <h2>SEE ALSO</h2>
<p><b>unibetaprep</b>(1), <b>beta2uni</b>(1), <b>uni2beta</b>(1), <b>libunibetacode</b>(3)</p> <h2>AUTHOR</h2>
<p>The <b>unibetacode</b> package was created by Paul Hardy.</p> <h2>LICENSE</h2>
<p>The <b>unibetacode</b> package is Copyright © 2018, 2019, 2020 Paul Hardy.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p> <h2>BUGS</h2>
<p>The format is very straightforward and no known bugs exist. However, Beta Code has been evolving for almost 50 years, especially since the advent of Unicode. As a result, many Beta Code-encoded documents exist in versions of the standard much older than the current version. This version also does not implement many numbered codes that are contained in the TLG Beta Code specification. There are no plans to support the TLG Beta Code formatting codes, as that is beyond the scope of Unicode.</p>
