---
title: "ldapdeletemachine(1)"
name: "ldapdeletemachine"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapdeletemachine/"
description: "ldapdeletemachine – deletes a POSIX machine (user$) account from LDAP."
---

<p>ldapdeletemachine – deletes a POSIX machine (user$) account from LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapdeletemachine &lt;machinename with ending $|uid&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;machinename with ending $ | uid&gt;</b></dt> 
<dd>The name of the machine account (including the ending $) to delete.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapdeleteuser(1), ldepdeletegroup(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
