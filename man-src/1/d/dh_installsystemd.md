---

title: "dh_installsystemd(1)"
name: "dh_installsystemd"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_installsystemd/"
description: "dh_installsystemd – install systemd unit files"
---

<p>dh_installsystemd – install systemd unit files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_installsystemd [debhelper options] [--restart-after-upgrade] [--no-stop-on-upgrade] [--no-enable] [--no-start] [--name=name] [unit file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_installsystemd</b> is a debhelper program that is responsible for installing package maintainer supplied systemd unit files.</p>
<p>It also finds the service files installed by a package and generates <i>preinst</i>, <i>postinst</i>, and <i>prerm</i> code blocks for enabling, disabling, starting, stopping, and restarting the corresponding systemd services, when the package is installed, updated, or removed. These snippets are added to the maintainer scripts by <b><a href="/docs/linux/man/1-dh_installdeb/">dh_installdeb</a></b>(1).</p>
<p><b>deb-systemd-helper</b>(1) is used to enable and disable systemd units, thus it is not necessary that the machine actually runs systemd during package installation time, enabling happens on all machines in order to be able to switch from sysvinit to systemd and back.</p>
<p><b>dh_installsystemd</b> operates on all unit files installed by a package. For only generating blocks for specific unit files, pass them as arguments, &quot;dh_installsystemd quota.service&quot;. Specific unit files can be excluded from processing using the <b>-X</b> common <b>debhelper</b>(1) option.</p> <h2>FILES</h2>
<dl> 
<dt>debian/<i>package</i>.mount, debian/<i>package</i>.path, debian/<i>package</i>@.path, debian/<i>package</i>.service, debian/<i>package</i>@.service, debian/<i>package</i>.socket, debian/<i>package</i>@.socket, debian/<i>package</i>.target, debian/<i>package</i>@.target, debian/<i>package</i>.timer, debian/<i>package</i>@.timer</dt> 
<dd>If any of those files exists, they are installed into <i>usr/lib/systemd/system/</i> in the package build directory.</dd> 
<dt>debian/<i>package</i>.tmpfile</dt> 
<dd>Only used in compat 12 or earlier. In compat 13+, this file is handled by <b>dh_installtmpfiles</b>(1) instead. <p>If this exists, it is installed into <i>usr/lib/tmpfiles.d/</i> in the package build directory.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n</b>, <b>--no-scripts</b></dt> 
<dd>Do not modify <i>postinst</i>/<i>postrm</i>/<i>prerm</i> scripts. <p>Note: This option was silently ignored before debhelper/13.24.</p> </dd> 
<dt><b>--no-enable</b></dt> 
<dd>Disable the service(s) on purge, but do not enable them on install. <p><b>Note</b> that this option does not affect whether the services are started. Please remember to also use <b>--no-start</b> if the service should not be started.</p> </dd> 
<dt><b>--name=</b><i>name</i></dt> 
<dd>This option controls several things. <p>It changes the name that <b>dh_installsystemd</b> uses when it looks for maintainer provided systemd unit files as listed in the &quot;FILES&quot; section. As an example, <b>dh_installsystemd --name foo</b> will look for <i>debian/package.</i><b><i>foo</i></b><i>.service</i> instead of <i>debian/package.service</i>). These unit files are installed as <i>name.unit-extension</i> (in the example, it would be installed as <b><i>foo</i></b><i>.service</i>).</p> <p>Furthermore, if no unit files are passed explicitly as command line arguments, <b>dh_installsystemd</b> will only act on unit files called <i>name</i> (rather than all unit files found in the package).</p> </dd> 
<dt><b>--restart-after-upgrade</b></dt> 
<dd>Do not stop the unit file until after the package upgrade has been completed. This is the default behaviour in compat 10. <p>In earlier compat levels the default was to stop the unit file in the <i>prerm</i>, and start it again in the <i>postinst</i>.</p> <p>This can be useful for daemons that should not have a possibly long downtime during upgrade. But you should make sure that the daemon will not get confused by the package being upgraded while it's running before using this option.</p> </dd> 
<dt><b>--no-restart-after-upgrade</b></dt> 
<dd>Undo a previous <b>--restart-after-upgrade</b> (or the default of compat 10). If no other options are given, this will cause the service to be stopped in the <i>prerm</i> script and started again in the <i>postinst</i> script.</dd> 
<dt><b>-r</b>, <b>--no-stop-on-upgrade</b>, <b>--no-restart-on-upgrade</b></dt> 
<dd>Do not stop service on upgrade. This has the side-effect of not restarting the service as a part of the upgrade. <p>If you want to restart the service with minimal downtime, please use <b>--restart-after-upgrade</b> (default in compat 10 or later). If you want the service to be restarted but be stopped during the upgrade, then please use <b>--no-restart-after-upgrade</b> (note the &quot;after-upgrade&quot;).</p> <p>Note that the <b>--no-restart-on-upgrade</b> alias is deprecated and will be removed in compat 14. This is to avoid confusion with the <b>--no-restart-after-upgrade</b> option.</p> </dd> 
<dt><b>--no-start</b></dt> 
<dd>Do not start the unit file after upgrades and after initial installation (the latter is only relevant for services without a corresponding init script). <p><b>Note</b> that this option does not affect whether the services are enabled. Please remember to also use <b>--no-enable</b> if the services should not be enabled.</p> </dd> 
<dt><b>unit file</b> ...</dt> 
<dd>Only process and generate maintscripts for the installed unit files with the (base)name <i>unit file</i>. <p>Note: <b>dh_installsystemd</b> will still install unit files from <i>debian/</i> but it will not generate any maintscripts for them unless they are explicitly listed in <b>unit file</b> ...</p> </dd>
</dl> <h2>NOTES</h2>
<p>This command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command (with the same arguments). Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7), <b><a href="/docs/linux/man/1-dh_installinit/">dh_installinit</a></b>(1), <b>deb-systemd-helper</b>(1)</p> <h2>AUTHORS</h2>
<p>pkg-systemd-maintainers@lists.alioth.debian.org</p>
