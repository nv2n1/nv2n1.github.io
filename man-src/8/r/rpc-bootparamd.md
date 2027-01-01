---
title: "rpc.bootparamd(8)"
name: "rpc-bootparamd"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpc-bootparamd/"
description: "bootparamd – boot parameter server"
---

<p><code>bootparamd</code> – boot parameter server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>rpc.bootparamd</code></td> <td>[<code>-d</code>] [<code>-s</code>] [<code>-r</code> <var>router</var>] [<code>-f</code> <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>bootparamd</code> is a server process that provides information to diskless clients necessary for booting. It consults the /etc/bootparams file to find the information it needs.</p>
<p>This version will allow the use of aliases on the hostname in the /etc/bootparams file. The returned hostname to the whoami request done by the booting client will be the name that appears in /etc/bootparams and not the canonical name. In this way you can keep the answer short enough so that machines that cannot handle long hostnames won't fail during boot.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-d</code></dt> 
<dd>Display debugging information.</dd> 
<dt><code>-s</code></dt> 
<dd>Log the debugging information to syslog.</dd> 
<dt><code>-r</code> <var>router</var></dt> 
<dd>The default router (a machine or an IP-address). This defaults to the machine running the server.</dd> 
<dt><code>-f</code> <var>file</var></dt> 
<dd>The file to use as boot parameter file instead of /etc/bootparams.</dd>
</dl> <h2>FILES</h2>
<p>/etc/bootparams</p> <h2>BUGS</h2>
<p>You may find the syslog loggings too verbose.</p> <h2>AUTHOR</h2>
<p>Written by Klas Heggemann &lt;klas@nada.kth.se&gt;</p>
