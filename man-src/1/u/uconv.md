---

title: "uconv(1)"
name: "uconv"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uconv/"
description: "uconv – convert data from one encoding to another"
---

<p><b>uconv</b> - convert data from one encoding to another</p> <h2>SYNOPSIS</h2>
<pre><code>uconv [ -h, -?, --help ] [ -V, --version ] [ -s, --silent ] [ -v, --verbose ] [ -l, --list | -l, --list-code code | --default-code | -L, --list-transliterators ] [ --canon ] [ -x transliteration ] [ --to-callback callback | -c ] [ --from-callback callback | -i ] [ --callback callback ] [ --fallback | --no-fallback ] [ -b, --block-size size ] [ -f, --from-code encoding ] [ -t, --to-code encoding ] [ --add-signature ] [ --remove-signature ] [ -o, --output file ] [ file... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>uconv</b> converts, or transcodes, each given <i>file</i> (or its standard input if no <i>file</i> is specified) from one <i>encoding</i> to another. The transcoding is done using Unicode as a pivot encoding (i.e. the data are first transcoded from their original encoding to Unicode, and then from Unicode to the destination encoding).</p>
<p>If an <i>encoding</i> is not specified or is <b>-</b>, the default encoding is used. Thus, calling <b>uconv</b> with no <i>encoding</i> provides an easy way to validate and sanitize data files for further consumption by tools requiring data in the default encoding.</p>
<p>When calling <b>uconv</b>, it is possible to specify callbacks that are used to handle invalid characters in the input, or characters that cannot be transcoded to the destination encoding. Some encodings, for example, offer a default substitution character that can be used to represent the occurrence of such characters in the input. Other callbacks offer a useful visual representation of the invalid data.</p>
<p><b>uconv</b> can also run the specified <i>transliteration</i> on the transcoded data, in which case transliteration will happen as an intermediate step, after the data have been transcoded to Unicode. The <i>transliteration</i> can be either a list of semicolon-separated transliterator names, or an arbitrarily complex set of rules in the ICU transliteration rules format.</p>
<p>For transcoding purposes, <b>uconv</b> options are compatible with those of <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), making it easy to replace it in scripts. It is not necessarily the case, however, that the encoding names used by <b>uconv</b> and ICU are the same as the ones used by <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1). Also, options that provide informational data, such as the <b>-l<b>, </b><b>--list</b></b> <b>one offered by some</b> <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1) variants such as GNU's, produce data in a slightly different and easier to parse format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h<b>, </b><b>-?</b><b>, </b><b>--help</b></b></dt> 
<dd>Print help about usage and exit.</dd> 
<dt><b>-V<b>, </b><b>--version</b></b></dt> 
<dd>Print the version of <b>uconv</b> and exit.</dd> 
<dt><b>-s<b>, </b><b>--silent</b></b></dt> 
<dd>Suppress messages during execution.</dd> 
<dt><b>-v<b>, </b><b>--verbose</b></b></dt> 
<dd>Display extra informative messages during execution.</dd> 
<dt><b>-l<b>, </b><b>--list</b></b></dt> 
<dd>List all the available encodings and exit.</dd> 
<dt><b>-l<b>, </b><b>--list-code</b></b><i><b> code</b></i></dt> 
<dd>List only the <i>code</i> encoding and exit. If <i>code</i> is not a proper encoding, exit with an error.</dd> 
<dt><b>--default-code</b></dt> 
<dd>List only the name of the default encoding and exit.</dd> 
<dt><b>-L<b>, </b><b>--list-transliterators</b></b></dt> 
<dd>List all the available transliterators and exit.</dd> 
<dt><b>--canon</b></dt> 
<dd>If used with <b>-l<b>, </b><b>--list</b></b> <b>or</b> <b>--default-code</b>, the list of encodings is produced in a format compatible with <b>convrtrs.txt</b>(5). If used with <b>-L<b>, </b><b>--list-transliterators</b></b><b>,</b> <b>print only one transliterator name per line.</b></dd> 
<dt><b>-x</b><i> transliteration</i></dt> 
<dd>Run the given <i>transliteration</i> on the transcoded Unicode data, and use the transliterated data as input for the transcoding to the destination encoding.</dd> 
<dt><b>--to-callback</b><i> callback</i></dt> 
<dd>Use <i>callback</i> to handle characters that cannot be transcoded to the destination encoding. See section <b>CALLBACKS</b> for details on valid callbacks.</dd> 
<dt><b>-c</b></dt> 
<dd>Omit invalid characters from the output. Same as <b>--to-callback skip</b>.</dd> 
<dt><b>--from-callback</b><i> callback</i></dt> 
<dd>Use <i>callback</i> to handle characters that cannot be transcoded from the original encoding. See section <b>CALLBACKS</b> for details on valid callbacks.</dd> 
<dt><b>-i</b></dt> 
<dd>Ignore invalid sequences in the input. Same as <b>--from-callback skip</b>.</dd> 
<dt><b>--callback</b><i> callback</i></dt> 
<dd>Use <i>callback</i> to handle both characters that cannot be transcoded from the original encoding and characters that cannot be transcoded to the destination encoding. See section <b>CALLBACKS</b> for details on valid callbacks.</dd> 
<dt><b>--fallback</b></dt> 
<dd>Use the fallback mapping when transcoding from Unicode to the destination encoding.</dd> 
<dt><b>--no-fallback</b></dt> 
<dd>Do not use the fallback mapping when transcoding from Unicode to the destination encoding. This is the default.</dd> 
<dt><b>-b<b>, </b><b>--block-size</b></b><i><b> size</b></i></dt> 
<dd>Read input in blocks of <i>size</i> bytes at a time. The default block size is 4096.</dd> 
<dt><b>-f<b>, </b><b>--from-code</b></b><i><b> encoding</b></i></dt> 
<dd>Set the original encoding of the data to <i>encoding</i>.</dd> 
<dt><b>-t<b>, </b><b>--to-code</b></b><i><b> encoding</b></i></dt> 
<dd>Transcode the data to <i>encoding</i>.</dd> 
<dt><b>--add-signature</b></dt> 
<dd>Add a U+FEFF Unicode signature character (BOM) if the output charset supports it and does not add one anyway.</dd> 
<dt><b>--remove-signature</b></dt> 
<dd>Remove a U+FEFF Unicode signature character (BOM).</dd> 
<dt><b>-o<b>, </b><b>--output</b></b><i><b> file</b></i></dt> 
<dd>Write the transcoded data to <i>file</i>.</dd>
</dl> <h2>CALLBACKS</h2>
<p><b>uconv</b> supports specifying callbacks to handle invalid data. Callbacks can be set for both directions of transcoding: from the original encoding to Unicode, with the <b>--from-callback</b> option, and from Unicode to the destination encoding, with the <b>--to-callback</b> option.</p>
<p>The following is a list of valid <i>callback</i> names, along with a description of their behavior. The list of callbacks actually supported by <b>uconv</b> is displayed when it is called with <b>-h<b>, </b><b>--help</b></b><b>.</b></p>
<dl> 
<dt><b>substitute</b></dt> 
<dd>Write the encoding's substitute sequence, or the Unicode replacement character <b>U+FFFD</b> when transcoding to Unicode.</dd> 
<dt><b>skip</b></dt> 
<dd>Ignore the invalid data.</dd> 
<dt><b>stop</b></dt> 
<dd>Stop with an error when encountering invalid data. This is the default callback.</dd> 
<dt><b>escape</b></dt> 
<dd>Same as <b>escape-icu</b>.</dd> 
<dt><b>escape-icu</b></dt> 
<dd>Replace the missing characters with a string of the format <b>%U<i>hhhh</i></b> for plane 0 characters, and <b>%U<i>hhhh</i>%U<i>hhhh</i></b> for planes 1 and above characters, where <i>hhhh</i> is the hexadecimal value of one of the UTF-16 code units representing the character. Characters from planes 1 and above are written as a pair of UTF-16 surrogate code units.</dd> 
<dt><b>escape-java</b></dt> 
<dd>Replace the missing characters with a string of the format <b>\u<i>hhhh</i></b> for plane 0 characters, and <b>\u<i>hhhh</i>\u<i>hhhh</i></b> for planes 1 and above characters, where <i>hhhh</i> is the hexadecimal value of one of the UTF-16 code units representing the character. Characters from planes 1 and above are written as a pair of UTF-16 surrogate code units.</dd> 
<dt><b>escape-c</b></dt> 
<dd>Replace the missing characters with a string of the format <b>\u<i>hhhh</i></b> for plane 0 characters, and <b>\U<i>hhhhhhhh</i></b> for planes 1 and above characters, where <i>hhhh</i> and <i>hhhhhhhh</i> are the hexadecimal values of the Unicode codepoint.</dd> 
<dt><b>escape-xml</b></dt> 
<dd>Same as <b>escape-xml-hex</b>.</dd> 
<dt><b>escape-xml-hex</b></dt> 
<dd>Replace the missing characters with a string of the format <b>&amp;#x<i>hhhh</i>;</b>, where <i>hhhh</i> is the hexadecimal value of the Unicode codepoint.</dd> 
<dt><b>escape-xml-dec</b></dt> 
<dd>Replace the missing characters with a string of the format <b>&amp;#<i>nnnn</i>;</b>, where <i>nnnn</i> is the decimal value of the Unicode codepoint.</dd> 
<dt><b>escape-unicode</b></dt> 
<dd>Replace the missing characters with a string of the format <b>{U+<i>hhhh</i>}</b>, where <i>hhhh</i> is the hexadecimal value of the Unicode codepoint. That hexadecimal string is of variable length and can use from 4 to 6 digits. This is the format universally used to denote a Unicode codepoint in the literature, delimited by curly braces for easy recognition of those substitutions in the output.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Convert data from a given <i>encoding</i> to the platform encoding:</p>

