---
title: "tss2_gettpmblobs(1)"
name: "tss2_gettpmblobs"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_gettpmblobs/"
description: "tss2_gettpmblobs(1) –"
---

<p><b>tss2_gettpmblobs</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_gettpmblobs [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_gettpmblobs</b>(1) - This command returns the public and private blobs of an object, such that they could be loaded by a low-level API (e.g. ESAPI). It also returns the policy associated with these blobs in JSON format.</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--force</b>:</dd>
</dl> <p>Force overwriting the output file.</p> <dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--path</b>=<i>STRING</i>:</dd>
</dl> <p>The path of the object for which the blobs will be returned.</p> <dl> 
<dt>•</dt> 
<dd><b>-u</b>, <b>--tpm2bPublic</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>The returned public area of the object as a marshalled TPM2B_PUBLIC. Optional parameter.</p> <dl> 
<dt>•</dt> 
<dd><b>-r</b>, <b>--tpm2bPrivate</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>The returned private area of the object as a marshalled TPM2B_PRIVATE. Optional parameter.</p> <dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--policy</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>The returned policy associated with the object, encoded in JSON. Optional parameter.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>tss2_gettpmblobs --path=HS/SRK/myRSACrypt --tpm2bPublic=tpm2bPublic.file --tpm2bPrivate=tpm2bPrivate.file --policy=policy.file
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
