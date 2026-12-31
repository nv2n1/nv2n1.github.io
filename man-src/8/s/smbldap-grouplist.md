---
title: "smbldap-grouplist(8)"
name: "smbldap-grouplist"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-grouplist/"
description: "smbldap-grouplist – list groups"
---

<p>smbldap-grouplist – list groups</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-grouplist [-S] [group template]</code></pre><h2>DESCRIPTION</h2>
<p>-d Show displayName</p>
<p>-S Show samba SID entry</p>
<p>-? show the help message</p> <h2>EXAMPLE</h2>
<p>smbldap-grouplist -dS</p>
<p>smbldap-grouplist &quot;*ourn*&quot;</p>
