---
title: "tss2_writeauthorizenv(1)"
name: "tss2_writeauthorizenv"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_writeauthorizenv/"
description: "tss2_writeauthorizenv(1) –"
---

<p><b>tss2_writeauthorizenv</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_writeauthorizenv [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>tss2_writeauthorizenv</b>(1) - This command writes the digest value of a policy to an NV index such that this policy can be used in other policies containing a corresponding PolicyAuthorizeNv element.</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--nvPath</b>=<i>STRING</i>:</dd>
</dl> <p>The path of the NV index.</p> <dl> 
<dt>•</dt> 
<dd><b>-P</b>, <b>--policyPath</b>=<i>STRING</i>:</dd>
</dl> <p>The path of the new policy.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>tss2_writeauthorizenv --nvPath=/nv/Owner/myNV --policyPath=/policy/pcr-policy
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
