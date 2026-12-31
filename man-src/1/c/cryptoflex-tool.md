---

title: "cryptoflex-tool(1)"
name: "cryptoflex-tool"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cryptoflex-tool/"
description: "cryptoflex-tool – utility for manipulating Schlumberger Cryptoflex data structures"
---

<p>cryptoflex-tool – utility for manipulating Schlumberger Cryptoflex data structures</p> <h2>SYNOPSIS</h2>
<pre><code>cryptoflex-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>cryptoflex-tool</b> is used to manipulate PKCS data structures on Schlumberger Cryptoflex smart cards. Users can create, list and read PINs and keys stored on the smart card. User PIN authentication is performed for those operations that require it.</p> <h2>OPTIONS</h2>
<p><b>--app-df</b> <i>num</i>, <b>-a</b> <i>num</i></p>
<p>Specifies the DF to operate in</p>
<p><b>--create-key-files</b> <i>arg</i>, <b>-c</b> <i>arg</i></p>
<p>Creates new RSA key files for <i>arg</i> keys</p>
<p><b>--create-pin-files</b> <i>id</i>, <b>-P</b> <i>id</i></p>
<p>Creates new PIN file for CHV<i>id</i></p>
<p><b>--exponent</b> <i>exp</i>, <b>-e</b> <i>exp</i></p>
<p>Specifies the RSA exponent, <i>exp</i>, to use in key generation. The default value is 3.</p>
<p><b>--generate-key</b>, <b>-g</b></p>
<p>Generate a new RSA key pair</p>
<p><b>--key-num</b> <i>num</i>, <b>-k</b> <i>num</i></p>
<p>Specifies the key number to operate on. The default is key number 1.</p>
<p><b>--list-keys</b>, <b>-l</b></p>
<p>Lists all keys stored in a public key file</p>
<p><b>--modulus-length</b> <i>length</i>, <b>-m</b> <i>length</i></p>
<p>Specifies the modulus <i>length</i> to use in key generation. The default value is 1024.</p>
<p><b>--prkey-file</b> <i>id</i>, <b>-p</b> <i>id</i></p>
<p>Specifies the private key file id, <i>id</i>, to use</p>
<p><b>--pubkey-file</b> <i>id</i>, <b>-u</b> <i>id</i></p>
<p>Specifies the public key file id, <i>id</i>, to use</p>
<p><b>--read-key</b>, <b>-R</b></p>
<p>Reads a public key from the card, allowing the user to extract and store or use the public key</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>cryptoflex-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p>
<p><b>--verify-pin</b>, <b>-V</b></p>
<p>Verifies CHV1 before issuing commands</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>cryptoflex-tool</b> to wait for a card insertion.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkcs15-tool/">pkcs15-tool</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>cryptoflex-tool</b> was written by Juha Yrjölä &lt;juha.yrjola@iki.fi&gt;.</p>
