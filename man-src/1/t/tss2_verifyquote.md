---
title: "tss2_verifyquote(1)"
name: "tss2_verifyquote"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_verifyquote/"
description: "tss2_verifyquote(1) –"
---

<p><b>tss2_verifyquote</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_verifyquote [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_verifyquote</b>(1) - This command verifies that the data returned by a quote is valid. This includes</p>
<ul> <li>Reconstructing the quoteInfo’s PCR values from the eventLog (if an eventLog was provided)</li> <li>Verifying the quoteInfo using the signature and the publicKeyPath</li>
</ul>
<p>The used signature verification scheme is specified in the cryptographic profile (cf., <b>fapi-profile(5)</b>).</p>
<p>An application using tss2_verifyquote() will further have to</p>
<ul> <li>Assess the publicKey’s trustworthiness</li> <li>Assess the eventLog entries’ trustworthiness</li>
</ul> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-Q</b>, <b>--qualifyingData</b>=<i>FILENAME</i> or <i>-</i> (for stdin):</dd>
</dl> <p>A nonce provided by the caller to ensure freshness of the signature. Optional parameter.</p> <dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--pcrLog</b>=<i>FILENAME</i> or <i>-</i> (for stdin):</dd>
</dl> <p>Returns the PCR event log for the chosen PCR. Optional parameter.</p>
<p>PCR event logs are a list (arbitrary length JSON array) of log entries with the following content.</p>
<dl> 
 
<dd> <pre>- recnum: Unique record number
- pcr: PCR index
- digest: The digests
- type: The type of event. At the moment the only possible value is: &quot;LINUX_IMA&quot; (legacy IMA)
- eventDigest: Digest of the event; e.g. the digest of the measured file
- eventName: Name of the event; e.g. the name of the measured file.
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-q</b>, <b>--quoteInfo</b>=<i>FILENAME</i> or <i>-</i> (for stdin):</dd>
</dl> <p>The JSON-encoded structure holding the inputs to the quote operation. This includes the digest value and PCR values.</p> <dl> 
<dt>•</dt> 
<dd><b>-k</b>, <b>--publicKeyPath</b>=<i>STRING</i>:</dd>
</dl> <p>Identifies the signing key. MAY be a path to the public key hierarchy /ext.</p> <dl> 
<dt>•</dt> 
<dd><b>-i</b>, <b>--signature</b>=<i>FILENAME</i> or <i>-</i> (for stdin):</dd>
</dl> <p>The signature over the quoted material.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>    tss2_verifyquote --publicKeyPath=&quot;ext/myNewParent&quot; --qualifyingData=qualifyingData.file --quoteInfo=quoteInfo.file --signature=signature.file --pcrLog=pcrLog.file
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
