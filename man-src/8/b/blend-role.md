---
title: "blend-role(8)"
name: "blend-role"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blend-role/"
description: "blend-role – add/remove roles in registered Debian Pure Blend"
---

<p><b>blend-role</b> - add/remove roles in registered Debian Pure Blend</p>
 <h2>SYNOPSIS</h2>
<pre><code>blend-role add|del &lt; Blend &gt; [&lt; Role &gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Add/remove (register/unregister) <b>Role</b> for the specified <b>Blend</b></p>
<p>If <b>Role</b> is not specified, it's assumed to be named like <b>Blend</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>Blend</b></dt> 
<dd>- a registered Debian Pure Blend in /etc/blends, of example one of <i>edu</i> , <i>gis</i> , <i>junior</i> , <i>med</i> or <i>science</i>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Tille &lt;tille@debian.org&gt; Cosimo Alfarano &lt;kalfa@debian.org&gt;</p>
