---
title: "ldapid(1)"
name: "ldapid"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapid/"
description: "ldapid – displays a user's list of IDs the way 'id' does."
---

<p>ldapid – displays a user's list of IDs the way 'id' does.</p>
<dl> 
<dt>The following is displayed : uid=uidNumber(uid) gid=gidNumber(cn) groups=gidNumber(cn)[,gidNumber(cn)...].</dt> 

</dl> <h2>SYNOPSIS</h2>
<pre><code>ldapid [-P][username|uid]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>[username | uid]</b></dt> 
<dd>Login or UID of a user to show information about. Acts on current user if not specified.</dd> 
<dt><b>[-P]</b></dt> 
<dd>Display user information as a password file entry.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapgid(1), lsldap(1), ldapfinger(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
