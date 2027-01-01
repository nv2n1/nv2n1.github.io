---
title: "ndctl-start-scrub(1)"
name: "ndctl-start-scrub"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-start-scrub/"
description: "ndctl-start-scrub – start an Address Range Scrub (ARS) operation"
---

<p>ndctl-start-scrub – start an Address Range Scrub (ARS) operation</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl start-scrub [&lt;bus-id&gt; &lt;bus-id2&gt; ... &lt;bus-idN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>NVDIMM Address Range Scrub is a capability provided by platform firmware that allows for the discovery of memory errors by system software. It enables system software to pre-emptively avoid accesses that could lead to uncorrectable memory error handling events, and it otherwise allows memory errors to be enumerated.</p>
<p>The kernel provides a sysfs file (<i>scrub</i>) that when written with the string &quot;1\n&quot; initiates an ARS operation. The <i>ndctl start-scrub</i> operation starts an ARS, across all specified buses, and the kernel in turn proceeds to scrub every persistent memory address region on the specified buses.</p> <h2>EXAMPLE</h2>
<p>Start a scrub on all nvdimm buses in the system. The json listing report only includes the buses that support ARS operations.</p>
 <pre># ndctl start-scrub
[
  {
    &quot;provider&quot;:&quot;nfit_test.1&quot;,
    &quot;dev&quot;:&quot;ndbus3&quot;,
    &quot;scrub_state&quot;:&quot;active&quot;
  },
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus2&quot;,
    &quot;scrub_state&quot;:&quot;active&quot;
  }
]</pre> <p>When specifying an individual bus, or if there is only one bus in the system, the command reports whether ARS support is available.</p>
 <pre># ndctl start-scrub e820
error starting scrub: Operation not supported</pre> <h2>OPTIONS</h2>
<p>-v, --verbose</p>
<p>Emit debug messages for the ARS start process</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>ndctl-wait-scrub(1), <i>ACPI</i> &lt;http://www.uefi.org/sites/default/files/resources/ACPI%206_2_A_Sept29.pdf&gt; 6.2 Specification Section 9.20.7.2 Address Range Scrubbing (ARS) Overview&quot;</p>
