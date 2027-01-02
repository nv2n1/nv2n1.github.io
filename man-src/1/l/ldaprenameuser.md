---
title: "ldaprenameuser(1)"
name: "ldaprenameuser"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldaprenameuser/"
description: "_ldaprenameuser – renames a POSIX user account in LDAP."
---

<p>_ldaprenameuser – renames a POSIX user account in LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>_ldaprenameuser &lt;old username|uid&gt; &lt;new username&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;old username | uid&gt;</b></dt> 
<dd>The old name or uid of the user to rename.</dd> 
<dt><b>&lt;new username&gt;</b></dt> 
<dd>The new name of the user.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldaprenamegroup(1), ldaprenamemachine(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>LIMITATIONS</h2>
<p>Group entries will NOT be updated. This means several groups may contain users that NO LONGER exist after having renamed a user. Home directories are NOT renamed (neither in he LDAP directory, nor on the filesystem).</p>
 <h2>BUGS</h2>
<p>No bug known.</p>
