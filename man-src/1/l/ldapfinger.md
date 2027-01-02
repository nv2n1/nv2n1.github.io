---
title: "ldapfinger(1)"
name: "ldapfinger"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapfinger/"
description: "ldapfinger – displays a user/machine/group POSIX account's details."
---

<p>ldapfinger – displays a user/machine/group POSIX account's details.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapfinger [-u|-g|-m][username|machinename|groupname|uid|gid]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>[username | machinename | groupname | uid | gid]</b></dt> 
<dd>The name or id of the user, machine (with an ending $) or group you want to display. You may use a wildcard here to look for substrings. e.g. 'marty*' or '*mart*'. Acts on current user if nothing is specified.</dd> 
<dt><b>[-u]</b></dt> 
<dd>Look for users only (by default, search the whole directory).</dd> 
<dt><b>[-g]</b></dt> 
<dd>Look for groups only (by default, search the whole directory).</dd> 
<dt><b>[-m]</b></dt> 
<dd>Look for machines only (by default, search the whole directory).  </dd>
</dl> <h2>SEE ALSO</h2>
<p>lsldap(1), ldapid(1), ldapgid(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>BUGS</h2>
<p>No bug known.</p>
