---
title: "sopv-inline-verify(1)"
name: "sopv-inline-verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sopv-inline-verify/"
description: "sopv-inline-verify – Verify OpenPGP signed message"
---

<p><b>sopv-inline-verify</b> - Verify OpenPGP signed message</p> <h2>SYNOPSIS</h2>
<pre><code>sopv [--debug] inline-verify [--not-before=DATE] [--not-after=DATE] [--verifications-out=VERIFICATIONS] [--] CERTS [CERTS...] &lt;INLINESIGNED</code></pre><h2>DESCRIPTION</h2>
<p><b>sopv inline-verify</b> evaluates OpenPGP signatures bundled in a message. Its standard input can be either an OpenPGP Signed Message or a message signed with the OpenPGP Cleartext Signing Framework. If a valid signature is found, it returns 0 and emits the contents of the message (without any signatures) on standard output.</p>
<p>If no valid OpenPGP signature is found, <b>sopv inline-verify</b> returns non-zero.</p> <h2>EXAMPLES</h2>
<pre>if sopv inline-verify signer.cert &lt; message.signed &gt; message.txt; then
    echo &quot;The information found in message.txt was signed&quot;
else
    rm message.txt
    echo &quot;no valid signature found&quot;
fi</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--not-before=</b><i>DATE</i></dt> 
<dd>Do not accept signatures made before the specified <i>DATE</i>. Supply <i>DATE</i> in ISO-8601 format, preferably in UTC (see <b>DATE</b> in sopv(1)).</dd> 
<dt><b>--not-after=</b><i>DATE</i></dt> 
<dd>Do not accept signatures made after the specified <i>DATE</i>. Supply <i>DATE</i> in ISO-8601 format, preferably in UTC (see <b>DATE</b> in sopv(1)).</dd> 
<dt><b>--verifications-out=</b><i>VERIFICATIONS</i></dt> 
<dd>If the caller wants to inspect the details of the valid signatures, it can use this argument to request those details. See <b>VERIFICATIONS</b> in sopv(1) for more details about this format.</dd>
</dl> <h2>ARGUMENTS</h2>
<p>One or more <i>CERTS</i> arguments should point to OpenPGP certificates that would be acceptable signers.</p> <h2>RETURN CODE</h2>
<p><b>sopv inline-verify</b> returns 0 to indicate that at least one valid signature was found.</p>
<p>It may fail for other reasons, but <b>NO_SIGNATURE</b> (3) is a likely failure mode when the message contains no valid signature from any of the <i>CERTS</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Kahn Gillmor. Your implementation of <b>sopv</b> is likely written by someone else in alignment with the SOP specification. Please run <b>sopv version</b> to learn more about your implementation.</p> <h2>SEE ALSO</h2>
<p>sopv(1), sopv-version(1), sopv-inline-verify(1), Stateless OpenPGP Command Line Interface <i>https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/</i>, RFC 9580 <i>https://www.rfc-editor.org/rfc/rfc9580.html</i></p>
