---
title: "Unicode::Japanese(3)"
name: "unicode-japanese"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-japanese/"
description: "Unicode::Japanese – Convert encoding of japanese text"
---

<p>Unicode::Japanese – Convert encoding of japanese text</p> <h2>SYNOPSIS</h2>
<pre><code> use Unicode::Japanese;
 use Unicode::Japanese qw(unijp);
 
 # convert utf8 -&gt; sjis
 
 print Unicode::Japanese-&gt;new($str)-&gt;sjis;
 print unijp($str)-&gt;sjis; # same as above.
 
 # convert sjis -&gt; utf8
 
 print Unicode::Japanese-&gt;new($str,'sjis')-&gt;get;
 
 # convert sjis (imode_EMOJI) -&gt; utf8
 
 print Unicode::Japanese-&gt;new($str,'sjis-imode')-&gt;get;
 
 # convert zenkaku (utf8) -&gt; hankaku (utf8)
 
 print Unicode::Japanese-&gt;new($str)-&gt;z2h-&gt;get;</code></pre><h2>DESCRIPTION</h2>
<p>The Unicode::Japanese module converts encoding of japanese text from one encoding to another.</p> <h3>FEATURES</h3>
<ul> <li>An instance of Unicode::Japanese internally holds a string in UTF-8.</li> <li>This module is implemented in two ways: XS and pure perl. If efficiency is important for you, you should build and install the XS module. If you don't want to, or if you can't build the XS module, you may use the pure perl module instead. In that case, only you have to do is to copy Japanese.pm into somewhere in @INC.</li> <li>This module can convert characters from zenkaku (full-width) form to hankaku (half-width) form, and vice versa. Conversion between hiragana (one of two sets of japanese phonetical alphabet) and katakana (another set of japanese phonetical alphabet) is also supported.</li> <li>This module has mapping tables for emoji (graphic characters) defined by various japanese mobile phones; DoCoMo i-mode, ASTEL dot-i and J-PHONE J-Sky. Those letters are mapped on Unicode Private Use Area so unicode strings it outputs are still valid even if they contain emoji, and you can safely pass them to other software that can handle Unicode.</li> <li>This module can map some emoji from one set to another. Different mobile phones define different sets of emoji, so mapping each other is not always possible. But since some emoji exist in two or more sets with similar appearance, this module considers those emoji to be the same.</li> <li>This module uses the mapping table for MS-CP932 instead of the standard Shift_JIS. The Shift_JIS encoding used by MS-Windows (MS-SJIS/MS-CP932) slightly differs from the standard.</li> <li>When the module converts strings from Unicode to Shift_JIS, EUC-JP or ISO-2022-JP, unicode letters which can't be represented in those encodings will be encoded in &quot;&amp;#dddd;&quot; form (decimal character reference). Note, however, that letters in Unicode Private Use Area will be replaced with '?' mark ('QUESTION MARK'; U+003F) instead of being encoded. In addition, encoding to character sets for mobile phones makes every unrepresentable letters being '?' mark.</li> <li>On perl-5.8.0 or later, this module handles the UTF-8 flag: the method <b>utf8()</b> returns UTF-8 <i>byte</i> string, and the method <b>getu()</b> returns UTF-8 <i>character</i> string. <p>Currently the method <b>get()</b> returns UTF-8 <i>byte</i> string but this behavior may be changed in the future.</p> <p>Methods like <b>sjis()</b>, <b>jis()</b>, <b>utf8()</b>, and such like return <i>byte</i> string. <b>new()</b>, <b>set()</b>, <b>getcode()</b> methods just ignore the UTF-8 flag of strings they take.</p> </li>
</ul> <h2>REQUIREMENT</h2>
<ul> <li>perl 5.10.x, 5.8.x, etc. (5.004 and later)</li> <li>(optional) C Compiler. This module supports both XS and Pure Perl. If you have no C Compilers, Unicode::Japanese will be installed as Pure Perl module.</li> <li>(optional) Test.pm and Test::More for testing.</li>
</ul>
<p>No other modules are required at run time.</p> <h2>METHODS</h2>
<dl> 
<dt>$s = Unicode::Japanese-&gt;new($str [, $icode [, $encode]])</dt> 
<dd>Create a new instance of Unicode::Japanese. <p>Any given parameters will be internally passed to the method &quot;set&quot;().</p> </dd> 
<dt>$s = unijp($str [, $icode [, $encode]])</dt> 
<dd>Same as Unicode::Jananese-&gt;new(...).</dd> 
<dt>$s-&gt;set($str [, $icode [, $encode]])</dt> 

