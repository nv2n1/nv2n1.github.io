---
title: "blend-update-menus(8)"
name: "blend-update-menus"
section: "8"
letter: "b"
url: "/docs/linux/man/8-blend-update-menus/"
description: "blend-update-menus – add menu of meta package to all Debian Pure Blend users"
---

<p><b>blend-update-menus</b> - add menu of meta package to all Debian Pure Blend users</p>
 <h2>SYNOPSIS</h2>
<pre><code>blend-update-menus [ --blend|-b &lt; Blend &gt; | --user|-u &lt; user &gt; ]</code></pre><h2>DESCRIPTION</h2>
<p>blend-update-menus behaves differently depending on who run the command:</p>
<p>If it's called by a user, it adds and keeps updated menu entries for the user who runs it.</p>
<p>If it's called by root, it adds and keeps updated user's menu entries (see menu package for users' menus) for all users who belong to the group of the specified Debian Pure Blend, or only for a specified user, depending on which parameter is passed to the script.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>Blend</b></dt> 
<dd>one of the installed Blends, listed in /etc/blends/, for example (if installed): <i>edu</i> , <i>gis</i> , <i>junior</i> , <i>med</i> or <i>science</i>  </dd> 
<dt><b>user</b></dt> 
<dd>a user present on the system and belonging to a Blend  </dd>
</dl> <h2>AUTHOR</h2>
<p>Andreas Tille &lt;tille@debian.org&gt;, Cosimo Alfarano &lt;kalfa@debian.org&gt;</p>
