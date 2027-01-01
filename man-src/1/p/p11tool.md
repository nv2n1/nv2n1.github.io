---
title: "p11tool(1)"
name: "p11tool"
section: "1"
letter: "p"
url: "/docs/linux/man/1-p11tool/"
description: "p11tool – GnuTLS PKCS #11 tool"
---

<p><b>p11tool</b> - GnuTLS PKCS #11 tool</p> <h2>SYNOPSIS</h2>
<p>p11tool [-flags] [-flag [value]] [--option-name[[=| ]value]] [url]</p><p>Operands and options may be intermixed. They will be reordered.</p><h2>DESCRIPTION</h2>
<p>Program that allows operations on PKCS #11 smart cards and security modules.</p>
<p>To use PKCS #11 tokens with GnuTLS the p11-kit configuration files need to be setup. That is create a .module file in /etc/pkcs11/modules with the contents 'module: /path/to/pkcs11.so'. Alternatively the configuration file /etc/gnutls/pkcs11.conf has to exist and contain a number of lines of the form 'load=/usr/lib/opensc-pkcs11.so'.</p>
<p>You can provide the PIN to be used for the PKCS #11 operations with the environment variables GNUTLS_PIN and GNUTLS_SO_PIN.</p>
 <h2>OPTIONS</h2> <h3>Tokens</h3>
