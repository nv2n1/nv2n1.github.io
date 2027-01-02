---
title: "tss2_createkey(1)"
name: "tss2_createkey"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_createkey/"
description: "tss2_createkey(1) –"
---

<p><b>tss2_createkey</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_createkey [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_createkey</b>(1) - This commands creates a key inside the TPM and stores it in the FAPI metadata store and if requested persistently inside the TPM. Depending on the specified key type, cryptographic algorithms and parameters for the created key are determined by the corresponding cryptographic profile (cf., <b>fapi-profile(5)</b>).</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--path</b>=<i>STRING</i>:</dd>
</dl> <p>The path to the new key.</p> <dl> 
<dt>•</dt> 
<dd><b>-t</b>, <b>--type</b>=<i>STRING</i>:</dd>
</dl> <p>Identifies the intended usage. Optional parameter. Types may be any comma-separated combination of:</p>
<dl> 
 
<dd> <pre>- &quot;sign&quot;: Sets the sign attribute of a key.
- &quot;decrypt&quot;: Sets the decrypt attribute of a key.
- Hint: If neither sign nor decrypt are provided, both attributes are set.
- &quot;restricted&quot;: Sets the restricted attribute of a key.
- Hint: If restricted is set, sign or decrypt (but not both) need to be set.
- &quot;exportable&quot;: Clears the fixedTPM and fixedParent attributes of a key or
  sealed object.
- &quot;noda&quot;: Sets the noda attribute of a key or NV index.
- &quot;system&quot;: Stores the data blobs and metadata for a created key or seal
  in the system-wide directory instead of user's personal directory.
- A hexadecimal number (e.g. &quot;0x81000001&quot;): Marks a key object to be
  made persistent and sets the persistent object handle to this value.
    </pre> </dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>-P</b>, <b>--policyPath</b>=<i>STRING</i>:</dd>
</dl> <p>The policy to be associated with the new key. Optional parameter. If omitted then no policy will be associated with the key.</p>
<p>A policyPath is composed of two elements, separated by “/”. A policyPath starts with “/policy”. The second path element identifies the policy or policy template using a meaningful name.</p> <dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--authValue</b>=<i>STRING</i>:</dd>
</dl> <p>The new UTF-8 password. Optional parameter. If it is neglected then the user is queried interactively for a password. To set no password, this option should be used with the empty string (““). The maximum password size is determined by the digest size of the chosen name hash algorithm in the cryptographic profile (cf., <b>fapi-profile(5)</b>). For example, choosing SHA256 as hash algorithm, allows passwords of a maximum size of 32 characters.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2> <h3>Create a key without password</h3>
<dl> 
 
<dd> <pre>tss2_createkey --path=HS/SRK/myRsaCryptKey --type=&quot;noDa, decrypt&quot; --authValue=&quot;&quot;
    </pre> </dd>
</dl> <h3>Create a key, ask for password on the command line</h3>
<dl> 
 
<dd> <pre>tss2_createkey --path=HS/SRK/myRsaCryptKey --type=&quot;noDa, decrypt&quot;
    </pre> </dd>
</dl> <h3>Create a key with password “abc”.</h3>
<dl> 
 
<dd> <pre>tss2_createkey --path=HS/SRK/myRsaCryptKey --type=&quot;noDa, decrypt&quot; --authValue=abc
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
