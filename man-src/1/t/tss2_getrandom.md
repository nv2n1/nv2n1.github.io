---
title: "tss2_getrandom(1)"
name: "tss2_getrandom"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_getrandom/"
description: "tss2_getrandom(1) – # SYNOPSIS"
---

<p><b>tss2_getrandom</b>(1) - # SYNOPSIS</p>
<p><b>tss2_getrandom</b> [<i>OPTIONS</i>]</p> <h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_getrandom</b>(1) - This command uses the TPM to create an array of random bytes.</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-n</b>, <b>--numBytes</b>=<i>INTEGER</i>:</dd>
</dl> <p>The number of bytes requested by the caller.</p> <dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--force</b>:</dd>
</dl> <p>Force overwriting the output file.</p> <dl> 
<dt>•</dt> 
<dd><b>-o</b>, <b>--data</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>The returned random bytes.</p> <dl> 
<dt>•</dt> 
<dd><b>--hex</b></dd>
</dl> <p>Convert the output data to hex format without a leading “0x”.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>    tss2_getrandom --numBytes=20 --data=- | hexdump -C
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
