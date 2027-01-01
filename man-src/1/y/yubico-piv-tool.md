---

title: "yubico-piv-tool(1)"
name: "yubico-piv-tool"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yubico-piv-tool/"
description: "yubico-piv-tool – Tool for managing Personal Identity Verification credentials on Yubikeys"
---

<p>yubico-piv-tool – Tool for managing Personal Identity Verification credentials on Yubikeys</p> <h2>SYNOPSIS</h2>
<pre><code>yubico-piv-tool [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help and exit</dd> 
<dt><b>--full-help</b></dt> 
<dd>Print help, including hidden options, and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b>[=<i>INT</i>]</dt> 
<dd>Print more information (default=`0')</dd> 
<dt><b>-r</b>, <b>--reader</b>=<i>STRING</i></dt> 
<dd>Only use a matching reader (default=`Yubikey')</dd> 
<dt><b>-k</b>, <b>--key</b>[=<i>STRING</i>]</dt> 
<dd>Management key to use, if no value is specified key will be asked for (default=`010203040506070801020304050607080102030405060708')</dd> 
<dt><b>-a</b>, <b>--action</b>=<i>ENUM</i></dt> 
<dd>Action to take (possible values=&quot;version&quot;, &quot;generate&quot;, &quot;set-mgm-key&quot;, &quot;reset&quot;, &quot;pin-retries&quot;, &quot;import-key&quot;, &quot;import-certificate&quot;, &quot;set-chuid&quot;, &quot;request-certificate&quot;, &quot;verify-pin&quot;, &quot;verify-bio&quot;, &quot;change-pin&quot;, &quot;change-puk&quot;, &quot;unblock-pin&quot;, &quot;selfsign-certificate&quot;, &quot;delete-certificate&quot;, &quot;read-certificate&quot;, &quot;read-public-key&quot;, &quot;status&quot;, &quot;test-signature&quot;, &quot;test-decipher&quot;, &quot;list-readers&quot;, &quot;set-ccc&quot;, &quot;write-object&quot;, &quot;read-object&quot;, &quot;attest&quot;, &quot;move-key&quot;, &quot;delete-key&quot;)</dd>
<dd>Multiple actions may be given at once and will be executed in order for example <b>--action</b>=<i>verify-pin</i> <b>--action</b>=<i>request-certificate</i></dd></dl>
<dl> 
<dt><b>-s</b>, <b>--slot</b>=<i>ENUM</i></dt> 
<dd>What key slot to operate on (possible values=&quot;9a&quot;, &quot;9c&quot;, &quot;9d&quot;, &quot;9e&quot;, &quot;82&quot;, &quot;83&quot;, &quot;84&quot;, &quot;85&quot;, &quot;86&quot;, &quot;87&quot;, &quot;88&quot;, &quot;89&quot;, &quot;8a&quot;, &quot;8b&quot;, &quot;8c&quot;, &quot;8d&quot;, &quot;8e&quot;, &quot;8f&quot;, &quot;90&quot;, &quot;91&quot;, &quot;92&quot;, &quot;93&quot;, &quot;94&quot;, &quot;95&quot;, &quot;f9&quot;)</dd>
<dd>9a is for PIV Authentication 9c is for Digital Signature (PIN always checked) 9d is for Key Management 9e is for Card Authentication (PIN never checked) 82-95 is for Retired Key Management f9 is for Attestation</dd></dl>
<dl> 
<dt><b>--to-slot</b>=<i>ENUM</i></dt> 
<dd>What slot to move an existing key to (possible values=&quot;9a&quot;, &quot;9c&quot;, &quot;9d&quot;, &quot;9e&quot;, &quot;82&quot;, &quot;83&quot;, &quot;84&quot;, &quot;85&quot;, &quot;86&quot;, &quot;87&quot;, &quot;88&quot;, &quot;89&quot;, &quot;8a&quot;, &quot;8b&quot;, &quot;8c&quot;, &quot;8d&quot;, &quot;8e&quot;, &quot;8f&quot;, &quot;90&quot;, &quot;91&quot;, &quot;92&quot;, &quot;93&quot;, &quot;94&quot;, &quot;95&quot;, &quot;f9&quot;)</dd>
<dd>9a is for PIV Authentication 9c is for Digital Signature (PIN always checked) 9d is for Key Management 9e is for Card Authentication (PIN never checked) 82-95 is for Retired Key Management f9 is for Attestation</dd></dl>
<dl> 
<dt><b>-A</b>, <b>--algorithm</b>=<i>ENUM</i></dt> 
<dd>What algorithm to use (possible values=&quot;RSA1024&quot;, &quot;RSA2048&quot;, &quot;RSA3072&quot;, &quot;RSA4096&quot;, &quot;ECCP256&quot;, &quot;ECCP384&quot;, &quot;ED25519&quot;, &quot;X25519&quot; default=`RSA2048')</dd> 
<dt><b>-H</b>, <b>--hash</b>=<i>ENUM</i></dt> 
<dd>Hash to use for signatures (possible values=&quot;SHA1&quot;, &quot;SHA256&quot;, &quot;SHA384&quot;, &quot;SHA512&quot; default=`SHA256')</dd> 
<dt><b>-n</b>, <b>--new-key</b>=<i>STRING</i></dt> 
<dd>New management key to use for action set-mgm-key, if omitted key will be asked for</dd> 
<dt><b>--pin-retries</b>=<i>INT</i></dt> 
<dd>Number of retries before the pin code is blocked</dd> 
<dt><b>--puk-retries</b>=<i>INT</i></dt> 
<dd>Number of retries before the puk code is blocked</dd> 
<dt><b>-i</b>, <b>--input</b>=<i>STRING</i></dt> 
<dd>Filename to use as input, - for stdin (default=`-')</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>STRING</i></dt> 
<dd>Filename to use as output, - for stdout (default=`-')</dd> 
<dt><b>-K</b>, <b>--key-format</b>=<i>ENUM</i></dt> 
<dd>Format of the key being read/written (possible values=&quot;PEM&quot;, &quot;PKCS12&quot;, &quot;GZIP&quot;, &quot;DER&quot;, &quot;SSH&quot; default=`PEM')</dd> 
<dt><b>--compress</b></dt> 
<dd>Compress a large certificate using GZIP before import (default=off)</dd> 
<dt><b>--global</b></dt> 
<dd>Reset the whole device over all applications (default=off)</dd> 
<dt><b>-p</b>, <b>--password</b>=<i>STRING</i></dt> 
<dd>Password for decryption of private key file, if omitted password will be asked for</dd> 
<dt><b>-S</b>, <b>--subject</b>=<i>STRING</i></dt> 
<dd>The subject to use for certificate request</dd>
<dd>The subject must be written as: /CN=host.example.com/OU=test/O=example.com/</dd></dl>
<dl> 
<dt><b>--serial</b>=<i>INT</i></dt> 
<dd>Serial number of the self-signed certificate</dd> 
<dt><b>--valid-days</b>=<i>INT</i></dt> 
<dd>Time (in days) until the self-signed certificate expires (default=`365')</dd> 
<dt><b>-P</b>, <b>--pin</b>=<i>STRING</i></dt> 
<dd>Pin/puk code for verification, if omitted pin/puk will be asked for</dd> 
<dt><b>-N</b>, <b>--new-pin</b>=<i>STRING</i></dt> 
<dd>New pin/puk code for changing, if omitted pin/puk will be asked for</dd> 
<dt><b>--pin-policy</b>=<i>ENUM</i></dt> 
<dd>Set pin policy for action generate or import-key. Only available on YubiKey 4 or newer (possible values=&quot;never&quot;, &quot;once&quot;, &quot;always&quot;, &quot;matchonce&quot;, &quot;matchalways&quot;)</dd> 
<dt><b>--touch-policy</b>=<i>ENUM</i></dt> 
<dd>Set touch policy for action generate, import-key or set-mgm-key. Only available on YubiKey 4 or newer (possible values=&quot;never&quot;, &quot;always&quot;, &quot;cached&quot;)</dd> 
<dt><b>--id</b>=<i>INT</i></dt> 
<dd>Id of object for write/read object</dd> 
<dt><b>-f</b>, <b>--format</b>=<i>ENUM</i></dt> 
<dd>Format of data for write/read object (possible values=&quot;hex&quot;, &quot;base64&quot;, &quot;binary&quot; default=`hex')</dd> 
<dt><b>--attestation</b></dt> 
<dd>Add attestation cross-signature (default=off)</dd> 
<dt><b>-m</b>, <b>--new-key-algo</b>=<i>ENUM</i></dt> 
<dd>New management key algorithm to use for action set-mgm-key (possible values=&quot;TDES&quot;, &quot;AES128&quot;, &quot;AES192&quot;, &quot;AES256&quot; default=`TDES')</dd> 
<dt><b>--scp11</b></dt> 
<dd>Communication with the YubiKey is done over an encrypted channel. DEPRECATED! Please use the '--enc' flag instead (default=off)</dd> 
<dt><b>--enc</b></dt> 
<dd>Communication with the YubiKey is done over an encrypted channel (default=off)</dd>
</dl>
