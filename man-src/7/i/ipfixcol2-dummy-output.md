---
title: "ipfixcol2-dummy-output(7)"
name: "ipfixcol2-dummy-output"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipfixcol2-dummy-output/"
description: "ipfixcol2-dummy-output – Dummy (output plugin)"
---

<p>ipfixcol2-dummy-output - Dummy (output plugin)</p> <h2>Description</h2>
<p>The plugin provides a means to test the collector without actually storing any data. Every processing of an IPFIX packet can have specified delay so that throughput of the collector can be tested and required performance of output plugins can be determined.</p> <h2>Example configuration</h2> 
<pre>&lt;output&gt;
    &lt;name&gt;Dummy output&lt;/name&gt;
    &lt;plugin&gt;dummy&lt;/plugin&gt;
    &lt;params&gt;
        &lt;delay&gt;0&lt;/delay&gt;
        &lt;stats&gt;true&lt;/stats&gt;
    &lt;/params&gt;
&lt;/output&gt;
</pre>
<h2>Parameters</h2> <dl> 
<dt><b><b>delay</b></b></dt> 
<dd>Minimum delay between processing of two consecutive messages in microseconds.</dd> 
<dt><b><b>stats</b></b></dt> 
<dd>Print basic statistics after termination (flows, bytes, packets). [values: true/false, default: false]</dd>
</dl><h2>Author</h2>
<p>Lukáš Huták (lukas.hutak@cesnet.cz), Petr Velan (petr.velan@cesnet.cz)</p> <h2>Copyright</h2>
<p>Copyright © 2018 CESNET, z.s.p.o.</p>
