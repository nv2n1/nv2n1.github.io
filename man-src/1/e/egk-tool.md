---
title: "egk-tool(1)"
name: "egk-tool"
section: "1"
letter: "e"
url: "/docs/linux/man/1-egk-tool/"
description: "egk-tool – displays information on the German electronic health card (elektronische Gesundheitskarte, eGK)"
---

<p>egk-tool – displays information on the German electronic health card (elektronische Gesundheitskarte, eGK)</p> <h2>SYNOPSIS</h2>
<pre><code>egk-tool [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>egk-tool</b> utility is used to display information stored on the German elektronic health card (elektronische Gesundheitskarte, eGK).</p> <h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p>Print help and exit.</p>
<p><b>--version</b>, <b>-V</b></p>
<p>Print version and exit.</p>
<p><b>--reader</b> <i>arg</i>, <b>-r</b> <i>arg</i></p>
<p>Number of the reader to use. By default, the first reader with a present card is used. If <i>arg</i> is an ATR, the reader with a matching card will be chosen.</p>
<p><b>--verbose</b>, <b>-v</b></p>
<p>Causes <b>egk-tool</b> to be more verbose. Specify this flag several times to be more verbose.</p> <h3>'Gesundheitsanwendung', Health Care Application (HCA)</h3>
<p><b>--pd</b></p>
<p>Show 'Persönliche Versichertendaten' (XML).</p>
<p><b>--vd</b></p>
<p>Show 'Allgemeine Versichertendaten' (XML).</p>
<p><b>--gvd</b></p>
<p>Show 'Geschützte Versichertendaten' (XML).</p>
<p><b>--vsd-status</b></p>
<p>Show 'Versichertenstammdaten-Status'.</p> <h2>AUTHORS</h2>
<p><b>egk-tool</b> was written by Frank Morgner &lt;frankmorgner@gmail.com&gt;.</p>
