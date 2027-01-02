---
title: "sfeed_xmlenc(1)"
name: "sfeed_xmlenc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_xmlenc/"
description: "sfeed_xmlenc – get text-encoding from XML"
---

<p><code>sfeed_xmlenc</code> – get text-encoding from XML</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_xmlenc</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_xmlenc</code> reads XML data from stdin and writes the found text-encoding to stdout. It converts characters in the encoding-name to lowercase and strips characters which are not allowed in an encoding-name.</p> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_xmlenc</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Get text-encoding from an Atom feed:</p> <pre>curl -s -L 'https://codemadness.org/atom.xml' | sfeed_xmlenc</pre> <h2>SEE ALSO</h2>
<p>sfeed_update(1), <a href="/docs/linux/man/1-sh/">sh</a>(1)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
