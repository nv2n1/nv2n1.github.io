---
title: "dnf4-system-upgrade(8)"
name: "dnf4-system-upgrade"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4-system-upgrade/"
description: "dnf4-system-upgrade – DNF system-upgrade Plugin"
---

<p>dnf4-system-upgrade – DNF system-upgrade Plugin</p> <h2>DESCRIPTION</h2>
<p>DNF system-upgrades plugin provides three commands: <b>system-upgrade</b>, <b>offline-upgrade</b>, and <b>offline-distrosync</b>. Only <b>system-upgrade</b> command requires increase of distribution major version (<b>--releasever</b>) compared to installed version.</p>
<p><b>dnf system-upgrade</b> is a recommended way to upgrade a system to a new major release. It replaces fedup (the old Fedora Upgrade tool). Before you proceed ensure that your system is fully upgraded (<b>dnf --refresh upgrade</b>).</p>
<p>The <b>system-upgrade</b> command also performes additional actions necessary for the upgrade of the system, for example an upgrade of groups and environments.</p> <h2>SYNOPSIS</h2>
<p>dnf system-upgrade download --releasever VERSION [OPTIONS]</p><p>dnf system-upgrade reboot</p><p>dnf system-upgrade reboot --poweroff</p><p>dnf system-upgrade clean</p><p>dnf system-upgrade log</p><p>dnf system-upgrade log --number=&lt;number&gt;</p><p>dnf offline-upgrade download [OPTIONS]</p><p>dnf offline-upgrade reboot</p><p>dnf offline-upgrade reboot --poweroff</p><p>dnf offline-upgrade clean</p><p>dnf offline-upgrade log</p><p>dnf offline-upgrade log --number=&lt;number&gt;</p><p>dnf offline-distrosync download [OPTIONS]</p><p>dnf offline-distrosync reboot</p><p>dnf offline-distrosync reboot --poweroff</p><p>dnf offline-distrosync clean</p><p>dnf offline-distrosync log</p><p>dnf offline-distrosync log --number=&lt;number&gt;</p><h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>download</b></b></dt> 
<dd>Downloads everything needed to upgrade to a new major release.</dd> 
<dt><b><b>reboot</b></b></dt> 
<dd>Prepares the system to perform the upgrade, and reboots to start the upgrade. This can only be used after the <b>download</b> command completes successfully.</dd> 
<dt><b><b>clean</b></b></dt> 
<dd>Remove previously-downloaded data. This happens automatically at the end of a successful upgrade.</dd> 
<dt><b><b>log</b></b></dt> 
<dd>Used to see a list of boots during which an upgrade was attempted, or show the logs from an upgrade attempt. The logs for one of the boots can be shown by specifying one of the numbers in the first column. Negative numbers can be used to number the boots from last to first. For example, <b>log --number=-1</b> can be used to see the logs for the last upgrade attempt.</dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--releasever=VERSION</b></b></dt> 
<dd>REQUIRED. The version to upgrade to. Sets <b>$releasever</b> in all enabled repos. Usually a number, or <b>rawhide</b>.</dd> 
<dt><b><b>--downloaddir=&lt;path&gt;</b></b></dt> 
<dd>Redirect download of packages to provided <b>&lt;path&gt;</b>. By default, packages are downloaded into (per repository created) subdirectories of /var/lib/dnf/system-upgrade.</dd> 
<dt><b><b>--distro-sync</b></b></dt> 
<dd>Behave like <b>dnf distro-sync</b>: always install packages from the new release, even if they are older than the currently-installed version. This is the default behavior.</dd> 
<dt><b><b>--no-downgrade</b></b></dt> 
<dd>Behave like <b>dnf update</b>: do not install packages from the new release if they are older than what is currently installed. This is the opposite of <b>--distro-sync</b>. If both are specified, the last option will be used. The option cannot be used with the <b>offline-distrosync</b> command.</dd> 
<dt><b><b>--poweroff</b></b></dt> 
<dd>When applied with the <b>reboot</b> subcommand, the system will power off after upgrades are completed, instead of restarting.</dd> 
<dt><b><b>--number</b></b></dt> 
<dd>Applied with <b>log</b> subcommand will show the log specified by the number.</dd>
</dl><h2>NOTES</h2>
<p><b>dnf system-upgrade reboot</b> does not create a &quot;System Upgrade&quot; boot item. The upgrade will start regardless of which boot item is chosen.</p>
<p>The <b>DNF_SYSTEM_UPGRADE_NO_REBOOT</b> environment variable can be set to a non-empty value to disable the actual reboot performed by <b>system-upgrade</b> (e.g. for testing purposes).</p>
<p>Since this is a DNF plugin, options accepted by <b>dnf</b> are also valid here, such as <b>--allowerasing</b>. See <b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b> for more information.</p>
<p>The <b>fedup</b> command is not provided, not even as an alias for <b>dnf system-upgrade</b>.</p> <h2>BUGS</h2>
<p>Upgrading from install media (e.g. a DVD or .iso file) currently requires the user to manually set up a DNF repo and fstab entry for the media.</p> <h2>EXAMPLES</h2> <h3>Typical upgrade usage</h3>
<p><b>dnf --refresh upgrade</b></p>
<p><b>dnf system-upgrade download --releasever 26</b></p>
<p><b>dnf system-upgrade reboot</b></p> <h3>Show logs from last upgrade attempt</h3>
<p><b>dnf system-upgrade log --number=-1</b></p> <h2>REPORTING BUGS</h2>
<p>Bugs should be filed here:</p> <p>&lt;https://bugzilla.redhat.com/&gt;</p><p>For more info on filing bugs, see the Fedora Project wiki:</p> <p>&lt;https://fedoraproject.org/wiki/How_to_file_a_bug_report&gt;</p><p>&lt;https://fedoraproject.org/wiki/Bugs_and_feature_requests&gt;</p>
<p>Please include <b>/var/log/dnf.log</b> and the output of <b>dnf system-upgrade log --number=-1</b> (if applicable) in your bug reports.</p>
<p>Problems with dependency solving during download are best reported to the maintainers of the package(s) with the dependency problems.</p>
<p>Similarly, problems encountered on your system after the upgrade completes should be reported to the maintainers of the affected components. In other words: if (for example) KDE stops working, it's best if you report that to the KDE maintainers.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b>, <b><a href="/docs/linux/man/5-dnf-conf/">dnf.conf</a>(5)</b>, <b><a href="/docs/linux/man/1-journalctl/">journalctl</a>(1)</b>.</p> <h3>Project homepage</h3>
<p>&lt;https://github.com/rpm-software-management/dnf-plugins-core&gt;</p> <h2>AUTHORS</h2>
<p>Will Woods &lt;&lt;wwoods@redhat.com&gt;&gt;</p>
<p>Štěpán Smetana &lt;&lt;ssmetana@redhat.com&gt;&gt;</p> <h2>Author</h2>
<p>See AUTHORS in your Core DNF Plugins distribution</p> <h2>Copyright</h2>
<p>2014, Red Hat, Licensed under GPLv2+</p>
