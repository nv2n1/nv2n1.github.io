---
title: "tss2_createseal(1)"
name: "tss2_createseal"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_createseal/"
description: "tss2_createseal(1) –"
---

<p><b>tss2_createseal</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_createseal [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_createseal</b>(1) - This command creates a sealed object and stores it in the FAPI metadata store. If no data is provided (i.e. a NULL-pointer) then the TPM generates random data and fills the sealed object. TPM signing schemes are used as specified in the cryptographic profile (cf., <b>fapi-profile(5)</b>).</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<dl> 
<dt>•</dt> 
<dd><b>-p</b>, <b>--path</b>=<i>STRING</i>:</dd>
</dl> <p>The path to the new key.</p> <dl> 
<dt>•</dt> 
<dd><b>-t</b>, <b>--type</b>=<i>STRING</i>:</dd>
</dl> <p>Identifies the intended usage. Optional parameter. Types may be any comma-separated combination of:</p>
<dl> 
 
<dd> <pre>- &quot;exportable&quot;: Clears the fixedTPM and fixedParent attributes of a key or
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
</dl> <p>Identifies the policy to be associated with the new key. Optional parameter. If omitted then no policy will be associated with the key.</p>
<p>A policyPath is composed of two elements, separated by “/”. A policyPath starts with “/policy”. The second path element identifies the policy or policy template using a meaningful name.</p> <dl> 
<dt>•</dt> 
<dd><b>-a</b>, <b>--authValue</b>=<i>STRING</i>:</dd>
</dl> <p>The new UTF-8 password. Optional parameter. If it is neglected then the user is queried interactively for a password. To set no password, this option should be used with the empty string (““). The maximum password size is determined by the digest size of the chosen name hash algorithm in the cryptographic profile (cf., <b>fapi-profile(5)</b>). For example, choosing SHA256 as hash algorithm, allows passwords of a maximum size of 32 characters.</p> <dl> 
<dt>•</dt> 
<dd><b>-i</b>, <b>--data</b>=<i>FILENAME</i> or <i>-</i> (for stdin):</dd>
</dl> <p>The data to be sealed by the TPM. Optional parameter. Must not be used together with --size.</p> <dl> 
<dt>•</dt> 
<dd><b>-s</b>, <b>--size</b>=<i>INTEGER</i>:</dd>
</dl> <p>Determines the number of random bytes the TPM should generate and seal. Optional parameter. Must not be “0”. Must no be used together with --data.</p> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2> <h3>Create a key with password “abc” and read sealing data from file.</h3>
<dl> 
 
<dd> <pre>tss2_createseal --path=HS/SRK/mySealKey --type=&quot;noDa&quot; --authValue=abc --data=data.file
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
