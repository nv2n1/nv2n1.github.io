---
title: "ldap2tinydns-conf(1)"
name: "ldap2tinydns-conf"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldap2tinydns-conf/"
description: "ldap2tinydns-conf – part of the ldap2dns DNS management system"
---

<p>ldap2tinydns-conf – part of the ldap2dns DNS management system</p> <h2>SYNOPSIS</h2>
<pre><code>ldap2tinydns-conf</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ldap2tinydns-conf</b> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page yet.</p>
<p><b>ldap2tinydns-conf</b> is a shell script to help configure ldap2dns for use with tinydns. This script wil add the directory structure and files required to run ldap2dns under daemontools.</p>
<p>Run this script within your tinydns directory. <br/> For example: <b>root@host[/var/tinydns]# ldap2tinydns-conf</b></p>
<p>This creates the ldap2tinydns directory under your tinydns directory and adds the default configuration under ldap2tinydns/env.</p>
 <h2>OPTIONS</h2>
<p>This shell script does not take any commanline options.</p>
 <h2>SEE ALSO</h2>
<p>tinydns, ldap2dns(1).</p>
<p>Please visit the project homepage for more detail: [<i>http://ldap2dns.tiscover.com/</i>]</p> <h2>AUTHOR</h2>
<p>This manual page was written by Johann Botha &lt;joe@blio.net&gt;, for the Debian GNU/Linux system and is distributed under the GPL version 2 or later.</p>
<p>Jacob Rief &lt;jacob.rief@tiscover.com&gt; is the original author of this program..</p>
