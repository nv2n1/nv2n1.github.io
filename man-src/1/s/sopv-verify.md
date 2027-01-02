---
title: "sopv-verify(1)"
name: "sopv-verify"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sopv-verify/"
description: "sopv-verify – Verify detached OpenPGP signatures on a message"
---

<p><b>sopv-verify</b> - Verify detached OpenPGP signatures on a message</p> <h2>SYNOPSIS</h2>
<pre><code>sopv [--debug] verify [--not-before=DATE] [--not-after=DATE] [--] SIGNATURES CERTS [CERTS...] &lt;DATA</code></pre><h2>DESCRIPTION</h2>
<p><b>sopv verify</b> returns 0 if any valid OpenPGP detached signature is made over the data on standard input from one of the specified OpenPGP certificates. If no valid OpenPGP signature is found, <b>sopv verify</b> returns non-zero.</p>
<p>It emits a stream of <b>VERIFICATIONS</b> (see <b>VERIFICATIONS</b> in sopv(1)) to standard output.</p> <h2>EXAMPLES</h2>
<pre>if sopv verify message.sig signer.cert &lt; message &gt; /dev/null; then
    echo &quot;message is signed&quot;
else
    echo &quot;no valid signature found&quot;
fi</pre>
<p>To implement a no-rollbacks mechanism (e.g. for software upgrades):</p>
<dl> 
 
<dd> <pre>LASTSIGDATE=$(cat lastsigdate || echo '1970-01-01T00:00:00Z')
rm -f verifs.out
if sopv verify --not-before=$LASTSIGDATE $SIG author.cert &lt; $PKG &gt; verifs.out; then
   # do something with the now-verified &quot;$PKG&quot;:
   #  ...
   # prevent rollback to prior version:
   cut -f1 -d' ' &lt; verifs.out | head -n1 &gt; lastsigdate
fi</pre> </dd> 
 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--not-before=</b><i>DATE</i></dt> 
<dd>Do not accept signatures made before the specified <i>DATE</i>. Supply <i>DATE</i> in ISO-8601 format, preferably in UTC (see <b>DATE</b> in sopv(1)).</dd> 
<dt><b>--not-after=</b><i>DATE</i></dt> 
<dd>Do not accept signatures made after the specified <i>DATE</i>. Supply <i>DATE</i> in ISO-8601 format, preferably in UTC (see <b>DATE</b> in sopv(1)).</dd>
</dl> <h2>ARGUMENTS</h2>
<p><b>sopv verify</b> looks for OpenPGP signatures in the <i>SIGNATURES</i> argument, either as a series of raw OpenPGP signature packets, or as an ASCII-armored series of OpenPGP signature packets. For the signatures to be verified, they must be made by one of the supplied <i>CERTS</i> over the message provided on standard input.</p>
<p>Any Invalid or broken signature will be ignored, as will any signature made by an unknown signer.</p>
<p>One or more <i>CERTS</i> arguments should point to OpenPGP certificates that would be acceptable signers.</p> <h2>RETURN CODE</h2>
<p><b>sopv verify</b> returns 0 to indicate that at least one valid signature was found.</p>
<p>It may fail for other reasons, but <b>NO_SIGNATURE</b> (3) is a likely failure mode when none of the <i>SIGNATURES</i> can be verified as being from any of the <i>CERTS</i>.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Daniel Kahn Gillmor. Your implementation of <b>sopv</b> is likely written by someone else in alignment with the SOP specification. Please run <b>sopv version</b> to learn more about your implementation.</p> <h2>SEE ALSO</h2>
<p>sopv(1), sopv-version(1), sopv-inline-verify(1), Stateless OpenPGP Command Line Interface <i>https://datatracker.ietf.org/doc/draft-dkg-openpgp-stateless-cli/</i>, RFC 9580 <i>https://www.rfc-editor.org/rfc/rfc9580.html</i></p>
