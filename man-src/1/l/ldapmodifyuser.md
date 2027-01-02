---
title: "ldapmodifyuser(1)"
name: "ldapmodifyuser"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapmodifyuser/"
description: "ldapmodifyuser – modifies a POSIX user account in LDAP interactively"
---

<p>ldapmodifyuser – modifies a POSIX user account in LDAP interactively</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapmodifyuser &lt;username|uid&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ldapmodifyuser first looks for the right entry to modify. Once found, the entry is presented and you are prompted to enter LDIF data to modify it as you would do using a standard LDIF file and <a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a>(1). The DN of the entry being modified is already specified : just begin with a changeType attribute or any other one(s) of your choice (in this case, the defaut changeType is 'modify').</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;username | uid&gt;</b></dt> 
<dd>The name or uid of the user to modify.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapmodifygroup(1), ldapmodifymachine(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
