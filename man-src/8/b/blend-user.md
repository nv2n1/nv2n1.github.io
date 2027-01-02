---
title: "blend-user(8)"
name: "blend-user"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blend-user/"
description: "blend-user – add/remove user to Role of a registered Debian Pure Blend"
---

<p><b>blend-user</b> - add/remove user to Role of a registered Debian Pure Blend</p>
 <h2>SYNOPSIS</h2>
<pre><code>blend-user add|del &lt; Blend &gt; &lt; user &gt; [&lt; Role &gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Add user to a <b>Role</b> of the specified <b>Blend</b></p>
<p>If <b>Role</b> is not specified, it's assumed to be named like <b>Blend</b></p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>Blend</b></dt> 
<dd>- a registered Debian Pure Blend in /etc/blends, for example one of <i>edu</i> , <i>gis</i> , <i>junior</i> , <i>med</i> or <i>science</i></dd> 
<dt><b>user</b></dt> 
<dd>- user to add <b>Role</b> - the role in the Blend that user will assume  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Tille &lt;tille@debian.org&gt; Cosimo Alfarano &lt;kalfa@debian.org&gt;</p>
