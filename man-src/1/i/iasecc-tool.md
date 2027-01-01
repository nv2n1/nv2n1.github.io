---
title: "iasecc-tool(1)"
name: "iasecc-tool"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iasecc-tool/"
description: "iasecc-tool – displays information about IAS/ECC card"
---

<p>iasecc-tool – displays information about IAS/ECC card</p> <h2>SYNOPSIS</h2>
<pre><code>iasecc-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>iasecc-tool</b> utility is used to display information about IAS/ECC v1.0.1 smart cards.</p> <h2>OPTIONS</h2>
<p><b>--reader</b> <i>arg</i>,</p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--list-applications</b>,</p>
<p>Get list of the on-card applications.</p>
<p><b>--aid</b> <i>hex-aid</i>,</p>
<p>Select <i>hex-aid</i> before processing.</p>
<p><b>--list-sdos</b> <i>sdo-type</i>,</p>
<p>List SDOs of the given <i>sdo-type</i>, present in default or selected application.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>cardos-tool</b> to be more verbose. Specify this flag several times to enable debug output in the opensc library.</p>
<p><b>--wait</b>, <b>-w</b></p>
<p>Causes <b>iasecc-tool</b> to wait for the token to be inserted into reader.</p> <h2>AUTHORS</h2>
<p><b>iasecc-tool</b> was written by Viktor Tarasov &lt;viktor.tarasov@gmail.com&gt;.</p>
