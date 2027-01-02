---
title: "tss2_provision(1)"
name: "tss2_provision"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tss2_provision/"
description: "tss2_provision(1) –"
---

<p><b>tss2_provision</b>(1) -</p> <h2>SYNOPSIS</h2>
<pre><code>tss2_provision [OPTIONS]</code></pre><h2>SEE ALSO</h2>
<p><b>fapi-config(5)</b> to adjust Fapi parameters like the used cryptographic profile and TCTI or directories for the Fapi metadata storages.</p>
<p><b>fapi-profile(5)</b> to determine the cryptographic algorithms and parameters for all keys and operations of a specific TPM interaction like the name hash algorithm, the asymmetric signature algorithm, scheme and parameters and PCR bank selection.</p> <h2>DESCRIPTION</h2>
<p><b>tss2_provision</b>(1) - This command provisions a FAPI instance and its associated TPM. The steps taken are:</p>
<ul> <li>Retrieve the EK template, nonce and certificate, verify that they match the TPM’s EK and store them in the key store.</li> <li>Set the authValues and policies for the Owner (Storage Hierarchy), the Privacy Administrator (Endorsement Hierarchy) and the lockout authority.</li> <li>Scan the TPM’s nv indices and create entries in the FAPI metadata store. This operation MAY use a heuristic to guess the originating programs for nv indices found and name the entries accordingly.</li> <li>Create the SRK (storage primary key) inside the TPM and make it persistent if required by the cryptographic profile (cf., <b>fapi-profile(5)</b>) and store its metadata in the system-wide FAPI metadata store. Note that the SRK will not have an authorization value associated.</li>
</ul>
<p>If an authorization value is associated with the storage hierarchy, it is highly recommended that the SRK without authorization value is made persistent.</p>
<p>The paths of the different metadata storages for keys and nv indices are configured in the FAPI configuration file (cf., <b>fapi-config(5)</b>).</p> <h2>OPTIONS</h2>
<p>These are the available options:</p>
<ul> <li><b>-E</b>, <b>--authValueEh</b>=<i>STRING</i>: The authorization value for the privacy admin, i.e. the endorsement hierarchy. Optional parameter.</li> <li><b>-S</b>, <b>--authValueSh</b>=<i>STRING</i>: The authorization value for the owner, i.e. the storage hierarchy. Optional parameter.</li> <li><b>-L</b>, <b>--authValueLockout</b>=<i>STRING</i>: The authorization value for the lockout authorization. Optional parameter.</li>
</ul> <h2>COMMON OPTIONS</h2>
<p>This collection of options are common to all tss2 programs and provide information that many users may expect.</p>
<dl> 
<dt>•</dt> 
<dd><b>-h</b>, <b>--help [man|no-man]</b>: Display the tools manpage. By default, it attempts to invoke the manpager for the tool, however, on failure will output a short tool summary. This is the same behavior if the “man” option argument is specified, however if explicit “man” is requested, the tool will provide errors from man on stderr. If the “no-man” option if specified, or the manpager fails, the short options will be output to stdout.</dd>
</dl> <p>To successfully use the manpages feature requires the manpages to be installed or on <i>MANPATH</i>, See <b><a href="/docs/linux/man/1-man/">man</a></b>(1) for more details.</p> <dl> 
<dt>•</dt> 
<dd><b>-v</b>, <b>--version</b>: Display version information for this tool, supported tctis and exit.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>tss2_provision
    </pre> </dd>
</dl> <h2>RETURNS</h2>
<p>0 on success or 1 on failure.</p> <h2>BUGS</h2>
<p><a href="https://github.com/tpm2-software/tpm2-tools/issues">Github Issues</a></p> <h2>HELP</h2>
<p>See the <a href="https://lists.linuxfoundation.org/mailman/listinfo/tpm2">Mailing List</a></p>
