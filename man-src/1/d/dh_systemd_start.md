---

title: "dh_systemd_start(1)"
name: "dh_systemd_start"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_systemd_start/"
description: "dh_systemd_start – start/stop/restart systemd unit files"
---

<p>dh_systemd_start – start/stop/restart systemd unit files</p> <h2>SYNOPSIS</h2>
<pre><code>dh_systemd_start [debhelper options] [--restart-after-upgrade] [--no-stop-on-upgrade] [unit file ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_systemd_start</b> is a debhelper program that is responsible for starting/stopping or restarting systemd unit files in case no corresponding sysv init script is available.</p>
<p>As with <b>dh_installinit</b>, the unit file is stopped before upgrades and started afterwards (unless <b>--restart-after-upgrade</b> is specified, in which case it will only be restarted after the upgrade). This logic is not used when there is a corresponding SysV init script because invoke-rc.d performs the stop/start/restart in that case.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--restart-after-upgrade</b></dt> 
<dd>Do not stop the unit file until after the package upgrade has been completed. This is the default behaviour in compat 10. <p>In earlier compat levels the default was to stop the unit file in the <i>prerm</i>, and start it again in the <i>postinst</i>.</p> <p>This can be useful for daemons that should not have a possibly long downtime during upgrade. But you should make sure that the daemon will not get confused by the package being upgraded while it's running before using this option.</p> </dd> 
<dt><b>--no-restart-after-upgrade</b></dt> 
<dd>Undo a previous <b>--restart-after-upgrade</b> (or the default of compat 10). If no other options are given, this will cause the service to be stopped in the <i>prerm</i> script and started again in the <i>postinst</i> script.</dd> 
<dt><b>-r</b>, <b>--no-stop-on-upgrade</b>, <b>--no-restart-on-upgrade</b></dt> 
<dd>Do not stop service on upgrade.</dd> 
<dt><b>--no-start</b></dt> 
<dd>Do not start the unit file after upgrades and after initial installation (the latter is only relevant for services without a corresponding init script).</dd>
</dl> <h2>NOTES</h2>
<p>Note that this command is not idempotent. <b><a href="/docs/linux/man/1-dh_prep/">dh_prep</a></b>(1) should be called between invocations of this command (with the same arguments). Otherwise, it may cause multiple instances of the same text to be added to maintainer scripts.</p>
<p>Note that <b>dh_systemd_start</b> should be run after <b>dh_installinit</b> so that it can detect corresponding SysV init scripts. The default sequence in <b>dh</b> does the right thing, this note is only relevant when you are calling <b>dh_systemd_start</b> manually.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p> <h2>AUTHORS</h2>
<p>pkg-systemd-maintainers@lists.alioth.debian.org</p>
