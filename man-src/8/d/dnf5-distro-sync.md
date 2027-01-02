---
title: "dnf5-distro-sync(8)"
name: "dnf5-distro-sync"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-distro-sync/"
description: "dnf5-distro-sync – Distro-Sync Command"
---

<p>dnf5-distro-sync – Distro-Sync Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 distro-sync [options] [&lt;package-spec-NPFB&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>distro-sync</b> command in <b>DNF5</b> serves to synchronize the installed packages with their latest available version from any enabled repository. It upgrades, downgrades or keeps packages as needed.</p>
<p>Optional <b>&lt;package-spec-NPFB&gt;</b> arguments could be passed to select only specific packages to be synced.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing packages that are causing problems from the transaction.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not possible to synchronize. All remaining packages will be synchronized.</pre>  </dd>
</dl><dl> 
<dt><b><b>--installed-from-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Filters installed packages by the ID of the repository they were installed from.</pre>  </dd>
</dl><dl> 
<dt><b><b>--from-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Packages (or their provides) explicitly specified on the command line will only be looked up in the specified repositories.
These repositories are automatically enabled.
Repository enabling and disabling still applies. Dependencies of these packages will be resolved from any enabled repository.</pre>  </dd>
</dl><dl> 
<dt><b><b>--from-vendor=VENDOR,...</b></b></dt> 
<dd> <pre>List of vendors separated by commas or spaces. Globs are supported (e.g., <b>--from-vendor='Fedora\ project, vendorA, vendorB*, vendorC'</b>).
Packages (or their provides) explicitly specified on the command line will only be looked up from the specified vendors.
The vendor change check is <b>bypassed</b> for these packages.
The vendor is ignored or vendor change policies (if <b>allow_vendor_change=0</b>) will still be used for packages that satisfy dependencies.</pre>  </dd>
</dl><dl> 
<dt><b><b>--downloadonly</b></b></dt> 
<dd> <pre>Download the resolved package set without executing an RPM transaction.</pre>  </dd>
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
<dt><b><b>dnf5 distro-sync</b></b></dt> 
<dd> <pre>Sync the whole system to the latest available version of packages.</pre>  </dd> 
<dt><b><b>dnf5 distro-sync vim</b></b></dt> 
<dd> <pre>Sync the <b>vim</b> package to the latest available version.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
