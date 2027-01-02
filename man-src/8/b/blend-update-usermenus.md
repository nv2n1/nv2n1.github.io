---
title: "blend-update-usermenus(8)"
name: "blend-update-usermenus"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blend-update-usermenus/"
description: "blend-update-usermenus – update user menus of all Debian Pure Blend users"
---

<p><b>blend-update-usermenus</b> - update user menus of all Debian Pure Blend users</p>
 <h2>SYNOPSIS</h2>
<pre><code>blend-update-menus &lt;Blend&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The script can only be called by root and calls <b><a href="/docs/linux/man/1-update-menus/">update-menus</a>(1)</b> for every user who is registered for the Debian Pure Blend <b>Blend</b>. If a user wants to update his own personal menu he should call <b><a href="/docs/linux/man/1-update-menus/">update-menus</a>(1)</b> directly.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>Blend</b></dt> 
<dd>- one of the installed Blends, listed in /etc/blends/, for example (if installed): <i>edu</i> , <i>gis</i> , <i>junior</i> , <i>med</i> or <i>science</i>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Tille &lt;tille@debian.org&gt;, Cosimo Alfarano &lt;kalfa@debian.org&gt;</p>
