---
title: "libwget-ip(3)"
name: "libwget-ip"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-ip/"
description: "libwget-ip – IP address functions"
---

<p>libwget-ip – IP address functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>bool wget_ip_is_family (const char *host, int family)</code></pre><h2>Detailed Description</h2>
<p>Routines to check IP address formats.</p> <h2>Function Documentation</h2> <h3>bool wget_ip_is_family (const char * host, int family)</h3>
<p><b>Parameters</b></p>
<p><i>host</i> Host/IP string
<br/>
<i>family</i> IP address family</p>
<p><b>Returns</b></p>
<p>1 if host matches is of family
<br/> 0 if host does not match family
</p>
<p>This functions checks if host matches the given family or not.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
