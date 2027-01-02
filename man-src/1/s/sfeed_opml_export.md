---
title: "sfeed_opml_export(1)"
name: "sfeed_opml_export"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_opml_export/"
description: "sfeed_opml_export – export feeds in a sfeedrc file to OPML data"
---

<p><code>sfeed_opml_export</code> – export feeds in a sfeedrc file to OPML data</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_opml_export</code></td> <td>[<var>sfeedrc</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_opml_export</code> reads the specified <var>sfeedrc</var> config file and output OPML XML data to stdout.</p> <h2>OPTIONS</h2>
<dl> 
<dt>sfeedrc</dt> 
<dd>Default: $HOME/.sfeed/sfeedrc see the sfeed_update(1) FILES READ section for more information.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_opml_export</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>sfeed_opml_export ~/.sfeed/sfeedrc &gt; opmlfile.xml</pre> <h2>SEE ALSO</h2>
<p>sfeed_update(1), sfeedrc(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
