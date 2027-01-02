---
title: "tss2_pcrread(1)"
name: "tss2_pcrread"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_pcrread/"
description: "tss2_pcrread(1) –"
---

<p><b>tss2_pcrread</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_pcrread [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_pcrread</b>(1) - This command provides a PCRs value and corresponding event log. The PCR bank to be used per PCR is defined in the cryptographic profile (cf., <b>fapi-profile(5)</b>).</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-o</b>, <b>--pcrValue</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>Returns PCR digest. Optional parameter.</p> <dl> 
<dt>•</dt> 
<dd><b>-x</b>, <b>--pcrIndex</b>=<i>INTEGER</i>:</dd>
</dl> <p>Identifies the PCR to read.</p> <dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--force</b>:</dd>
</dl> <p>Force overwriting the output files.</p> <dl> 
<dt>•</dt> 
<dd><b>-l</b>, <b>--pcrLog</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>Returns the PCR log for that PCR. Optional parameter.</p>
<p>PCR event logs are a list (arbitrary length JSON array) of log entries with the following content.</p>
<dl> 
 
<dd> <pre>- recnum: Unique record number
- pcr: PCR index
- digest: The digests
- type: The type of event. At the moment the only possible value is: &quot;LINUX_IMA&quot; (legacy IMA)
- eventDigest: Digest of the event; e.g. the digest of the measured file
- eventName: Name of the event; e.g. the name of the measured file.
    </pre> </dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>tss2_pcrread --pcrIndex=16 --pcrValue=pcrValue.file --pcrLog=pcrLog.file
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
