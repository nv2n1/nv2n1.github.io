---
title: "dh_installsysusers(1)"
name: "dh_installsysusers"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installsysusers/"
description: "dh_installsysusers – install and integrates systemd sysusers files"
---

<p>dh_installsysusers – install and integrates systemd sysusers files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installsysusers [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installsysusers</b> is a debhelper program that is responsible for installing package maintainer supplied systemd sysusers files.</p>
<p>It also finds the systemd sysusers files installed in a package and generates relevant integration snippets for enabling the users on installation. These snippets are added to the package by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.sysusers</dt> 
<dd>If the file exist, it will be installed as <i>/usr/lib/sysusers.d/package.conf</i>.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>When this parameter is used, <b>dh_installsysusers</b> looks for and installs files named debian/<i>package</i>.<i>name</i>.sysusers instead of the usual debian/<i>package</i>.sysusers. <p>Furthermore, the file is installed as <i>/usr/lib/sysusers.d/name.conf</i> rather than <i>/usr/lib/sysusers.d/package.conf</i>.</p> </dd>
</dl> <h2>NOTES</h2>
<p>This command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command (with the same arguments). Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
