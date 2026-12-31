---

title: "tcucodec(1)"
name: "tcucodec"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcucodec/"
description: "tcucodec – popular encoders and decoders"
---

<p>tcucodec – popular encoders and decoders</p>
 <h2>DESCRIPTION</h2>
<p>The command `<b>tcucodec</b>' is a tool to use encoding and decoding features. This command is used in the following format. `<i>file</i>' specifies a input file. If it is omitted, the standard input is read.</p>

<p><br/>
<b>tcucodec url </b>[<b>-d</b>]<b> </b>[<b>-br</b>]<b> </b>[<b>-rs </b><i>base</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform URL encoding and its decoding.</p><p><br/>
<b>tcucodec base </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform Base64 encoding and its decoding.</p><p><br/>
<b>tcucodec quote </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform quoted-printable encoding and its decoding.</p><p><br/>
<b>tcucodec mime </b>[<b>-d</b>]<b> </b>[<b>-en </b><i>name</i><b></b>]<b> </b>[<b>-q</b>]<b> </b>[<b>-on</b>]<b> </b>[<b>-hd</b>]<b> </b>[<b>-bd</b>]<b> </b>[<b>-part </b><i>num</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform MIME encoding and its decoding.</p><p><br/>
<b>tcucodec hex </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform hexadecimal encoding and its decoding.</p><p><br/>
<b>tcucodec pack </b>[<b>-d</b>]<b> </b>[<b>-bwt</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform Packbits encoding and its decoding.</p><p><br/>
<b>tcucodec tcbs </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform TCBS encoding and its decoding.</p><p><br/>
<b>tcucodec zlib </b>[<b>-d</b>]<b> </b>[<b>-gz</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform ZLIB encoding and its decoding.</p><p><br/>
<b>tcucodec bzip </b>[<b>-d</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform BZIP2 encoding and its decoding.</p><p><br/>
<b>tcucodec xml </b>[<b>-d</b>]<b> </b>[<b>-br</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Process XML. By default, escape meta characters.</p><p><br/>
<b>tcucodec cstr </b>[<b>-d</b>]<b> </b>[<b>-js</b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform C-string escaping and its unescaping.</p><p><br/>
<b>tcucodec ucs </b>[<b>-d</b>]<b> </b>[<b>-un</b>]<b> </b>[<b>-kw </b><i>str</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Convert UTF-8 string into UCS-2 array.</p><p><br/>
<b>tcucodec hash </b>[<b>-crc</b>]<b> </b>[<b>-ch </b><i>num</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Calculate the hash value. By default, use MD5 function.</p><p><br/>
<b>tcucodec cipher </b>[<b>-key </b><i>str</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform stream cipher and its decipher.</p><p><br/>
<b>tcucodec date </b>[<b>-ds </b><i>str</i><b></b>]<b> </b>[<b>-jl </b><i>num</i><b></b>]<b> </b>[<b>-wf</b>]<b> </b>[<b>-rf</b>]<b></b></p><p>Process date string. By default, print the current UNIX time.</p><p><br/>
<b>tcucodec tmpl </b>[<b>-var </b><i>name</i><b> </b><i>value</i><b></b>]<b> </b>[<b></b><i>file</i><b></b>]<b></b></p><p>Perform template serialization.</p><p><br/>
<b>tcucodec conf </b>[<b>-v</b>|<b>-i</b>|<b>-l</b>|<b>-p</b>]<b></b></p><p>Print some configurations.</p> <p>Options feature the following.</p>

<p><b>-d</b> : perform decoding (unescaping), not encoding (escaping).
<br/>
<b>-br</b> : break up URL or XML into elements.
<br/>
<b>-rs </b><i>base</i> : specify the base URL and resolve the relative URL.
<br/>
<b>-en </b><i>name</i> : specify the input encoding, which is UTF-8 by default.
<br/>
<b>-q</b> : use quoted-printable encoding, which is Base64 by default.
<br/>
<b>-on</b> : output the charset name when decoding.
<br/>
<b>-bd</b> : perform MIME parsing and output the body.
<br/>
<b>-hd</b> : perform MIME parsing and output the headers.
<br/>
<b>-part </b><i>num</i> : perform MIME parsing and output the specified part.
<br/>
<b>-bwt</b> : convert by BWT as preprocessing.
<br/>
<b>-gz</b> : use GZIP format.
<br/>
<b>-crc</b> : use CRC32 function.
<br/>
<b>-js</b> : use JSON compatible format.
<br/>
<b>-un</b> : perform UCS normalization.
<br/>
<b>-kw </b><i>str</i> : generate KWIC string.
<br/>
<b>-ch </b><i>num</i> : use consistent hashing function.
<br/>
<b>-key </b><i>str</i> : specify the cipher key.
<br/>
<b>-ds </b><i>str</i> : specify the time.
<br/>
<b>-jl </b><i>num</i> : specify the jet lag.
<br/>
<b>-wf</b> : format the output in W3CDTF.
<br/>
<b>-rf</b> : format the output in RFC 1123 format.
<br/>
<b>-var </b><i>name</i> <i>value</i> : specify a template variable.
<br/>
<b>-v</b> : show the version number of Tokyo Cabinet.
<br/>
<b>-i</b> : show options to include the headers of Tokyo Cabinet.
<br/>
<b>-l</b> : show options to link the library of Tokyo Cabinet.
<br/>
<b>-p</b> : show the directory path of the commands of Tokyo Cabinet.
</p>
<p>This command returns 0 on success, another on failure.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-tcutest/">tcutest</a></b>(1), <b><a href="/docs/linux/man/1-tcumttest/">tcumttest</a></b>(1), <b><a href="/docs/linux/man/3-tcutil/">tcutil</a></b>(3), <b><a href="/docs/linux/man/3-tokyocabinet/">tokyocabinet</a></b>(3)</p>
