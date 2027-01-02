---
title: "sfeed_frames(1)"
name: "sfeed_frames"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_frames/"
description: "sfeed_frames – format feed data to HTML with frames"
---

<p><code>sfeed_frames</code> – format feed data to HTML with frames</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_frames</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_frames</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to HTML. It writes HTML files for the frameset to the current directory. If no <var>file</var> arguments are specified and so the data is read from stdin then the menu.html file is not written.</p>
<p>Items with a timestamp from the last day compared to the system time at the time of formatting are counted and marked as new. Items are marked as new using a bold markup. This value might be overridden through environment variables.</p>
<p>There is an example style.css stylesheet file included in the distribution.</p> <h2>FILES WRITTEN</h2>
<dl> 
<dt>index.html</dt> 
<dd>The main HTML file referencing the files for the frames: items.html and menu.html.</dd> 
<dt>items.html</dt> 
<dd>The HTML file of the items frame which contains all the item links to the feeds.</dd> 
<dt>menu.html</dt> 
<dd>The HTML file of the menu frame which contains navigation &quot;anchor&quot; links (like &quot;#feedname&quot;) to the feed names in items.html.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>SFEED_NEW_AGE</code></dt> 
<dd>Overwrite the maximum age in seconds to mark feeds as new. By default this is 86400, which equals one day.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_frames</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>sfeed_frames ~/.sfeed/feeds/*</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_html(1), sfeed_plain(1), sfeed(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
