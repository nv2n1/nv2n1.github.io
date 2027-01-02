---
title: "ldapsetpasswd(1)"
name: "ldapsetpasswd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldapsetpasswd/"
description: "ldapsetpasswd – modifies a POSIX user account's password in LDAP."
---

<p>ldapsetpasswd – modifies a POSIX user account's password in LDAP.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ldapsetpasswd &lt;username|uid&gt; [encodedpassword]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>&lt;username | uid&gt;</b></dt> 
<dd>The name or uid of the user whose password has to be modified.</dd> 
<dt><b>[encoded password]</b></dt> 
<dd>If specified this way, the password will be copied verbatim into the LDAP directory. If not specified, you will be prompted for a password that will be changed using the <a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a>(1) command.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ldapfinger(1), ldapid(1), ldapgid(1), ldapscripts(5).</p>
 <h2>AVAILABILITY</h2>
<p>The ldapscripts are provided under the GNU General Public License v2 (see COPYING for more details). The latest version of the ldapscripts is available on : <b>http://contribs.martymac.org</b></p>
 <h2>LIMITATIONS</h2>
<p>When used interactively, passwords generated with this command are propagated with the <a href="/docs/linux/man/1-ldappasswd/">ldappasswd</a>(1) command. Thus, the resulting format depends on the 'password-hash' option of your server's <a href="/docs/linux/man/5-slapd-conf/">slapd.conf</a>(5) file.</p>
<p>You can always force an encoded password (using the hash format of your choice) by specifying it on the command line.</p>
 <h2>BUGS</h2>
<p>No bug known.</p>
