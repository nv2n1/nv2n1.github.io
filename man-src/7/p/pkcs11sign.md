---
title: "pkcs11sign(7)"
name: "pkcs11sign"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pkcs11sign/"
description: "pkcs11sign – OpenSSL PKCS#11 sign provider module"
---

<p>pkcs11sign – OpenSSL PKCS#11 sign provider module</p> <h2>DESCRIPTION</h2>
<p>The pkcs11-sign-provider implements the OpenSSL 3.0 provider interface and provides cryptographic operation on asymmetric key material, available in PKCS#11 infrastructure (e.g. opencryptoki). The pkcs11-sign-provider will register a key storage for PKCS#11 URIs (RFC 7512). All keys which are referenced by a PKCS#11 URI will be handled by the pkcs11-sign-provider. Other keys (e.g. file-based) are forwarded by the pkcs11-sign-provider to another OpenSSL-Provider, e.g. the built-in OpenSSL default provider.</p>
<p>The pkcs11-sign-provider will only process algorithms with existing (private) asymmetric keys in the related PKCS11-token. All other actions will be handled by the forward-provider as clear-key operations.</p>
<p>The pkcs11-sign-provider does not support key creation or removal of PKCS#11 keys. For key management, external tools are required.</p>
<p>Supported PKCS#11 mechanisms for RSA:</p>
<dl> 
<dt>•</dt> 
<dd>CKM_RSA_PKCS</dd> 
<dt>•</dt> 
<dd>CKM_RSA_PKCS_OAEP</dd> 
<dt>•</dt> 
<dd>CKM_RSA_PSS</dd> 
<dt>•</dt> 
<dd>CKM_RSA_X_509</dd>
</dl>
<p>Supported PKCS#11 mechanisms for EC:</p>
<dl> 
<dt>•</dt> 
<dd>CKM_ECDSA</dd>
</dl> <h2>APPLICATION INTERFACE</h2>
<p>An application, which should use asymmetric keys in PKCS#11 infrastructure, must use an OpenSSL configuration for the pkcs11-sign-provider and refer to the keys by an PKCS#11 URI. The rest of the application should not need any changes.</p> <h3>Configuration</h3>
<p>If the system-wide OpenSSL configuration does not configure the pkcs11-sign-provider, the application can use its own OpenSSL configuration file and refer to it in its environment variable <i>OPENSSL_CONF</i>. For more details about the configuration see pkcs11sign.cnf(5).</p> <h3>Key references</h3>
<p>Instead of referring to a private key file (e.g. &quot;file:/path/to/key.pem&quot;), the application should use the PKCS#11 URI of the key (&quot;pkcs11:&lt;path-attributes&gt;?&lt;queue-attributes&gt;&quot;).</p>
<p>The PKCS#11 URI should specify path parameters of the key, at least the ID or label of the key, as well as its type. The key reference should be unique.</p>
<p>Example for a PKCS#11 URI to a private key: <br/>
</p>
<pre>pkcs11:token=mytok;object=ec-key;type=private&amp;pin-source=/path/to/token-pinfile.txt
</pre><dl> 
<dt><b>Note</b></dt> 
<dd>The current version of pkcs11-sign-provider supports only the queue parameters <i>pin-value</i> and <i>pin-source</i>. All other queue parameters are not yet supported.</dd>
</dl> <h3>PIN handling</h3>
<p>The PIN is required to login to a PKCS#11 token, to manage or work with sensitive PKCS#11 objects (keys) and should not be proposed to anyone without a need-to-know.</p>
<p>An application, which is using key material in a PKCS#11 token, has such a need-to-know, so the PIN should be under control of the application.</p>
<p>The pkcs11-sign-provider supports the PIN handling in the PKCS#11 URI with the queue attributes <i>pin-value</i> and <i>pin-source</i>. While the first one contains the plain-text PIN, the latter one refers to a file, which contains the PIN. It is highly recommended to use the file reference and set the access permissions of the PIN file accordingly.</p> <h3>PIN file</h3>
<p>The PIN gives access to a PKCS#11 token and its objects (keys, certificates, data). It should be treated as a secret information and only the application should have access to it. With the right setup, the usage of a PIN file provides the best protection for the PIN.</p>
<p>Rules for the PIN file:</p>
<dl> 
<dt>•</dt> 
<dd>one PIN per PIN file</dd> 
<dt>•</dt> 
<dd>the PIN file must only contain the PIN, no comments, no linefeed or other characters</dd> 
<dt>•</dt> 
<dd>the PIN file must be readable by the application</dd> 
<dt>•</dt> 
<dd>the PIN file should not be writable by the application</dd> 
<dt>•</dt> 
<dd>the PIN file must not be readable nor writable by other unprivileged users.</dd>
</dl>
<p>The following snippet shows, how to create a protected PIN file. It will prompt for the PIN and write it to a file, which is only accessible for the user.</p>

<pre>PINFILE=&quot;/path/to/my_pinfile.txt&quot;
touch &quot;${PINFILE}&quot;
chmod u=rw,g=,o= &quot;${PINFILE}&quot;
(read -rsp &quot;Enter PIN: &quot; PIN; echo -n ${PIN}) &gt; &quot;${PINFILE}&quot;
</pre><p>If required, the file ownership can later be changed to another user and group. This would require extra capabilities (e.g. by using &quot;sudo&quot;).</p> <h2>SEE ALSO</h2>
<p><b>pkcs11sign.cnf</b>(5), <b>EVP</b>(7)</p> <h2>Copyright</h2>
<p>Copyright © International Business Machines Corp. 2022, 2023</p>
