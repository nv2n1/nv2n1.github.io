---
title: "dnf5-offline(8)"
name: "dnf5-offline"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-offline/"
description: "dnf5-offline – Offline Command"
---

<p>dnf5-offline – Offline Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 offline &lt;subcommand&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>offline</b> command is used to manage &quot;offline&quot; transactions---transactions that run when the system is booted into a minimal environment. Running a transaction in this stripped-down environment can be safer than running it when the system is booted normally since the transaction is less likely to interfere with running processes.</p>
<p>Offline transactions can be initiated by specifying the <b>--offline</b> flag on any operation (<b>install</b>, <b>upgrade</b>, <b>distro-sync</b>, etc.), or via <b>dnf5 system-upgrade download</b>. Once an offline transaction is initiated, run <b>dnf5 offline reboot</b> to reboot and begin the transaction.</p>
<p>Data for offline transactions is stored under the &quot;system state&quot; directory at <b>/usr/lib/sysimage/libdnf5/offline</b>.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>clean</b></b></dt> 
<dd> <pre>Removes any stored offline transaction and deletes cached package files.</pre>  </dd> 
<dt><b><b>log</b></b></dt> 
<dd> <pre>Used to see a list of boots during which an offline transaction was attempted, or show the logs from an attempted offline transaction. The logs for one of the boots can be shown by specifying one of the numbers in the first column with the <b>--number</b> argument. Negative numbers can be used to number the boots from last to first. For example, <b>log --number=-1</b> can be used to see the logs for the last offline transaction.</pre>  </dd> 
<dt><b><b>reboot</b></b></dt> 
<dd> <pre>Prepares the system to perform the offline transaction and reboots to start the transaction. This command can only be run after an offline transaction is initiated (e.g. by <b>dnf5 system-upgrade download</b>).</pre>  </dd> 
<dt><b><b>status</b></b></dt> 
<dd> <pre>Shows the status of the current offline transaction.</pre>  </dd> 
<dt><b><b>_execute</b></b></dt> 
<dd> <pre>Execute the transaction in the offline environment.</pre>  <p><b>Warning:</b></p> </dd>
</dl> <p>For internal use only. Not intended to be run by the user.</p><h2>OPTIONS</h2> <dl> 
<dt><b><b>--number=&lt;boot number&gt;</b></b></dt> 
<dd> <pre>Show the log specified by the number. Run <b>dnf5 offline log</b> with <b>--number</b> first to get a list of logs to choose from.
Used with the <b>log</b> subcommand.</pre>  </dd> 
<dt><b><b>--poweroff</b></b></dt> 
<dd> <pre>The system will power off after the transaction is completed instead of restarting. If the transaction failed, the system will reboot instead of powering off even with this flag.
Used with the <b>reboot</b> subcommand.</pre>  </dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b><b>DNF_SYSTEM_UPGRADE_NO_REBOOT</b></b></dt> 
<dd>If set, the system won't be rebooted or powered off by DNF5 when the normal work flow would do so.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 install --offline hello</b></b></dt> 
<dd> <pre>Prepares the installation of the <b>hello</b> package as an offline transaction.</pre>  </dd> 
<dt><b><b>dnf5 offline status</b></b></dt> 
<dd> <pre>Shows the status of the current offline transaction.</pre>  </dd> 
<dt><b><b>dnf5 offline reboot --poweroff</b></b></dt> 
<dd> <pre>Reboot and run the offline transaction, then power the system off after the transaction is complete.</pre>  </dd> 
<dt><b><b>dnf5 offline log</b></b></dt> 
<dd> <pre>List boots during which an offline transaction was attempted.</pre>  </dd> 
<dt><b><b>dnf5 offline log --number=-1</b></b></dt> 
<dd> <pre>View the log from the latest boot during which an offline transaction was attempted.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-system-upgrade(8)</b>, System-upgrade command
&lt;https://www.freedesktop.org/wiki/Software/systemd/SystemUpdates&gt;</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
