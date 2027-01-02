---
title: "sfeed_gopher(1)"
name: "sfeed_gopher"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_gopher/"
description: "sfeed_gopher – format feed data to Gopher files"
---

<p><code>sfeed_gopher</code> – format feed data to Gopher files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_gopher</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_gopher</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout in the raw Gopher output format.</p>
<p>If one or more <var>file</var> arguments are specified then the basename of the <var>file</var> is used as the feed name in the output. <code>sfeed_gopher</code> creates an index file named &quot;index&quot; and for each feed it creates a file with the same name as the basename of the feed <var>file</var>.</p>
<p>If no <var>file</var> arguments are specified and so the data is read from stdin then the data is written to stdout and no files are written.</p>
<p>Items with a timestamp from the last day compared to the system time at the time of formatting are counted and marked as new. This value might be overridden through environment variables. Items are marked as new with the prefix &quot;N&quot; at the start of the line. If an index file is used then feeds with new items are marked as new with the prefix &quot;N&quot; at the start of the line.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>SFEED_GOPHER_PATH</code></dt> 
<dd>This environment variable can be used as the prefix for each path in the index file. The default is &quot;/&quot;.</dd> 
<dt><code>SFEED_GOPHER_HOST</code></dt> 
<dd>This environment variable can be used as the Gopher Host field. The default is &quot;127.0.0.1&quot;.</dd> 
<dt><code>SFEED_GOPHER_PORT</code></dt> 
<dd>This environment variable can be used as the Gopher Port field. The default is &quot;70&quot;.</dd> 
<dt><code>SFEED_NEW_AGE</code></dt> 
<dd>Overwrite the maximum age in seconds to mark feeds as new. By default this is 86400, which equals one day.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_gopher</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2> <pre>SFEED_GOPHER_HOST=&quot;codemadness.org&quot; SFEED_GOPHER_PATH=&quot;/feeds/&quot; \
	sfeed_gopher ~/.sfeed/feeds/*</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed(5)</p> <h2>STANDARDS</h2>
<p><cite>The Internet Gopher Protocol, RFC 1436, March 1993.</cite></p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p> <h2>CAVEATS</h2>
<p>The common-used 'h' and 'i' types are used in this program. These types are an extension to Gopher.</p>
