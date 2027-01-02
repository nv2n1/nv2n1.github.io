---
title: "dnf5-system-upgrade(8)"
name: "dnf5-system-upgrade"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-system-upgrade/"
description: "dnf5-system-upgrade – System-Upgrade Command"
---

<p>dnf5-system-upgrade – System-Upgrade Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 system-upgrade &lt;subcommand&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>system-upgrade</b> command is used to upgrade the system to a new major release. First, the <b>download</b> subcommand downloads packages while the system is running normally. Then, the <b>reboot</b> subcommand reboots the system into a minimal &quot;offline&quot; environment to apply the upgrades.</p>
<p><b>dnf5 system-upgrade</b> is a recommended way to upgrade a system to a new major release. Before you proceed, ensure that your system is fully upgraded (<b>dnf5 --refresh upgrade</b>).</p>
<p><b>system-upgrade</b> shares many subcommands with the offline subcommand.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>clean</b></b></dt> 
<dd> <pre>See <b>dnf5-offline(8)</b>, Offline command</pre>  </dd> 
<dt><b><b>download</b></b></dt> 
<dd> <pre>Downloads all packages needed to upgrade to a new major release and checks that they can be installed.</pre>  </dd> 
<dt><b><b>log</b></b></dt> 
<dd> <pre>See <b>dnf5-offline(8)</b>, Offline command</pre>  </dd> 
<dt><b><b>reboot</b></b></dt> 
<dd> <pre>See <b>dnf5-offline(8)</b>, Offline command</pre>  </dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--releasever=&lt;version&gt;</b></b></dt> 
<dd> <pre>Required. The version to upgrade to. Sets <b>$releasever</b> in all enabled repos. Usually a number, or <b>rawhide</b>.</pre>  </dd> 
<dt><b><b>--no-downgrade</b></b></dt> 
<dd> <pre>Behave like <b>dnf5 update</b>: do not install packages from the new release if they are older than what is currently installed. This is the opposite of the default behavior, which behaves like <b>dnf5 distro-sync</b>, always installing packages from the new release, even if they are older than the currently-installed version.</pre>  </dd> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--number=&lt;boot number&gt;</b></b></dt> 
<dd> <pre>See <b>dnf5-offline(8)</b>, Offline command</pre>  </dd> 
<dt><b><b>--poweroff</b></b></dt> 
<dd> <pre>See <b>dnf5-offline(8)</b>, Offline command</pre>  </dd>
</dl><h2>ENVIRONMENT</h2>
<p>See <b>dnf5-offline(8)</b>, Offline command.</p> <h2>EXAMPLES</h2> <h3>Typical upgrade usage</h3>
<p><b>dnf5 --refresh upgrade</b></p>
<p><b>dnf5 system-upgrade download --releasever 40</b></p>
<p><b>dnf5 system-upgrade reboot</b></p> <h3>Show logs from last upgrade attempt</h3>
<p><b>dnf5 system-upgrade log --number=-1</b></p> <h2>SEE ALSO</h2> <pre><b>dnf5-offline(8)</b>, Offline command
&lt;https://www.freedesktop.org/wiki/Software/systemd/SystemUpdates&gt;</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