<dl> 
<dt><b>--list-tokens</b></dt> 
<dd>List all available tokens.  </dd> 
<dt><b>--list-token-urls</b></dt> 
<dd>List the URLs available tokens. <p>This is a more compact version of --list-tokens.</p> </dd> 
<dt><b>--list-mechanisms</b></dt> 
<dd>List all available mechanisms in a token.  </dd> 
<dt><b>--initialize</b></dt> 
<dd>Initializes a PKCS #11 token.  </dd> 
<dt><b>--initialize-pin</b></dt> 
<dd>Initializes/Resets a PKCS #11 token user PIN.  </dd> 
<dt><b>--initialize-so-pin</b></dt> 
<dd>Initializes/Resets a PKCS #11 token security officer PIN. <p>This initializes the security officer's PIN. When used non-interactively use the GNUTLS_NEW_SO_PIN environment variables to initialize SO's PIN.</p> </dd> 
<dt><b>--set-pin</b>=<i>str</i></dt> 
<dd>Specify the PIN to use on token operations. <p>Alternatively the GNUTLS_PIN environment variable may be used.</p> </dd> 
<dt><b>--set-so-pin</b>=<i>str</i></dt> 
<dd>Specify the Security Officer's PIN to use on token initialization. <p>Alternatively the GNUTLS_SO_PIN environment variable may be used.</p> </dd>
</dl> <h3>Object listing</h3>
<dl> 
<dt><b>--list-all</b></dt> 
<dd>List all available objects in a token. <p>All objects available in the token will be listed. That includes objects which are potentially unaccessible using this tool.</p> </dd> 
<dt><b>--list-all-certs</b></dt> 
<dd>List all available certificates in a token. <p>That option will also provide more information on the certificates, for example, expand the attached extensions in a trust token (like p11-kit-trust).</p> </dd> 
<dt><b>--list-certs</b></dt> 
<dd>List all certificates that have an associated private key. <p>That option will only display certificates which have a private key associated with them (share the same ID).</p> </dd> 
<dt><b>--list-all-privkeys</b></dt> 
<dd>List all available private keys in a token. <p>Lists all the private keys in a token that match the specified URL.</p> </dd> 
<dt><b>--list-privkeys</b></dt> 
<dd>This is an alias for the <i>--list-all-privkeys</i> option.</dd> 
<dt><b>--list-keys</b></dt> 
<dd>This is an alias for the <i>--list-all-privkeys</i> option.</dd> 
<dt><b>--list-all-trusted</b></dt> 
<dd>List all available certificates marked as trusted.  </dd> 
<dt><b>--export</b></dt> 
<dd>Export the object specified by the URL. This option must not appear in combination with any of the following options: export-stapled, export-chain, export-pubkey.  </dd> 
<dt><b>--export-stapled</b></dt> 
<dd>Export the certificate object specified by the URL. This option must not appear in combination with any of the following options: export, export-chain, export-pubkey. <p>Exports the certificate specified by the URL while including any attached extensions to it. Since attached extensions are a p11-kit extension, this option is only available on p11-kit registered trust modules.</p> </dd> 
<dt><b>--export-chain</b></dt> 
<dd>Export the certificate specified by the URL and its chain of trust. This option must not appear in combination with any of the following options: export-stapled, export, export-pubkey. <p>Exports the certificate specified by the URL and generates its chain of trust based on the stored certificates in the module.</p> </dd> 
<dt><b>--export-pubkey</b></dt> 
<dd>Export the public key for a private key. This option must not appear in combination with any of the following options: export-stapled, export, export-chain. <p>Exports the public key for the specified private key</p> </dd> 
<dt><b>--info</b></dt> 
<dd>List information on an available object in a token.  </dd> 
<dt><b>--trusted</b></dt> 
<dd>This is an alias for the <i>--mark-trusted</i> option.</dd> 
<dt><b>--distrusted</b></dt> 
<dd>This is an alias for the <i>--mark-distrusted</i> option.</dd>
</dl> <h3>Key generation</h3>
<dl> 
<dt><b>--generate-privkey</b>=<i>str</i></dt> 
<dd>Generate private-public key pair of given type. <p>Generates a private-public key pair in the specified token. Acceptable types are RSA, ECDSA, Ed25519, and DSA. Should be combined with --sec-param or --bits.</p> </dd> 
<dt><b>--generate-rsa</b></dt> 
<dd>Generate an RSA private-public key pair. <p>Generates an RSA private-public key pair on the specified token. Should be combined with --sec-param or --bits.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--generate-dsa</b></dt> 
<dd>Generate a DSA private-public key pair. <p>Generates a DSA private-public key pair on the specified token. Should be combined with --sec-param or --bits.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--generate-ecc</b></dt> 
<dd>Generate an ECDSA private-public key pair. <p>Generates an ECDSA private-public key pair on the specified token. Should be combined with --curve, --sec-param or --bits.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--bits</b>=<i>num</i></dt> 
<dd>Specify the number of bits for the key generate. This option takes an integer number as its argument. <p>For applications which have no key-size restrictions the --sec-param option is recommended, as the sec-param levels will adapt to the acceptable security levels with the new versions of gnutls.</p> </dd> 
<dt><b>--curve</b>=<i>str</i></dt> 
<dd>Specify the curve used for EC key generation. <p>Supported values are secp192r1, secp224r1, secp256r1, secp384r1 and secp521r1.</p> </dd> 
<dt><b>--sec-param</b>=<i>security parameter</i></dt> 
<dd>Specify the security level. <p>This is alternative to the bits option. Available options are [low, legacy, medium, high, ultra].</p> </dd>
</dl> <h3>Writing objects</h3>
<dl> 
<dt><b>--set-id</b>=<i>str</i></dt> 
<dd>Set the CKA_ID (in hex) for the specified by the URL object. This option must not appear in combination with any of the following options: write. <p>Modifies or sets the CKA_ID in the specified by the URL object. The ID should be specified in hexadecimal format without a '0x' prefix.</p> </dd> 
<dt><b>--set-label</b>=<i>str</i></dt> 
<dd>Set the CKA_LABEL for the specified by the URL object. This option must not appear in combination with any of the following options: write, set-id. <p>Modifies or sets the CKA_LABEL in the specified by the URL object</p> </dd> 
<dt><b>--write</b></dt> 
<dd>Writes the loaded objects to a PKCS #11 token. <p>It can be used to write private, public keys, certificates or secret keys to a token. Must be combined with one of --load-privkey, --load-pubkey, --load-certificate option.</p> <p>When writing a certificate object, its CKA_ID is set to the same CKA_ID of the corresponding public key, if it exists on the token; otherwise it will be derived from the X.509 Subject Key Identifier of the certificate. If this behavior is undesired, write the public key to the token beforehand.</p> </dd> 
<dt><b>--delete</b></dt> 
<dd>Deletes the objects matching the given PKCS #11 URL.  </dd> 
<dt><b>--label</b>=<i>str</i></dt> 
<dd>Sets a label for the write operation.  </dd> 
<dt><b>--id</b>=<i>str</i></dt> 
<dd>Sets an ID for the write operation. <p>Sets the CKA_ID to be set by the write operation. The ID should be specified in hexadecimal format without a '0x' prefix.</p> </dd> 
<dt><b>--mark-wrap</b>, <b>--no-mark-wrap</b></dt> 
<dd>Marks the generated key to be a wrapping key. The <i>no-mark-wrap</i> form will disable the option. <p>Marks the generated key with the CKA_WRAP flag.</p> </dd> 
<dt><b>--mark-trusted</b>, <b>--no-mark-trusted</b></dt> 
<dd>Marks the object to be written as trusted. This option must not appear in combination with any of the following options: mark-distrusted. The <i>no-mark-trusted</i> form will disable the option. <p>Marks the object to be generated/written with the CKA_TRUST flag.</p> </dd> 
<dt><b>--mark-distrusted</b></dt> 
<dd>When retrieving objects, it requires the objects to be distrusted. This option must not appear in combination with any of the following options: mark-trusted. <p>Ensures that the objects retrieved have the CKA_X_TRUST flag. This is p11-kit trust module extension, thus this flag is only valid with p11-kit registered trust modules.</p> </dd> 
<dt><b>--mark-decrypt</b>, <b>--no-mark-decrypt</b></dt> 
<dd>Marks the object to be written for decryption. The <i>no-mark-decrypt</i> form will disable the option. <p>Marks the object to be generated/written with the CKA_DECRYPT flag set to true.</p> </dd> 
<dt><b>--mark-sign</b>, <b>--no-mark-sign</b></dt> 
<dd>Marks the object to be written for signature generation. The <i>no-mark-sign</i> form will disable the option. <p>Marks the object to be generated/written with the CKA_SIGN flag set to true.</p> </dd> 
<dt><b>--mark-ca</b>, <b>--no-mark-ca</b></dt> 
<dd>Marks the object to be written as a CA. The <i>no-mark-ca</i> form will disable the option. <p>Marks the object to be generated/written with the CKA_CERTIFICATE_CATEGORY as CA.</p> </dd> 
<dt><b>--mark-private</b>, <b>--no-mark-private</b></dt> 
<dd>Marks the object to be written as private. The <i>no-mark-private</i> form will disable the option. <p>Marks the object to be generated/written with the CKA_PRIVATE flag. The written object will require a PIN to be used.</p> </dd> 
<dt><b>--ca</b></dt> 
<dd>This is an alias for the <i>--mark-ca</i> option.</dd> 
<dt><b>--private</b></dt> 
<dd>This is an alias for the <i>--mark-private</i> option.</dd> 
<dt><b>--mark-always-authenticate</b>, <b>--no-mark-always-authenticate</b></dt> 
<dd>Marks the object to be written as always authenticate. The <i>no-mark-always-authenticate</i> form will disable the option. <p>Marks the object to be generated/written with the CKA_ALWAYS_AUTHENTICATE flag. The written object will Mark the object as requiring authentication (pin entry) before every operation.</p> </dd> 
<dt><b>--secret-key</b>=<i>str</i></dt> 
<dd>Provide a hex encoded secret key. <p>This secret key will be written to the module if --write is specified.</p> </dd> 
<dt><b>--load-privkey</b>=<i>file</i></dt> 
<dd>Private key file to use.  </dd> 
<dt><b>--load-pubkey</b>=<i>file</i></dt> 
<dd>Public key file to use.  </dd> 
<dt><b>--load-certificate</b>=<i>file</i></dt> 
<dd>Certificate file to use.  </dd>
</dl> <h3>Other options</h3>
<dl> 
<dt><b>-d</b> <i>num</i>, <b>--debug</b>=<i>num</i></dt> 
<dd>Enable debugging. This option takes an integer number as its argument. The value of <i>num</i> is constrained to being: <br/> <pre>in the range 0 through 9999</pre> <p>Specifies the debug level.</p> </dd> 
<dt><b>--outfile</b>=<i>str</i></dt> 
<dd>Output file.  </dd> 
<dt><b>--login</b>, <b>--no-login</b></dt> 
<dd>Force (user) login to token. The <i>no-login</i> form will disable the option.  </dd> 
<dt><b>--so-login</b>, <b>--no-so-login</b></dt> 
<dd>Force security officer login to token. The <i>no-so-login</i> form will disable the option. <p>Forces login to the token as security officer (admin).</p> </dd> 
<dt><b>--admin-login</b></dt> 
<dd>This is an alias for the <i>--so-login</i> option.</dd> 
<dt><b>--test-sign</b></dt> 
<dd>Tests the signature operation of the provided object. <p>It can be used to test the correct operation of the signature operation. If both a private and a public key are available this operation will sign and verify the signed data.</p> </dd> 
<dt><b>--sign-params</b>=<i>str</i></dt> 
<dd>Sign with a specific signature algorithm. <p>This option can be combined with --test-sign, to sign with a specific signature algorithm variant. The only option supported is 'RSA-PSS', and should be specified in order to use RSA-PSS signature on RSA keys.</p> </dd> 
<dt><b>--hash</b>=<i>str</i></dt> 
<dd>Hash algorithm to use for signing. <p>This option can be combined with test-sign. Available hash functions are SHA1, RMD160, SHA256, SHA384, SHA512, SHA3-224, SHA3-256, SHA3-384, SHA3-512.</p> </dd> 
<dt><b>--generate-random</b>=<i>num</i></dt> 
<dd>Generate random data. This option takes an integer number as its argument. <p>Asks the token to generate a number of bytes of random bytes.</p> </dd> 
<dt><b>-8</b>, <b>--pkcs8</b></dt> 
<dd>Use PKCS #8 format for private keys.  </dd> 
<dt><b>--inder</b>, <b>--no-inder</b></dt> 
<dd>Use DER/RAW format for input. The <i>no-inder</i> form will disable the option. <p>Use DER/RAW format for input certificates and private keys.</p> </dd> 
<dt><b>--inraw</b></dt> 
<dd>This is an alias for the <i>--inder</i> option.</dd> 
<dt><b>--outder</b>, <b>--no-outder</b></dt> 
<dd>Use DER format for output certificates, private keys, and DH parameters. The <i>no-outder</i> form will disable the option. <p>The output will be in DER or RAW format.</p> </dd> 
<dt><b>--outraw</b></dt> 
<dd>This is an alias for the <i>--outder</i> option.</dd> 
<dt><b>--provider</b>=<i>file</i></dt> 
<dd>Specify the PKCS #11 provider library. <p>This will override the default options in /etc/gnutls/pkcs11.conf</p> </dd> 
<dt><b>--provider-opts</b>=<i>str</i></dt> 
<dd>Specify parameters for the PKCS #11 provider library. <p>This is a PKCS#11 internal option used by few modules. <br/> Mainly for testing PKCS#11 modules.</p> <p><b>NOTE: THIS OPTION IS DEPRECATED</b></p> </dd> 
<dt><b>--detailed-url</b>, <b>--no-detailed-url</b></dt> 
<dd>Print detailed URLs. The <i>no-detailed-url</i> form will disable the option.  </dd> 
<dt><b>--only-urls</b></dt> 
<dd>Print a compact listing using only the URLs.  </dd> 
<dt><b>--batch</b></dt> 
<dd>Disable all interaction with the tool. <p>In batch mode there will be no prompts, all parameters need to be specified on command line.</p> </dd> 
<dt><b>-v</b> <i>arg</i>, <b>--version</b>=<i>arg</i></dt> 
<dd>Output version of program and exit. The default mode is `v', a simple version. The `c' mode will print copyright information and `n' will print the full copyright notice.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>To view all tokens in your system use: <br/> <br/>
</p>
<pre>$ p11tool --list-tokens
</pre>
<p>To view all objects in a token use: <br/> <br/>
</p>
<pre>$ p11tool --login --list-all &quot;pkcs11:TOKEN-URL&quot;
</pre>
<p>To store a private key and a certificate in a token run: <br/> <br/>
</p>
<pre>$ p11tool --login --write &quot;pkcs11:URL&quot; --load-privkey key.pem           --label &quot;Mykey&quot;
$ p11tool --login --write &quot;pkcs11:URL&quot; --load-certificate cert.pem           --label &quot;Mykey&quot;
</pre>
<p>Note that some tokens require the same label to be used for the certificate and its corresponding private key.</p>
<p>To generate an RSA private key inside the token use: <br/> <br/>
</p>
<pre>$ p11tool --login --generate-privkey rsa --bits 1024 --label &quot;MyNewKey&quot;           --outfile MyNewKey.pub &quot;pkcs11:TOKEN-URL&quot;
</pre><p>The bits parameter in the above example is explicitly set because some tokens only support limited choices in the bit length. The output file is the corresponding public key. This key can be used to general a certificate request with certtool.
<br/>
</p><pre>certtool --generate-request --load-privkey &quot;pkcs11:KEY-URL&quot;    --load-pubkey MyNewKey.pub --outfile request.pem
</pre> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd>
</dl> <h2>SEE ALSO</h2>
<p>certtool (1)</p>  <h2>COPYRIGHT</h2>
<p>Copyright (C) 2020-2023 Free Software Foundation, and others all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later</p> <h2>BUGS</h2>
<p>Please send bug reports to: bugs@gnutls.org</p>
