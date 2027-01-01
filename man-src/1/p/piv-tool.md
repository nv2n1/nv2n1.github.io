---
title: "piv-tool(1)"
name: "piv-tool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-piv-tool/"
description: "piv-tool – smart card utility for HSPD-12 PIV cards"
---

<p>piv-tool – smart card utility for HSPD-12 PIV cards</p> <h2>SYNOPSIS</h2>
<pre><code>piv-tool [OPTIONS]</code></pre><h2></h2>
<p>The <b>piv-tool</b> utility can be used from the command line to perform miscellaneous smart card operations on a HSPD-12 PIV smart card as defined in NIST 800-73-3. It is intended for use with test cards only. It can be used to load objects, and generate key pairs, as well as send arbitrary APDU commands to a card after having authenticated to the card using the card key provided by the card vendor.</p> <h2>OPTIONS</h2>
<p><b>--serial</b></p>
<p>Print the card serial number derived from the CHUID object, if any. Output is in hex byte format.</p>
<p><b>--name</b>, <b>-n</b></p>
<p>Print the name of the inserted card (driver)</p>
<p><b>--admin</b> <i>argument</i>, <b>-A</b> <i>argument</i></p>
<p>Authenticate to the card using a 2DES, 3DES or AES key. The <i>argument</i> of the form</p> <pre> {A|M}:<i>ref</i>:<i>alg</i></pre> <p>is required, were A uses &quot;EXTERNAL AUTHENTICATION&quot; and M uses &quot;MUTUAL AUTHENTICATION&quot;. <i>ref</i> is normally 9B, and <i>alg</i> is 03 for 3DES, 01 for 2DES, 08 for AES-128, 0A for AES-192 or 0C for AES-256. The key is provided by the card vendor. The environment variable <i>PIV_EXT_AUTH_KEY</i> must point to either a binary file matching the length of the key or a text file containing the key in the format: XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX:XX</p> <p><b>--genkey</b> <i>argument</i>, <b>-G</b> <i>argument</i></p>
<p>Generate a key pair on the card and output the public key. The <i>argument</i> of the form</p> <pre><i>ref</i>:<i>alg</i></pre> <p>is required, where <i>ref</i> is 9A, 9C, 9D or 9E and <i>alg</i> is 06, 07, 11 or 14 for RSA 1024, RSA 2048, ECC 256 or ECC 384 respectively.</p> <p><b>--object</b> <i>ContainerID</i>, <b>-O</b> <i>ContainerID</i></p>
<p>Load an object onto the card. The <i>ContainerID</i> is as defined in NIST 800-73-n without leading 0x. Example: CHUID object is 3000</p>
<p><b>--cert</b> <i>ref</i>, <b>-C</b> <i>ref</i></p>
<p>Load a certificate onto the card. <i>ref</i> is 9A, 9C, 9D or 9E</p>
<p><b>--compresscert</b> <i>ref</i>, <b>-Z</b> <i>ref</i></p>
<p>Load a certificate that has been gzipped onto the card. <i>ref</i> is 9A, 9C, 9D or 9E</p>
<p><b>--out</b> <i>file</i>, <b>-o</b> <i>file</i></p>
<p>Output file for any operation that produces output.</p>
<p><b>--in</b> <i>file</i>, <b>-i</b> <i>file</i></p>
<p>Input file for any operation that requires an input file.</p>
<p><b>--key-slots-discovery</b> <i>file</i></p>
<p>Print properties of the key slots. Needs 'admin' authentication.</p>
<p><b>--send-apdu</b> <i>apdu</i>, <b>-s</b> <i>apdu</i></p>
<p>Sends an arbitrary APDU to the card in the format AA:BB:CC:DD:EE:FF.... This option may be repeated.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>piv-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opensc-tool/">opensc-tool</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>piv-tool</b> was written by Douglas E. Engert &lt;deengert@gmail.com&gt;.</p>
