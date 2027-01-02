---
title: "stpm-keygen(1)"
name: "stpm-keygen"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stpm-keygen/"
description: "stpm-keygen – Generate key pair for use with simple-tpm-pk11"
---

<p>stpm-keygen – Generate key pair for use with simple-tpm-pk11</p> <h2>SYNOPSIS</h2>
<pre><code>stpm-keygen [ -hps ] -o output file</code></pre><h2>DESCRIPTION</h2>
<p><i>stpm-keygen</i> generates a 2048 RSA key inside the TPM chip, and saves the public key and the SRK-encrypted private key (the &quot;blob&quot;) in the <i>output file</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show usage info.</dd> 
<dt>-o <i>output file</i></dt> 
<dd>Output file, where the public key and key blob will be written.</dd> 
<dt>-p</dt> 
<dd>Create the key with a PIN / password. The password will be prompted for inteactively.</dd> 
<dt>-s</dt> 
<dd>Ask for the SRK password interactively. By default the &quot;Well Known Secret&quot; (20 nulls) is used. The SRK password is an access token that must be presented for the TPM to perform any operation that involves the TPM, and an actual secret password is usually not required or useful.</dd> 
<dt>-S</dt> 
<dd>Generate key in software instead of hardware. The choice between generating the key in software and hardware is not an obvious one. It’s hard to verify the quality of keys generated in hardware (e.g. bugs or backdoors), but software keys have existed in RAM at some point. And because software generated keys have to be generated as migratable keys, they can be extracted by someone who knows the TPM owner password. The recommended choice is to generate in hardware, which is also the default.  </dd>
</dl> <h2>EXAMPLES</h2>

<pre>stpm-keygen -o ~/.simple-tpm-pk11/my.key</pre>
<pre>stpm-keygen -p -o ~/.simple-tpm-pk11/my.key
Enter key PIN: my secret password here</pre>
<pre>stpm-keygen -sp -o ~/.simple-tpm-pk11/my.key
Enter SRK PIN: 12345678
Enter key PIN: my secret password here</pre><h2>DIAGNOSTICS</h2>
<p>Most errors will probably be related to interacting with the TPM chip. Resetting the TPM chip and taking ownership should take care of most of them. See the <i>TPM-TROUBLESHOOTING</i> section of <b>simple-tpm-pk11(7)</b>.</p> <h2>SEE ALSO</h2>
<p><b>simple-tpm-pk11(7)</b>, <b>stpm-sign(1)</b>.</p>
<p>http://blog.habets.se/2013/11/Should-I-generate-my-keys-in-software-or-hardware</p> <h2>AUTHOR</h2>
<p>Simple-TPM-PK11 was written By Thomas Habets &lt;habets@google.com&gt; / &lt;thomas@habets.se&gt;.</p>
<p>git clone https://github.com/ThomasHabets/simple-tpm-pk11.git</p>
