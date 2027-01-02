---
title: "tss2_list(1)"
name: "tss2_list"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_list/"
description: "tss2_list(1) –"
---

<p><b>tss2_list</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_list [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_list</b>(1) - This command enumerates all objects in the FAPI metadata store in a given a path.</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-f</b>, <b>--force</b>:</dd>
</dl> <p>Force overwriting the output file.</p> <dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--searchPath</b>=<i>STRING</i>:</dd>
</dl> <p>The path identifying the root of the search. Optional parameter. If omitted, all entities will be searched.</p> <dl> 
<dt>•</dt> 
<dd><b>-o</b>, <b>--pathList</b>=<i>FILENAME</i> or <i>-</i> (for stdout):</dd>
</dl> <p>Returns the colon-separated list of paths. Optional parameter. If omitted, results will be printed to <i>-</i> (stdout).</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>List all entities and print results to stdout</h3>
<dl> 
 
<dd> <pre>tss2_list
    </pre> </dd>
</dl> <h3>List all entities under the HS path and print results to file</h3>
<dl> 
 
<dd> <pre>tss2_list --searchPath=HS --pathList=output.file
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
