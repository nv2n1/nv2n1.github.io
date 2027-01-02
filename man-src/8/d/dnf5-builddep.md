---
title: "dnf5-builddep(8)"
name: "dnf5-builddep"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-builddep/"
description: "dnf5-builddep – Builddep Command"
---

<p>dnf5-builddep – Builddep Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 builddep [options] [&lt;package&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Install missing dependencies for building an RPM package.</p>
<p><b>Warning:</b></p> <p>Build dependencies in a source package (i.e. src.rpm) might be different than you would expect because dependencies were evaluated according macros set on the package build host.</p><p><b>Warning:</b></p> <p>Because build dependency information is only available in source packages, the <b>dnf5 builddep</b> command ignores <i>enabled=0</i> on the source repositories matching the naming convention.</p><h2>OPTIONS</h2> <dl> 
<dt><b><b>-D &quot;macro expr&quot;, --define=&quot;macro expr&quot;</b></b></dt> 
<dd> <pre>Define a rpm macro. Set the value &quot;expr&quot; to the macro &quot;macro&quot; when parsing spec files. Does not apply for source rpm files.</pre>  </dd> 
<dt><b><b>--with=OPTION, --without=OPTION</b></b></dt> 
<dd> <pre>Enable or disable conditional build OPTION when parsing spec files. Does not apply for source rpm files.</pre>  </dd> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd> <pre>Allow removing of installed packages to resolve any potential dependency problems.</pre>  </dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd> <pre>Allow skipping packages that are not possible to downgrade. All remaining packages will be downgraded.</pre>  </dd> 
<dt><b><b>--allow-downgrade</b></b></dt> 
<dd> <pre>Enable downgrade of dependencies when resolving the requested operation.</pre>  </dd> 
<dt><b><b>--no-allow-downgrade</b></b></dt> 
<dd> <pre>Disable downgrade of dependencies when resolving the requested operation.</pre>  </dd>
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
<dt><b><b>--spec</b></b></dt> 
<dd> <pre>Treat command line arguments following this option as spec files.</pre>  </dd> 
<dt><b><b>--srpm</b></b></dt> 
<dd> <pre>Treat command line arguments following this option as source rpms.</pre>  </dd>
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
</dl><h2>ARGUMENTS</h2> <dl> 
<dt><b><b>&lt;package&gt;</b></b></dt> 
<dd> <pre>Either path to .src.rpm, .nosrc.rpm or .spec file or package available in a repository.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf builddep foobar.spec</b></b></dt> 
<dd> <pre>Install the needed build requirements, defined in the foobar.spec file.</pre>  </dd> 
<dt><b><b>dnf builddep foobar-1.0-1.src.rpm</b></b></dt> 
<dd> <pre>Install the needed build requirements, defined in the foobar-1.0-1.src.rpm file.</pre>  </dd> 
<dt><b><b>dnf builddep foobar-1.0-1</b></b></dt> 
<dd> <pre>Look up foobar-1.0-1 in enabled repositories and install build requirements for its source rpm.</pre>  </dd> 
<dt><b><b>dnf builddep -D 'scl python27' python-foobar.spec</b></b></dt> 
<dd> <pre>Install the needed build requirements for the python27 SCL version of python-foobar.</pre>  </dd> 
<dt><b><b>dnf builddep --without=selinux foobar.spec</b></b></dt> 
<dd> <pre>Install the needed build requirements except those for optional SELinux support.</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
