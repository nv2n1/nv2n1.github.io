---
title: "ldapsetprimarygroup(1)"
name: "ldapsetprimarygroup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapsetprimarygroup/"
description: "ldapsetprimarygroup – modifies the gidNumber of a POSIX user or machine account in LDAP (sets a user's primary group in LDAP)."
---

<p>ldapsetprimarygroup – modifies the gidNumber of a POSIX user or machine account in LDAP (sets a user's primary group in LDAP).</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapsetprimarygroup &lt;username|uid&gt; &lt;groupname|gid&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;username | uid&gt;</b></dt> 
<dd>The name or uid of the user to modify.</dd> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>The new primary group name or gid of the specified user.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapaddusertogroup(1), ldapdeleteuserfromgroup(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
