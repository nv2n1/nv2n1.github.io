---

title: "ndctl-read-labels(1)"
name: "ndctl-read-labels"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-read-labels/"
description: "ndctl-read-labels – read out the label area on a dimm or set of dimms"
---

<p>ndctl-read-labels – read out the label area on a dimm or set of dimms</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl read-labels &lt;nmem0&gt; [&lt;nmem1&gt;..&lt;nmemN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The namespace label area is a small persistent partition of capacity available on some NVDIMM devices. The label area is used to provision one, or more, namespaces from regions. This command dumps the raw binary data in a dimm’s label area to stdout or a file. In the multi-dimm case the data is concatenated.</p> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>nmemX</i> device name, or a dimm id number. Restrict the operation to the specified dimm(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --dimm option at all.</p>
<p>-s, --size=</p>
<p>Limit the operation to the given number of bytes. A size of 0 indicates to operate over the entire label capacity.</p>
<p>-O, --offset=</p>
<p>Begin the operation at the given offset into the label area.</p>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if ndctl was built with logging and debug enabled).</p>
<p>-I, --index</p>
<p>Limit the span of the label operation to just the index-block area. This is useful to determine if the dimm label area is initialized. Note that this option and --size/--offset are mutually exclusive.</p>
<p>-o, --output</p>
<p>output file</p>
<p>-j, --json</p>
<p>parse the label data into json assuming the <i>NVDIMM Namespace</i> <i>Specification</i> format.</p>
<p>-u, --human</p>
<p>enable json output and convert number formats to human readable strings, for example show the size in terms of &quot;KB&quot;, &quot;MB&quot;, &quot;GB&quot;, etc instead of a signed 64-bit numbers per the JSON interchange format (implies --json).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt;</p>
