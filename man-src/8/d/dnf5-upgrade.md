---
title: "dnf5-upgrade(8)"
name: "dnf5-upgrade"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-upgrade/"
description: "dnf5-upgrade – Upgrade Command"
---

<p>dnf5-upgrade – Upgrade Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 upgrade [options] [&lt;package-spec-NPFB&gt;|@&lt;group-spec&gt;|@&lt;environment-spec&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upgrade</b> command in <b>DNF5</b> is used for upgrading installed packages, groups or environments to newer available version.</p>
<p>Since groups and environments are not versioned the upgrade basically means a synchronization with the currently available definition. In addition group upgrade also upgrades all packages the group contains and environment upgrade also upgrades all groups the environment contains.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--minimal</b></b></dt> 
<dd> <pre>Upgrade packages only to the lowest available versions that fix advisories of type bugfix, enhancement, security, or
newpackage. In case that any option limiting advisories is used it upgrades packages only to the lowest versions
that fix advisories matching selected advisory properties</pre>  </dd> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not possible to upgrade. All remaining packages will be upgraded.</pre>  </dd> 
<dt><b><b>--allow-downgrade</b></b></dt> 
<dd> <pre>Enable downgrade of dependencies when resolving the requested operation.</pre>  </dd> 
<dt><b><b>--no-allow-downgrade</b></b></dt> 
<dd> <pre>Disable downgrade of dependencies when resolving the requested operation.</pre>  </dd> 
<dt><b><b>--destdir=&lt;path&gt;</b></b></dt> 
<dd> <pre>Set directory used for downloading packages to. Default location is to the current working directory.
Automatically sets the <b>downloadonly</b> option.</pre>  </dd>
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
<dd> <pre>Only download packages for transaction.</pre>  </dd>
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
</dl><dl> 
<dt><b><b>--advisories=ADVISORY_NAME,...</b></b></dt> 
<dd> <pre>Include content contained in advisories with specified name.
This is a list option.
Expected values are advisory IDs, e.g. <i>FEDORA-2201-123</i>.
Any transaction command (install, upgrade) will fail with an error if there is no existing advisory in the list; this can be bypassed by using the --skip-unavailable switch.</pre>  </dd>
</dl><dl> 
<dt><b><b>--advisory-severities=ADVISORY_SEVERITY,...</b></b></dt> 
<dd> <pre>Include content contained in advisories with specified severity.
This is a list option.
Accepted values are: <i>critical</i>, <i>important</i>, <i>moderate</i>, <i>low</i>, <i>none</i>.</pre>  </dd>
</dl><dl> 
<dt><b><b>--bzs=BUGZILLA_ID,...</b></b></dt> 
<dd> <pre>Include content contained in advisories that fix a ticket of the given Bugzilla ID.
This is a list option.
Expected values are numeric IDs, e.g. <i>123123</i>.
Any transaction command (install, upgrade) will fail with an error if there is no advisory fixing the given ticket; this can be bypassed by using the --skip-unavailable switch.</pre>  </dd>
</dl><dl> 
<dt><b><b>--cves=CVE_ID,...</b></b></dt> 
<dd> <pre>Include content contained in advisories that fix a ticket of the given CVE (Common Vulnerabilities and Exposures) ID.
This is a list option.
Expected values are string IDs in CVE format, e.g. <i>CVE-2201-0123</i>.
Any transaction command (install, upgrade) will fail with an error if there is no advisory fixing the given ticket; this can be bypassed by using the --skip-unavailable switch.</pre>  </dd>
</dl><dl> 
<dt><b><b>--security</b></b></dt> 
<dd> <pre>Include content contained in security advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--bugfix</b></b></dt> 
<dd> <pre>Include content contained in bugfix advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--enhancement</b></b></dt> 
<dd> <pre>Include content contained in enhancement advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--newpackage</b></b></dt> 
<dd> <pre>Include content contained in newpackage advisories.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 upgrade</b></b></dt> 
<dd> <pre>Upgrade all installed packages to the newest available version.</pre>  </dd> 
<dt><b><b>dnf5 upgrade tito</b></b></dt> 
<dd> <pre>Upgrade the <b>tito</b> package.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-advisory(8)</b>, Advisory command
<b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
