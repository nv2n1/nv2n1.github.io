---
title: "sfeed_html(1)"
name: "sfeed_html"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_html/"
description: "sfeed_html – format feed data to HTML"
---

<p><code>sfeed_html</code> – format feed data to HTML</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_html</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_html</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout in HTML. If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. If no <var>file</var> arguments are specified and so the data is read from stdin then the feed name is empty.</p>
<p>Items with a timestamp from the last day compared to the system time at the time of formatting are counted and marked as new. This value might be overridden through environment variables. Items are marked as new using a bold markup.</p>
<p>There is an example style.css stylesheet file included in the distribution.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>SFEED_NEW_AGE</code></dt> 
<dd>Overwrite the maximum age in seconds to mark feeds as new. By default this is 86400, which equals one day.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_html</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>sfeed_html ~/.sfeed/feeds/*</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_frames(1), sfeed_plain(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
