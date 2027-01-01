---
title: "makepage(1)"
name: "makepage"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makepage/"
description: "makepage – convert markdown input to a fully-formed xhtml page"
---

<p><code>makepage</code> – convert markdown input to a fully-formed xhtml page</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>makepage</code></td> <td>[<code>-V</code>] [<code>-F</code> bitmap] [<code>-f</code> <var>flags</var>] [file]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>makepage</code> utility parses a <a href="/docs/linux/man/7-markdown/">markdown</a>(7)-formatted textfile (or stdin if not specified,) compiles it, then prints a fully-formed xhtml page to stdout.</p>
<p>The <code>-F</code>, <code>-f</code>, and <code>-V</code> flags are identical to the same options in <a href="/docs/linux/man/1-markdown/">markdown</a>(1).</p>
<p><code>makepage</code> is part of discount.</p> <h2>RETURN VALUES</h2>
<p>The <code>makepage</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-markdown/">markdown</a>(1), markdown(3), <a href="/docs/linux/man/7-markdown/">markdown</a>(7), <a href="/docs/linux/man/7-mkd-extensions/">mkd-extensions</a>(7).</p> <h2>AUTHOR</h2>
<p>David Parsons (<code>orc@pell.portland.or.us</code>)</p>
