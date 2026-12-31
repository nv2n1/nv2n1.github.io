---

title: "nkf(1)"
name: "nkf"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nkf/"
description: "nkf – Network Kanji Filter"
---

<p>nkf – Network Kanji Filter</p> <h2>SYNOPSIS</h2>
<pre><code>nkf [-butjnesliohrTVvwWJESZxXFfmMBOcdILg] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Nkf</b> is a yet another kanji code converter among networks, hosts and terminals. It converts input kanji code to designated kanji code such as ISO-2022-JP, Shift_JIS, EUC-JP, UTF-8, UTF-16 or UTF-32.</p>
<p>One of the most unique faculty of <b>nkf</b> is the guess of the input kanji encodings. It currently recognizes ISO-2022-JP, Shift_JIS, EUC-JP, UTF-8, UTF-16 and UTF-32. So users needn't set the input kanji code explicitly.</p>
<p>By default, X0201 kana is converted into X0208 kana. For X0201 kana, SO/SI, SSO and ESC-(-I methods are supported. For automatic code detection, nkf assumes no X0201 kana in Shift_JIS. To accept X0201 in Shift_JIS, use <b>-X</b>, <b>-x</b> or <b>-S</b>.</p>
<p>multiple options are specified as seprate strings, such as</p>

<pre>  print nkf('--ic=UTF8-MAC', '-w', $string), &quot;\n&quot;;
</pre>
<p>except the last arguments.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-J -S -E -W -W16 -W32 -j -s -e -w -w16 -w32</b></dt> 
<dd>Specify input and output encodings. Upper case is input. cf. --ic and --oc.</dd>
</dl> <dl> 
<dt><b>-J</b></dt> 
<dd>ISO-2022-JP (JIS code).</dd> 
<dt><b>-S</b></dt> 
<dd>Shift_JIS and JIS X 0201 kana. EUC-JP is recognized as X0201 kana. Without <b>-x</b> flag, JIS X 0201 Katakana (a.k.a.halfwidth kana) is converted into JIS X 0208. If you use Windows, see Windows-31J (CP932).</dd> 
<dt><b>-E</b></dt> 
<dd>EUC-JP.</dd> 
<dt><b>-W</b></dt> 
<dd>UTF-8N.</dd> 
<dt><b>-W16[BL][0]</b></dt> 
<dd>UTF-16. B or L gives whether Big Endian or Little Endian. 0 gives whther put BOM or not.</dd> 
<dt><b>-W32[BL][0]</b></dt> 
<dd>UTF-32. B or L gives whether Big Endian or Little Endian. 0 gives whther put BOM or not.</dd>
</dl> 
<dl> 
<dt><b>-b -u</b></dt> 
<dd>Output is buffered (DEFAULT), Output is unbuffered.</dd> 
<dt><b>-t</b></dt> 
<dd>No conversion.</dd> 
<dt><b>-i[@B]</b></dt> 
<dd>Specify the escape sequence for JIS X 0208.</dd>
</dl> <dl> 
<dt><b>-i@</b></dt> 
<dd>Use ESC ( @. (JIS X 0208-1978)</dd> 
<dt><b>-iB</b></dt> 
<dd>Use ESC ( B. (JIS X 0208-1983/1990 DEFAULT)</dd>
</dl> 
<dl> 
<dt><b>-o[BJ]</b></dt> 
<dd>Specify the escape sequence for US-ASCII/JIS X 0201 Roman. (DEFAULT B)</dd> 
<dt><b>-r</b></dt> 
<dd>{de/en}crypt ROT13/47</dd> 
<dt><b>-h[123] --hiragana --katakana --katakana-hiragana</b></dt> 

</dl> <dl> 
<dt><b>-h1 --hiragana</b></dt> 
<dd>Katakana to Hiragana conversion.</dd> 
<dt><b>-h2 --katakana</b></dt> 
<dd>Hiragana to Katakana conversion.</dd> 
<dt><b>-h3 --katakana-hiragana</b></dt> 
<dd>Katakana to Hiragana and Hiragana to Katakana conversion.</dd>
</dl> 
<dl> 
<dt><b>-T</b></dt> 
<dd>Text mode output (MS-DOS)</dd> 
<dt><b>-f[</b><b><i>m</i></b><b> [- </b><b><i>n</i></b><b>]]</b></dt> 
<dd>Folding on <i>m</i> length with <i>n</i> margin in a line. Without this option, fold length is 60 and fold margin is 10.</dd> 
<dt><b>-F</b></dt> 
<dd>New line preserving line folding.</dd> 
<dt><b>-Z[0-3]</b></dt> 
<dd>Convert X0208 alphabet (Fullwidth Alphabets) to ASCII.</dd>
</dl> <dl> 
<dt><b>-Z -Z0</b></dt> 
<dd>Convert X0208 alphabet to ASCII.</dd> 
<dt><b>-Z1</b></dt> 
<dd>Convert X0208 kankaku to single ASCII space.</dd> 
<dt><b>-Z2</b></dt> 
<dd>Convert X0208 kankaku to double ASCII spaces.</dd> 
<dt><b>-Z3</b></dt> 
<dd>Replacing fullwidth &gt;, &lt;, &quot;, &amp; into '&amp;gt;', '&amp;lt;', '&amp;quot;', '&amp;amp;' as in HTML.</dd>
</dl> 
<dl> 
<dt><b>-X -x</b></dt> 
<dd>With <b>-X</b> or without this option, X0201 is converted into X0208 Kana. With <b>-x</b>, try to preserve X0208 kana and do not convert X0201 kana to X0208. In JIS output, ESC-(-I is used. In EUC output, SS2 is used.</dd> 
<dt><b>-B[0-2]</b></dt> 
<dd>Assume broken JIS-Kanji input, which lost ESC. Useful when your site is using old B-News Nihongo patch.</dd>
</dl> <dl> 
<dt><b>-B1</b></dt> 
<dd>allows any chars after ESC-( or ESC-$.</dd> 
<dt><b>-B2</b></dt> 
<dd>force ASCII after NL.</dd>
</dl> 
<dl> 
<dt><b>-I</b></dt> 
<dd>Replacing non iso-2022-jp char into a geta character (substitute character in Japanese).</dd> 
<dt><b>-m[BQN0]</b></dt> 
<dd>MIME ISO-2022-JP/ISO8859-1 decode. (DEFAULT) To see ISO8859-1 (Latin-1) -l is necessary.</dd>
</dl> <dl> 
<dt><b>-mB</b></dt> 
<dd>Decode MIME base64 encoded stream. Remove header or other part before conversion.</dd> 
<dt><b>-mQ</b></dt> 
<dd>Decode MIME quoted stream. '_' in quoted stream is converted to space.</dd> 
<dt><b>-mN</b></dt> 
<dd>Non-strict decoding. It allows line break in the middle of the base64 encoding.</dd> 
<dt><b>-m0</b></dt> 
<dd>No MIME decode.</dd>
</dl> 
<dl> 
<dt><b>-M</b></dt> 
<dd>MIME encode. Header style. All ASCII code and control characters are intact.</dd>
</dl> <dl> 
<dt><b>-MB</b></dt> 
<dd>MIME encode Base64 stream. Kanji conversion is performed before encoding, so this cannot be used as a picture encoder.</dd> 
<dt><b>-MQ</b></dt> 
<dd>Perform quoted encoding.</dd>
</dl> 
<dl> 
<dt><b>-l</b></dt> 
<dd>Input and output code is ISO8859-1 (Latin-1) and ISO-2022-JP. <b>-s</b>, <b>-e</b> and <b>-x</b> are not compatible with this option.</dd> 
<dt><b>-L[uwm] -d -c</b></dt> 
<dd>Convert line breaks.</dd>
</dl> <dl> 
<dt><b>-Lu -d</b></dt> 
<dd>unix (LF)</dd> 
<dt><b>-Lw -c</b></dt> 
<dd>windows (CRLF)</dd> 
<dt><b>-Lm</b></dt> 
<dd>mac (CR) <p>Without this option, nkf doesn't convert line breaks.</p> </dd>
</dl> 
<dl> 
<dt><b>--fj --unix --mac --msdos --windows</b></dt> 
<dd>Convert for these systems.</dd> 
<dt><b>--jis --euc --sjis --mime --base64</b></dt> 
<dd>Convert to named code.</dd> 
<dt><b>--jis-input --euc-input --sjis-input --mime-input --base64-input</b></dt> 
<dd>Assume input system</dd> 
<dt><b>--ic=</b><b><i>input codeset</i></b><b> --oc=</b><b><i>output codeset</i></b><b></b></dt> 
<dd>Set the input or output codeset. NKF supports following codesets and those codeset names are case insensitive.</dd>
</dl> <dl> 
<dt>ISO-2022-JP</dt> 
<dd>a.k.a. RFC1468, 7bit JIS, JUNET</dd> 
<dt>EUC-JP (eucJP-nkf)</dt> 
<dd>a.k.a. AT&amp;T JIS, Japanese EUC, UJIS</dd> 
<dt>eucJP-ascii</dt> 
 
<dt>eucJP-ms</dt> 
 
<dt>CP51932</dt> 
<dd>Microsoft Version of EUC-JP.</dd> 
<dt>Shift_JIS</dt> 
<dd>a.k.a. SJIS, MS_Kanji</dd> 
<dt>Windows-31J</dt> 
<dd>a.k.a. CP932</dd> 
<dt>UTF-8</dt> 
<dd>same as UTF-8N</dd> 
<dt>UTF-8N</dt> 
<dd>UTF-8 without BOM</dd> 
<dt>UTF-8-BOM</dt> 
<dd>UTF-8 with BOM</dd> 
<dt>UTF8-MAC (input only)</dt> 
<dd>decomposed UTF-8</dd> 
<dt>UTF-16</dt> 
<dd>same as UTF-16BE</dd> 
<dt>UTF-16BE</dt> 
<dd>UTF-16 Big Endian without BOM</dd> 
<dt>UTF-16BE-BOM</dt> 
<dd>UTF-16 Big Endian with BOM</dd> 
<dt>UTF-16LE</dt> 
<dd>UTF-16 Little Endian without BOM</dd> 
<dt>UTF-16LE-BOM</dt> 
<dd>UTF-16 Little Endian with BOM</dd> 
<dt>UTF-32</dt> 
<dd>same as UTF-32BE</dd> 
<dt>UTF-32BE</dt> 
<dd>UTF-32 Big Endian without BOM</dd> 
<dt>UTF-32BE-BOM</dt> 
<dd>UTF-32 Big Endian with BOM</dd> 
<dt>UTF-32LE</dt> 
<dd>UTF-32 Little Endian without BOM</dd> 
<dt>UTF-32LE-BOM</dt> 
<dd>UTF-32 Little Endian with BOM</dd>
</dl> 
<dl> 
<dt><b>--fb-{skip, html, xml, perl, java, subchar}</b></dt> 
<dd>Specify the way that nkf handles unassigned characters. Without this option, --fb-skip is assumed.</dd> 
<dt><b>--prefix=</b><b><i>escape character</i></b><b></b><b><i>target character</i></b><b>..</b></dt> 
<dd>When nkf converts to Shift_JIS, nkf adds a specified escape character to specified 2nd byte of Shift_JIS characters. 1st byte of argument is the escape character and following bytes are target characters.</dd> 
<dt><b>--no-cp932ext</b></dt> 
<dd>Handle the characters extended in CP932 as unassigned characters.</dd> 
<dt><b>--no-best-fit-chars</b></dt> 
<dd>When Unicode to Encoded byte conversion, don't convert characters which is not round trip safe. When Unicode to Unicode conversion, with this and -x option, nkf can be used as UTF converter. (In other words, without this and -x option, nkf doesn't save some characters) <p>When nkf converts strings that related to path, you should use this option.</p> </dd> 
<dt><b>--cap-input</b></dt> 
<dd>Decode hex encoded characters.</dd> 
<dt><b>--url-input</b></dt> 
<dd>Unescape percent escaped characters.</dd> 
<dt><b>--numchar-input</b></dt> 
<dd>Decode character reference, such as &quot;&amp;#....;&quot;.</dd> 
<dt><b>--in-place[=</b><i>SUFFIX</i><b>]</b> <b>--overwrite[=</b><i>SUFFIX</i><b>]</b></dt> 
<dd>Overwrite <b>original</b> listed files by filtered result. <p><b>Note</b> --overwrite preserves timestamps of original files.</p> </dd> 
<dt><b>--guess=[12]</b></dt> 
<dd>Print guessed encoding and newline. (2 is default, 1 is only encoding)</dd> 
<dt><b>--help</b></dt> 
<dd>Print nkf's help.</dd> 
<dt><b>--version</b></dt> 
<dd>Print nkf's version.</dd> 
<dt><b>--</b></dt> 
<dd>Ignore rest of -option.</dd>
</dl> <h2>AUTHOR</h2>
<p>Copyright (c) 1987, Fujitsu LTD. (Itaru ICHIKAWA).</p>
<p>Copyright (c) 1996-2018, The nkf Project.</p>
