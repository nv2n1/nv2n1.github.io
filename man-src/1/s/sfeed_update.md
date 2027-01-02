---
title: "sfeed_update(1)"
name: "sfeed_update"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_update/"
description: "sfeed_update – update feeds and merge with old feeds"
---

<p><code>sfeed_update</code> – update feeds and merge with old feeds</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_update</code></td> <td>[<var>sfeedrc</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_update</code> writes TAB-separated feed files and merges new items with the items in any existing files. The items are stored as one file per feed in the directory $HOME/.sfeed/feeds by default. The directory can be changed in the sfeedrc(5) file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><var>sfeedrc</var></dt> 
<dd>Config file. The default is $HOME/.sfeed/sfeedrc.</dd>
</dl> <h2>FILES READ</h2>
<dl> 
<dt><var>sfeedrc</var></dt> 
<dd>This file is evaluated as a shellscript in <code>sfeed_update</code>. See also the sfeedrc(5) man page for a detailed description of the format and an example file.</dd>
</dl> <h2>FILES WRITTEN</h2>
<dl> 
<dt>feedname</dt> 
<dd>TAB-separated sfeed(5) format containing all items per feed. The <code>sfeed_update</code> script merges new items with this file.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>SFEED_UPDATE_INCLUDE</dt> 
<dd>When set to &quot;1&quot; <code>sfeed_update</code> can be sourced as a script, but it won't run the <code>main</code>() entry-point.</dd>
</dl> <h2>LOGGING</h2>
<p>When processing a feed it will log failures to stderr and non-failures to stdout in the format:</p> <pre>[HH:MM:SS] feedname message</pre> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_update</code> utility exits 0 on success, and &gt;0 if an error occurs. If any of the feeds failed to update then the exit status is non-zero.</p> <h2>EXAMPLES</h2>
<p>To update your feeds and format them in various formats:</p> <pre># Update feeds
sfeed_update &quot;configfile&quot;
# Format to a plain-text list
sfeed_plain ~/.sfeed/feeds/* &gt; ~/.sfeed/feeds.txt
# Format to HTML
sfeed_html ~/.sfeed/feeds/* &gt; ~/.sfeed/feeds.html
# Format to HTML with frames
mkdir -p somedir &amp;&amp; cd somedir &amp;&amp; sfeed_frames ~/.sfeed/feeds/*</pre> <h2>SEE ALSO</h2>
<p>sfeed(1), sfeed_frames(1), sfeed_html(1), sfeed_plain(1), <a href="/docs/linux/man/1-sh/">sh</a>(1), sfeed(5), sfeedrc(5)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
