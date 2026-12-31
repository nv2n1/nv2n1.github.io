---

title: "pkcs15-tool(1)"
name: "pkcs15-tool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs15-tool/"
description: "pkcs15-tool – utility for manipulating PKCS #15 data structures on smart cards and similar security tokens"
---

<p>pkcs15-tool – utility for manipulating PKCS #15 data structures on smart cards and similar security tokens</p> <h2>SYNOPSIS</h2>
<pre><code>pkcs15-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pkcs15-tool</b> utility is used to manipulate the PKCS #15 data structures on smart cards and similar security tokens. Users can list and read PINs, keys and certificates stored on the token. User PIN authentication is performed for those operations that require it.</p> <h2>OPTIONS</h2>
<p><b>--version</b></p>
<p>Print the OpenSC package release version.</p>
<p><b>--aid</b> <i>aid</i></p>
<p>Specify in a hexadecimal form the AID of the on-card PKCS#15 application to bind to.</p>
<p><b>--auth-id</b> <i>id</i>, <b>-a</b> <i>id</i></p>
<p>Specifies the auth id of the PIN to use for the operation. This is useful with the --change-pin operation.</p>
<p><b>--change-pin</b></p>
<p>Changes a PIN or PUK stored on the token. User authentication is required for this operation.</p>
<p><b>--dump</b>, <b>-D</b></p>
<p>List all card objects.</p>
<p><b>--list-info</b></p>
<p>List card objects.</p>
<p><b>--list-applications</b></p>
<p>List the on-card PKCS#15 applications.</p>
<p><b>--list-certificates</b>, <b>-c</b></p>
<p>List all certificates stored on the token.</p>
<p><b>--list-data-objects</b>, <b>-C</b></p>
<p>List all data objects stored on the token. For some cards the PKCS#15 attributes of the private data objects are protected for reading and need the authentication with the User PIN. In such a case the <b>--verify-pin</b> option has to be used.</p>
<p><b>--list-keys</b>, <b>-k</b></p>
<p>List all private keys stored on the token. General information about each private key is listed (eg. key name, id and algorithm). Actual private key values are not displayed. For some cards the PKCS#15 attributes of the private keys are protected for reading and need the authentication with the User PIN. In such a case the <b>--verify-pin</b> option has to be used.</p>
<p><b>--list-secret-keys</b></p>
<p>List all secret (symmetric) keys stored on the token. General information about each secret key is listed (eg. key name, id and algorithm). Actual secret key values are not displayed. For some cards the PKCS#15 attributes of the private keys are protected for reading and need the authentication with the User PIN. In such a case the <b>--verify-pin</b> option has to be used.</p>
<p><b>--list-pins</b></p>
<p>List all PINs stored on the token. General information about each PIN is listed (eg. PIN name). Actual PIN values are not shown.</p>
<p><b>--list-public-keys</b></p>
<p>List all public keys stored on the token, including key name, id, algorithm and length information.</p>
<p><b>--short</b>, <b>-s</b></p>
<p>Output lists in compact format.</p>
<p><b>--no-cache</b></p>
<p>Disables token data caching.</p>
<p><b>--clear-cache</b></p>
<p>Removes the user's cache directory. On Windows, this option additionally removes the system's caching directory (requires administrator privileges).</p>
<p><b>--output</b> <i>filename</i>, <b>-o</b> <i>filename</i></p>
<p>Specifies where key output should be written. If <i>filename</i> already exists, it will be overwritten. If this option is not given, keys will be printed to standard output.</p>
<p><b>--raw</b></p>
<p>Changes how <b>--read-data-object</b> prints the content to standard output. By default, when <b>--raw</b> is not given, it will print the content in hex notation. If <b>--raw</b> is set, it will print the binary data directly. This does not affect the output that is written to the file specified by the <b>--output</b> option. Data written to a file will always be in raw binary.</p>
<p><b>--read-certificate</b> <i>cert</i></p>
<p>Reads the certificate with the given id.</p>
<p><b>--read-data-object</b> <i>data</i>, <b>-R</b> <i>data</i></p>
<p>Reads data object with OID, applicationName or label. The content is printed to standard output in hex notation, unless the <b>--raw</b> option is given. If an output file is given with the <b>--output</b> option, the content is additionally written to the file. Output to the file is always written in raw binary mode, the <b>--raw</b> only affects standard output behavior.</p>
<p><b>--read-public-key</b> <i>id</i></p>
<p>Reads the public key with id <i>id</i>, allowing the user to extract and store or use the public key.</p>
<p><b>--read-ssh-key</b> <i>id</i></p>
<p>Reads the public key with id <i>id</i>, writing the output in format suitable for $HOME/.ssh/authorized_keys.</p><p>The key label, if any will be shown in the 'Comment' field.</p>
<p><b>--rfc4716</b></p>
<p>When used in conjunction with option <b>--read-ssh-key</b> the output format of the public key follows rfc4716.</p>
<p>The default output format is a single line (openssh).</p> <p><b>--test-update</b>, <b>-T</b></p>
<p>Test if the card needs a security update</p>
<p><b>--update</b>, <b>-U</b></p>
<p>Update the card with a security update</p>
<p><b>--reader</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--unblock-pin</b>, <b>-u</b></p>
<p>Unblocks a PIN stored on the token. Knowledge of the Pin Unblock Key (PUK) is required for this operation.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>pkcs15-tool</b> to be more verbose. Specify this flag several times to enable debug output in the OpenSC library.</p>
<p><b>--pin</b> <i>pin</i>, <b>--new-pin</b> <i>newpin</i>, <b>--puk</b> <i>puk</i></p>
<p>These options can be used to specify the PIN/PUK values on the command line. If the value is set to env:<i>VARIABLE</i>, the value of the specified environment variable is used. By default, the code is prompted on the command line if needed.</p><p>Note that on most operation systems, any user can display the command line of any process on the system using utilities such as <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>. Therefore, you should prefer passing the codes via an environment variable on an unsecured system.</p> <p><b>--new-pin</b> <i>pin</i></p>
<p>Specify New PIN (when changing or unblocking)</p>
<p><b>--verify-pin</b></p>
<p>Verify PIN after card binding and before issuing any command (without 'auth-id' the first non-SO, non-Unblock PIN will be verified)</p>
<p><b>--test-session-pin</b></p>
<p>Equivalent to <b>--verify-pin</b> with additional session PIN generation</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>pkcs15-tool</b> to wait for a card insertion.</p>
<p><b>--use-pinpad</b></p>
<p>Do not prompt the user; if no PINs supplied, pinpad will be used.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pkcs15-init/">pkcs15-init</a></b>(1), <b><a href="/docs/linux/man/1-pkcs15-crypt/">pkcs15-crypt</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>pkcs15-tool</b> was written by Juha Yrjölä &lt;juha.yrjola@iki.fi&gt;.</p>
