---
title: "sfeed_opml_import(1)"
name: "sfeed_opml_import"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_opml_import/"
description: "sfeed_opml_import – generate a sfeedrc config file from an OPML subscription list"
---

<p><code>sfeed_opml_import</code> – generate a sfeedrc config file from an OPML subscription list</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_opml_import</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_opml_import</code> reads the OPML XML data from stdin and writes the config file text to stdout.</p> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_opml_import</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>sfeed_opml_import &lt; opmlfile.xml &gt; ~/.sfeed/sfeedrc</pre> <h2>SEE ALSO</h2>
<p>sfeed_update(1), sfeedrc(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
