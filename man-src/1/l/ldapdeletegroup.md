---
title: "ldapdeletegroup(1)"
name: "ldapdeletegroup"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapdeletegroup/"
description: "ldapdeletegroup – deletes a POSIX group account from LDAP."
---

<p>ldapdeletegroup – deletes a POSIX group account from LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapdeletegroup &lt;groupname|gid&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;groupname | gid&gt;</b></dt> 
<dd>The name or gid of the group to delete.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapdeleteuser(1), ldapdeletemachine(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>LIMITATIONS</h2>
<p>A user's primary group can be deleted ; the user entry will NOT be updated. This means the user will belong to a group that not longer exists.</p>
 <h2>BUGS</h2>
<p>No bug known.</p>
