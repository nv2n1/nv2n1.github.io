---
title: "ldapdeleteuserfromgroup(1)"
name: "ldapdeleteuserfromgroup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapdeleteuserfromgroup/"
description: "ldapdeleteuserfromgroup – deletes a member from a group in LDAP."
---

<p>ldapdeleteuserfromgroup – deletes a member from a group in LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapdeleteuserfromgroup &lt;username|dn&gt; &lt;groupname|gid&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;username | dn&gt;</b></dt> 
<dd>The name of the user to delete. It can be a machine name (with an ending $) or a user name. When working with groupOfNames or groupOfUniqueNames group entries, a full DN can also be provided to permit deletion of an entry that does not exist anymore in the directory.</dd> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>The name or the gid of the group that should say goodbye to the user.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapaddusertogroup(1), ldapsetprimarygroup(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
