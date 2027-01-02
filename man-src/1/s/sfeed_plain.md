---
title: "sfeed_plain(1)"
name: "sfeed_plain"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_plain/"
description: "sfeed_plain – format feed data to a plain-text list"
---

<p><code>sfeed_plain</code> – format feed data to a plain-text list</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_plain</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_plain</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout as a plain-text list. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. If no <var>file</var> arguments are specified and so the data is read from stdin then the feed name is empty.</p>
<p>Items with a timestamp from the last day compared to the system time at the time of formatting are marked as new. This value might be overridden through environment variables. Items are marked as new with the prefix &quot;N&quot; at the start of the line.</p>
<p><code>sfeed_plain</code> aligns the output. It shows a maximum of 70 column-wide characters for the title and outputs an ellipsis symbol if the title is longer and truncated. Make sure the environment variable <code>LC_CTYPE</code> is set to a UTF-8 locale, so it can determine the proper column-width per rune, using <a href="/docs/linux/man/3-mbtowc/">mbtowc</a>(3) and <a href="/docs/linux/man/3-wcwidth/">wcwidth</a>(3).</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>SFEED_NEW_AGE</code></dt> 
<dd>Overwrite the maximum age in seconds to mark feeds as new. By default this is 86400, which equals one day.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_plain</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>curl -s 'https://codemadness.org/atom.xml' | sfeed | sfeed_plain</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_html(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
