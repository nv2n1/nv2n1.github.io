---
title: "dnf5-remove(8)"
name: "dnf5-remove"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-remove/"
description: "dnf5-remove – Remove Command"
---

<p>dnf5-remove – Remove Command</p> <h2>SYNOPSIS</h2>
<p>dnf5 remove [options] &lt;package-spec-NF&gt;|@&lt;group-spec&gt;|@&lt;environment-spec&gt;...</p><p>dnf5 remove --oldinstallonly [--limit=&lt;LIMIT&gt;] [&lt;package-spec-NF&gt;...]</p><p>dnf5 remove --duplicates [&lt;package-spec-NF&gt;...]</p><h2>DESCRIPTION</h2>
<p>The <b>remove</b> command in <b>DNF5</b> is used for removing installed packages, groups or environments from the system.</p>
<p>If you want to keep the dependencies that were installed together with the given package, set the <b>clean_requirements_on_remove</b> configuration option to <b>False</b>.</p>
<p>When the <b>--oldinstallonly</b> option is used, the command removes old installonly packages (e.g. kernels) that exceed the configured <b>installonly_limit</b>. The currently running kernel is never removed. If package specs are provided, only matching installonly packages are considered for removal.</p>
<p>When the <b>--duplicates</b> option is used, the command removes older versions of duplicate packages. Duplicate packages are packages with the same name and architecture but different version installed on the system. Installonly packages (such as kernels) are excluded since they are expected to have multiple versions installed. To ensure the integrity of the system, the newest version of each duplicate is reinstalled. If package specs are provided, only matching packages are considered.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--installed-from-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Filters installed packages by the ID of the repository they were installed from.</pre>  </dd>
</dl><dl> 
<dt><b><b>--no-autoremove</b></b></dt> 
<dd> <pre>Disable removal of dependencies that are no longer used.</pre>  </dd> 
<dt><b><b>--oldinstallonly</b></b></dt> 
<dd> <pre>Remove old installonly packages that exceed the <b>installonly_limit</b> configuration value.
When used without package specs, all installonly package types are considered.
The currently running kernel is automatically skipped.</pre>  </dd> 
<dt><b><b>--limit=&lt;LIMIT&gt;</b></b></dt> 
<dd> <pre>Override the <b>installonly_limit</b> configuration value. Must be greater than or equal to 1
to keep at least the newest installed version. Can only be used with <b>--oldinstallonly</b>.</pre>  </dd> 
<dt><b><b>--duplicates</b></b></dt> 
<dd> <pre>Remove older versions of duplicate packages and reinstall the newest version.
Installonly packages are automatically excluded.
Cannot be used together with <b>--oldinstallonly</b>.</pre>  </dd>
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
<dt><b><b>dnf5 remove tito</b></b></dt> 
<dd> <pre>Remove the <b>tito</b> package.</pre>  </dd> 
<dt><b><b>dnf5 remove --oldinstallonly</b></b></dt> 
<dd> <pre>Remove all old installonly packages exceeding the configured <b>installonly_limit</b>.</pre>  </dd> 
<dt><b><b>dnf5 remove --oldinstallonly kernel</b></b></dt> 
<dd> <pre>Remove old kernel packages exceeding the configured <b>installonly_limit</b>.</pre>  </dd> 
<dt><b><b>dnf5 remove --oldinstallonly --limit=2</b></b></dt> 
<dd> <pre>Remove old installonly packages, keeping only the 2 newest versions of each.</pre>  </dd> 
<dt><b><b>dnf5 remove --duplicates</b></b></dt> 
<dd> <pre>Remove all older duplicate packages and reinstall the newest versions.</pre>  </dd> 
<dt><b><b>dnf5 remove --duplicates glibc</b></b></dt> 
<dd> <pre>Remove older duplicate versions of <b>glibc</b> and reinstall the newest.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
