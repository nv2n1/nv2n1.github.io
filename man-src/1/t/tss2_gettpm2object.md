---
title: "tss2_gettpm2object(1)"
name: "tss2_gettpm2object"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_gettpm2object/"
description: "tss2_gettpm2object(1)"
---

<p><b>tss2_gettpm2object</b>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_gettpm2object [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_gettpm2object</b>(1) - With this command for FAPI objects context files which can be used by tpm2 tool commands can be created. For persistent object only the textual representation of the handle number as hex number will be written and for keys a tpm2 tool context file will be written. If the default TCTI differs from the FAPI profile the default the tcti can be defined with the -T (–tcti) option. <b>Note</b> To avoid wrong nv_written state in keystore before writing data to the NV ram with tpm2_nvwrite, at least an empty string should be written with tss2_nvwrite.</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--force</b>:</dd>
</dl> <p>Force overwriting the output file.</p> <dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--path</b>=<i>STRING</i>:</dd>
</dl> <p>Path of the object for which the application data will be loaded.</p> <dl> 
<dt>•</dt> 
<dd><b>-c</b>, <b>--context</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>The returned key context or handle.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>tss2_gettpm2object --path=/HS/SRK/myRSACrypt --key-context=mykey.ctx
tss2_gettpm2object --path=/nv/Owner/mynv -c-
    </pre> </dd>
</dl>
<p>The command can be used in options of tpm2 commands:</p>
<dl> 
 
<dd> <pre>handle=$(tss2_gettpm2object --path=/nv/Owner/mynv -c-)
tpm2_nvread $handle
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
