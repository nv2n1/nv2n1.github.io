---
title: "p11kmip(1)"
name: "p11kmip"
section: "1"
letter: "p"
url: "/docs/linux/man/1-p11kmip/"
description: "p11kmip – Transfer cryptographic keys between PKCS #11 and KMIP."
---

<p>p11kmip – Transfer cryptographic keys between PKCS #11 and KMIP.</p> <h2>SYNOPSIS</h2>
<p>p11kmip command [OPTIONS]</p><p>p11kmip --help|-h p11kmip --version|-v</p><h2>DESCRIPTION</h2>
<p>The <b>p11kmip</b> tool can be used to transfer target keys between a PKCS #11 key repository and a KMIP server. Target keys may be imported or exported, and are wrapped using public-key cryptography during transit. Keys used for wrapping may also be sent and received. Only AES keys are supported as target keys, and only RSA is supported for key wrapping.</p> <h3>KMIP CLIENT AUTHENTICATION</h3>
<p>KMIP authenticates the users with the client certificate exchanged during TLS handshake. Thus, the client must generate a private RSA or EC key and a client certificate. The client certificate must be registered with the KMIP server. This is a KMIP server product-specific out-of-band process, which is not described here. The client certificate can be a self-signed certificate or a CA-signed certificate. In a production environment, use a CA-signed certificate.</p>
<p>The client private key identifies the client to the KMIP server, and thus must be kept secret. If the client private key gets stolen by an attacker then the attacker can identify itself at the KMIP server and thus gets access to the keys stored in the KMIP server.</p> <h3>USING A CLEAR CLIENT KEY</h3>
<p>You can generate the client private key with OpenSSL command line tools. In this case, the private key is a clear key stored in a PEM file. For security reasons, store the client private key in a password-protected PEM file. See an example on how to create a password-protected client key and a self-signed certificate using OpenSSL commands:</p>
<p><b></b> <br/> <b> openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 \</b> <br/> <b> -out '/path_to_client_key/client.key' -pass stdin \</b> <br/> <b> -aes-256-cbc</b> <b></b></p>
<p>If you want to generate an EC key instead, use <b>-algorithm EC</b> and <b>-pkeyopt ec_paramgen_curve:&lt;curve-name&gt;</b>. Create a self-signed certificate with the just generated client key as follows:</p>
<p><b></b> <br/> <b> openssl req -x509 -key '/path_to_client_key/client.key' \</b> <br/> <b> -out '/path_to_client_certificate/selfsigned_client.crt' \</b> <br/> <b> -nodes -days 3650 \</b> <br/> <b> -subj '/CN=www.mydom.com/O=My Company Name LTD./C=US'</b> <b></b></p>
<p>When using a password-protected client key PEM file, then you are prompted for the PEM password. You are also prompted for further information for the certificate to create, unless these details are supplied via the OpenSSL config file. Refer to the man page of the <b>openssl req</b> command for further details.</p>
<p>If you want to generate a CA-signed certificate instead, omit the <b>-x509</b> option. Thus, the command generates a certificate signing request instead, that you pass to the CA. With this request, you let the CA sign the certificate and issue a CA-signed certificate for you.</p> <h3>USING AN HSM-PROTECTED CLIENT KEY</h3>
<p>A more secure way to protect the client private key is to generate and store the client key inside a PKCS#11 token. If a secure key token, such as a CCA or EP11 token, is used then the client private key is HSM protected and can not be stolen. This requires the use of a PKCS#11 OpenSSL provider (with OpenSSL 3.0.0 or later), that is, the <b>pkcs11-provider</b> from <b>https://github.com/latchset/pkcs11-provider</b>. The PKCS#11 provider must be installed and configured properly to allow access to openCryptoki. Use an OpenSSL configuration file similar to the following:</p>
<p><b></b> <br/> <b> [openssl_init]</b> <br/> <b> providers = provider_sect</b></p>
<p> <br/> [provider_sect] <br/> default = default_sect <br/> pkcs11 = pkcs11_sect</p>
<p> <br/> [default_sect] <br/> activate = 1</p>
<p> <br/> [pkcs11_sect] <br/> pkcs11-module-path = /path/to/libopencryptoki.so <br/> activate = 1 <b></b></p>
<p>Generate an RSA client key pair in a PKCS#11 token:</p>
<p><b></b> <br/> <b> p11sak generate-key rsa 2048 --label '&lt;name-of-client-key&gt;' --slot &lt;n&gt;</b> <b></b></p>
<p>If you want to generate an EC key instead, use:</p>
<p><b></b> <br/> <b> p11sak generate-key EC &lt;curve-name&gt; --label '&lt;name-of-client-key&gt;' --slot &lt;n&gt;</b> <b></b></p>
<p>Then export the private client key as a URI-PEM file. A URI-PEM file contains a PKCS#11 URI referencing the key in the PKCS#11 token, but no key material. By default, the PKCS#11 URI does not contain the PKCS#11 user PIN. Refer to the man page of <b>p11sak</b>(1) and option <b>--uri-pem</b> for details about how to include the PKCS#11 user PIN or a PIN source into the URI.</p>
<p><b></b> <br/> <b> p11sak export-key --label '&lt;name-of-client.key&gt;:prv' --uri-pem \</b> <br/> <b> --file '/path_to_client_key/client.key' \</b> <br/> <b> --slot &lt;n&gt;&gt;</b> <b></b></p>
<p>With that private client key as URI-PEM file you can create a self-signed certificate using the following OpenSSL command:</p>
<p><b></b> <br/> <b> openssl req -x509 -key '/path_to_client_key/client.key' \</b> <br/> <b> -out '/path_to_client_certificate/selfsigned_client.crt' \</b> <br/> <b> -nodes -days 3650 \</b> <br/> <b> -subj '/CN=www.mydom.com/O=My Company Name LTD./C=US'</b> <b></b></p>
<p>You are prompted for the PKCS#11 user PIN, unless the user PIN is contained in the PKCS#11 URI. You are also prompted for further information for the certificate to create, unless these details are supplied via the OpenSSL config file. Refer to the man page of the <b>openssl req</b> command for further details.</p>
<p>If you want to generate a CA-signed certificate instead, omit the <b>-x509</b> option. Thus, the command generates a certificate signing request instead, that you pass to the CA. With this request, you let the CA sign the certificate and issue a CA-signed certificate for you.</p>
<p>Instead of using an URI-PEM file, you can also use the PKCS#11 URI directly. Use the <b>p11sak list-key</b> command with the <b>--long</b> option to display the PKCS#11 URI of the client private key object. Then specify this URI as-is at the <b>-key</b> option of the <b>openssl req</b> command from above:</p>
<p><b></b> <br/> <b> openssl req -x509 -key 'pkcs11:....;type=private' \</b> <br/> <b> -out '/path_to_client_certificate/selfsigned_client.crt' \</b> <br/> <b> -nodes -days 3650 \</b> <br/> <b> -subj '/CN=www.mydom.com/O=My Company Name LTD./C=US'</b> <b></b></p>
<p>There is no need to export the client private key as URI-PEM file in this case.</p> <h3>USING THE CLIENT KEY AND CERTIFICATE WITH P11KMIP</h3>
<p>Use the private client key as URI-PEM (<b>'/path_to_client_key/client.key'</b>) or as PKCS#11 URI (<b>'pkcs11:....;type=private'</b>) and the client certificate (<b>'/path_to_client_certificate/selfsigned_client.crt'</b>) with the <b>p11kmip</b> commands described below. You can specify the client key and client certificate using options <b>--kmip-client-key</b> and <b>--kmip-client-cert</b>, or in the <b>/etc/opencryptoki/p11kmip.conf</b> configuration file, or via environment variables.</p>
<p>When using a URI-PEM file, or a password-protected PEM file as client key, then you are prompted for the PKCS#11 user PIN or the PEM password when the <b>p11kmip</b> tool reads the client key PEM file, unless the PEM password is specified using the <b>--pem-password</b> option. The prompt looks like this:</p>
<p><b></b> <br/> <b> Please enter PEM password for '/path_to_client_key/client.key':</b> <b></b></p>
<p>Note that the prompt message is the same when using a URI-PEM file, and it is prompting for the PKCS#11 user PIN. For a URI-PEM file, the PEM password is the PKCS#11 user PIN required to access the PKCS#11 token that contains the key the URI is referring to.</p>
<p>If you specify a PKCS#11 URI directly as client private key, then you are explicitely prompted for the PKCS#11 user PIN for the specified URI.</p> <h2>COMMANDS</h2>
<p>The <b>p11kmip</b> tool supports commands to import and export keys between a PKCS #11 token repository and KMIP server.</p> <h3>Importing target keys</h3>
<p><b>p11kmip</b> <b>import-key</b>|<b>import</b>|<b>imp</b> <b>--targkey-label</b>|<b>-t</b> <i>TARGKEY-LABEL</i> <b>--wrapkey-label</b>|<b>-w</b> <i>WRAPKEY-LABEL</i> [<b>--unwrapkey-label</b>|<b>-u</b> <i>UNWRAPKEY-LABEL</i>] [<b>--send-wrapkey</b>] [<b>--targkey-attrs</b> <i>TARGKEY-ATTRS</i>] [<b>--targkey-id</b> <i>ID</i>] [<b>--gen-targkey</b>] [<b>--targkey-length</b> <i>LENGTH</i>] [<b>OPTIONS</b>]</p>
<p>Use the <b>import-key</b> command to import a target key located on a KMIP server to a PKCS #11 token repository. Importing a key from a KMIP server requires a wrapping key present on the server with its corresponding unwrapping key present in a local PKCSCurrently RSA is supported for wrapping and unwrapping keys and AES is supported for target keys.</p>
<p>The <b>--targkey-label</b>|<b>-t</b> <i>TARGKEY-LABEL</i> option specifies the KMIP name attribute of the target key to be imported. Once imported into the PKCS #11 token repository, the <b>CKA_LABEL</b> attribute of the target key will be set to the same value as <i>TARGKEY-LABEL</i>. The <b>--wrapkey-label</b>|<b>-w</b> <i>WRAPKEY-LABEL</i> option specifies the KMIP name attribute of the key to be used for wrapping. This wrapping key must already be present on the KMIP server, unless the <b>--send-wrapkey</b> option is specified.</p>
<p>The imported key will be unwrapped using a corresponding unwrapping key located in the PKCS #11 token repository with a <b>CKA_LABEL</b> attribute value that is the same as <i>WRAPKEY-LABEL</i> , unless the <b>--unwrapkey-label | -u</b> <i>UNWRAPKEY-LABEL</i> option identifies a different private key instead.</p>
<p>When the <b>--send-wrapkey</b> option is specified, the <b>--wrapkey-label</b>|<b>-w</b> <i>WRAPKEY-LABEL</i> option will instead be used to identify a public key located in the PKCS #11 token repository, with a <b>CKA_LABEL</b> attribute value that is the same as specified by <i>WRAPKEY-LABEL</i>. This public key is sent and registered on the KMIP server with a KMIP name specified by <b>--wrapkey-label</b>. The public key will then be used for wrapping.</p>
<p>After the import operation has been completed successfully, information will be displayed about the keys involved. This includes the <b>CKA_LABEL</b> attribute values of the imported target key and wrapping key, the KMIP UID attributes of both keys, and a SHA-256 digest of the imported target key from both the KMIP server and the PKCS #11 token repository.</p>
<p>Example: <br/> Target Key <br/> PKCS#11 Label...TARGET_KEY_LABEL <br/> PKCS#11 Digest..FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF <br/> KMIP UID........TARGET_KEY_UUID <br/> KMIP Digest.....AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA <br/> Wrapping Key <br/> PKCS#11 Label...WRAPPING_KEY_LABEL <br/> KMIP UID........WRAPPING_KEY_UUID</p>
<p>The <b>--targkey-attrs</b> <i>TARGKEY-ATTRS</i> option can be used to set the boolean attributes of the imported target key (see below for detailed description of the attributes). The <b>--targkey-id</b> <i>ID</i> option may be used to set the value of the <b>CKA_ID</b> attribute of the target key.</p>
<p>When the <b>--gen-targkey</b> option is specified, the target key will first be generated on the KMIP server. In this case, the value of the <b>--targkey-label</b>|<b>-t</b> <i>TARGKEY-LABEL</i> option will be used as the KMIP name attribute of the generated key. Currently, only AES symmetric keys may be generated in this way.</p>
<p>The <b>--targkey-length</b> <i>LENGTH</i> option may be used to specify the length of the generated with the <b>--gen-targkey</b> option, and is only valid when specified with that option. <i>LENGTH</i> must be one of 128, 192, or 256. The default is 256.</p>
<p>See below for a detailed description of <b>OPTIONS</b>. The <b>--help</b>|<b>-h</b> option will also show the arguments and options available.</p> <h3>Exporting target keys</h3>
<p><b>p11kmip</b> <b>export-key</b>|<b>export</b>|<b>exp</b> <b>--targkey-label</b>|<b>-t</b> <i>TARGKEY-LABEL</i> <b>--wrapkey-label</b>|<b>-w</b> <i>WRAPKEY-LABEL</i> [<b>--retr-wrapkey</b>] [<b>--wrapkey-attrs</b> <i>WRAPKEY-ATTRS</i>] [<b>--wrapkey-id</b> <i>ID</i>] [<b>OPTIONS</b>]</p>
<p>Use the <b>export-key</b> command to export a target key located in a PKCS #11 token repository to a KMIP server. Exporting a key from a PKCS #11 slot to a KMIP server requires an unwrapping key to be present on the server with a corresponding wrapping key present in the PKCS #11 slot. Currently only RSA is supported for wrapping and unwrapping keys and AES for target keys.</p>
<p>The <b>--targkey-label</b>|<b>-t</b> <i>TARGKEY-LABEL</i> option specifies the <b>CKA_LABEL</b> attribute value of the target key to be exported. Once exported to the KMIP server, the KMIP name attribute of the target key will be set to the same value as <i>TARGKEY-LABEL</i>. The <b>--wrapkey-label</b>|<b>-w</b> <i>WRAPKEY-LABEL</i> option species the <b>CKA_LABEL</b> attribute value of key to be used for wrapping the exported key. The wrapping key must already be present in PKCS #11 token repository, unless the <b>--retr-wrapkey</b> option is specified.</p>
<p>The exported key will be unwrapped corresponding unwrapping key located on the KMIP server with a KMIP name attribute that is the same as <i>WRAPKEY-LABEL</i></p>
<p>When the <b>--retr-wrapkey</b> option is specified, the <b>--wrapkey-label</b>|<b>-w</b> <i>WRAPKEY-LABEL</i> option will instead be used to identify a wrapping key located on the KMIP server with a KMIP name attribute that is the same as <i>WRAPKEY-LABEL</i>. This wrapping key will be retrieved from the KMIP server and imported into the PKCS #11 token repository, with a <b>CKA_LABEL</b> attribute value of <i>WRAPKEY-LABEL</i> , and used to wrap the exported key. When the wrapping key is being retrieved from the KMIP server, the <b>--wrapkey-attrs</b> <i>WRAPKEY-ATTRS</i> option can be used to set the boolean attributes of the retrieved wrapping key (see below for detailed description of the attributes). The <b>--wrapkey-id</b> <i>ID</i> option may be used to set the value of the <b>CKA_ID</b> attribute of the public key.</p>
<p>After the export operation has been completed successfully, information will be displayed about the keys involved. This includes the <b>CKA_LABEL</b> attribute values of the exported target key and public key, the KMIP UID attributes of both keys, and a SHA-256 digest of the exported target key from both the KMIP server and the PKCS #11 token repository.</p>
<p>Example: <br/> Target Key <br/> PKCS#11 Label...TARGET_KEY_LABEL <br/> PKCS#11 Digest..FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF <br/> KMIP UID........TARGET_KEY_UUID <br/> KMIP Digest.....AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA <br/> Wrapping Key <br/> PKCS#11 Label...WRAPPING_KEY_LABEL <br/> KMIP UID........WRAPPING_KEY_UUID</p>
<p>See below for a detailed description of <b>OPTIONS</b>. The <b>--help</b>|<b>-h</b> option will also show the arguments and options available.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--wrapkey-attrs</b>-a <i>WRAPKEY-ATTRS</i><b>|</b>--targkey-attrs<b>-a <i>TARGKEY-ATTRS</i></b></dt> 
<dd>For the <b>export-key</b> command, specify the PKCS #11 boolean attributes that are to be set for the retrieved wrapping key. For the <b>import-key</b> , specify the PKCS #11 boolean attributes that are to be set for the imported target key.</dd>
</dl>

