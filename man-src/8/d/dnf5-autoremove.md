---
title: "dnf5-autoremove(8)"
name: "dnf5-autoremove"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-autoremove/"
description: "dnf5-autoremove – Autoremove Command"
---

<p>dnf5-autoremove – Autoremove Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 autoremove</code></pre><h2>DESCRIPTION</h2>
<p>The <b>autoremove</b> command in <b>DNF5</b> is used for removing unneeded packages from the system.</p>
<p>Unneeded packages are all &quot;leaf&quot; packages that were originally installed as dependencies of user-installed packages, but which are no longer required by any such package.</p>
<p>Installonly packages (e.g. kernels) are never automatically removed by this command even if they were installed as dependencies.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--offline</b></b></dt> 
<dd> <pre>Store the transaction to be performed offline. See offline command, <b>dnf5-offline(8)</b>.</pre>  </dd>
</dl><dl> 
<dt><b><b>--transient</b></b></dt> 
<dd>Applicable only on bootc (bootable containers) systems. Perform transactions using a transient overlay which will be lost on the next reboot. See also the persistence configuration option.</dd> 
<dt><b><b>--store=PATH</b></b></dt> 
<dd> <pre>Store the current transaction in a directory at the specified <b>PATH</b> instead of running it.
The stored transaction can be performed by the replay command, <b>dnf5-replay(8)</b>.
Note that repository ids in the stored transaction are mangled to <b>@stored_transaction(repo_id)</b> this is required
because during replaying the stored repositories are recreated and they might collide with already present repositories
(this doesn't apply to the special @System repository).</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
