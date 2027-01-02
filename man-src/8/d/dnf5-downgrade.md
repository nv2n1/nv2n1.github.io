---
title: "dnf5-downgrade(8)"
name: "dnf5-downgrade"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-downgrade/"
description: "dnf5-downgrade – Downgrade Command"
---

<p>dnf5-downgrade – Downgrade Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 downgrade [options] &lt;package-spec-NPFB&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>downgrade</b> command in <b>DNF5</b> is used to downgrade each package specified in <b>package-spec-NPFB</b> list to the highest installable version of all known lower versions if possible. When the version is explicitly given in the argument and it is lower than the version of the installed package then it downgrades to this one.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing packages that are causing problems from the transaction.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not possible to downgrade. All remaining packages will be downgraded.</pre>  </dd> 
<dt><b><b>--allow-downgrade</b></b></dt> 
<dd> <pre>Enable downgrade of dependencies when resolving the requested operation.</pre>  </dd> 
<dt><b><b>--no-allow-downgrade</b></b></dt> 
<dd> <pre>Disable downgrade of dependencies when resolving the requested operation.</pre>  </dd>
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
<dt><b><b>dnf5 downgrade nano-0:6.0-2.fc36</b></b></dt> 
<dd> <pre>Downgrade the <b>nano</b> package to the given version.</pre>  </dd> 
<dt><b><b>dnf5 downgrade gcc glibc --allowerasing</b></b></dt> 
<dd> <pre>Downgrade <b>gcc</b>, <b>glibc</b> packages and allow removing of installed packages when needed.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
