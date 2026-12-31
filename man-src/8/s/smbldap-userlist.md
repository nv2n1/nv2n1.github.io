---
title: "smbldap-userlist(8)"
name: "smbldap-userlist"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smbldap-userlist/"
description: "smbldap-userlist – list users or machines with some info"
---

<p>smbldap-userlist – list users or machines with some info</p> <h2>SYNOPSIS</h2>
<pre><code>smbldap-userlist [-a] [-g] [-d] [-e] [-l] [-m] [user template]</code></pre><h2>DESCRIPTION</h2>
<p>-a Show gecos, password last change, expiration date and account status</p>
<p>-g Show gecos entry</p>
<p>-d Show last modification password date</p>
<p>-e Show the expiration date</p>
<p>-l Show account status (locl/unlock)</p>
<p>-m Only list machines</p>
<p>-u Only list users</p>
<p>-? show the help message</p> <h2>EXAMPLE</h2>
<p>smbldap-userlist -a</p>
<p>smbldap-userlist -a jtournier</p>
<p>smbldap-userlist -a &quot;*ourn*&quot;</p>
