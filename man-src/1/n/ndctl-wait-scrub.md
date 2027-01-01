---
title: "ndctl-wait-scrub(1)"
name: "ndctl-wait-scrub"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-wait-scrub/"
description: "ndctl-wait-scrub – wait for an Address Range Scrub (ARS) operation to complete"
---

<p>ndctl-wait-scrub – wait for an Address Range Scrub (ARS) operation to complete</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl wait-scrub [&lt;bus-id&gt; &lt;bus-id2&gt; ... &lt;bus-idN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>NVDIMM Address Range Scrub is a capability provided by platform firmware that allows for the discovery of memory errors by system software. It enables system software to pre-emptively avoid accesses that could lead to uncorrectable memory error handling events, and it otherwise allows memory errors to be enumerated.</p>
<p>The kernel provides a <a href="/docs/linux/man/2-poll/">POLL</a>(2) capable sysfs file (<i>scrub</i>) to indicate the state of ARS. The <i>scrub</i> file maintains a running count of ARS runs that have taken place. While a current run is in progress a <i>+</i> character is emitted along with the current count. The <i>ndctl</i> <i>wait-scrub</i> operation waits for <i>scrub</i>, across all specified buses, to indicate not in-progress at least once.</p> <h2>EXAMPLE</h2>
<p>Wait for scrub on all nvdimm buses in the system. The json listing report at the end only includes the buses that support ARS operations.</p>
 <pre># ndctl wait-scrub
[
  {
    &quot;provider&quot;:&quot;nfit_test.1&quot;,
    &quot;dev&quot;:&quot;ndbus3&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;
  },
  {
    &quot;provider&quot;:&quot;nfit_test.0&quot;,
    &quot;dev&quot;:&quot;ndbus2&quot;,
    &quot;scrub_state&quot;:&quot;idle&quot;
  }
]</pre> <p>When specifying an individual bus, or if there is only one bus in the system, the command reports whether ARS support is available.</p>
 <pre># ndctl wait-scrub e820
error waiting for scrub completion: Operation not supported</pre> <h2>OPTIONS</h2>
<p>-v, --verbose</p>
<p>Emit debug messages for the ARS wait process</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>ndctl-start-scrub(1), <i>ACPI</i> &lt;http://www.uefi.org/sites/default/files/resources/ACPI%206_2_A_Sept29.pdf&gt; 6.2 Specification Section 9.20.7.2 Address Range Scrubbing (ARS) Overview&quot;</p>
