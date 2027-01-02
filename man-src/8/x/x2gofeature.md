---
title: "x2gofeature(8)"
name: "x2gofeature"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x2gofeature/"
description: "x2gofeature – Query X2Go Feature Availability on X2Go Server"
---

<p>x2gofeature – Query X2Go Feature Availability on X2Go Server</p> <h2>SYNOPSIS</h2>
<pre><code>x2gofeature &lt;feature_name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>x2gofeature</b> allows client applications to query the server for certain features before trying to use them.</p>
<p><b>x2gofeature</b> can be run with user privileges.</p> <h2>RETURN VALUES</h2>
<p>If feature <i>&lt;feature_name&gt;</i> is available on the X2Go server, then ,,ok'' is written to stdout. Otherwise the expression ,,not available'' is written to stdout.</p> <h2>SEE ALSO</h2>
<p>/usr/share/x2go/x2gofeature.d/*.features x2gofeaturelist(8)</p> <h2>AUTHOR</h2>
<p>This manual has been written by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; for the X2Go project (https://www.x2go.org).</p>
