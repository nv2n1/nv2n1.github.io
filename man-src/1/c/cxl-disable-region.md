---
title: "cxl-disable-region(1)"
name: "cxl-disable-region"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-disable-region/"
description: "cxl-disable-region – disable specified region(s)."
---

<p>cxl-disable-region – disable specified region(s).</p> <h2>SYNOPSIS</h2>
<pre><code>cxl disable-region &lt;region&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A CXL region is composed of one or more slices of CXL memdevs, with configurable interleave settings - both the number of interleave ways, and the interleave granularity.</p>
<p>If there are memory blocks that are still online, the operation will attempt to offline the relevant blocks. If the offlining fails, the operation fails when not using the -f (force) parameter.</p> <h2>EXAMPLE</h2> <pre># cxl disable-region all
disabled 2 regions</pre> <p>Given any enable or disable command, if the operation is a no-op due to the current state of a target (i.e. already enabled or disabled), it is still considered successful when executed even if no actual operation is performed. The target can be a bus, decoder, memdev, or region. The operation will still succeed, and report the number of bus/decoder/memdev/region operated on, even if the operation is a no-op.</p> <h2>OPTIONS</h2>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-f, --force</p>
<p>Attempt to disable-region even though memory cannot be offlined successfully. Will emit warning that operation will permanently leak physical address space and cannot be recovered until a reboot.</p>
<p>-d, --decoder=</p>
<p>The root decoder to limit the operation to. Only regions that are children of the specified decoder will be acted upon.</p>
<p>--debug</p>
<p>Turn on additional debug messages including library debug.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-list(1), cxl-enable-region(1)</p>
