---
title: "cxl-destroy-region(1)"
name: "cxl-destroy-region"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-destroy-region/"
description: "cxl-destroy-region – destroy specified region(s)."
---

<p>cxl-destroy-region – destroy specified region(s).</p> <h2>SYNOPSIS</h2>
<pre><code>cxl destroy-region &lt;region&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A CXL region is composed of one or more slices of CXL memdevs, with configurable interleave settings - both the number of interleave ways, and the interleave granularity.</p> <h2>EXAMPLE</h2> <pre># cxl destroy-region all
destroyed 2 regions</pre> <h2>OPTIONS</h2>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-f, --force</p>
<p>Force a destroy operation even if the region is active. This will attempt to disable the region first.</p>
<p>-d, --decoder=</p>
<p>The root decoder to limit the operation to. Only regions that are children of the specified decoder will be acted upon.</p>
<p>--debug</p>
<p>Turn on additional debug messages including library debug.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-list(1), cxl-create-region(1)</p>
