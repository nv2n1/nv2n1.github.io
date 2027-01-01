---
title: "m17n-view(1)"
name: "m17n-view"
section: "1"
letter: "m"
url: "/docs/linux/man/1-m17n-view/"
description: "m17n-view – view file"
---

<p>m17n-view – view file</p> <h2>SYNOPSIS</h2>
<pre><code>m17n-view [ XT-OPTION ...] [ OPTION ... ] [ FILE ]</code></pre><h2>DESCRIPTION</h2>
<p>Display FILE on a window.</p>
<p>If FILE is omitted, the input is taken from standard input.</p>
<p>XT-OPTIONs are standard Xt arguments (e.g. -fn, -fg).</p>
<p>The following OPTIONs are available.</p>
<dl> 
<dt>•</dt> 
<dd>-e ENCODING</dd>
</dl>
<p>ENCODING is the encoding of FILE (defaults to UTF-8).</p>
<dl> 
<dt>•</dt> 
<dd>-s FONTSIZE</dd>
</dl>
<p>FONTSIZE is the fontsize in point. If omitted, it defaults to the size of the default font defined in X resource.</p>
<dl> 
<dt>•</dt> 
<dd>--version</dd>
</dl>
<p>Print version number.</p>
<dl> 
<dt>•</dt> 
<dd>-h, --help</dd>
</dl>
<p>Print this message.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
