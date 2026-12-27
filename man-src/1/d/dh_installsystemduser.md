---
title: "dh_installsystemduser(1)"
name: "dh_installsystemduser"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installsystemduser/"
description: "dh_installsystemduser – install systemd unit files"
---

<p>dh_installsystemduser – install systemd unit files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installsystemduser [debhelper options] [--no-enable] [--name=name] [unit file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installsystemduser</b> finds the systemd user instance service files installed by a package and generates <i>preinst</i>, <i>postinst</i>, and <i>prerm</i> code blocks for enabling, disabling, starting, stopping, and restarting the corresponding systemd user instance services, when the package is installed, updated, or removed. These snippets are added to the maintainer scripts by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p>
<p><b>deb-systemd-helper</b>(1) is used to enable and disable the systemd units, thus it is not necessary that the machine actually runs systemd during package installation time, enabling happens on all machines.</p>
<p><b>dh_installsystemduser</b> operates on all user instance unit files installed by a package. For only generating blocks for specific unit files, pass them as arguments. Specific unit files can be excluded from processing using the <b>-X</b> common <b>debhelper</b>(1) option.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.user.path, debian/<i>package</i>@.user.path, debian/<i>package</i>.user.service, debian/<i>package</i>@.user.service, debian/<i>package</i>.user.socket, debian/<i>package</i>@.user.socket, debian/<i>package</i>.user.target, debian/<i>package</i>@.user.target, debian/<i>package</i>.user.timer, debian/<i>package</i>@.user.timer</dt> 
<dd>If any of those files exists, they are installed into <i>usr/lib/systemd/user/</i> in the package build directory removing the <i>.user</i> file name part.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Install the service file as <i>name.service</i> instead of the default filename <i>package.service</i>. When this parameter is used, <b>dh_installsystemd</b> looks for and installs files named <i>debian/package.name.user.service</i> instead of the usual <i>debian/package.user.service</i>. Moreover, maintainer scripts are only generated for units that match the given <i>name</i>.</dd> 
<dt><b>--no-enable</b></dt> 
<dd>Disable the service(s) on purge, but do not enable them on install.</dd>
</dl> <h2>NOTES</h2>
<p>This command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command (with the same arguments). Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh_installsystemd/">dh_installsystemd</a></b>(1), <b>deb-systemd-helper</b>(1)</p> <h2>AUTHORS</h2>
<p>pkg-systemd-maintainers@lists.alioth.debian.org</p>
