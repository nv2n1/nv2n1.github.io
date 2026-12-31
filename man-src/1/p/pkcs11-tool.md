---

title: "pkcs11-tool(1)"
name: "pkcs11-tool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pkcs11-tool/"
description: "pkcs11-tool – utility for managing and using PKCS #11 security tokens"
---

<p>pkcs11-tool – utility for managing and using PKCS #11 security tokens</p> <h2>SYNOPSIS</h2>
<pre><code>pkcs11-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pkcs11-tool</b> utility is used to manage the data objects on smart cards and similar PKCS #11 security tokens. Users can list and read PINs, keys and certificates stored on the token. User PIN authentication is performed for those operations that require it.</p> <h2>OPTIONS</h2>
<p><b>--attr-from</b> <i>filename</i></p>
<p>Extract information from <i>filename</i> (DER-encoded certificate file) and create the corresponding attributes when writing an object to the token. Example: the certificate subject name is used to create the CKA_SUBJECT attribute.</p>
<p><b>--change-pin</b>, <b>-c</b></p>
<p>Change the user PIN on the token</p>
<p><b>--unlock-pin</b></p>
<p>Unlock User PIN (without <b>--login</b> unlock in logged in session; otherwise <b>--login-type</b> has to be 'context-specific').</p>
<p><b>--hash</b>, <b>-h</b></p>
<p>Hash some data.</p>
<p><b>--hash-algorithm</b> <i>mechanism</i></p>
<p>Specify hash algorithm used with RSA-PKCS-PSS signature or RSA-OAEP decryption. Allowed values are &quot;SHA-1&quot;, &quot;SHA256&quot;, &quot;SHA384&quot;, &quot;SHA512&quot;, and some tokens may also allow &quot;SHA224&quot;. Default is &quot;SHA-1&quot;.</p><p>Note that the input to RSA-PKCS-PSS has to be of the size equal to the specified hash algorithm. E.g., for SHA256 the signature input must be exactly 32 bytes long (for mechanisms SHA256-RSA-PKCS-PSS there is no such restriction). For RSA-OAEP, the plaintext input size mLen must be at most keyLen - 2 - 2*hashLen. For example, for RSA 3072-bit key and SHA384, the longest plaintext to encrypt with RSA-OAEP is (with all sizes in bytes): 384 - 2 - 2*48 = 286, aka 286 bytes.</p> <p><b>--id</b> <i>id</i>, <b>-d</b> <i>id</i></p>
<p>Specify the id of the object to operate on.</p>
<p><b>--init-pin</b></p>
<p>Initializes the user PIN. This option differs from <b>--change-pin</b> in that it sets the user PIN for the first time. Once set, the user PIN can be changed using <b>--change-pin</b>.</p>
<p><b>--init-token</b></p>
<p>Initialize a token: set the token label as well as a Security Officer PIN (the label must be specified using <b>--label</b>).</p>
<p><b>--input-file</b> <i>filename</i>, <b>-i</b> <i>filename</i></p>
<p>Specify the path to a file for input.</p>
<p><b>--keypairgen</b>, <b>-k</b></p>
<p>Generate a new key pair (public and private pair.)</p>
<p><b>--keygen</b></p>
<p>Generate a new key.</p>
<p><b>--key-type</b> <i>specification</i></p>
<p>Specify the type and (not always compulsory) flavour (byte-wise symmetric key length, bit-wise asymmetric key length, elliptic curve identifier, etc.) of the key to create, for example RSA:2048, EC:prime256v1, EC:ED25519, EC:X448, GOSTR3410-2012-256:B, DES:8, DES3:24, AES:16, AES:, CHACHA20, POLY1305 or GENERIC:64. If the key type was incompletely specified, possible values are listed.</p>
<p><b>--usage-sign</b></p>
<p>Specify 'sign' key usage flag (sets SIGN in privkey, sets VERIFY in pubkey).</p>
<p><b>--usage-decrypt</b></p>
<p>Specify 'decrypt' key usage flag.</p><p>For RSA keys, sets DECRYPT in privkey and ENCRYPT in pubkey. For secret keys, sets both DECRYPT and ENCRYPT.</p> <p><b>--usage-derive</b></p>
<p>Specify 'derive' key usage flag (EC only).</p>
<p><b>--usage-wrap</b></p>
<p>Specify 'wrap' key usage flag.</p>
<p><b>--usage-encapsulate</b></p>
<p>Specify 'encapsulate' key usage flag (sets DECAPSULATE in privkey, sets ENCAPSULATE in pubkey).</p>
<p><b>--label</b> <i>name</i>, <b>-a</b> <i>name</i></p>
<p>Specify the name of the object to operate on (or the token label when <b>--init-token</b> is used).</p>
<p><b>--list-mechanisms</b>, <b>-M</b></p>
<p>Display a list of mechanisms supported by the token.</p>
<p><b>--list-objects</b>, <b>-O</b></p>
<p>Display a list of objects.</p><p>The options <b>--keytype</b>, <b>--label</b> , <b>--id</b> or <b>--application-id</b> can be used to filter the listed objects.</p> <p><b>--list-slots</b>, <b>-L</b></p>
<p>Display a list of available slots on the token.</p>
<p><b>--list-token-slots</b>, <b>-T</b></p>
<p>List slots with tokens.</p>
<p><b>--list-interfaces</b></p>
<p>List interfaces of PKCS #11 3.0 library.</p>
<p><b>--session-rw</b>,</p>
<p>Forces to open the PKCS#11 session with CKF_RW_SESSION.</p>
<p><b>--login</b>, <b>-l</b></p>
<p>Authenticate to the token before performing other operations. This option is not needed if a PIN is provided on the command line.</p>
<p><b>--login-type</b></p>
<p>Specify login type ('so', 'user', 'context-specific'; default:'user').</p>
<p><b>--mechanism</b> <i>mechanism</i>, <b>-m</b> <i>mechanism</i></p>
<p>Use the specified <i>mechanism</i> for token operations. See <b>-M</b> for a list of mechanisms supported by your token. The mechanism can also be specified in hexadecimal, e.g., <i>0x80001234</i>.</p>
<p><b>--mgf</b> <i>function</i></p>
<p>Use the specified Message Generation Function (MGF) <i>function</i> for RSA-PKCS-PSS signatures or RSA-OAEP decryptions. Supported arguments are MGF1-SHA1 to MGF1-SHA512 if supported by the driver. The default is based on the hash selection.</p>
<p><b>--module</b> <i>mod</i></p>
<p>Specify a PKCS#11 module (or library) to load.</p>
<p><b>--moz-cert</b> <i>filename</i>, <b>-z</b> <i>filename</i></p>
<p>Test a Mozilla-like key pair generation and certificate request. Specify the <i>filename</i> to the certificate file.</p>
<p><b>--output-file</b> <i>filename</i>, <b>-o</b> <i>filename</i></p>
<p>Specify the path to a file for output.</p>
<p><b>--pin</b> <i>pin</i>, <b>-p</b> <i>pin</i></p>
<p>Use the given <i>pin</i> for token operations. If set to env:<i>VARIABLE</i>, the value of the environment variable <i>VARIABLE</i> is used. WARNING: Be careful using this option as other users may be able to read the command line from the system or if it is embedded in a script. If set to env:<i>VARIABLE</i>, the value of the environment variable <i>VARIABLE</i> is used.</p><p>This option will also set the <b>--login</b> option.</p> <p><b>--public-key-info</b></p>
<p>Read public key from the module using &quot;CKA_PUBLIC_KEY_INFO&quot; (use with <b>--read-object --type public</b>). The output is a &quot;SubjectPublicKeyInfo&quot; i.e. as used in certificates and openssl.</p>
<p><b>--puk</b> <i>puk</i></p>
<p>Supply User PUK on the command line.</p>
<p><b>--new-pin</b> <i>pin</i></p>
<p>Supply new User PIN on the command line.</p>
<p><b>--sensitive</b></p>
<p>Set the CKA_SENSITIVE attribute (object cannot be revealed in plaintext).</p>
<p><b>--extractable</b></p>
<p>Set the CKA_EXTRACTABLE attribute (object can be extracted)</p>
<p><b>--undestroyable</b></p>
<p>Set the CKA_DESTROYABLE attribute to false (object cannot be destroyed)</p>
<p><b>--set-id</b> <i>id</i>, <b>-e</b> <i>id</i></p>
<p>Set the CKA_ID of the object.</p>
<p><b>--show-info</b>, <b>-I</b></p>
<p>Display general token information.</p>
<p><b>--sign</b>, <b>-s</b></p>
<p>Sign some data.</p>
<p><b>--decrypt</b>,</p>
<p>Decrypt some data.</p>
<p><b>--encrypt</b>,</p>
<p>Encrypt some data.</p>
<p><b>--unwrap</b>,</p>
<p>Unwrap key.</p>
<p><b>--wrap</b>,</p>
<p>Wrap key.</p>
<p><b>--derive</b>,</p>
<p>Derive a secret key using another key and some data.</p>
<p><b>--derive-pass-der</b>,</p>
<p>Derive ECDHpass DER encoded pubkey for compatibility with some PKCS#11 implementations</p>
<p><b>--salt-len</b> <i>bytes</i></p>
<p>Specify how many bytes of salt should be used in RSA-PSS signatures. Accepts two special values: &quot;-1&quot; means salt length equals to digest length, &quot;-2&quot; or &quot;-3&quot; means use maximum permissible length. For verify operation &quot;-2&quot; means that the salt length is automatically recovered from signature. The value &quot;-2&quot; for the verify operation is supported for opensc pkcs#11 module only. Default is digest length (-1).</p>
<p><b>--slot</b> <i>id</i></p>
<p>Specify the id of the slot to use (accepts HEX format with 0x.. prefix or decimal number).</p>
<p><b>--slot-description</b> <i>description</i></p>
<p>Specify the description of the slot to use.</p>
<p><b>--slot-index</b> <i>index</i></p>
<p>Specify the index of the slot to use.</p>
<p><b>--object-index</b> <i>index</i></p>
<p>Specify the index of the object to use.</p>
<p><b>--use-locking</b></p>
<p>Tell pkcs11 module it should use OS thread locking.</p>
<p><b>--test-threads</b> <i>options</i></p>
<p>Test a pkcs11 module's thread implication. (See source code).</p>
<p><b>--token-label</b> <i>label</i></p>
<p>Specify the label of token. Will be used the first slot, that has the inserted token with this label.</p>
<p><b>--so-pin</b> <i>pin</i></p>
<p>Use the given <i>pin</i> as the Security Officer PIN for some token operations (token initialization, user PIN initialization, etc). If set to env:<i>VARIABLE</i>, the value of the environment variable <i>VARIABLE</i> is used. The same warning as <b>--pin</b> also applies here.</p>
<p><b>--test</b>, <b>-t</b></p>
<p>Perform some tests on the token. This option is most useful when used with either <b>--login</b> or <b>--pin</b>.</p>
<p><b>--test-hotplug</b></p>
<p>Test hotplug capabilities (C_GetSlotList + C_WaitForSlotEvent).</p>
<p><b>--private</b></p>
<p>Set the CKA_PRIVATE attribute (object is only viewable after a login).</p>
<p><b>--always-auth</b></p>
<p>Set the CKA_ALWAYS_AUTHENTICATE attribute to a private key object. If set, the user has to supply the PIN for each use (sign or decrypt) with the key.</p>
<p><b>--allowed-mechanisms</b> <i>mechanisms</i></p>
<p>Sets the CKA_ALLOWED_MECHANISMS attribute to a key objects when importing an object or generating a keys. The argument accepts comma-separated list of algorithmsm, that can be used with the given key.</p>
<p><b>--test-ec</b></p>
<p>Test EC (best used with the <b>--login</b> or <b>--pin</b> option).</p>
<p><b>--test-fork</b></p>
<p>Test forking and calling C_Initialize() in the child.</p>
<p><b>--type</b> <i>type</i>, <b>-y</b> <i>type</i></p>
<p>Specify the type of object to operate on. Valid value are cert, privkey, pubkey, secrkey and data.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Cause <b>pkcs11-tool</b> to be more verbose.</p><p>NB! This does not affect OpenSC debugging level! To set OpenSC PKCS#11 module into debug mode, set the <i>OPENSC_DEBUG</i> environment variable to a non-zero number.</p> <p><b>--verify</b>,</p>
<p>Verify signature of some data.</p>
<p><b>--read-object</b>, <b>-r</b></p>
<p>Get object's CKA_VALUE attribute (use with <b>--type</b>).</p>
<p><b>--delete-object</b>, <b>-b</b></p>
<p>Delete an object.</p>
<p><b>--application-label</b> <i>label</i></p>
<p>Specify the application label of the data object (use with <b>--type</b> data).</p>
<p><b>--application-id</b> <i>id</i></p>
<p>Specify the application ID of the data object (use with <b>--type</b> data).</p>
<p><b>--issuer</b> <i>data</i></p>
<p>Specify the issuer in hexadecimal format (use with <b>--type</b> cert).</p>
<p><b>--subject</b> <i>data</i></p>
<p>Specify the subject in hexadecimal format (use with <b>--type</b> cert/privkey/pubkey).</p>
<p><b>--signature-file</b> <i>filename</i></p>
<p>The path to the signature file for signature verification</p>
<p><b>--signature-format</b> <i>format</i></p>
<p>Format for ECDSA signature: 'rs' (default), 'sequence', 'openssl'.</p>
<p><b>--write-object</b> <i>filename</i>, <b>-w</b> <i>filename</i></p>
<p>Write a key or certificate object to the token. <i>filename</i> points to the DER-encoded certificate or key file.</p>
<p><b>--generate-random</b> <i>num</i></p>
<p>Get <i>num</i> bytes of random data.</p>
<p><b>--allow-sw</b></p>
<p>Allow using software mechanisms that do not have the CKF_HW flag set. May be required when using software tokens and emulators.</p>
<p><b>--iv</b> <i>data</i></p>
<p>Initialization vector for symmetric ciphers. The <i>data</i> is hexadecimal number, i.e. &quot;000013aa7bffa0&quot;.</p>
<p><b>--mac-general-param</b> <i>num</i></p>
<p>Sets the length of the MAC for the general-length MACing mechanisms to <i>num</i> bytes.</p>
<p><b>--aad</b> <i>data</i></p>
<p>Additional authenticated data for AEAD ciphers. The <i>data</i> is an hexadecimal number.</p>
<p><b>--tag-bits-len</b> <i>num</i></p>
<p>Sets the length of the tag for AEAD ciphers to <i>num</i> bits.</p>
<p><b>--salt-file</b> <i>filename</i></p>
<p>Specify the file containing the salt for HKDF (optional)</p>
<p><b>--info-file</b> <i>filename</i></p>
<p>Specify the file containing the info for HKDF (optional)</p>
<p><b>--uri</b> <i>value</i></p>
<p>Specify the PKCS#11 URI for module, slot, token or object</p>
<p><b>--uri-with-slot-id</b></p>
<p>Include SlotId in PKCS#11 URI</p> <h2>EXAMPLES</h2>
<p>Perform a basic functionality test of the card:</p>
 <pre>pkcs11-tool --test --login</pre> <p>List all certificates on the smart card:</p>
 <pre>pkcs11-tool --list-objects --type cert</pre> <p>Read the certificate with ID <i>CERT_ID</i> in DER format from smart card and convert it to PEM via OpenSSL:</p>
 <pre>pkcs11-tool --read-object --id $CERT_ID --type cert \
					--output-file cert.der
