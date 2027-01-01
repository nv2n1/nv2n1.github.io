---
title: "sc-hsm-tool(1)"
name: "sc-hsm-tool"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sc-hsm-tool/"
description: "sc-hsm-tool – smart card utility for SmartCard-HSM"
---

<p>sc-hsm-tool – smart card utility for SmartCard-HSM</p> <h2>SYNOPSIS</h2>
<pre><code>sc-hsm-tool [OPTIONS]</code></pre><h2></h2>
<p>The <b>sc-hsm-tool</b> utility can be used from the command line to perform extended maintenance tasks not available via PKCS#11 or other tools in the OpenSC package. It can be used to query the status of a SmartCard-HSM, initialize a device, generate and import Device Key Encryption Key (DKEK) shares and to wrap and unwrap keys.</p> <h2>OPTIONS</h2>
<p><b>--initialize</b>, <b>-X</b></p>
<p>Initialize token, removing all existing keys, certificates and files.</p><p>Use <b>--so-pin</b> to define SO-PIN for first initialization or to verify in subsequent initializations.</p>
<p>Use <b>--pin</b> to define the initial user pin value.</p>
<p>Use <b>--pin-retry</b> to define the maximum number of wrong user PIN presentations.</p>
<p>Use with <b>--dkek-shares</b> to enable key wrap / unwrap.</p>
<p>Use with <b>--label</b> to define a token label</p>
<p>Use with <b>--public-key-auth</b> and <b>--required-pub-keys</b> to require public key authentication for login</p> <p><b>--create-dkek-share</b> <i>filename</i>, <b>-C</b> <i>filename</i></p>
<p>Create a DKEK share encrypted under a password and save it to the file given as parameter.</p><p>Use <b>--password</b> to provide a password for encryption rather than prompting for one.</p>
<p>Use <b>--pwd-shares-threshold</b> and <b>--pwd-shares-total</b> to randomly generate a password and split is using a (t, n) threshold scheme.</p> <p><b>--import-dkek-share</b> <i>filename</i>, <b>-I</b> <i>filename</i></p>
<p>Prompt for user password, read and decrypt DKEK share and import into SmartCard-HSM.</p><p>Use <b>--password</b> to provide a password for decryption rather than prompting for one.</p>
<p>Use <b>--pwd-shares-total</b> to specify the number of shares that should be entered to reconstruct the password.</p> <p><b>--wrap-key</b> <i>filename</i>, <b>-W</b> <i>filename</i></p>
<p>Wrap the key referenced in <b>--key-reference</b> and save with it together with the key description and certificate to the given file.</p><p>Use <b>--pin</b> to provide the user PIN on the command line.</p> <p><b>--unwrap-key</b> <i>filename</i>, <b>-U</b> <i>filename</i></p>
<p>Read wrapped key, description and certificate from file and import into SmartCard-HSM under the key reference given in <b>--key-reference</b>.</p><p>Determine the key reference using the output of <b>pkcs15-tool -D</b>.</p>
<p>Use <b>--pin</b> to provide a user PIN on the command line.</p>
<p>Use <b>--force</b> to remove any key, key description or certificate in the way.</p> <p><b>--dkek-shares</b> <i>number-of-shares</i>, <b>-s</b> <i>number-of-shares</i></p>
<p>Define the number of DKEK shares to use for recreating the DKEK.</p><p>This is an optional parameter. Using <b>--initialize</b> without <b>--dkek-shares</b> will disable the DKEK completely.</p>
<p>Using <b>--dkek-shares</b> with 0 shares requests the SmartCard-HSM to generate a random DKEK. Keys wrapped with this DKEK can only be unwrapped in the same SmartCard-HSM.</p>
<p>After using <b>--initialize</b> with one or more DKEK shares, the SmartCard-HSM will remain in the initialized state until all DKEK shares have been imported. During this phase no new keys can be generated or imported.</p> <p><b>--pin</b> <i>pin</i>, <b>--so-pin</b> <i>sopin</i>,</p>
<p>These options can be used to specify the PIN values on the command line. If the value is set to env:<i>VARIABLE</i>, the value of the specified environment variable is used. By default, the code is prompted on the command line if needed.</p><p>Note that on most operation systems, any user can display the command line of any process on the system using utilities such as <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b>. Therefore, you should prefer passing the codes via an environment variable on an unsecured system.</p> <p><b>--pin-retry</b> <i>value</i></p>
<p>Define number of PIN retries for user PIN during initialization. Default is 3.</p>
<p><b>--bio-server1</b> <i>value</i></p>
<p>The hexadecimal AID of of the biometric server for template 1. Switches on the use of the user PIN as session PIN.</p>
<p><b>--bio-server2</b> <i>value</i></p>
<p>The hexadecimal AID of of the biometric server for template 2. Switches on the use of the user PIN as session PIN.</p>
<p><b>--password</b> <i>value</i></p>
<p>Define password for DKEK share encryption. If set to env:<i>VARIABLE</i>, the value of the environment variable <i>VARIABLE</i> is used.</p>
<p><b>--pwd-shares-threshold</b> <i>value</i></p>
<p>Define threshold for number of password shares required for reconstruction.</p>
<p><b>--pwd-shares-total</b> <i>value</i></p>
<p>Define number of password shares.</p>
<p><b>--force</b></p>
<p>Force removal of existing key, description and certificate.</p>
<p><b>--label</b> <i>label</i>, <b>-l</b> <i>label</i></p>
<p>Define the token label to be used in --initialize.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--public-key-auth</b> <i>total-number-of-public-keys</i>, <b>-K</b> <i>total-number-of-public-keys</i></p>
<p>Define the total number of public keys to use for public key authentication when using <b>--initialize</b>. <b>--public-key-auth</b> is optional, but if it's present, it must be used with <b>--required-pub-keys</b>.</p><p>When the SmartCard-HSM is initialized with these options, it will require M-of-N public key authentication to be used, where <b>--required-pub-keys</b> sets the M and <b>--public-key-auth</b> sets the N. After the initialization, the user should use <b>--register-public-key</b> to register the N public keys before the SmartCard-HSM can be used.</p> <p><b>--required-pub-keys</b> <i>required-number-of-public-keys</i>, <b>-n</b> <i>required-number-of-public-keys</i></p>
<p>Define the required number of public keys to use for public key authentication when using <b>--initialize</b>. This is the M in M-of-N public key authentication. See <b>--public-key-auth</b> for more information.</p>
<p><b>--register-public-key</b> <i>input-public-key-file</i>, <b>-g</b> <i>input-public-key-file</i></p>
<p>Register a public key to be used for M-of-N public key authentication. The file can be exported from a different SmartCard-HSM with <b>--export-for-pub-key-auth</b>. This can only be used when the SmartCard-HSM has been initialized with <b>--public-key-auth</b> and <b>--required-pub-keys</b> and fewer than N public keys have been registered. Use <b>--public-key-auth-status</b> to check the how many public keys have been registered.</p>
<p><b>--export-for-pub-key-auth</b> <i>output-public-key-file</i>, <b>-e</b> <i>output-public-key-file</i></p>
<p>Export a public key to be used for M-of-N public key authentication. This should be used with <b>--key-reference</b> to choose the key to export. The file should be registered on another SmartCard-HSM using <b>--register-public-key</b>.</p>
<p><b>--public-key-auth-status</b> <b>-S</b></p>
<p>Print the public key authentication status. This is only valid if the SmartCard-HSM was initialized to use M-of-N public key authentication.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Wait for a card to be inserted</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>sc-hsm-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p> <h2>EXAMPLES</h2>
<p>Create a DKEK share:</p>
<p><b>sc-hsm-tool --create-dkek-share dkek-share-1.pbe</b></p>
<p>Create a DKEK share with random password split up using a (3, 5) threshold scheme:</p>
<p><b>sc-hsm-tool --create-dkek-share dkek-share-1.pbe --pwd-shares-threshold 3 --pwd-shares-total 5</b></p>
<p>Initialize SmartCard-HSM to use a single DKEK share:</p>
<p><b>sc-hsm-tool --initialize --so-pin 3537363231383830 --pin 648219 --dkek-shares 1 --label mytoken</b></p>
<p>Import DKEK share:</p>
<p><b>sc-hsm-tool --import-dkek-share dkek-share-1.pbe</b></p>
<p>Import DKEK share using a password split up using a (3, 5) threshold scheme for encryption:</p>
<p><b>sc-hsm-tool --import-dkek-share dkek-share-1.pbe --pwd-shares-total 3</b></p>
<p>Wrap referenced key, description and certificate:</p>
<p><b>sc-hsm-tool --wrap-key wrap-key.bin --key-reference 1 --pin 648219</b></p>
<p>Unwrap key into same or in different SmartCard-HSM with the same DKEK:</p>
<p><b>sc-hsm-tool --unwrap-key wrap-key.bin --key-reference 10 --pin 648219 --force</b></p>
<p>Initialize SmartCard-HSM to use M-of-N public key authentication with M=2 and N=5</p>
<p><b>sc-hsm-tool --initialize --required-pub-keys 2 --public-key-auth 5</b></p>
<p>Export a public key for M-of-N public key authentication to a file</p>
<p><b>sc-hsm-tool --key-reference 1 --export-for-pub-key-auth ./public_key1.asn1</b></p>
<p>Register a public key for M-of-N public key authentication from a file</p>
<p><b>sc-hsm-tool --register-public-key ./public_key1.asn1</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-opensc-tool/">opensc-tool</a></b>(1)</p> <h2>AUTHORS</h2>
<p><b>sc-hsm-tool</b> was written by Andreas Schwier &lt;andreas.schwier@cardcontact.de&gt;.</p>