<p><b>Note:</b> Not all boolean attributes are applicable to all key types and/or commands and will be silently ignored if not applicable.</p><p>The respective attributes are set to <b>TRUE</b> when the corresponding letter is specified in uppercase, or <b>FALSE</b> when the corresponding letter is specified in lowercase. Attributes (except <b>CKA_TOKEN</b> and <b>CKA_SENSITIVE</b>, see below) that are not specified get the default value as defined by the PKCS #11 standard or the used PKCS #11 token implementation when generating keys, or are not updated when setting the attributes of an existing key.</p>
<p>Attribute <b>CKA_TOKEN</b> is always set to <b>TRUE</b> for imported symmetric keys, and is set to <b>TRUE</b> by default for public keys. This is because session keys are not persistent, and thus would no longer exist after the session that the <b>p11kmip</b> tool has opened is closed when it exists. For public keys only, this can be overridden by specifying the respective uppercase or lowercase letter for the CKA_TOKEN attribute in the attribute string, as desired.</p>
<p>When importing or recieving a key with the <b>p11kmip</b> tool, attribute <b>CKA_SENSITIVE</b> defaults to <b>TRUE</b> for symmetric keys. However, this can be overridden by specifying the respective uppercase or lowercase letter for the CKA_SENSITIVE attribute in the attribute string, as desired.</p>
<p><b>Note:</b> The default setting for the <b>CKA_SENSITIVE</b> attribute is defined by the <b>p11kmip</b> tool, and might be different from the default setting that would be chosen by the used PKCS #11 implementation.</p>
<p>The following letters are associated with the respective <b>CK_ATTRIBUTE</b>:</p>
<ul> <li><b>H</b> - CKA_TOKEN</li> <li><b>P</b> - CKA_PRIVATE</li> <li><b>M</b> - CKA_MODIFIABLE</li> <li><b>B</b> - CKA_COPYABLE</li> <li><b>Y</b> - CKA_DESTROYABLE</li> <li><b>S</b> - CKA_SENSITIVE</li> <li><b>X</b> - CKA_EXTRACTABLE</li> <li><b>K</b> - CKA_IBM_PROTKEY_EXTRACTABLE (IBM specific, not all tokens support this)</li>
</ul>
<p>For multiple attributes, specify a set of these letters without any blanks in between, e. g. <b>'MlD'</b>. An uppercase letter means <b>TRUE</b>, while a lowercase letter means <b>FALSE</b>. From Example above, <b>'MbS'</b> corresponds to: <b>CKA_MODIFIABLE=TRUE,</b> <b>CKA_COPYABLE=FALSE, CKA_SENSITIVE=TRUE</b>.</p> <dl> 
<dt><b>--slot</b>|<b>-s <i>SLOT</i></b></dt> 
<dd>Specifies the slot number of the PKCS #11 token to use.</dd>
</dl>

