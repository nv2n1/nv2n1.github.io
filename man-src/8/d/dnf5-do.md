---
title: "dnf5-do(8)"
name: "dnf5-do"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-do/"
description: "dnf5-do – Do Command"
---

<p>dnf5-do – Do Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 do [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>do</b> command is a universal command for package management in DNF5. It allows a user to define multiple actions (<b>install</b>, <b>remove</b>, <b>upgrade</b>, <b>downgrade</b>, and <b>reinstall</b>).</p>
<p>Unlike a series of specific commands (<b>install</b>, <b>remove</b>, <b>upgrade</b>, <b>downgrade</b>, and <b>reinstall</b>), the <b>do</b> command handles all requested actions together and performs them in a single transaction. This simplifies complex operations and makes them more efficient.</p>
<p>Another difference is that the <b>do</b> command allows for the explicit specification of object types in the transaction: <b>package</b>, <b>group</b>, or <b>auto</b>. For the <b>group</b> type, it is possible to specify whether a group ID or a group name is used. By default, the <b>auto</b> type is active. In this mode, the <b>do</b> command behaves like other commands, inferring the object's type from its specification. For example, if a specification starts with the <b>@</b> character, it is treated as a group ID or a module.</p>
<p>Individual actions and object types are specified by options and are combinable.</p>
<p>Other options have the same meaning and use as with the commands (<b>install</b>, <b>remove</b>, <b>upgrade</b>, <b>downgrade</b>, and <b>reinstall</b>). The exceptions are the <b>--installed-from-repo</b> and <b>--from-repo</b> options. While they have the same meaning, they only apply to the packages that follow them on the command line. Additionally, they can be repeated with different values.</p> <h2>OPTIONS</h2> <dl> 
<dt><b><b>--action</b></b></dt> 
<dd> <pre>Action to be done on the following items.</pre>  <p>This is a mandatory option that must precede the transaction's items (objects). The do command needs this information to know which action to perform on the specified items. Supports: <b>install</b>, <b>remove</b>, <b>upgrade</b>, <b>downgrade</b>, <b>reinstall</b>.</p> </dd> 
<dt><b><b>--type</b></b></dt> 
<dd> <pre>Type of the following items.</pre>  <p>Supports: <b>auto</b>, <b>package</b>, <b>group</b>. <b>auto</b> is the default until the <b>type</b> option is used.</p> </dd> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd> <pre>Resolve any dependency problems by removing packages that are causing problems from the transaction.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not available in repositories. All available packages will be installed.</pre>  </dd> 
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
<dt><b><b>--offline</b></b></dt> 
<dd> <pre>Store the transaction to be performed offline. See <b>dnf5-offline(8)</b>, Offline command.</pre>  </dd> 
<dt><b><b>--transient</b></b></dt> 
<dd>Applicable only on bootc (bootable containers) systems. Perform transactions using a transient overlay which will be lost on the next reboot. See also the persistence configuration option.</dd>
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
<dt><b><b>dnf5 do --action=install tito</b></b></dt> 
<dd>Install the <b>tito</b> package.</dd> 
<dt><b><b>dnf5 do --action=remove sddm-wayland-plasma --action=install sddm-x11</b></b></dt> 
<dd>Replace package <b>sddm-wayland-plasma</b> with <b>sddm-x11</b>.</dd> 
<dt><b><b>dnf5 do --action=install --type=group id=office 'name=Games and Entertainment' --type=package iftop --action=remove atop</b></b></dt> 
<dd>Install the <b>office</b> group (by ID), the <b>Games and Entertainment</b> group (by name), and the <b>iftop</b> package, and remove the <b>atop</b> package.</dd> 
<dt><b><b>dnf5 do --action=install pkg --from-repo=myrepo1 pkg1 --from-repo=myrepo2 pkg2 --action=remove --installed-from-repo=compromised_repo '*'</b></b></dt> 
<dd>Install the <b>pkg</b> package from any enabled repository, as well as package <b>pkg1</b> from the <b>myrepo1</b> repository and package <b>pkg2</b> from the <b>myrepo2</b> repository. Dependencies for these packages are installed from any enabled repository. Additionally, remove all packages installed from the <b>compromised_repo</b>.</dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-install(8)</b>, Install command
<b>dnf5-remove(8)</b>, Remove command
<b>dnf5-upgrade(8)</b>, Upgrade command
<b>dnf5-downgrade(8)</b>, Downgrade command
<b>dnf5-reinstall(8)</b>, Reinstall command
<b>dnf5-advisory(8)</b>, Advisory command
<b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