</dl> <dl> 
<dt>$str: string</dt> 
 
<dt>$icode: optional character encoding (default: 'utf8')</dt> 
 
<dt>$encode: optional binary encoding (default: no binary encodings are assumed)</dt> 

</dl> <p>Store a string into the instance.</p>
<p>Possible character encodings are:</p>

<pre> auto
 utf8 ucs2 ucs4
 utf16-be utf16-le utf16
 utf32-be utf32-le utf32
 sjis cp932 euc euc-jp jis
 sjis-imode sjis-imode1 sjis-imode2
 utf8-imode utf8-imode1 utf8-imode2
 sjis-doti sjis-doti1
 sjis-jsky sjis-jsky1 sjis-jsky2
 jis-jsky  jis-jsky1  jis-jsky2
 utf8-jsky utf8-jsky1 utf8-jsky2
 sjis-au sjis-au1 sjis-au2
 jis-au  jis-au1  jis-au2
 sjis-icon-au sjis-icon-au1 sjis-icon-au2
 euc-icon-au  euc-icon-au1  euc-icon-au2
 jis-icon-au  jis-icon-au1  jis-icon-au2
 utf8-icon-au utf8-icon-au1 utf8-icon-au2
 ascii binary
</pre>
<p>(see also &quot;SUPPORTED ENCODINGS&quot;.)</p>
<p>If you want the Unicode::Japanese detect the character encoding of string, you must explicitly specify 'auto' as the second argument. In that case, the given string will be passed to the method <b>getcode()</b> to guess the encoding.</p>
<p>For binary encodings, only 'base64' is currently supported. If you specify 'base64' as the third argument, the given string will be decoded using Base64 decoder.</p>
<p>Specify 'binary' as the second argument if you want your string to be stored without modification.</p>
<p>When you specify 'sjis-imode' or 'sjis-doti' as the character encoding, any occurences of '&amp;#dddd;' (decimal character reference) in the string will be interpreted and decoded as code point of emoji, just like emoji implanted into the string in binary form.</p>
<p>Since encoded forms of strings in various encodings are not clearly distinctive to each other, it is not always certainly possible to detect what encoding is used for a given string.</p>
<p>When a given string is possibly interpreted as both Shift_JIS and UTF-8 string, this module considers such a string to be encoded in Shift_JIS. And if the encoding is not distinguishable between 'sjis-au' and 'sjis-doti', this module considers it 'sjis-au'.</p> <dl> 
<dt>$str = $s-&gt;get</dt> 

</dl> <dl> 
<dt>$str: string (UTF-8)</dt> 

</dl> <p>Get the internal string in UTF-8.</p>
<p>This method currently returns a byte string (whose UTF-8 flag is turned off), but this behavior may be changed in the future.</p>
<p>If you absolutely want a byte string, you should use the method <b>utf8()</b> instead. And if you want a character string (whose UTF-8 flag is turned on), you have to use the method <b>getu()</b>.</p> <dl> 
<dt>$str = $s-&gt;getu</dt> 

</dl> <dl> 
<dt>$str: string (UTF-8)</dt> 

</dl> <p>Get the internal string in UTF-8.</p>
<p>On perl-5.8.0 or later, this method returns a character string with its UTF-8 flag turned on.</p> <dl> 
<dt>$code = $s-&gt;getcode($str)</dt> 

