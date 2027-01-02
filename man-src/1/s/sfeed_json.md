---
title: "sfeed_json(1)"
name: "sfeed_json"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_json/"
description: "sfeed_json – format feed data to JSON Feed"
---

<p><code>sfeed_json</code> – format feed data to JSON Feed</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_json</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_json</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout as JSON Feed data. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. If no <var>file</var> arguments are specified and so the data is read from stdin then the feed name is empty.</p>
<p>If <code>sfeed_json</code> is reading from one or more <var>file</var> arguments it will prefix the entry title with &quot;[feed name] &quot;.</p> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_json</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>curl -s 'https://codemadness.org/atom.xml' | sfeed | sfeed_json</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_atom(1), sfeed(5)</p> <h2>STANDARDS</h2>
<p><cite>JSON Feed Version 1.1, <a href="https://www.jsonfeed.org/version/1.1/">https://www.jsonfeed.org/version/1.1/</a>, Nov, 2022.</cite></p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
