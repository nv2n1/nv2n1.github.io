---
title: "ndctl-inject-smart(1)"
name: "ndctl-inject-smart"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-inject-smart/"
description: "ndctl-inject-smart – perform smart threshold/injection operations on a DIMM"
---

<p>ndctl-inject-smart – perform smart threshold/injection operations on a DIMM</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl inject-smart &lt;dimm&gt; [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A generic DIMM device object, named /dev/nmemX, is registered for each memory device indicated in the ACPI NFIT table, or other platform NVDIMM resource discovery mechanism.</p>
<p>ndctl-inject-smart can be used to set smart thresholds, and inject smart attributes.</p> <h2>EXAMPLES</h2>
<p>Set smart controller temperature and spares threshold for DIMM-0 to 32C, spares threshold to 8, and enable the spares alarm.</p>

<pre>ndctl inject-smart --ctrl-temperature-threshold=32 --spares-threshold=8 --spares-alarm nmem0</pre>
<p>Inject a media temperature value of 52 and fatal health status flag for DIMM-0</p>

<pre>ndctl inject-smart --media-temperature=52 --health=fatal nmem0</pre> <h2>OPTIONS</h2>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-m, --media-temperature=</p>
<p>Inject &lt;value&gt; for the media temperature smart attribute.</p>
<p>-M, --media-temperature-threshold=</p>
<p>Set &lt;value&gt; for the smart media temperature threshold.</p>
<p>--media-temperature-alarm=</p>
<p>Enable or disable the smart media temperature alarm. Options are <i>on</i> or <i>off</i>.</p>
<p>--media-temperature-uninject</p>
<p>Uninject any media temperature previously injected.</p>
<p>-c, --ctrl-temperature=</p>
<p>Inject &lt;value&gt; for the controller temperature smart attribute.</p>
<p>-C, --ctrl-temperature-threshold=</p>
<p>Set &lt;value&gt; for the smart controller temperature threshold.</p>
<p>--ctrl-temperature-alarm=</p>
<p>Enable or disable the smart controller temperature alarm. Options are <i>on</i> or <i>off</i>.</p>
<p>--ctrl-temperature-uninject</p>
<p>Uninject any controller temperature previously injected.</p>
<p>-s, --spares=</p>
<p>Inject &lt;value&gt; for the spares smart attribute.</p>
<p>-S, --spares-threshold=</p>
<p>Set &lt;value&gt; for the smart spares threshold.</p>
<p>--spares-alarm=</p>
<p>Enable or disable the smart spares alarm. Options are <i>on</i> or <i>off</i>.</p>
<p>--spares-uninject</p>
<p>Uninject any spare percentage previously injected.</p>
<p>-f, --fatal</p>
<p>Set the flag to spoof fatal health status.</p>
<p>--fatal-uninject</p>
<p>Uninject the fatal health status flag.</p>
<p>-U, --unsafe-shutdown</p>
<p>Set the flag to spoof an unsafe shutdown on the next power down.</p>
<p>--unsafe-shutdown-uninject</p>
<p>Uninject the unsafe shutdown flag.</p>
<p>-N, --uninject-all</p>
<p>Uninject all possible smart fields/values irrespective of whether they have been previously injected or not.</p>
<p>-v, --verbose</p>
<p>Emit debug messages for the error injection process</p>
<p>-u, --human</p>
<p>Format numbers representing storage sizes, or offsets as human readable strings with units instead of the default machine-friendly raw-integer data. Convert other numeric fields into hexadecimal strings.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-list/">ndctl-list</a>(1),</p>