</dl> <dl> 
<dt>$str: string</dt> 
 
<dt>$code: name of character encoding</dt> 

</dl> <p>Detect the character encoding of given string.</p>
<p>Note that this method, exceptionaly, doesn't deal with the internal string of an instance.</p>
<p>To guess the encoding, the following algorithm is used:</p>
<p>(For pure perl implementation)</p>
<dl> 
<dt>1.</dt> 
<dd>If the string has an UTF-32 BOM, its encoding is 'utf32'.</dd> 
<dt>2.</dt> 
<dd>If it has an UTF-16 BOM, its encoding is 'utf16'.</dd> 
<dt>3.</dt> 
<dd>If it is valid for UTF-32BE, its encoding is 'utf32-be'.</dd> 
<dt>4.</dt> 
<dd>If it is valid for UTF-32LE, its encoding is 'utf32-le'.</dd> 
<dt>5.</dt> 
<dd>If it contains no ESC characters or bytes whose eighth bit is on, its encoding is 'ascii'. Every ASCII control characters (0x00-0x1F and 0x7F) except ESC (0x1B) are considered to be in the range of 'ascii'.</dd> 
<dt>6.</dt> 
<dd>If it contains escape sequences of ISO-2022-JP, its encoding is 'jis'.</dd> 
<dt>7.</dt> 
<dd>If it contains any emoji defined for J-PHONE, its encoding is 'sjis-jsky'.</dd> 
<dt>8.</dt> 
<dd>If it is valid for EUC-JP, its encoding is 'euc'.</dd> 
<dt>9.</dt> 
<dd>If it is valid for Shift_JIS, its encoding is 'sjis'.</dd> 
<dt>10.</dt> 
<dd>If it contains any emoji defined for au, and everything else is valid for Shift_JIS, its encoding is 'sjis-au'.</dd> 
<dt>11.</dt> 
<dd>If it contains any emoji defined for i-mode, and everything else is valid for Shift_JIS, its encoding is 'sjis-imode'.</dd> 
<dt>12.</dt> 
<dd>If it contains any emoji defined for dot-i, and everything else is valid for Shift_JIS, its encoding is 'sjis-doti'.</dd> 
<dt>13.</dt> 
<dd>If it is valid for UTF-8, its encoding is 'utf8'.</dd> 
<dt>14.</dt> 
<dd>If no conditions above are fulfilled, its encoding is 'unknown'.</dd>
</dl> <p>(For XS implementation)</p>
<dl> 
<dt>1.</dt> 
<dd>If the string has an UTF-32 BOM, its encoding is 'utf32'.</dd> 
<dt>2.</dt> 
<dd>If it has an UTF-16 BOM, its encoding is 'utf16'.</dd> 
<dt>3.</dt> 
<dd>Find all possible encodings that might have been applied to the string from the following: <p>ascii / euc / sjis / jis / utf8 / utf32-be / utf32-le / sjis-jsky / sjis-imode / sjis-au / sjis-doti</p> </dd> 
<dt>4.</dt> 
<dd>If any encodings have been found possible, this module picks out one encoding having the highest priority among them. The priority order is as follows: <p>utf32-be / utf32-le / ascii / jis / euc / sjis / sjis-jsky / sjis-imode / sjis-au / sjis-doti / utf8</p> </dd> 
<dt>5.</dt> 
<dd>If no conditions above are fulfilled, its encoding is 'unknown'.</dd>
</dl> <p>Pay attention to the following pitfalls in the above algorithm:</p>
<ul> <li>UTF-8 strings might be accidentally considered to be encoded in Shift_JIS.</li> <li>UCS-2 strings (sequence of raw UCS-2 letters in big-endian; each letters has always 2 bytes) can't be detected because they look like nothing but sequences of random bytes whose length is an even number.</li> <li>UTF-16 strings must have BOM to be detected.</li> <li>Emoji are only be recognized if they are implanted into the string in binary form. If they are described in '&amp;#dddd;' form, they aren't considered to be emoji.</li>
</ul> <p>Since the XS and pure perl implementations use different algorithms to guess encoding, they may guess differently for the same string. Especially, the pure perl implementation finds Shift_JIS strings containing ESC character (0x1B) to be actually encoded in Shift_JIS but XS implementation doesn't. This is because such strings can hardly be distinguished from 'sjis-jsky'. In addition, EUC-JP strings containing ESC character are also rejected for the same reason.</p> <dl> 
<dt>$code = $s-&gt;getcodelist($str)</dt> 

