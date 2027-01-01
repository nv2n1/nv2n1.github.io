---
title: "cxl-zero-labels(1)"
name: "cxl-zero-labels"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-zero-labels/"
description: "cxl-zero-labels – zero out the label area on a set of memdevs"
---

<p>cxl-zero-labels – zero out the label area on a set of memdevs</p> <h2>SYNOPSIS</h2>
<pre><code>cxl zero-labels &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>The region label area is a small persistent partition of capacity available on some CXL memory devices. The label area is used to and configure or determine the set of memory devices participating in different interleave sets. This command resets the device to its default state by deleting all labels.</p> <h2>OPTIONS</h2>
<p>&lt;memory device(s)&gt;</p>
<p>A <i>memX</i> device name, or a memdev id number. Restrict the operation to the specified memdev(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction.</p>
<p>-S, --serial</p>
<p>Rather an a memdev id number, interpret the &lt;memdev&gt; argument(s) as a list of serial numbers.</p>
<p>-s, --size=</p>
<p>Limit the operation to the given number of bytes. A size of 0 indicates to operate over the entire label capacity.</p>
<p>-O, --offset=</p>
<p>Begin the operation at the given offset into the label area.</p>
<p>-v</p>
<p>Turn on verbose debug messages in the library (if libcxl was built with logging and debug enabled).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-read-labels(1), cxl-write-labels(1), CXL-2.0 9.13.2</p>
