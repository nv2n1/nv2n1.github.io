---
title: "base32plain(1)"
name: "base32plain"
section: "1"
letter: "b"
url: "/docs/linux/man/1-base32plain/"
description: "basez – base 16/32/64 encode/decode data to standard output"
---

<p>basez – base 16/32/64 encode/decode data to standard output</p> <h2>SYNOPSIS</h2>
<pre><code>basez [OPTION]... [FILE]
hex [OPTION]... [FILE]
base16 [OPTION]... [FILE]
base32plain [OPTION]... [FILE]
base32hex [OPTION]... [FILE]
base64plain [OPTION]... [FILE]
base64url [OPTION]... [FILE]
base64mime [OPTION]... [FILE]
base64pem [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p>BaseZ encodes/decodes base16, base32, base32hex, base64 or base64url data stream per RFC 4648; MIME base64 Content-Transfer-Encoding per RFC 2045; or PEM Printable Encoding per RFC 1421.</p>
<p>Base16 encoding produces a multiple of two-character blocks in hexadecimal notation [0-9a-f]. It needs no padding and preserves the sort order of the encoded data. Decoding is case insensitive.</p>
<p>Base32 encoded stream is a multiple of eight-character blocks consisting of letters and numbers [A-Z2-7]. Numbers easily confused with some letters are skipped intentionally to make this encoding suitable for storage on <b>--</b> or transport over <b>--</b> any medium or data transport mechanism, including non-case-preserving barcodes or printed out strings that could be spelled out and typed in by humans. If needed, the last encoded block is padded with equal sign end padding. Appearance of the padding character [=] at the end of the encoded steam can be avoided by encoding data of size divisible by 5. Base32 decoding is case insensitive.</p>
<p>Base32hex encoding works the same way as base32 but with an alternative character-set [0-9a-v] to preserve the encoded data sort order. This encoding should not be confused with base32.</p>
<p>Base64 encoded stream is a multiple of four-character blocks using uppercase letters, lowercase letters, numbers, plus and slash [A-Za-z0-9+/]. It uses equal sign [=] for end padding. Base64 decoding is case sensitive. It has an option to convert local native text line breaks into canonical CRLF sequences prior to encoding or to convert CRLF sequences into native text line breaks after the decoding.</p>
<p>Base64url encoding is technically the same as base64 but instead of the plus and slash signs [+/] it uses minus and underscore [-_]. Appearance of the padding character [=] in the encoded stream can be avoided by encoding data of size divisible by 3.</p>
<p>Base64mime and base64pem are the same encodes as base64 but with encoded stream line length limit of 76 and 64 characters respectively. PEM decoding ignores all white and non-printable characters; MIME decoding ignores all characters outside of the encode character-set.</p> <h2>OPTIONS</h2>
<p>When no FILE is specified or when FILE is -, read standard input. When multiple conflicting options appear, the last option wins.</p>
<dl> 
<dt><b>-d</b>, <b>-D</b>, <b>--decode</b></dt> 
<dd>Decode. By default ignore the space and newline characters. The <b>--strict</b>, <b>--ignore-all-space</b>, and <b>--ignore-garbage</b> options provide alternative behaviors. Default option for unhex command.</dd> 
<dt><b>-r</b>, <b>--strict</b></dt> 
<dd>Do not ignore any characters outside of the encode character-set on decoding.</dd> 
<dt><b>-s</b>, <b>--ignore-all-space</b></dt> 
<dd>Ignore all white and non-printable ASCII characters on decoding. Default for base64pem decoding.</dd> 
<dt><b>-g</b>, <b>--ignore-garbage</b></dt> 
<dd>Ignore all characters outside of the encode character-set on decoding. Default for base64mime decoding.</dd> 
<dt><b>-x</b>, <b>--hex</b>, <b>--base16</b></dt> 
<dd>Base16 coding. Default for base16, hex and unhex commands.</dd> 
<dt><b>-j</b>, <b>--base32</b></dt> 
<dd>Base32 coding. Default for base32 and base32plain commands.</dd> 
<dt><b>-e</b> <b>--base32hex</b></dt> 
<dd>Base32hex coding. Default for base32hex command.</dd> 
<dt><b>-c</b>, <b>--capitals</b>, <b>--upper-case</b></dt> 
<dd>Output upper case letters on encoding, if applicable.</dd> 
<dt><b>-l</b>, <b>--lower-case</b></dt> 
<dd>Output lower case letters on encoding, if applicable.</dd> 
<dt><b>-a</b>, <b>--base64</b></dt> 
<dd>Base64 coding. Default for basez, base64 and base64plain commands.</dd> 
<dt><b>-u</b>, <b>--base64url</b></dt> 
<dd>Base64url coding. Default for base64url command.</dd> 
<dt><b>-p</b>, <b>--base64pem</b></dt> 
<dd>PEM printable coding. Default for base64pem command.</dd> 
<dt><b>-m</b>, <b>--base64mime</b></dt> 
<dd>MIME base64 coding. Default for base64mime command.</dd> 
<dt><b>-t</b>, <b>--text</b></dt> 
<dd>Convert native text line breaks into CRLF sequences prior to encoding or convert CRLF sequences into native text line breaks after decoding. This option applies to all variants of base64 codings.</dd> 
<dt><b>-w</b> N, <b>-b</b> N, <b>--wrap</b>=<i>N</i>, <b>--break</b>=<i>N</i></dt> 
<dd>Set encoded stream line length limit to N characters. The default value is 76 for base64mime encode, 64 for base64pem encode, infinity for all other encodes. To disable any appearance of EOL characters in the encoded stream, set to 0.</dd> 
<dt><b>-i</b> FILEIN, <b>--input</b>=<i>FILEIN</i></dt> 
<dd>Input file. Default is standard input. When FILEIN is -, read stdin.</dd> 
<dt><b>-o</b> FILEOUT, <b>--output</b>=<i>FILEOUT</i></dt> 
<dd>Output file. Default is standard output. When FILEOUT is -, write to stdout.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>--version</b></dt> 
<dd>Display program version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Base16 decode a string:</p>
<dl> 
 
<dd>echo 4a6f650a | hex --decode</dd>
</dl>
<p>Inspect output of a command:</p>
<dl> 
 
<dd>echo Joe | hex --wrap 2</dd>
</dl>
<p>Base32 encode a string:</p>
<dl> 
 
<dd>printf &quot;Hi People\n&quot; | base32plain</dd>
</dl>
<p>MIME base64 encode a binary file to stdout per RFC 2045:</p>
<dl> 
 
<dd>base64mime FILE</dd>
</dl>
<p>MIME base64 encode a text file to stdout per RFC 2045:</p>
<dl> 
 
<dd>base64mime --text FILE</dd>
</dl>
<p>Base64 encode a file per RFC 4648</p>
<dl> 
 
<dd>base64plain FILE &gt; base64.rfc4648.file</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Milan Kupcevic.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-basez@quarkline.net&gt; with a 'bug:' somewhere in the subject line.</p>
<p>These commands are parts of the BaseZ software package.</p>
<dl> 
<dt>[BaseZ]</dt> 
<dd>&lt;http://www.quarkline.net/basez&gt;</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2013, 2015, 2016 Milan Kupcevic. This program comes with ABSOLUTELY NO WARRANTY; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. This program is licensed under the terms of the GNU GPL version 3 or any later version as published by the Free Software Foundation. User documentation is alternatively licensed under the Creative Commons Attribution-ShareAlike license version 3 or a later version as published by the Creative Commons Corporation.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-base64/">base64</a></b>(1), <b><a href="/docs/linux/man/1-base32/">base32</a></b>(1), <b><a href="/docs/linux/man/1-uuencode/">uuencode</a></b>(1), <b><a href="/docs/linux/man/1-uudecode/">uudecode</a></b>(1)</p>
