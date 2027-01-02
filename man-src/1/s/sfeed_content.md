---
title: "sfeed_content(1)"
name: "sfeed_content"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_content/"
description: "sfeed_content – view RSS/Atom content"
---

<p><code>sfeed_content</code> – view RSS/Atom content</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_content</code></td> <td>[<var>file ...</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_content</code> formats feed data (TSV) from sfeed(1) from stdin or for each <var>file</var> to stdout as plain-text content. For HTML content it uses <a href="/docs/linux/man/1-lynx/">lynx</a>(1) to convert it to plain-text. At the end it uses the pager to view the output. The <code>sfeed_content</code> script can be used by sfeed_curses(1) to view content.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><code>PAGER</code></dt> 
<dd>The pager used to view the content. If it is not set it will use &quot;less -R&quot; by default.</dd> 
<dt><code>SFEED_HTMLCONV</code></dt> 
<dd>The program used to convert HTML content to plain-text. If it is not set it will use lynx by default.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_content</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Example:</p> <pre>curl -s 'https://codemadness.org/atom_content.xml' | sfeed | sfeed_content</pre> <p>The output format will look like this:</p> <pre>Title:     The title.
Author:    The line with the author if it is set.
Category:  The line with the categories if it is set.
Link:      The line with the link if it is set.
Enclosure: The line with the enclosure if it is set.

The content converted to plain-text.

&lt;form feed character&gt; if there are multiple items.</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-awk/">awk</a>(1), <a href="/docs/linux/man/1-less/">less</a>(1), <a href="/docs/linux/man/1-lynx/">lynx</a>(1), sfeed_curses(1)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
