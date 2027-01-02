---
title: "sfeed_markread(1)"
name: "sfeed_markread"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_markread/"
description: "sfeed_markread – mark items as read/unread"
---

<p><code>sfeed_markread</code> – mark items as read/unread</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_markread</code></td> <td><var>read</var> | <var>unread</var> [<var>urlfile</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_markread</code> reads a plain-text list of URLs from stdin. The file format for the list of URLs is one URL per line. <code>sfeed_markread</code> will write to the file specified as <var>urlfile</var> or with the environment variable <code>SFEED_URL_FILE</code>. The <code>sfeed_markread</code> script can be used by sfeed_curses(1) to mark items as read and unread.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>SFEED_URL_FILE</code></dt> 
<dd>This variable can be set to use as the path to the file containing a plain-text list of read URLs.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_markread</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Example:</p> <pre>export SFEED_URL_FILE=&quot;$HOME/.sfeed/urls&quot;
echo 'https://codemadness.org/sfeed.html' | sfeed_markread read</pre> <p>or pass the <var>urlfile</var> as a parameter:</p> <pre>echo 'https://codemadness.org/sfeed.html' | sfeed_markread read ~/.sfeed/urls</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-awk/">awk</a>(1), sfeed_curses(1)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
