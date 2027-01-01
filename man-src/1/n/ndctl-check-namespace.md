---
title: "ndctl-check-namespace(1)"
name: "ndctl-check-namespace"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-check-namespace/"
description: "ndctl-check-namespace – check namespace metadata consistency"
---

<p>ndctl-check-namespace – check namespace metadata consistency</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl check-namespace &lt;namespace&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A namespace in the <i>sector</i> mode will have metadata on it to describe the kernel BTT (Block Translation Table). The check-namespace command can be used to check the consistency of this metadata, and optionally, also attempt to repair it, if it has enough information to do so.</p>
<p>The namespace being checked has to be disabled before initiating a check on it as a precautionary measure. The --force option can override this.</p> <h2>EXAMPLES</h2>
<p>Check a namespace (only report errors)</p>

<pre>ndctl disable-namespace namespace0.0
ndctl check-namespace namespace0.0</pre>
<p>Check a namespace, and perform repairs if possible</p>

<pre>ndctl disable-namespace namespace0.0
ndctl check-namespace --repair namespace0.0</pre> <h2>OPTIONS</h2>
<p>-R, --repair</p>
<p>Perform metadata repairs if possible. Without this option, the raw namespace contents will not be touched.</p>
<p>-L, --rewrite-log</p>
<p>Regenerate the BTT log and write it to media. This can be used to convert from the old (pre 4.15) padding format that was incompatible with other BTT implementations to the updated format. This requires the --repair option to be provided.</p> <pre>WARNING: Do not interrupt this operation as it can potentially cause
unrecoverable metadata corruption. It is highly recommended to create
a backup of the raw namespace before attempting this.</pre> <p>-f, --force</p>
<p>Unless this option is specified, a check-namespace operation will fail if the namespace is presently active. Specifying --force causes the namespace to be disabled before checking.</p>
<p>-v, --verbose</p>
<p>Emit debug messages for the namespace check process.</p>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-disable-namespace/">ndctl-disable-namespace</a>(1), <a href="/docs/linux/man/1-ndctl-enable-namespace/">ndctl-enable-namespace</a>(1), <i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt;</p>
