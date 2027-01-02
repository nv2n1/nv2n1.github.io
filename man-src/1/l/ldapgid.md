---
title: "ldapgid(1)"
name: "ldapgid"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapgid/"
description: "ldapgid – displays a group's list of IDs the way ldapid(1) does."
---

<p>ldapgid – displays a group's list of IDs the way ldapid(1) does.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapgid [-P]&lt;groupname|gid&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt>The following is displayed : gid=gidNumber(cn) users(primary)=uidNumber(uid)[,uidNumber(uid)...] users(secondary)=uidNumber(uid)[,uidNumber(uid)...].</dt> 
 
<dt>users(primary) lists users having the group declared as their primary group. users(secondary) lists users using the group as a secondary one.</dt> 

</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>Group name or GID of a group to show information about.</dd> 
<dt><b>[-P]</b></dt> 
<dd>Display group information as a /etc/group file entry.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapid(1), lsldap(1), ldapfinger(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
