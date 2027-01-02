---
title: "ldapaddmachine(1)"
name: "ldapaddmachine"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapaddmachine/"
description: "ldapaddmachine – adds a POSIX machine (user$) account to LDAP."
---

<p>ldapaddmachine – adds a POSIX machine (user$) account to LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapaddmachine &lt;machinename with ending $&gt; &lt;groupname|gid&gt; [uid]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;machinename with ending $&gt;</b></dt> 
<dd>The name of the machine to add. It must include the ending dollar (the famous win32 machine name specification).</dd> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>The group name or the gid of the machine to add.</dd> 
<dt><b>[uid]</b></dt> 
<dd>The uid of the machine to add. Automatically computed if not specified.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapadduser(1), ldapaddgroup(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
