---

title: "pkcs15-crypt(1)"
name: "pkcs15-crypt"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs15-crypt/"
description: "pkcs15-crypt – perform crypto operations using PKCS#15 smart cards"
---

<p>pkcs15-crypt – perform crypto operations using PKCS#15 smart cards</p> <h2>SYNOPSIS</h2>
<pre><code>pkcs15-crypt [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pkcs15-crypt</b> utility can be used from the command line to perform cryptographic operations such as computing digital signatures or decrypting data, using keys stored on a PKCS#15 compliant smart card.</p> <h2>OPTIONS</h2>
<p><b>--version</b>,</p>
<p>Print the OpenSC package release version.</p>
<p><b>--aid</b> <i>aid</i></p>
<p>Specify the AID of the on-card PKCS#15 application to bind to. The <i>aid</i> must be in hexadecimal form.</p>
<p><b>--decipher</b>, <b>-c</b></p>
<p>Decrypt the contents of the file specified by the <b>--input</b> option. The result of the decryption operation is written to the file specified by the <b>--output</b> option. If this option is not given, the decrypted data is printed to standard output, displaying non-printable characters using their hex notation xNN (see also <b>--raw</b>).</p>
<p><b>--input</b> <i>file</i>, <b>-i</b> <i>file</i></p>
<p>Specifies the input file to use. Defaults to stdin if not specified.</p>
<p><b>--key</b> <i>id</i>, <b>-k</b> <i>id</i></p>
<p>Selects the ID of the key to use.</p>
<p><b>--output</b> <i>file</i>, <b>-o</b> <i>file</i></p>
<p>Any output will be sent to the specified file. Defaults to stdout if not specified.</p>
<p><b>--pin</b> <i>pin</i>, <b>-p</b> <i>pin</i></p>
<p>When the cryptographic operation requires a PIN to access the key, <b>pkcs15-crypt</b> will prompt the user for the PIN on the terminal. Using this option allows you to specify the PIN on the command line.</p><p>Note that on most operating systems, the command line of a process can be displayed by any user using the <a href="/docs/linux/man/1-ps/">ps</a>(1) command. It is therefore a security risk to specify secret information such as PINs on the command line. If you specify '-' as PIN, it will be read from STDIN.</p> <p><b>--pkcs1</b></p>
<p>By default, <b>pkcs15-crypt</b> assumes that input data has been padded to the correct length (i.e. when computing an RSA signature using a 1024 bit key, the input must be padded to 128 bytes to match the modulus length). When giving the <b>--pkcs1</b> option, however, <b>pkcs15-crypt</b> will perform the required padding using the algorithm outlined in the PKCS #1 standard version 1.5.</p>
<p><b>--raw</b>, <b>-R</b></p>
<p>Outputs raw 8 bit data.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--md5</b> <b>--sha-1</b> <b>--sha-224</b> <b>--sha-256</b> <b>--sha-384</b> <b>--sha-512</b></p>
<p>These options tell <b>pkcs15-crypt</b> that the input file is the result of the specified hash operation. By default, an MD5 hash is expected. Again, the data must be in binary representation.</p>
<p><b>--sign</b>, <b>-s</b></p>
<p>Perform digital signature operation on the data read from a file specified using the <b>--input</b> option. By default, the contents of the file are assumed to be the result of an MD5 hash operation. Note that <b>pkcs15-crypt</b> expects the data in binary representation, not ASCII.</p><p>The digital signature is stored, in binary representation, in the file specified by the <b>--output</b> option. If this option is not given, the signature is printed on standard output, displaying non-printable characters using their hex notation x<i>NN</i> (see also <b>--raw</b>).</p> <p><b>--signature-format</b>, <b>--f</b></p>
<p>When signing with ECDSA key this option indicates to <b>pkcs15-crypt</b> the signature output format. Possible values are 'rs'(default) -- two concatenated integers (PKCS#11), 'sequence' or 'openssl' -- DER encoded sequence of two integers (OpenSSL).</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>pkcs15-crypt</b> to wait for a card insertion.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>pkcs15-crypt</b> to be more verbose. Specify this flag several times to enable debug output in the OpenSC library.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkcs15-init/">pkcs15-init</a></b>(1), <b><a href="/docs/linux/man/1-pkcs15-tool/">pkcs15-tool</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>pkcs15-crypt</b> was written by Juha Yrjölä &lt;juha.yrjola@iki.fi&gt;.</p>
