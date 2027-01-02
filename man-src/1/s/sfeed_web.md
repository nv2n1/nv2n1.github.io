---
title: "sfeed_web(1)"
name: "sfeed_web"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sfeed_web/"
description: "sfeed_web – finds URLs to feeds from a HTML webpage"
---

<p><code>sfeed_web</code> – finds URLs to feeds from a HTML webpage</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sfeed_web</code></td> <td>[<var>baseurl</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>sfeed_web</code> reads the HTML data of the webpage from stdin and writes the found URLs to stdout.</p>
<p>Such a link reference in HTML code looks like:</p> <pre>&lt;link rel=&quot;alternate&quot; href=&quot;atom.xml&quot; type=&quot;application/atom+xml&quot; /&gt;</pre> <h2>OPTIONS</h2>
<dl> 
<dt><var>baseurl</var></dt> 
<dd>Optional base URL to use for found feed URLs that are relative.</dd>
</dl> <h2>OUTPUT FORMAT</h2>
<p>url&lt;TAB&gt;content-type&lt;newline&gt;</p>
<dl> 
<dt>URL</dt> 
<dd>Found relative or absolute URL. <p>For relative URLs if a &lt;base href=&quot;...&quot; /&gt; tag is found it will be used, otherwise if the <var>baseurl</var> option is specified then that is used, if neither are set then the relative URL is printed.</p> </dd> 
<dt>content-type</dt> 
<dd>Usually application/atom+xml or application/rss+xml.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>sfeed_web</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Get URLs from a website:</p> <pre>curl -s -L 'https://codemadness.org/' | sfeed_web 'https://codemadness.org/'</pre> <h2>SEE ALSO</h2>
<p>sfeed_update(1), <a href="/docs/linux/man/1-sh/">sh</a>(1)</p> <h2>AUTHORS</h2>
<p>Hiltjo Posthuma &lt;<a href="mailto:hiltjo@codemadness.org">hiltjo@codemadness.org</a>&gt;</p>
