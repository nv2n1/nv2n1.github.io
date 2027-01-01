---
title: "cxl-read-labels(1)"
name: "cxl-read-labels"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-read-labels/"
description: "cxl-read-labels – read out the label area on a CXL memdev"
---

<p>cxl-read-labels – read out the label area on a CXL memdev</p> <h2>SYNOPSIS</h2>
<pre><code>cxl read-labels &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The region label area is a small persistent partition of capacity available on some CXL memory devices. The label area is used to and configure or determine the set of memory devices participating in different interleave sets. This command dumps the raw binary data in a memdev’s label area to stdout or a file. In the multi-memdev case the data is concatenated.</p> <h2>OPTIONS</h2>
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
<p>-o, --output</p>
<p>output file</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-write-labels(1), cxl-zero-labels(1), CXL-2.0 9.13.2</p>
