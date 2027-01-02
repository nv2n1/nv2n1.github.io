---
title: "ldaprenamemachine(1)"
name: "ldaprenamemachine"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldaprenamemachine/"
description: "ldaprenamemachine – renames a POSIX machine account in LDAP."
---

<p>ldaprenamemachine – renames a POSIX machine account in LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldaprenamemachine &lt;old machinename with ending $|uid&gt; &lt;new machinename with ending $&gt;</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;old machinename with ending $ | uid&gt;</b></dt> 
<dd>The old name or uid of the machine to rename.</dd> 
<dt><b>&lt;new machinename with ending $&gt;</b></dt> 
<dd>The new name of the machine.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldaprenameuser(1), ldaprenamegroup(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>LIMITATIONS</h2>
<p>Group entries will NOT be updated. This means several groups may contain machines that NO LONGER exist after having renamed a machine.</p>
 <h2>BUGS</h2>
<p>No bug known.</p>
