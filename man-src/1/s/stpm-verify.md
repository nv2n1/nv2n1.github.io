---
title: "stpm-verify(1)"
name: "stpm-verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stpm-verify/"
description: "stpm-verify – Verify data using the TPM chip"
---

<p>stpm-verify – Verify data using the TPM chip</p> <h2>SYNOPSIS</h2>
<pre><code>stpm-verify [ -hq ] -f data -s sig file -k &lt;key file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><i>stpm-verify</i> verifies data signed by <i>stpm-sign</i>.</p>
<p>This program is mostly made for debugging, to make sure that the TPM is set up correctly and a valid key was generated.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show usage info.</dd> 
<dt>-f <i>data file</i></dt> 
<dd>File containing data to be verified.</dd> 
<dt>-s <i>sig file</i></dt> 
<dd>File containing signature from <i>stpm-sign</i>.</dd> 
<dt>-k <i>key file</i></dt> 
<dd>File containing the encrypted key blob.  </dd>
</dl> <h2>EXAMPLES</h2>
<pre>dd if=/dev/urandom of=to-sign bs=1 count=35
stpm-sign -k ~/.simple-tpm-pk11/my.key -f to-sign -r &gt; to-sign.sig
stpm-verify -f to-sign -k ~/.simple-tpm-pk11/my.key -s to-sign.sig</pre>
<h2>DIAGNOSTICS</h2>
<p>Most errors will probably be related to interacting with the TPM chip. Resetting the TPM chip and taking ownership should take care of most of them. See the <i>TPM-TROUBLESHOOTING</i> section of <b>simple-tpm-pk11(7)</b>.</p> <h2>SEE ALSO</h2>
<p><b>simple-tpm-pk11(7)</b>, <b>stpm-keygen(1)</b>, <b>stpm-sign(1)</b>.</p> <h2>AUTHOR</h2>
<p>Simple-TPM-PK11 was written By Thomas Habets &lt;habets@google.com&gt; / &lt;thomas@habets.se&gt;.</p>
<p>git clone https://github.com/ThomasHabets/simple-tpm-pk11.git</p>
