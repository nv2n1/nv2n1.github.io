---
title: "sfeed_atom(1)"
name: "sfeed_atom"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_atom/"
description: "sfeed_atom – format feed data to an Atom feed"
---

<p><code>sfeed_atom</code> – format feed data to an Atom feed</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_atom</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_atom</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout as an Atom (XML) feed. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. If no <var>file</var> arguments are specified and so the data is read from stdin then the feed name is empty.</p>
<p>If <code>sfeed_atom</code> is reading from one or more <var>file</var> arguments it will prefix the entry title with &quot;[feed name] &quot;.</p> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_atom</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>sfeed_atom ~/.sfeed/feeds/*</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_plain(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