<p><b>$ uconv -f <i>encoding</i></b></p>
<p>Check if a <i>file</i> contains valid data for a given <i>encoding</i>:</p>

<p><b>$ uconv -f <i>encoding</i> -c <i>file</i> &gt;/dev/null</b></p>
<p>Convert a UTF-8 <i>file</i> to a given <i>encoding</i> and ensure that the resulting text is good for any version of HTML:</p>

<p><b>$ uconv -f utf-8 -t <i>encoding</i> \</b>
<br/>
<b> --callback escape-xml-dec <i>file</i></b></p>
<p>Display the names of the Unicode code points in a UTF-file:</p>

<p><b>$ uconv -f utf-8 -x any-name <i>file</i></b></p>
<p>Print the name of a Unicode code point whose value is known (<b>U+30AB</b> in this example):</p>

<p><b>$ echo '\u30ab' | uconv -x 'hex-any; any-name'; echo</b>
<br/>
{KATAKANA LETTER KA}{LINE FEED}
<br/>
$</p>
<p>(The names are delimited by curly braces. Also, the name of the line terminator is also displayed.)</p>
<p>Normalize UTF-8 data using Unicode NFKC, remove all control characters, and map Katakana to Hiragana:</p>

<p><b>$ uconv -f utf-8 -t utf-8 \</b>
<br/>
<b> -x '::nfkc; [:Cc:] &gt;; ::katakana-hiragana;'</b></p> <h2>CAVEATS AND BUGS</h2>
<p><b>uconv</b> does report errors as occurring at the first invalid byte encountered. This may be confusing to users of GNU <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1), which reports errors as occurring at the first byte of an invalid sequence. For multi-byte character sets or encodings, this means that <b>uconv</b> error positions may be at a later offset in the input stream than would be the case with GNU <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</p>
<p>The reporting of error positions when a transliterator is used may be inaccurate or unavailable, in which case <b>uconv</b> will report the offset in the output stream at which the error occurred.</p> <h2>AUTHORS</h2>
<p>Jonas Utterstroem <br/> Yves Arrouye</p> <h2>VERSION</h2>
<p>78.3</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2005 IBM, Inc. and others.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1)</p>