</dl> <dl> 
<dt>$str: string</dt> 
 
<dt>$code: name of character encodings</dt> 

</dl> <p>Detect the character encoding of given string.</p>
<p>Unlike the method <b>getcode()</b>, <b>getcodelist()</b> returns a list of possible encodings.</p> <dl> 
<dt>$str = $s-&gt;conv($ocode, $encode)</dt> 

</dl> <dl> 
<dt>$ocode: character encoding (possible encodings are:)</dt> 
<dd> <pre> utf8 ucs2 ucs4 utf16
 sjis cp932 euc euc-jp jis
 sjis-imode sjis-imode1 sjis-imode2
 utf8-imode utf8-imode1 utf8-imode2
 sjis-doti sjis-doti1
 sjis-jsky sjis-jsky1 sjis-jsky2
 jis-jsky  jis-jsky1  jis-jsky2
 utf8-jsky utf8-jsky1 utf8-jsky2
 sjis-au sjis-au1 sjis-au2
 jis-au  jis-au1  jis-au2
 sjis-icon-au sjis-icon-au1 sjis-icon-au2
 euc-icon-au  euc-icon-au1  euc-icon-au2
 jis-icon-au  jis-icon-au1  jis-icon-au2
 utf8-icon-au utf8-icon-au1 utf8-icon-au2
 binary
    </pre> <p>(see also &quot;SUPPORTED ENCODINGS&quot;.)</p> <p>Some encodings for mobile phones have a trailing digit like 'sjis-au2'. Those digits represent the version number of encodings. Such encodings have a variant with no trailing digits, like 'sjis-au', which is the same as the latest version among its variants.</p> </dd> 
<dt>$encode: optional binary encoding</dt> 
 
<dt>$str: string</dt> 

