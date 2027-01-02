---
title: "dbusxx-xml2cpp(1)"
name: "dbusxx-xml2cpp"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dbusxx-xml2cpp/"
description: "dbusxx-xml2cpp – generate proxy and adapter interfaces."
---

<p>dbusxx-xml2cpp – generate proxy and adapter interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>dbusxx-xml2cpp [xmlfile] [--proxy=outfile.h] [--adaptor=outfile.h]</code></pre><h2>DESCRIPTION</h2>
<p><b>dbusxx-xml2cpp</b> generates proxy and adapter interfaces from modified D-Bus XML introspection documents.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--proxy=</b><i>outfile.h</i></dt> 
<dd>Generate a proxy interface to <i>outfile.h</i>.</dd> 
<dt><b>--adapter=</b><i>outfile.h</i></dt> 
<dd>Generate an adapter interface to <i>outfile.h</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dbusxx-introspection</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Vincent Cheng &lt;vcheng@debian.org&gt;, for the Debian project (and may be used by others).</p>
