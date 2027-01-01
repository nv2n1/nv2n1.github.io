---

title: "aptd(1)"
name: "aptd"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aptd/"
description: "aptd – package managing daemon proving a D-Bus interface"
---

<p>aptd – package managing daemon proving a D-Bus interface</p> <h2>SYNOPSIS</h2>
<pre><code>aptd [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>aptd</b> allows to perform package management tasks, e.g. installing or removing software, using a D-Bus interface. The privileges are handled by PolicyKit so the client application doesn't need to run as root. Furthermore aptd is started by D-Bus activation only when an user calls a method.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-d, --debug</dt> 
<dd>Show additional information on the command line.</dd> 
<dt>-h, --help</dt> 
<dd>Show information about the usage of the command.</dd> 
<dt>-r, --replace</dt> 
<dd>Replace another aptd instance if it is running.</dd> 
<dt>-p PROFILE_FILE</dt> 
<dd>Write profiling data to <i>PROFILE_FILE</i> using Python's profiler. This is only of use to developers.</dd> 
<dt>-t, --disable-timeout</dt> 
<dd>Do not shutdown the daemon after an idle time.</dd> 
<dt>--dummy</dt> 
<dd>Instead of applying the changes to the system only show a progress. This option is only usable for developers to locate problems in client applications.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/apt/apt.conf.d/20dbus</i></dt> 
<dd>Adds a small post update hook which will emit the org.debian.apt.CacheChanged signal on the system D-Bus to indicate that the cache has been changed and a possible running aptd instance should reloade its internal cache.</dd> 
<dt><i>/usr/share/polkit-1/actions/org.debian.apt.policy</i></dt> 
<dd>The PolicyKit definitions of the privileges used by aptdaemon, e.g. to install packages. To change the privileges please have a look at <b>PolicyKit.conf</b>(1).</dd> 
<dt><i>/etc/dbus-1/system.d/org.debian.apt.conf</i></dt> 
<dd>The D-Bus configuration of the org.debian.apt name space.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>By default aptdaemon logs to the syslog facility AptDaemon. Furthermore you can use the -d option to get additional information on the command line.</p> <h2>HOMEPAGE</h2>
<p>https://launchpad.net/aptdaemon</p> <h2>BUGS</h2>
<p>You can report bugs at the Launchpad site of aptdaemon: https://bugs.launchpad.net/aptdaemon/+filebug</p> <h2>AUTHOR</h2>
<p>Sebastian Heinlein &lt;devel at glatzor dot de&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-aptdcon/">aptdcon</a></b>(1), <b><a href="/docs/linux/man/7-org-debian-apt/">org.debian.apt</a></b>(7), <b><a href="/docs/linux/man/7-org-debian-apt-transaction/">org.debian.apt.transaction</a></b>(7), <b>PolicyKit.conf</b>(7)</p>
