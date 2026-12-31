---
title: "atmdiag(8)"
name: "atmdiag"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atmdiag/"
description: "atmdiag – show ATM device driver diagnostics"
---

<p>atmdiag – show ATM device driver diagnostics</p> <h2>SYNOPSIS</h2>
<pre><code>atmdiag [-z] [interface...]</code></pre><h2>DESCRIPTION</h2>
<p><b>atmdiag</b> shows statistic counters maintained by ATM device drivers. If one or more interface numbers are specified, the statistics of only these interfaces are shown. Otherwise, statistics of all interfaces are displayed.</p>
<p>The following counters are shown for each AAL:</p> <dl> 
<dt><b>TX_okay</b></dt> 
<dd>number of successfully sent PDUs.</dd> 
<dt><b>TX_err</b></dt> 
<dd>number of PDUs not sent because of errors.</dd> 
<dt><b>RX_okay</b></dt> 
<dd>number of successfully received PDUs.</dd> 
<dt><b>RX_err</b></dt> 
<dd>number of PDUs discarded because of errors.</dd> 
<dt><b>RX_drop</b></dt> 
<dd>number of PDUs dropped because of lack of memory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-z</b></dt> 
<dd>zero all counters after showing them.</dd>
</dl> <h2>AUTHOR</h2>
<p>Werner Almesberger, EPFL ICA &lt;Werner.Almesberger@epfl.ch&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-atmdump/">atmdump</a>(8), sonetdiag(8)</p>