</dl> <p>Get the internal string of instance with encoding it using a given character encoding method.</p>
<p>If you want the resulting string to be encoded in Base64, specify 'base64' as the second argument.</p>
<p>On perl-5.8.0 or later, the UTF-8 flag of resulting string is turned off even if you specify 'utf8' to the first argument.</p> <dl> 
<dt>$s-&gt;tag2bin</dt> 
<dd>Interpret decimal character references (&amp;#dddd;) in the instance, and replaces them with single characters they represent.</dd> 
<dt>$s-&gt;z2h</dt> 
<dd>Replace zenkaku (full-width) letters in the instance with hankaku (half-width) letters.</dd> 
<dt>$s-&gt;h2z</dt> 
<dd>Replace hankaku (half-width) letters in the instance with zenkaku (full-width) letters.</dd> 
<dt>$s-&gt;hira2kata</dt> 
<dd>Replace any hiragana in the instance with katakana.</dd> 
<dt>$s-&gt;kata2hira</dt> 
<dd>Replace any katakana in the instance with hiragana.</dd> 
<dt>$str = $s-&gt;jis</dt> 
<dd>$str: byte string in ISO-2022-JP <p>Get the internal string of instance with encoding it in ISO-2022-JP.</p> </dd> 
<dt>$str = $s-&gt;euc</dt> 
<dd>$str: byte string in EUC-JP <p>Get the internal string of instance with encoding it in EUC-JP.</p> </dd> 
<dt>$str = $s-&gt;utf8</dt> 
<dd>$str: byte string in UTF-8 <p>Get the internal UTF-8 string of instance.</p> <p>On perl-5.8.0 or later, the UTF-8 flag of resulting string is turned off.</p> </dd> 
<dt>$str = $s-&gt;ucs2</dt> 
<dd>$str: byte string in UCS-2 <p>Get the internal string of instance as a sequence of raw UCS-2 letters in big-endian. Note that this is different from UTF-16BE as raw UCS-2 sequence has no concept of surrogate pair.</p> </dd> 
<dt>$str = $s-&gt;ucs4</dt> 
<dd>$str: byte string in UCS-4 <p>Get the internal string of instance as a sequence of raw UCS-4 letters in big-endian. This is practically the same as UTF-32BE.</p> </dd> 
<dt>$str = $s-&gt;utf16</dt> 
<dd>$str: byte string in UTF-16 <p>Get the insternal string of instance with encoding it in UTF-16 in big-endian with no BOM prepended.</p> </dd> 
<dt>$str = $s-&gt;sjis</dt> 
<dd>$str: byte string in Shift_JIS <p>Get the internal string of instance with encoding it in Shift_JIS (MS-SJIS / MS-CP932).</p> </dd> 
<dt>$str = $s-&gt;sjis_imode</dt> 
<dd>$str: byte string in 'sjis-imode' <p>Get the internal string of instance with encoding it in 'sjis-imode'.</p> </dd> 
<dt>$str = $s-&gt;sjis_imode1</dt> 
<dd>$str: byte string in 'sjis-imode1' <p>Get the internal string of instance with encoding it in 'sjis-imode1'.</p> </dd> 
<dt>$str = $s-&gt;sjis_imode2</dt> 
<dd>$str: byte string in 'sjis-imode2' <p>Get the internal string of instance with encoding it in 'sjis-imode2'.</p> </dd> 
<dt>$str = $s-&gt;sjis_doti</dt> 
<dd>$str: byte string in 'sjis-doti' <p>Get the internal string of instance with encoding it in 'sjis-doti'.</p> </dd> 
<dt>$str = $s-&gt;sjis_jsky</dt> 
<dd>$str: byte string in 'sjis-jsky' <p>Get the internal string of instance with encoding it in 'sjis-jsky'.</p> </dd> 
<dt>$str = $s-&gt;sjis_jsky1</dt> 
<dd>$str: byte string in 'sjis-jsky1' <p>Get the internal string of instance with encoding it in 'sjis-jsky1'.</p> </dd> 
<dt>$str = $s-&gt;sjis_jsky</dt> 
<dd>$str: byte string in 'sjis-jsky' <p>Get the internal string of instance with encoding it in 'sjis-jsky'.</p> </dd> 
<dt>$str = $s-&gt;sjis_icon_au</dt> 
<dd>$str: byte string in 'sjis-icon-au' <p>Get the internal string of instance with encoding it in 'sjis-icon-au'.</p> </dd> 
<dt>$str_arrayref = $s-&gt;strcut($len)</dt> 

</dl> <dl> 
<dt>$len: maximum length of each chunks (in number of full-width characters)</dt> 
 
<dt>$str_arrayref: reference to array of strings</dt> 

</dl> <p>Split the internal string of instance into chunks of a given length.</p>
<p>On perl-5.8.0 or later, UTF-8 flags of each chunks are turned on.</p> <dl> 
<dt>$len = $s-&gt;strlen</dt> 
<dd>$len: character width of the internal string <p>Calculate the character width of the internal string. Half-width characters have width of one unit, and full-width characters have width of two units.</p> </dd> 
<dt>$s-&gt;join_csv(@values);</dt> 
<dd>@values: array of strings <p>Build a line of CSV from the arguments, and store it into the instance. The resulting line has a trailing line break (&quot;\n&quot;).</p> </dd> 
<dt>@values = $s-&gt;split_csv;</dt> 
<dd>@values: array of strings <p>Parse a line of CSV in the instance and return each columns. The line will be <b>chomp()</b>ed before getting parsed.</p> <p>If the internal string was decoded from 'binary' encoding (see methods <b>new()</b> and <b>set()</b>), the UTF-8 flags of the resulting array of strings are turned off. Otherwise the flags are turned on.</p> </dd>
</dl> <h2>SUPPORTED ENCODINGS</h2>
<pre> +---------------+----+-----+-------+
 |encoding       | in | out | guess |
 +---------------+----+-----+-------+
 |auto           : OK : --  | ----- |
 +---------------+----+-----+-------+
 |utf8           : OK : OK  | OK    |
 |ucs2           : OK : OK  | ----- |
 |ucs4           : OK : OK  | ----- |
 |utf16-be       : OK : --  | ----- |
 |utf16-le       : OK : --  | ----- |
 |utf16          : OK : OK  | OK(#) |
 |utf32-be       : OK : --  | OK    |
 |utf32-le       : OK : --  | OK    |
 |utf32          : OK : --  | OK(#) |
 +---------------+----+-----+-------+
 |sjis           : OK : OK  | OK    |
 |cp932          : OK : OK  | ----- |
 |euc            : OK : OK  | OK    |
 |euc-jp         : OK : OK  | ----- |
 |jis            : OK : OK  | OK    |
 +---------------+----+-----+-------+
 |sjis-imode     : OK : OK  | OK    |
 |sjis-imode1    : OK : OK  | ----- |
 |sjis-imode2    : OK : OK  | ----- |
 |utf8-imode     : OK : OK  | ----- |
 |utf8-imode1    : OK : OK  | ----- |
 |utf8-imode2    : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |sjis-doti      : OK : OK  | OK    |
 |sjis-doti1     : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |sjis-jsky      : OK : OK  | OK    |
 |sjis-jsky1     : OK : OK  | ----- |
 |sjis-jsky2     : OK : OK  | ----- |
 |jis-jsky       : OK : OK  | ----- |
 |jis-jsky1      : OK : OK  | ----- |
 |jis-jsky2      : OK : OK  | ----- |
 |utf8-jsky      : OK : OK  | ----- |
 |utf8-jsky1     : OK : OK  | ----- |
 |utf8-jsky2     : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |sjis-au        : OK : OK  | OK    |
 |sjis-au1       : OK : OK  | ----- |
 |sjis-au2       : OK : OK  | ----- |
 |jis-au         : OK : OK  | ----- |
 |jis-au1        : OK : OK  | ----- |
 |jis-au2        : OK : OK  | ----- |
 |sjis-icon-au   : OK : OK  | ----- |
 |sjis-icon-au1  : OK : OK  | ----- |
 |sjis-icon-au2  : OK : OK  | ----- |
 |euc-icon-au    : OK : OK  | ----- |
 |euc-icon-au1   : OK : OK  | ----- |
 |euc-icon-au2   : OK : OK  | ----- |
 |jis-icon-au    : OK : OK  | ----- |
 |jis-icon-au1   : OK : OK  | ----- |
 |jis-icon-au2   : OK : OK  | ----- |
 |utf8-icon-au   : OK : OK  | ----- |
 |utf8-icon-au1  : OK : OK  | ----- |
 |utf8-icon-au2  : OK : OK  | ----- |
 +---------------+----+-----+-------+
 |ascii          : OK : --  | OK    |
 |binary         : OK : OK  | ----- |
 +---------------+----+-----+-------+
 (#): guessed when it has bom.
</pre> <h3>GUESSING ORDER</h3>
<pre> 1.  utf32 (#)
 2.  utf16 (#)
 3.  utf32-be
 4.  utf32-le
 5.  ascii
 6.  jis
 7.  sjis-jsky (pp)
 8.  euc
 9.  sjis
 10. sjis-jsky (xs)
 11. sjis-au
 12. sjis-imode
 13. sjis-doti
 14. utf8
 15. unknown
</pre> <h2>DESCRIPTION OF UNICODE MAPPING</h2>
<p>Transcoding between Unicode encodings and other ones is performed as below:</p>
<dl> 
<dt>Shift_JIS</dt> 
<dd>This module uses the mapping table of MS-CP932. <p>&lt;ftp://ftp.unicode.org/Public/MAPPINGS/VENDORS/MICSFT/WINDOWS/CP932.TXT&gt;</p> <p>When the module tries to convert Unicode string to Shift_JIS, it represents most letters which isn't available in Shift_JIS as decimal character reference ('&amp;#dddd;'). There is one exception to this: every graphic characters for mobile phones are replaced with '?' mark.</p> <p>For variants of Shift_JIS defined for mobile phones, every unrepresentable characters are replaced with '?' mark unlike the plain Shift_JIS.</p> </dd> 
<dt>EUC-JP/ISO-2022-JP</dt> 
<dd>This module doesn't directly convert Unicode string from/to EUC-JP or ISO-2022-JP: it once converts from/to Shift_JIS and then do the rest translation. So characters which aren't available in the Shift_JIS can not be properly translated.</dd> 
<dt>DoCoMo i-mode</dt> 
<dd>This module maps emoji in the range of F800 - F9FF to U+0FF800 - U+0FF9FF.</dd> 
<dt>ASTEL dot-i</dt> 
<dd>This module maps emoji in the range of F000 - F4FF to U+0FF000 - U+0FF4FF.</dd> 
<dt>J-PHONE J-SKY</dt> 
<dd>The encoding method defined by J-SKY is as follows: first an escape sequence &quot;\e\$&quot; comes to indicate the beginning of emoji, then the first byte of an emoji comes next, then the second bytes of at least one emoji comes next, then &quot;\x0f&quot; comes last to indicate the end of emoji. If a string contains a series of emoji whose first bytes are identical, such sequence can be compressed by cascading second bytes of them to the single first byte. <p>This module considers a pair of those first and second bytes to be one letter, and map them from 4500 - 47FF to U+0FFB00 - U+0FFDFF.</p> <p>When the module encodes J-SKY emoji, it performs the compression automatically.</p> </dd> 
<dt>AU</dt> 
<dd>This module maps AU emoji to U+0FF500 - U+0FF6FF.</dd>
</dl> <h2>PurePerl mode</h2>
<pre>   use Unicode::Japanese qw(PurePerl);
</pre>
<p>If you want to explicitly take the pure perl implementation, pass 'PurePerl' to the argument of the &quot;use&quot; statement.</p> <h2>BUGS</h2>
<p>Please report bugs and requests to &quot;bug-unicode-japanese at rt.cpan.org&quot; or &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Unicode-Japanese&gt;. If you report them to the web interface, any progress to your report will be automatically sent back to you.</p>
<ul> <li>This module doesn't directly convert Unicode string from/to EUC-JP or ISO-2022-JP: it once converts from/to Shift_JIS and then do the rest translation. So characters which aren't available in the Shift_JIS can not be properly translated.</li> <li>The XS implementation of <b>getcode()</b> fails to detect the encoding when the given string contains \e while its encoding is EUC-JP or Shift_JIS.</li> <li>Japanese.pm is composed of textual perl script and binary character conversion table. If you transfer it on FTP using ASCII mode, the file will collapse.</li>
</ul> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc Unicode::Japanese
</pre>
<p>You can find more information at:</p>
<ul> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Unicode-Japanese&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Unicode-Japanese&gt;</p> </li> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Unicode-Japanese&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Unicode-Japanese&gt;</p> </li>
</ul> <h2>CREDITS</h2>
<p>Thanks very much to:</p>
<p>NAKAYAMA Nao</p>
<p>SUGIURA Tatsuki &amp; Debian JP Project</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2001-2008 SANO Taku (SAWATARI Mikage) and YAMASHINA Hio, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
