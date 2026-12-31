---

title: "virt-manager(1)"
name: "virt-manager"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-manager/"
description: "virt-manager – Graphical tool for managing libvirt VMs"
---

<p>virt-manager - Graphical tool for managing libvirt VMs</p> <h2>SYNOPSIS</h2>
<pre><code>virt-manager [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>virt-manager</b> is a desktop tool for managing virtual machines. It provides the ability to control the lifecycle of existing machines (bootup/shutdown,pause/resume,suspend/restore), provision new virtual machines and various types of store, manage virtual networks, access the graphical console of virtual machines, and view performance statistics, all done locally or remotely.</p> <h2>OPTIONS</h2>
<p>Standard GTK options like <b>--g-fatal-warnings</b> are accepted.</p>
<p>The following options are accepted when running <b>virt-manager</b></p> <dl> 
<dt><b><b>-h</b>, <b>--help</b></b></dt> 
<dd>Display command line help summary</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show virt-manager's version number and exit</dd> 
<dt><b><b>-c</b>, <b>--connect</b></b></dt> 
<dd>Specify the hypervisor connection <b>URI</b></dd> 
<dt><b><b>--debug</b></b></dt> 
<dd>List debugging output to the console (normally this is only logged in ~/.cache/virt-manager/virt-manager.log). This function implies --no-fork.</dd> 
<dt><b><b>--no-fork</b></b></dt> 
<dd>Don't fork <b>virt-manager</b> off into the background. See <b>VIRT-MANAGER, SSH, AND FORKING</b> section for more info.</dd> 
<dt><b><b>--fork</b></b></dt> 
<dd>Force forking <b>virt-manager</b> off into the background. This is the default behavior. See <b>VIRT-MANAGER, SSH, AND FORKING</b> section for more info.</dd>
</dl><h2>DIALOG WINDOW OPTIONS</h2>
<p>For these options, only the requested window will be shown, the manager window will not be run in this case. Connection autostart will also be disabled. All these options require specifying a manual <b>--connect</b> URI.</p> <dl> 
<dt><b><b>--show-domain-creator</b></b></dt> 
<dd>Display the wizard for creating new virtual machines</dd> 
<dt><b><b>--show-domain-editor</b> NAME|ID|UUID</b></dt> 
<dd>Display the dialog for editing properties of the virtual machine with unique ID matching either the domain name, ID, or UUID</dd> 
<dt><b><b>--show-domain-performance</b> NAME|ID|UUID</b></dt> 
<dd>Display the dialog for monitoring performance of the virtual machine with unique ID matching either the domain name, ID, or UUID</dd> 
<dt><b><b>--show-domain-console</b> NAME|ID|UUID</b></dt> 
<dd>Display the virtual console of the virtual machine with unique ID matching either the domain name, ID, or UUID</dd> 
<dt><b><b>--show-host-summary</b></b></dt> 
<dd>Display the host/connection details window.</dd>
</dl><h2>SYSTEM TRAY OPTION</h2>
<p>Connection autostart will not be disabled and thus don't require specifying a manual <b>--connect</b> URI. But it supports <b>--connect</b> URI as well:</p> <dl> 
<dt><b><b>--show-systray</b></b></dt> 
<dd>Launch virt-manager only in system tray</dd>
</dl><h2>VIRT-MANAGER, SSH, AND FORKING</h2>
<p>Historically, on startup virt-manager would detach from the running terminal and fork into the background. This was to force any usage of ssh to call ssh-askpass when it needed a password, rather than silently asking on a terminal the user probably isn't watching.</p>
<p>openssh 8.4p1 released in Sep 2020 added the SSH_ASKPASS_REQUIRE environment variable that saves us from having to do the fork dance. &lt;https://man.openbsd.org/ssh.1#SSH_ASKPASS_REQUIRE&gt;</p>
<p>virt-manager now sets SSH_ASKPASS_REQUIRE=force. However to get this to work with libvirt ssh connections, you'll need libvirt 10.8.0 released in October 1st 2024.</p>
<p>virt-manager no longer forks by defaults.</p>
<p>You can get the old forking behavior with the <b>--fork</b> option, or by setting the <b>VIRT_MANAGER_DEFAULT_FORK=yes</b> environment variable.</p>
<p>However if you find you need forking for a usecase other than temporarily working around libvirt version issues, please let the virt-manager developers know by filing a bug report.</p> <h2>BUGS</h2>
<p>Please see &lt;https://virt-manager.org/bugs/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) Red Hat, Inc, and various contributors. This is free software. You may redistribute copies of it under the terms of the GNU General Public License &lt;https://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-virsh/">virsh</a>(1)</b>, <b><a href="/docs/linux/man/1-virt-viewer/">virt-viewer</a>(1)</b>, the project website &lt;https://virt-manager.org&gt;</p>
