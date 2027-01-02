---
title: "dnf5-group(8)"
name: "dnf5-group"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-group/"
description: "dnf5-group – Group Command"
---

<p>dnf5-group – Group Command</p> <h2>SYNOPSIS</h2>
<p>dnf5 group {list|info} [options] [&lt;group-spec&gt;...]</p><p>dnf5 group {install|remove|upgrade} [options] &lt;group-spec|environment-spec&gt;...</p><h2>DESCRIPTION</h2>
<p>The <b>group</b> command in <b>DNF5</b> offers several queries for getting information about groups, packages related to them and it is also used for groups installation. To query environments use separate <b>environment</b> command. Note: <b>dnf-4</b> listed both environments and groups with the <b>group</b> command.</p>
<p>Optional <b>group-spec</b> arguments can be passed to filter groups with given IDs or names. The install, remove and upgrade commands take both <b>group-spec</b> and <b>environment-spec</b>, but in case both groups and environments match, only groups are affected.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>list</b></b></dt> 
<dd>List all matching groups, either among installed or available groups. If nothing is specified, list all known groups. <b>--installed</b> and <b>--available</b> options narrow down the requested list. If <b>--hidden</b> option is used, also hidden groups are included in the list.</dd> 
<dt><b><b>info</b></b></dt> 
<dd>Print detailed information about groups. The command accepts the same options as the <b>list</b> subcommand.</dd> 
<dt><b><b>install</b></b></dt> 
<dd>Mark the specified environments or groups installed and install groups and packages they contain. <p>If an environments or group is already (partially) installed, the command installs the missing groups and packages it contains.</p> <p>In case both groups and environments match, only groups are affected.</p> <p>For environments, all groups from their grouplist and default groups from their optionlist are installed.</p> <p>If the <b>--with-optional</b> option is used, also include <b>Optional</b> packages of groups. By default, all <b>Mandatory</b> and <b>Default</b> packages will be installed whenever possible. <b>Conditional</b> packages are installed if they meet their requirement. This can be configured by <b>dnf5.conf(5)</b>, group_package_types.</p> <p>If the <b>--no-packages</b> option is used, no packages will be installed by this command. Only currently installed group packages are considered to be installed with the groups.</p> </dd> 
<dt><b><b>remove</b></b></dt> 
<dd>Mark the specified environments or groups removed and remove groups and packages they contain unless they belong to another installed environment or group, were installed explicitly by the user or (in case of packages) were installed as a dependency. <p>In case both groups and environments match, only groups are affected.</p> <p>If the <b>--no-packages</b> option is used, no packages will be removed by this command.</p> </dd> 
<dt><b><b>upgrade</b></b></dt> 
<dd>Upgrade a definition of the specified environments and groups and the groups and packages they contain. If new groups or packages have been added to the current definitions since the environments or groups were installed, the new groups and packages will be installed. Likewise, if some groups or packages have been removed from the definition, they will be removed unless they were installed for a different reason (belong to another installed environment or group, were installed explicitly by the user or were installed as a dependency). <p>In case both groups and environments match, only groups are affected.</p> </dd>
</dl><h2>OPTIONS FOR LIST AND INFO</h2> <dl> 
<dt><b><b>--available</b></b></dt> 
<dd> <pre>Show only available groups. Those which are not installed, but known to <b>DNF5</b>.</pre>  </dd> 
<dt><b><b>--installed</b></b></dt> 
<dd> <pre>Show only installed groups.</pre>  </dd> 
<dt><b><b>--hidden</b></b></dt> 
<dd> <pre>Show also hidden groups.</pre>  </dd> 
<dt><b><b>--contains-pkgs=PACKAGE_NAME,...</b></b></dt> 
<dd> <pre>Show only groups containing packages with specified names. List option, supports globs.</pre>  </dd>
</dl><h2>OPTIONS FOR INSTALL, REMOVE AND UPGRADE</h2> <dl> 
<dt><b><b>--with-optional</b></b></dt> 
<dd> <pre>Include optional packages from the groups.
Used with <b>install</b> command.</pre>  </dd> 
<dt><b><b>--no-packages</b></b></dt> 
<dd> <pre>Operate exclusively on the environments and groups without manipulating any packages.
Used with <b>install</b> and <b>remove</b> commands.</pre>  </dd> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.
Used with <b>install</b> and <b>upgrade</b> commands.</pre>  </dd> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing packages that are causing problems from the transaction.
Used with <b>install</b> command.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not possible to install or upgrade.
Used with <b>install</b> and <b>upgrade</b> commands.</pre>  </dd> 
<dt><b><b>--allow-downgrade</b></b></dt> 
<dd> <pre>Enable downgrade of dependencies when resolving the requested operation.
Used with <b>install</b> and <b>upgrade</b> commands.</pre>  </dd> 
<dt><b><b>--no-allow-downgrade</b></b></dt> 
<dd> <pre>Disable downgrade of dependencies when resolving the requested operation.
Used with <b>install</b> and <b>upgrade</b> commands.</pre>  </dd> 
<dt><b><b>--downloadonly</b></b></dt> 
<dd> <pre>Download the resolved package set without executing an RPM transaction.
Used with <b>install</b> and <b>upgrade</b> commands.</pre>  </dd>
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
<dt><b><b>dnf5 group list --hidden</b></b></dt> 
<dd> <pre>Show list of all groups, including hidden ones.</pre>  </dd> 
<dt><b><b>dnf5 group info *xfce*</b></b></dt> 
<dd> <pre>Show detailed info about all groups related to <b>Xfce</b>.</pre>  </dd> 
<dt><b><b>dnf5 group install mysql --with-optional</b></b></dt> 
<dd> <pre>Install the <b>mysql</b> group including optional packages.</pre>  </dd> 
<dt><b><b>dnf5 group upgrade mysql</b></b></dt> 
<dd> <pre>Bring packages of the <b>mysql</b> group to compliance with a current
definition of the group.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-comps(7)</b>, Comps groups and environments
<b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
