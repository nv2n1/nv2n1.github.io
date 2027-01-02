---
title: "stpm-exfiltrate(1)"
name: "stpm-exfiltrate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stpm-exfiltrate/"
description: "stpm-exfiltrate – Extract key from TPM chip"
---

<p>stpm-exfiltrate – Extract key from TPM chip</p> <h2>SYNOPSIS</h2>
<pre><code>stpm-exfiltrate [ -hOps ] -k key file</code></pre><h2>DESCRIPTION</h2>
<p><i>stpm-exfiltrate</i> extracts a key that is otherwise protected by the TPM chip. This only works if the key is &quot;migratable&quot; (meaning it was generated in software), and the TPM owner password is known.</p>
<p>This is why you should generate keys in hardware (the default) with stpm-keygen and not use its -S option.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Show usage info.</dd> 
<dt>-k <i>key file</i></dt> 
<dd>Key blob file to read.</dd> 
<dt>-O</dt> 
<dd>Use Well Known Secret for owner password. Default is ask.</dd> 
<dt>-p</dt> 
<dd>Ask for key PIN / password. Default is Well Known Secret.</dd> 
<dt>-o</dt> 
<dd>Ask for SRK PIN / password. Default is Well Known Secret.  </dd>
</dl> <h2>EXAMPLES</h2>

<pre>stpm-exfiltrate -k ~/.simple-tpm-pk11/my.key
Enter owner password: blah blah
[ ... key data here ...]</pre>
<pre>stpm-exfiltrate -p -k ~/.simple-tpm-pk11/my.key
Enter owner password: blah blah
Enter key PIN: my secret password here
[ ... key data here ...]</pre>
<pre>stpm-exfiltrate -sp -k ~/.simple-tpm-pk11/my.key
Enter owner password: blah blah
Enter key PIN: my secret password here
Enter SRK PIN: 12345678
[ ... key data here ...]</pre><h2>DIAGNOSTICS</h2>
<p>Most errors will probably be related to interacting with the TPM chip. Resetting the TPM chip and taking ownership should take care of most of them. See the <i>TPM-TROUBLESHOOTING</i> section of <b>simple-tpm-pk11(7)</b>.</p> <h2>SEE ALSO</h2>
<p><b>simple-tpm-pk11(7)</b>, <b>stpm-sign(1)</b>, <b>stpm-keygen</b>.</p> <h2>AUTHOR</h2>
<p>Simple-TPM-PK11 was written By Thomas Habets &lt;habets@google.com&gt; / &lt;thomas@habets.se&gt;.</p>
<p>git clone https://github.com/ThomasHabets/simple-tpm-pk11.git</p>
