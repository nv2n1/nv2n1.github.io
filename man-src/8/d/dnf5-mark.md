---
title: "dnf5-mark(8)"
name: "dnf5-mark"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-mark/"
description: "dnf5-mark – Mark Command"
---

<p>dnf5-mark – Mark Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 mark &lt;subcommand&gt; [global options] [&lt;group-id&gt;] &lt;package-spec-NPFB&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mark</b> command in <b>DNF5</b> is used to change reason of installed packages defined in <b>package-spec-NPFB</b> arguments.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>user</b></b></dt> 
<dd> <pre>Mark the package as user-installed.</pre>  <p>This can be useful if any package was installed as a dependency and is desired to stay on the system when <b>remove</b> command along with <b>clean_requirements_on_remove</b> configuration option set to <b>True</b> is executed.</p> </dd> 
<dt><b><b>dependency</b></b></dt> 
<dd> <pre>Mark the package as a dependency.</pre>  <p>This can be useful if you as the user don't need a specific package. The package stays installed on the system, but will be removed when <b>remove</b> command along with <b>clean_requirements_on_remove</b> configuration option set to <b>True</b> is executed.</p> <p>You should use this operation instead of <b>remove</b> command if you're not sure whether the package is a requirement of other user installed package on the system.</p> </dd> 
<dt><b><b>weak</b></b></dt> 
<dd> <pre>Mark the package as a weak dependency.</pre>  </dd>
</dl><dl> 
<dt><b><b>group</b></b></dt> 
<dd> <pre>Mark the package as installed by the group defined in <b>group-id</b> argument.</pre>  <p>This can be useful if any package was installed as a dependency or the user and is desired to be protected and handled as a group member like during <b>group remove</b> command.</p> </dd>
</dl><h2>OPTIONS</h2> <dl> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not installed on the system. All remaining installed packages will be marked.</pre>  </dd>
</dl><dl> 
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
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 mark user fuse-devel</b></b></dt> 
<dd> <pre>Mark the <b>fuse-devel</b> package as user-installed.</pre>  </dd> 
<dt><b><b>dnf5 mark group xfce-desktop vim-enhanced</b></b></dt> 
<dd> <pre>Mark the <b>vim-enhanced</b> package as installed by the <b>xfce-desktop</b> group.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-comps(7)</b>, Comps groups and environments
<b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
