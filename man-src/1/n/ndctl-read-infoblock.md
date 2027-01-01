---
title: "ndctl-read-infoblock(1)"
name: "ndctl-read-infoblock"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-read-infoblock/"
description: "ndctl-read-infoblock – read and optionally parse the info-block a namespace"
---

<p>ndctl-read-infoblock – read and optionally parse the info-block a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl read-infoblock &lt;namespace0.0&gt; [&lt;namespace1.0&gt;..&lt;namespaceN.Y&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>As described in the theory of operation section of <a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a>(1), the raw capacity of a namespace may encapsulate a personality, or mode of operation. Specifically, the mode may be set to one of &quot;sector&quot;, &quot;fsdax&quot;, and &quot;devdax&quot;. Each of those modes is defined by an info-block format that uniquely identifies the mode of operation. The read-infoblock command knows the location (relative to the start of the namespace) and field definition of those data structures.</p>
<p>Note that unlike a partition table info-block is not exposed by default, so the namespace needs to be disabled before the info-block can be accessed.</p> <h2>EXAMPLE</h2>
<pre>ndctl disable-namespace namespace0.0
disabled 1 namespace
ndctl read-infoblock -j namespace0.0
[
  {
    &quot;dev&quot;:&quot;namespace0.0&quot;,
    &quot;signature&quot;:&quot;NVDIMM_PFN_INFO&quot;,
    &quot;uuid&quot;:&quot;56b11990-66b1-4d91-9cac-ca084c051259&quot;,
    &quot;parent_uuid&quot;:&quot;00000000-0000-0000-0000-000000000000&quot;,
    &quot;flags&quot;:0,
    &quot;version&quot;:&quot;1.3&quot;,
    &quot;dataoff&quot;:69206016,
    &quot;npfns&quot;:1031680,
    &quot;mode&quot;:2,
    &quot;start_pad&quot;:0,
    &quot;end_trunc&quot;:0,
    &quot;align&quot;:2097152
  }
]</pre> <h2>OPTIONS</h2>
<p>&lt;namespace(s)&gt;</p>
<p>One or more <i>namespaceX.Y</i> device names. The keyword <i>all</i> can be specified to operate on every namespace in the system, optionally filtered by bus id (see --bus= option), or region id (see --region= option).</p>
<p>-V, --verify</p>
<p>Attempt to validate that the info-block is self consistent by validating the embedded checksum, and that info-block formats that contain a <i>parent-uuid</i> attribute also match the base-uuid of the namespace.</p>
<p>-o, --output</p>
<p>Output file</p>
<p>-j, --json</p>
<p>Parse the info-block data into json.</p>
<p>-u, --human</p>
<p>Enable json output and convert number formats to human readable strings, for example show the size in terms of &quot;KB&quot;, &quot;MB&quot;, &quot;GB&quot;, etc instead of a signed 64-bit numbers per the JSON interchange format (implies --json).</p>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a>(1), <i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt;</p>
