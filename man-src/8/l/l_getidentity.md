---
title: "l_getidentity(8)"
name: "l_getidentity"
section: "8"
letter: "l"
url: "/docs/linux/man/8-l_getidentity/"
description: "l_getidentity – Handle Lustre user/group cache upcall"
---

<p>l_getidentity – Handle Lustre user/group cache upcall</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>l_getidentity</code></td> <td>{<b>-d</b>|<b>mdtname</b>} <i>UID</i></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The identity upcall command specifies the path to an executable that, when properly installed, is invoked to resolve the numeric <i>UID</i> to a group membership list.</p>
<p><b>l_getidentity</b> is the reference implementation of the user/group cache upcall. This command is normally run directly by the Lustre MDS service and specifies the <b>mdtname</b> argument for the MDT that should be updated.</p> <h3>The permissions file</h3>
<p><b>/etc/lustre/perm.conf</b> supports a flat file database of permissions in the format:</p>
<pre><i>UID</i><b>&lt;space&gt;</b><i>NID</i><b>&lt;space&gt;</b><i>PERM1</i><b>,</b><i>PERM2</i><b>,...,</b><i>PERMN</i>
</pre>
<p>where <i>PERM</i> is one of: <b>[no]setuid</b> <b>[no]setgid</b> <b>[no]setgrp</b> <b>[no]rmtacl</b> <b>[no]rmtown</b></p>
<p><b><a href="/docs/linux/man/5-nss/">nss</a></b>(5) modules can be enabled for auth handling by adding a <b>lookup</b> command with a list of nss modules to the first line of <b>perm.conf</b></p>
<p>At the time of writing, known <b><a href="/docs/linux/man/5-nss/">nss</a></b>(5) modules include: <b>lustre</b>, <b>nss_files</b>, <b>ldap</b>, <b>nis</b>, <b>sss</b>, and<b>systemd</b> additional modules may be documented in <b><a href="/docs/linux/man/5-nsswitch-conf/">nsswitch.conf</a></b>(5) or installed separately.</p>
<p><b><a href="/docs/linux/man/5-nss/">nss</a></b>(5) modules are searched in order. Once an entry is found in the module no further modules are searched.</p>
<p>A special <b>lustre</b> module is used to enable lustre specific password and group auth by way of <b>/etc/lustre/passwd</b> and <b>/etc/lustre/group</b></p>
<p>For historical reasons <b>nss_files</b> was needed to use the <b><a href="/docs/linux/man/5-nss/">nss</a></b>(5) <b>files</b> module. This alias is now deprecated and will be removed in a future release.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Run in debug mode and print supplementary groups information for <i>UID</i> to <b>stdout</b> instead of updating Lustre.</dd>
</dl> <h2>FILES</h2>
<pre>/{proc,sys}/fs/lustre/mdt/<i>mdt-service</i>/identity_upcall
/etc/lustre/perm.conf
/etc/lustre/passwd
/etc/lustre/group
</pre> <h2>LIMITS</h2>
<p>A maximum of 8 nss modules can be enabled.</p> <h2>EXAMPLES</h2>
<p>The identity upcall command can be specified via:</p> <pre><b>lctl set_param mdt.</b><i>MDTNAME</i><b>.identity_upcall=</b><i>PATH_TO_UPCALL</i>
</pre> <p>Enable lustre auth and ldap:</p> <pre>[/etc/lustre/perm.conf]
<b># lookup lustre ldap</b>
[/etc/lustre/passwd]
root:x:0:0:root:/root:/bin/bash
...
[/etc/lustre/group]
root:x:0:root
...
</pre><p>Lustre passwd and group files use the same format as the system <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) and <b><a href="/docs/linux/man/5-group/">group</a></b>(5) files.</p><p>In this configuration root is local to the cluster and all other perms are delegated to ldap.</p> <h2>AVAILABILITY</h2>
<p><b>l_getidentity</b> is part of the <b>lustre</b>(7) filesystem package since release 1.7.0</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-nss/">nss</a></b>(5), <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)</p>
<p>Lustre Programming Interfaces section of Lustre Operations Manual.</p>
