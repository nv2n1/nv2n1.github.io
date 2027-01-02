---
title: "x2goversion(8)"
name: "x2goversion"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2goversion/"
description: "x2goversion – Retrieve Code Versions of X2Go Server Components"
---

<p>x2goversion – Retrieve Code Versions of X2Go Server Components</p> <h2>SYNOPSIS</h2>
<pre><code>x2goversion [&lt;x2go-component&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>x2goversion</b> allows one to retrieve code versions of X2Go server components.</p>
<p>If the <b>[&lt;x2go-component&gt;]</b> parameter is omitted then a list of all available X2Go server component names and versions is listed.</p>
<p>If an X2Go component is specified with the <b>[&lt;x2go-component&gt;]</b> parameter, then only the component's version is printed to stdout.</p>
<p>The <b>x2goversion</b> tool can be used by X2Go client implementations to query server-side versions of X2Go components.</p> <h2>RETURN VALUES</h2>
<p><b>x2goversion</b> reports X2Go component version information to stdout.</p>
<p>As exitcode <b>x2goversion</b> always returns 0.</p> <h2>FILES</h2>
<p>/usr/share/x2go/versions/VERSION.*</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
