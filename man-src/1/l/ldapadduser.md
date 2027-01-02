---
title: "ldapadduser(1)"
name: "ldapadduser"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapadduser/"
description: "ldapadduser – adds a POSIX user account to LDAP."
---

<p>ldapadduser – adds a POSIX user account to LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapadduser &lt;username&gt; &lt;groupname|gid&gt; [uid]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;username&gt;</b></dt> 
<dd>The name of the user to add.</dd> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>The group name or the gid of the user to add.</dd> 
<dt><b>[uid]</b></dt> 
<dd>The uid of the user to add. Automatically computed if not specified.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapaddgroup(1), ldapaddmachine(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
