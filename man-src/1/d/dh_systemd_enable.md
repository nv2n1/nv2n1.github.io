---

title: "dh_systemd_enable(1)"
name: "dh_systemd_enable"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_systemd_enable/"
description: "dh_systemd_enable – enable/disable systemd unit files"
---

<p>dh_systemd_enable – enable/disable systemd unit files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_systemd_enable [debhelper options] [--no-enable] [--name=name] [unit file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_systemd_enable</b> is a debhelper program that is responsible for enabling and disabling systemd unit files.</p>
<p>In the simple case, it finds all unit files installed by a package (e.g. bacula-fd.service) and enables them. It is not necessary that the machine actually runs systemd during package installation time, enabling happens on all machines in order to be able to switch from sysvinit to systemd and back.</p>
<p>In the complex case, you can call <b>dh_systemd_enable</b> and <b>dh_systemd_start</b> manually (by overwriting the debian/rules targets) and specify flags per unit file. An example is colord, which ships colord.service, a dbus-activated service without an [Install] section. This service file cannot be enabled or disabled (a state called &quot;static&quot; by systemd) because it has no [Install] section. Therefore, running dh_systemd_enable does not make sense.</p>
<p>For only generating blocks for specific service files, you need to pass them as arguments, e.g. <b>dh_systemd_enable quota.service</b> and <b>dh_systemd_enable</b> <b>--name=quotarpc quotarpc.service</b>.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.service, debian/<i>package</i>@.service</dt> 
<dd>If this exists, it is installed into <i>usr/lib/systemd/system/package.service</i> (or <i>usr/lib/systemd/system/package@.service</i>) in the package build directory.</dd> 
<dt>debian/<i>package</i>.tmpfile</dt> 
<dd>If this exists, it is installed into usr/lib/tmpfiles.d/<i>package</i>.conf in the package build directory.</dd> 
<dt>debian/<i>package</i>.target, debian/<i>package</i>@.target</dt> 
<dd>If this exists, it is installed into <i>usr/lib/systemd/system/package.target</i> (or <i>usr/lib/systemd/system/package@.target</i>) in the package build directory.</dd> 
<dt>debian/<i>package</i>.socket, debian/<i>package</i>@.socket</dt> 
<dd>If this exists, it is installed into <i>usr/lib/systemd/system/package.socket</i> (or <i>usr/lib/systemd/system/package@.socket</i>) in the package build directory.</dd> 
<dt>debian/<i>package</i>.mount</dt> 
<dd>If this exists, it is installed into <i>usr/lib/systemd/system/package.mount</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.path, debian/<i>package</i>@.path</dt> 
<dd>If this exists, it is installed into <i>usr/lib/systemd/system/package.path</i> (or <i>usr/lib/systemd/system/package@.path</i>) in the package build directory.</dd> 
<dt>debian/<i>package</i>.timer, debian/<i>package</i>@.timer</dt> 
<dd>If this exists, it is installed into <i>usr/lib/systemd/system/package.timer</i> (or <i>usr/lib/systemd/system/package@.timer</i>) in the package build directory.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--no-enable</b></dt> 
<dd>Disable the service(s) on purge, but do not enable them on install. <p><b>Note</b> that this option does not affect whether the services are started. That is controlled by <b><a href="/docs/linux/man/1-dh_systemd_start/">dh_systemd_start</a></b>(1) (using e.g. its <b>--no-start</b> option).</p> </dd> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>Install the service file as <i>name.service</i> instead of the default filename, which is the <i>package.service</i>. When this parameter is used, <b>dh_systemd_enable</b> looks for and installs files named <i>debian/package.name.service</i> instead of the usual <i>debian/package.service</i>.</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command (with the same arguments). Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p>
<p>Note that <b>dh_systemd_enable</b> should be run before <b>dh_installinit</b>. The default sequence in <b>dh</b> does the right thing, this note is only relevant when you are calling <b>dh_systemd_enable</b> manually.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dh_systemd_start/">dh_systemd_start</a></b>(1), <b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHORS</h2>
<p>pkg-systemd-maintainers@lists.alioth.debian.org</p>
