---
title: "dwww-txt2html(8)"
name: "dwww-txt2html"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dwww-txt2html/"
description: "dwww-txt2html – simple txt to HTML converter for dwww"
---

<p>dwww-txt2html – simple txt to HTML converter for dwww</p> <h2>SYNOPSIS</h2>
<pre><code>dwww-txt2html [--man] [--utf8] [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>dwww-txt2html</b> is part of the dwww package, which provides access to on-line documentation on a Debian system via WWW.</p>
<p><b>dwww-txt2html</b> is a very simple text to HTML filter, which reads text to convert from a <i>file</i> argument if was given or <i>stdin</i> otherwise. Converts `&lt;', `&gt;', and `&amp;' properly. Adds &lt;pre&gt; and &lt;/pre&gt; tags, but it does not add &lt;html&gt; or &lt;body&gt; tags. Handles backspace characters. <br/> Converts local man pages and documentation files references to anchors and adds links for both http and ftp sites, mail addresses or Debian `closes: #bug_no' statements (e.g. closes: #100000).</p>
<p><b>dwww-txt2html</b> is usually run by the <b>dwww-convert</b>(8) command.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--man</b></dt> 
<dd>Input is an uncompressed manual page.</dd> 
<dt><b>--utf8</b></dt> 
<dd>Input is encoded in UTF-8.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dwww</b>(7), <b>dwww-convert</b>(8), <b>dwww-cache</b>(8).</p> <h2>AUTHOR</h2>
<p>Lars Wirzenius. Modified and improved by Robert Luberda. <br/> See <b>dwww</b>(7) for copyrights and stuff.</p>
