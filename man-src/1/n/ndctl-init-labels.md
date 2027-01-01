---
title: "ndctl-init-labels(1)"
name: "ndctl-init-labels"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-init-labels/"
description: "ndctl-init-labels – initialize the label data area on a dimm or set of dimms"
---

<p>ndctl-init-labels – initialize the label data area on a dimm or set of dimms</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl init-labels &lt;nmem0&gt; [&lt;nmem1&gt;..&lt;nmemN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The namespace label area is a small persistent partition of capacity available on some NVDIMM devices. The label area is used to provision one, or more, namespaces from regions. Starting with v4.10 the kernel will honor labels for sub-dividing PMEM if all the DIMMs in an interleave set / region have a valid namespace index block.</p>
<p>This command can be used to initialize the namespace index block if it is missing or reinitialize it if it is damaged. Note that reinitialization effectively destroys all existing namespace labels on the DIMM.</p> <h2>EXAMPLE</h2>
<p>Find the DIMMs that comprise a given region:</p>
 <pre># ndctl list -RD --region=region1
{
  &quot;dimms&quot;:[
    {
      &quot;dev&quot;:&quot;nmem0&quot;,
      &quot;id&quot;:&quot;8680-56341200&quot;
    }
  ],
  &quot;regions&quot;:[
    {
      &quot;dev&quot;:&quot;region1&quot;,
      &quot;size&quot;:268435456,
      &quot;available_size&quot;:0,
      &quot;type&quot;:&quot;pmem&quot;,
      &quot;mappings&quot;:[
        {
          &quot;dimm&quot;:&quot;nmem0&quot;,
          &quot;offset&quot;:13958643712,
          &quot;length&quot;:268435456
        }
      ]
    }
  ]
}</pre> <p>Disable that region so the DIMM label area can be written from userspace:</p>
 <pre># ndctl disable-region region1</pre> <p>Initialize labels:</p>
 <pre># ndctl init-labels nmem0</pre> <p>Re-enable the region:</p>
 <pre># ndctl enable-region region1</pre> <p>Create a namespace in that region:</p>
 <pre># ndctl create-namespace --region=region1</pre> <h2>OPTIONS</h2>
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
<p>-f, --force</p>
<p>Force initialization of the label space even if there appears to be an existing / valid namespace index. Warning, this will destroy all defined namespaces on the dimm.</p>
<p>-V, --label-version</p>
<p>Initialize with a specific version of labels from the namespace label specification. Defaults to 1.1</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-create-namespace/">ndctl-create-namespace</a>(1), <i>UEFI NVDIMM Label Protocol</i> &lt;http://www.uefi.org/sites/default/files/resources/UEFI_Spec_2_7.pdf&gt;</p>