<p>Alternatively, the slot number may be specified using the <b>PKCS11_SLOT_ID</b> environment variable or the <b>p11kmip.conf</b> configuration file. See <b>p11kmip.conf</b>(5) for more details about using the configuration file. When one or more of these are set, the option takes highest priority, the environment variable second highest, and the configuration file least priority. When none are set, an error occurs.</p>
<dl> 
<dt><b>--pin</b>|<b>-p <i>PIN</i></b></dt> 
<dd>Specifies the PKCS #11 token user PIN to login with.</dd>
</dl>

<p>Alternatively, the <b>PKCS11_USER_PIN</b> environment variable may be used to provide the token user PIN. If neither this option is specified nor the environment variable is set, the user is prompted for the PIN.</p>
<dl> 
<dt><b>--force-pin-prompt</b></dt> 
<dd>Force the <b>p11kmip</b> tool to prompt for the token user PIN (regardless of if it has been specified elsewhere)</dd> 
<dt><b>--kmip-host <i>HOSTNAME</i></b></dt> 
<dd>The hostname of the KMIP server with which to connect.</dd>
</dl>

<p>Alternatively, the hostname may be specified using the <b>KMIP_HOSTNAME</b> environment variable or the <b>p11kmip.conf</b> configuration file. See <b>p11kmip.conf</b>(5) for more details about using the configuration file. When one or more of these are set, the option takes highest priority, the environment variable second highest, and the configuration file least priority. When none are set, an error occurs.</p>
<dl> 
<dt><b>--kmip-client-cert <i>CERT-PATH</i></b></dt> 
<dd>A path to the TLS client certificate to use for the KMIP connection.</dd>
</dl>

