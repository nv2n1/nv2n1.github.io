---

title: "ndctl-zero-labels(1)"
name: "ndctl-zero-labels"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-zero-labels/"
description: "ndctl-zero-labels – zero out the label area on a dimm or set of dimms"
---

<p>ndctl-zero-labels – zero out the label area on a dimm or set of dimms</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl zero-labels &lt;nmem0&gt; [&lt;nmem1&gt;..&lt;nmemN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The namespace label area is a small persistent partition of capacity available on some NVDIMM devices. The label area is used to provision one, or more, namespaces from regions. This command resets the device to its default state by deleting all labels.</p> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>nmemX</i> device name, or a dimm id number. Restrict the operation to the specified dimm(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --dimm option at all.</p>
<p>-s, --size=</p>
<p>Limit the operation to the given number of bytes. A size of 0 indicates to operate over the entire label capacity.</p>
<p>-O, --offset=</p>
<p>Begin the operation at the given offset into the label area.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if ndctl was built with logging and debug enabled).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt;</p>
