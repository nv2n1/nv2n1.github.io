---
title: "sfeed_twtxt(1)"
name: "sfeed_twtxt"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_twtxt/"
description: "sfeed_twtxt – format feed data to a twtxt feed"
---

<p><code>sfeed_twtxt</code> – format feed data to a twtxt feed</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_twtxt</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_twtxt</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout as a twtxt feed. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. If no <var>file</var> arguments are specified and so the data is read from stdin then the feed name is empty.</p>
<p>If <code>sfeed_twtxt</code> is reading from one or more <var>file</var> arguments it will prefix the entry title with &quot;[feed name] &quot;.</p> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_twtxt</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>curl -s 'https://codemadness.org/atom.xml' | sfeed | sfeed_twtxt</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_plain(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
