---
title: "clevis-encrypt-pkcs11(1)"
name: "clevis-encrypt-pkcs11"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clevis-encrypt-pkcs11/"
description: "clevis-encrypt-pkcs11 – Encrypts using a PKCS#11 device"
---

<p>clevis-encrypt-pkcs11 – Encrypts using a PKCS#11 device</p> <h2>SYNOPSIS</h2>
<pre><code>clevis encrypt pkcs11 CONFIG &lt; PT &gt; JWE</code></pre><h2>OVERVIEW</h2>
<p>The <b>clevis encrypt pkcs11</b> command encrypts using a PKCS#11 device. Its only argument is the JSON configuration object.</p>
<p>When using this pin, we create a new random key which is encrypted using the PKCS#11 chip. Then at decryption time, the key is decrypted again using the PKCS#11 chip, normally, by providing a PIN (Personal Identity Number) at boot time. Configuration object must be provided with <b>uri</b> JSON key, and JSON value associated to <b>uri</b> key must start with <b>pkcs11:</b> word:</p>
 <pre>$ clevis encrypt pkcs11 '{&quot;uri&quot;:&quot;pkcs11:&quot;}' &lt; PT &gt; JWE</pre> <p>As an alternative, PIN can be stored at configuration time. For security reasons, this is NOT recommended. But, if still required, it can be done through <b>pin-value</b> parameter:</p>
 <pre>$ clevis encrypt pkcs11 '{&quot;uri&quot;:&quot;pkcs11:?pin-value=123456&quot;}' &lt; PT &gt; JWE</pre> <p>In case it is required to provide a module library, it can be done through URI *module-path&quot; parameter:</p>
 <pre>$ clevis encrypt pkcs11 '{&quot;uri&quot;:&quot;pkcs11:module-path=/usr/lib64/libykcs11.so&quot;}' &lt; PT &gt; JWE</pre> <p>Clevis will be used in top of OpenSC to provide PKCS#11 functionality. OpenSC, and, in particular, pkcs11-tool, provides an option to indicate the mechanism to use for decryption. For testing purposes, some libraries, such as <i>SoftHSM</i> &lt;https://www.opendnssec.org/softhsm&gt;, don’t work with default pkcs11-tool mechanism, so it is required to provide a particular mechanism for them to work. For this reason, Clevis can be provided with the mechanism to use, in case the default one, <b>RSA-PKCS-OAEP</b>, is not valid:</p>
 <pre>$ clevis luks bind -d /dev/sda1 pkcs11 '{&quot;uri&quot;: &quot;pkcs11:&quot;, &quot;mechanism&quot;:&quot;RSA-PKCS&quot;}'</pre> <p>To decrypt the data, simply provide the ciphertext (JWE):</p>
 <pre>$ clevis decrypt &lt; JWE &gt; PT</pre> <p>Note that like other pins no configuration is used for decryption, this is due clevis storing the public and private keys to unseal the encrypted object in the JWE so clevis can fetch that information from there.</p> <h2>CONFIG</h2>
<p>This command uses the following configuration properties:</p>

<p>•<b>uri</b> (string) : The PKCS#11 URI to use (REQUIRED)</p>

<p>•<b>mechanism</b> (string) : Mechanism to be used when working with pkcs11-tool. It must be supported by pkcs11-tool. Examples of supported mechanisms are:</p>
<p>•<b>RSA-PKCS-OAEP</b> (default one)</p>

<p>•<b>RSA-PKCS</b></p> <p>For a complete list of supported mechanisms, execute next command:</p>
 <pre>$ pkcs11-tool -M</pre> <p>It must be highlighted that previous command will show if the mechanism allows encryption/decryption, something that is required for PKCS#11 Clevis pin to work appropriately.</p> <h2>SEE ALSO</h2>
<p><i></i><b>clevis-decrypt</b><i>(1)</i><b> &lt;clevis-decrypt.1.adoc&gt;</b></p>