<p>Alternatively, the client certificate path may be specified using the <b>KMIP_CLIENT_CERT</b> environment variable, or the <b>p11kmip.conf</b> configuration file. See <b>p11kmip.conf</b>(5) for more details about using the configuration file. When one or more of these are set, the option takes highest priority, the environment variable second highest, and the configuration file least priority. When none are set, an error occurs.</p>
<dl> 
<dt><b>--kmip-client-key <i>KEY-PATH</i></b></dt> 
<dd>A path to the TLS client private key to use for the KMIP connection.</dd>
</dl>

<p>Alternatively, the client private key path may be specified using the <b>KMIP_CLIENT_KEY</b> environment variable or the <b>p11kmip.conf</b> configuration file. See <b>p11kmip.conf</b>(5) for more more details about using the configuration file. When one or more of these are set, the option takes highest priority, the environment variable second highest, and the configuration file least priority. When none are set, an error occurs.</p>
<dl> 
<dt><b>--pem-password <i>PEM-PASSWORD</i></b></dt> 
<dd>The password to use for the TLS client key PEM file, if it is password-protected.</dd>
</dl>

<p>Alternatively, the PEM password may be specified using the <b>KMIP_PEM_PASSWORD</b> environment variable. When both are set, the option takes higher priority. When neither are set, the user is prompted for the password.</p>
<dl> 
<dt><b>--force-pem-password-prompt</b></dt> 
<dd>Force the <b>p11kmip</b> tool to prompt for the TLS client key PEM password (regardless of if it has been specified elsewhere).</dd> 
<dt><b>--tls-verify-hostname</b></dt> 
<dd>Enforce verification of the KMIP server hostname.</dd> 
<dt><b>--tls-no-verify-certificate</b></dt> 
<dd>Skip verification of the KMIP server TLS certificate.</dd> 
<dt><b>--tls-trust-server-cert</b></dt> 
<dd>Perform verification of the KMIP server TLS certificate, but do not prompt the user for trust of this server.</dd> 
<dt><b>--debug</b>|<b>-d</b></dt> 
<dd>Increase debug information.</dd> 
<dt><b>--quiet</b>|<b>-q</b></dt> 
<dd>Suppress messages.</dd> 
<dt><b>--short</b>|<b>-r</b></dt> 
<dd>Print shortened results. <p>Example: SECRET_KEY_LABEL:FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF SECRET_KEY_UUID:AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA</p> </dd> 
<dt><b>--help</b>|<b>-h</b></dt> 
<dd>Prints help for the usage of the <b>p11kmip</b> tool and/or the respective command and then exits.</dd>
</dl><dl> 
<dt><b>--version</b>|<b>-v</b></dt> 
<dd>Prints the version of the <b>p11kmip</b> tool and then exits.</dd>
</dl> <h2>FILES</h2> <h3>/etc/opencryptoki/p11kmip.conf</h3>
<p>This configuration file can be used to specify persistent settings to be used by the <b>p11kmip</b> for connections to KMIP servers and interactions with PKCS #11 token repositories. A custom file path can be set with environment variable <b>P11KMIP_DEFAULT_CONF_FILE</b>. If the environment variable is not set, then the global <b>/etc/opencryptoki/p11kmip.conf</b> config file is read. If this file is unavailable, an error message is displayed.</p> <h2>ENVIRONMENT VARIABLES</h2> <h3>P11KMIP_DEFAULT_CONF_FILE</h3>
<p>A custom path for the <b>p11kmip.conf</b> config file can be set with the environment variable <b>P11KMIP_DEFAULT_CONF_FILE</b>. If the environment variable is not set, then the global <b>/etc/opencryptoki/p11kmip.conf</b> config file is read. If this file is unavailable, an error message is displayed.</p> <h3>PKCS11_USER_PIN</h3>
<p>The PKCS #11 token user PIN can be specified via the environment variable <b>PKCS11_USER_PIN</b>. If this environment variable is not set, and the option <b>--pin</b>|<b>-p</b> <i>PIN</i> is not specified, p11kmip will prompt for the token user PIN interactively.</p> <h3>PKCS11_SLOT_ID</h3>
<p>The PKCS #11 token slot number can be specified via the environment variable <b>PKCS11_SLOT_ID</b>. If this environment variable is not set, and the option <b>--pin</b>|<b>-p <i>PIN</i></b> is not specified, the value will be read from the <b>p11kmip.conf</b> configuration file.</p> <h3>PKCSLIB</h3>
<p>An alternative PKCS #11 library name can be specified with the <b>PKCSLIB</b> environment variable. If this environment variable is not set, then the default PKCS #11 library <b>libopencryptoki.so</b> is used.</p> <h3>KMIP_HOSTNAME</h3>
<p>The hostname of the KMIP server with which to connect can be specified using the <b>KMIP_HOSTNAME</b> environment variable. If this environment variable is not set, and the option <b>--kmip-host OSTNAME<b></b></b> <b>is not specified, the value will be read from the </b><b>p11kmip.conf</b><b></b> <b>configuration file.</b></p> <h3>KMIP_CLIENT_CERT</h3>
<p>The path to the TLS client certificate to use for the KMIP connection can be specified using the <b>KMIP_CLIENT_CERT</b> environment variable. If this environment variable is not set, and the option <b>--kmip-client-cert ERT-PATH<b></b></b></p> <h3>KMIP_CLIENT_KEY</h3>
<p>The path to the TLS client key to use for the KMIP connection can be specified using the <b>KMIP_CLIENT_KEY</b> environment variable. If this environment variable is not set, and the option <b>--kmip-client-key <b>KEY-PATH</b></b></p> <h3>KMIP_PEM_PASSWORD</h3>
<p>The PEM file used for the TLS client key may be password protected. The PEM password can be specified via the environment variable <b>KMIP_PEM_PASSWORD</b>. If this environment variable is not set, and the option <b>--pem-password <b>EM-PASSWORD</b></b> is not specified, p11kmip will prompt for the PEM password interactively.</p> <h2>EXIT STATUS</h2>
<p>The <b>p11kmip</b> tool returns error codes as defined by the PKCS #11 standard, i.e. the <b>CKR_nnn</b> errors. On success, <b>CKR_OK</b> (which is zero) is returned.</p>
<p>The PKCS #11 error codes may originate from a PKCS #11 function called by the <b>p11kmip</b> tool, or from the <b>p11kmip</b> tool itself, like the following:</p>
 <h3>CKR_ARGUMENTS_BAD (0x00000007):</h3>
<p>An argument, option or keyword is not valid.</p> <h3>CKR_DATA_INVALID (0x00000020):</h3>
<p>The <b>p11kmip.conf</b> cannot be parsed or its syntax is invalid.</p> <h3>CKR_MECHANISM_INVALID (0x00000070):</h3>
<p>The token does not support the key generation mechanism for the specified key type.</p> <h3>CKR_KEY_SIZE_RANGE (0x00000062):</h3>
<p>The token does not support the key size for the specified key type.</p> <h3>CKR_HOST_MEMORY (0x00000002):</h3>
<p>Allocating memory has failed.</p> <h3>CKR_FUNCTION_FAILED (0x00000006):</h3>
<p>A subfunction or library call has failed.</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>p11kmip.conf</b>(5)</dt> 
 
<dt><b>p11sak</b>(1)</dt> 
 
<dt><b>openssl-genpkey</b>(1)</dt> 
 
<dt><b>openssl-req</b>(1)</dt> 

</dl>
