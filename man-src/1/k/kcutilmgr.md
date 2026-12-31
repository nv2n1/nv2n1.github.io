---

title: "kcutilmgr(1)"
name: "kcutilmgr"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kcutilmgr/"
description: "kcutilmgr – command line interface of miscellaneous utilities"
---

<p>kcutilmgr – command line interface of miscellaneous utilities</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>kcutilmgr</b>' is a tool of miscellaneous utilities, and to show the configuration. This command is used in the following format. `<i>file</i>' specifies a input file. If it is omitted, the standard input is read. If it begins with &quot;@&quot;, the trailing substring is treated as the input. `<i>pattern</i>' specifies an matching pattern.</p>

<p><br/>
<b>kcutilmgr hex </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Performs hexadecimal encoding and its decoding.</p><p><br/>
<b>kcutilmgr enc </b>[<b>-hex</b>|<b>-url</b>|<b>-quote</b>]<b> </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Performs Base64 encoding and its decoding.</p><p><br/>
<b>kcutilmgr ciph </b>[<b>-key </b><i>str</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Performs Arcfour cipher and its decipher.</p><p><br/>
<b>kcutilmgr comp </b>[<b>-def</b>|<b>-gz</b>|<b>-lzo</b>|<b>-lzma</b>]<b> </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Performs ZLIB encoding and its decoding. By default, use the raw format.</p><p><br/>
<b>kcutilmgr hash </b>[<b>-fnv</b>|<b>-path</b>|<b>-crc</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Calculates the hash value. By default, use MurMur hashing.</p><p><br/>
<b>kcutilmgr regex </b>[<b>-alt </b><i>str</i><b></b>]<b> </b>[<b>-ic</b>]<b> </b><i>pattern</i><b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Prints lines matching a regular expression.</p><p><br/>
<b>kcutilmgr conf </b>[<b>-v</b>|<b>-i</b>|<b>-l</b>|<b>-p</b>]<b></b></p><p>Shows the configuration of Kyoto Cabinet.</p><p><br/>
<b>kcutilmgr version</b></p><p>Shows the version information of Kyoto Cabinet.</p> <p>Options feature the following.</p>

<p><b>-d</b> : perform decoding (unescaping), not encoding (escaping).
<br/>
<b>-hex</b> : use hexadecimal encoding.
<br/>
<b>-url</b> : use URL encoding.
<br/>
<b>-quote</b> : use Quoted-printable encoding.
<br/>
<b>-key </b><i>str</i> : set the cipher key.
<br/>
<b>-def</b> : use the deflate format.
<br/>
<b>-gz</b> : use the gzip format.
<br/>
<b>-lzo</b> : use LZO encoding.
<br/>
<b>-lzma</b> : use LZMA encoding.
<br/>
<b>-fnv</b> : use FNV hashing.
<br/>
<b>-path</b> : use the path hashing of the directory database.
<br/>
<b>-crc</b> : calculate the CRC32 checksum.
<br/>
<b>-alt </b><i>str</i> : replaces matching substring with the alternative string.
<br/>
<b>-ic</b> : ignores difference between upper and lower cases.
<br/>
<b>-v</b> : show the version number of Kyoto Cabinet.
<br/>
<b>-i</b> : show options to include the headers of Tokyo Cabinet.
<br/>
<b>-l</b> : show options to link the library of Tokyo Cabinet.
<br/>
<b>-p</b> : show the directory path of the commands.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kcutiltest/">kcutiltest</a></b>(1)</p>
