---
title: "tss2_changeauth(1)"
name: "tss2_changeauth"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_changeauth/"
description: "tss2_changeauth(1) – This command changes the authorization data of an entity referred to by the path."
---

<p><b>tss2_changeauth</b>(1) - This command changes the authorization data of an entity referred to by the path.</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_changeauth [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_changeauth</b>(1) -</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--authValue</b>=<i>STRING</i>:</dd>
</dl> <p>The new UTF-8 password. Optional parameter. If it is neglected then the user is queried interactively for a password. To set no password, this option should be used with the empty string (““). The maximum password size is determined by the digest size of the chosen name hash algorithm in the cryptographic profile (cf., <b>fapi-profile(5)</b>). For example, choosing SHA256 as hash algorithm, allows passwords of a maximum size of 32 characters.</p> <dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--entityPath</b>=<i>STRING</i>:</dd>
</dl> <p>The path identifying the entity to modify.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Change a password for an entity HS/SRK/myRSACryptKey to M1</h3>
<dl> 
 
<dd> <pre>tss2_changeauth --entityPath=HS/SRK/myRSACryptKey --authValue=M1
    </pre> </dd>
</dl> <h3>Change a password for an entity HS/SRK/myRSACryptKey and ask the user to enter the password.</h3>
<dl> 
 
<dd> <pre>tss2_changeauth --entityPath=HS/SRK/myRSACryptKey
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
