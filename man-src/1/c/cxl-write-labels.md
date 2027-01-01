---
title: "cxl-write-labels(1)"
name: "cxl-write-labels"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-write-labels/"
description: "cxl-write-labels – write data to the label area on a memdev"
---

<p>cxl-write-labels – write data to the label area on a memdev</p> <h2>SYNOPSIS</h2>
<pre><code>cxl write-labels &lt;mem&gt; [-i &lt;filename&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The region label area is a small persistent partition of capacity available on some CXL memory devices. The label area is used to and configure or determine the set of memory devices participating in different interleave sets. Read data from the input filename, or stdin, and write it to the given &lt;mem&gt; device. Note that the device must not be active in any region, or actively registered with the nvdimm subsystem. If it is, the kernel will not allow write access to the device’s label data area.</p> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-s, --size=</p>
<p>Limit the operation to the given number of bytes. A size of 0 indicates to operate over the entire label capacity.</p>
<p>-O, --offset=</p>
<p>Begin the operation at the given offset into the label area.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-i, --input</p>
<p>input file</p> <h2>SEE ALSO</h2>
<p>cxl-read-labels(1), cxl-zero-labels(1), CXL-2.0 9.13.2</p>