openssl x509 -inform DER -in cert.der -outform PEM &gt; cert.pem
			</pre> <p>Write a certificate to token:</p>
 <pre>pkcs11-tool --login --write-object certificate.der --type cert</pre> <p>Generate new RSA Key pair:</p>
 <pre>pkcs11-tool --login --keypairgen --key-type RSA:2048</pre> <p>Generate new extractable RSA Key pair:</p>
 <pre>pkcs11-tool --login --keypairgen --key-type RSA:2048 --extractable</pre> <p>Generate an elliptic curve key pair with OpenSSL and import it to the card as <i>$ID</i>:</p>
 <pre>openssl genpkey -out EC_private.der -outform DER \
	-algorithm EC -pkeyopt ec_paramgen_curve:P-521
pkcs11-tool --write-object EC_private.der --id &quot;$ID&quot; \
	--type privkey --label &quot;EC private key&quot; -p &quot;$PIN&quot;
openssl pkey -in EC_private.der -out EC_public.der \
	-pubout -inform DER -outform DER
pkcs11-tool --write-object EC_public.der --id &quot;$ID&quot; \
	--type pubkey  --label &quot;EC public key&quot; -p $PIN</pre> <p>List private keys:</p>
 <pre>pkcs11-tool --login --list-objects --type privkey</pre> <p>Sign some data stored in file data using the private key with ID <i>ID</i> and using the RSA-PKCS mechanism:</p>
 <pre>pkcs11-tool --sign --id $ID --mechanism RSA-PKCS \
	--input-file data --output-file data.sig
			</pre> <p>The same is also possible by piping the data from stdin rather than specifying a input file:</p>
 <pre>dd if=data bs=128 count=1 \
	| pkcs11-tool --sign --id $ID --mechanism RSA-PKCS \
	&gt; data.sig
			</pre> <p>Verify the signed data:</p>
 <pre>pkcs11-tool --id ID --verify -m RSA-PKCS \
	--input-file data --signature-file data.sig
			</pre> <p>To encrypt file using the AES key with ID 85 and using mechanism AES-CBC with padding:</p>
 <pre>pkcs11-tool --login --encrypt --id 85 -m AES-CBC-PAD \
	--iv &quot;00000000000000000000000000000000&quot; \
	-i file.txt -o encrypted_file.data
				</pre> <p>Decipher the encrypted file:</p>
 <pre>pkcs11-tool --login --decrypt --id 85 -m AES-CBC-PAD \
	--iv &quot;00000000000000000000000000000000&quot; \
	--i encrypted_file.data -o decrypted.txt
				</pre> <p>Use the key with ID 75 using mechanism AES-CBC-PAD, with initialization vector &quot;00000000000000000000000000000000&quot; to wrap the key with ID 76 into output file exported_aes.key</p>
 <pre>pkcs11-tool --login --wrap --id 75 --mechanism AES-CBC-PAD \
	--iv &quot;00000000000000000000000000000000&quot; \
	--application-id 76 \
	--output-file exported_aes.key
				</pre> <p>Use the key with ID 22 and mechanism RSA-PKCS to unwrap key from file aes_wrapped.key. After a successful unwrap operation, a new AES key is created on token. ID of this key is set to 90 and label of this key is set to unwrapped-key Note: for the MyEID card, the AES key size must be present in key specification i.e. AES:16</p>
 <pre>pkcs11-tool --login --unwrap --mechanism RSA-PKCS --id 22 \
	-i aes_wrapped.key --key-type AES: \
	--application-id 90 --application-label unwrapped-key
				</pre> <p>Use the SO-PIN to initialize or re-set the PIN:</p>
 <pre>pkcs11-tool --login --login-type so --init-pin
				</pre>  <h2>AUTHORS</h2>
<p><b>pkcs11-tool</b> was written by Olaf Kirch &lt;okir@suse.de&gt;.</p>
