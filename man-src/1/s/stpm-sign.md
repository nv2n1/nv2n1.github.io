---
title: "stpm-sign(1)"
name: "stpm-sign"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stpm-sign/"
description: "stpm-sign – Sign data using the TPM chip"
---

<p>stpm-sign – Sign data using the TPM chip</p> <h2>SYNOPSIS</h2>
<pre><code>stpm-sign [ -hs ] -k key file -f input file</code></pre><h2>DESCRIPTION</h2>
<p><i>stpm-sign</i> takes the SRK-encrypted key blob and has the TPM sign the contents of <i>input file</i> using the key.</p>
<p>This program is mostly made for debugging, to make sure that the TPM is set up correctly and a valid key was generated.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show usage info.</dd> 
<dt>-f <i>input file</i></dt> 
<dd>File containing data to be signed.</dd> 
<dt>-k</dt> 
<dd>Key to sign with. The key is generated with <i>stpm-keygen</i>.</dd> 
<dt>-s</dt> 
<dd>Ask for the SRK password interactively. By default the &quot;Well Known Secret&quot; (20 nulls) is used. The SRK password is an access token that must be presented for the TPM to perform any operation that involves the TPM, and an actual secret password is usually not required or useful.  </dd>
</dl> <h2>EXAMPLES</h2>

<pre>stpm-sign -k ~/.simple-tpm-pk11/my.key -f my-data-here</pre>
<pre>stpm-sign -k ~/.simple-tpm-pk11/my-PIN-key.key -f my-data-here
Enter key PIN: my secret password here</pre>
<pre>stpm-sign -sk ~/.simple-tpm-pk11/my-PIN-key.key -f my-data-here
Enter SRK PIN: 12345678
Enter key PIN: my secret password here</pre><h2>DIAGNOSTICS</h2>
<p>Most errors will probably be related to interacting with the TPM chip. Resetting the TPM chip and taking ownership should take care of most of them. See the <i>TPM-TROUBLESHOOTING</i> section of <b>simple-tpm-pk11(7)</b>.</p> <h2>SEE ALSO</h2>
<p><b>simple-tpm-pk11(7)</b>, <b>stpm-keygen(1)</b>, <b>stpm-verify(1)</b>.</p> <h2>AUTHOR</h2>
<p>Simple-TPM-PK11 was written By Thomas Habets &lt;habets@google.com&gt; / &lt;thomas@habets.se&gt;.</p>
<p>git clone https://github.com/ThomasHabets/simple-tpm-pk11.git</p>
