---
title: "ldapaddusertogroup(1)"
name: "ldapaddusertogroup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapaddusertogroup/"
description: "ldapaddusertogroup – adds a member to a group in LDAP."
---

<p>ldapaddusertogroup – adds a member to a group in LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapaddusertogroup &lt;username|uid|dn&gt; &lt;groupname|gid&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;username | uid | dn&gt;</b></dt> 
<dd>The name or the uid of the user to add. It can be a machine name (with an ending $) or a user name. When working with groupOfNames or groupOfUniqueNames group entries, a full DN can also be provided.</dd> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>The name or the gid of the group that should welcome the new user.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapdeleteuserfromgroup(1), ldapsetprimarygroup(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known</p>
