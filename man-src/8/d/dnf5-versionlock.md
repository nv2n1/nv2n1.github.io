---
title: "dnf5-versionlock(8)"
name: "dnf5-versionlock"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-versionlock/"
description: "dnf5-versionlock – Versionlock Command"
---

<p>dnf5-versionlock – Versionlock Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 versionlock &lt;subcommand&gt; &lt;package-spec-N&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>versionlock</b> command in <b>DNF5</b> takes a set of names and versions for packages and excludes all other versions of those packages. This allows you to protect packages from being updated by newer versions. Alternately, it accepts a specific package version to exclude from updates, e.g. for when it's necessary to skip a specific release of a package that has known issues.</p>
<p>The plugin will walk each entry of the versionlock file, and exclude any package of given name that doesn't match conditions listed within the file. This is basically the same as using <i>dnf5 --exclude</i> for the package name itself (as you cannot exclude installed packages), but dnf will still see the versions you have installed/versionlocked as available so that <i>dnf reinstall</i> will still work.</p>
<p>Note the versionlock command does not apply any excludes in non-transactional operations like <i>repoquery</i>, <i>list</i>, <i>info</i>, etc.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>add</b></b></dt> 
<dd> <pre>Add a versionlock for all available packages matching the spec. It means that only versions of packages represented by <b>package-spec-N</b> are available for transaction operations. The NEVRAs to lock to are first searched among installed packages and then (if none is found) in all currently available packages.</pre>  </dd> 
<dt><b><b>exclude</b></b></dt> 
<dd> <pre>Add an exclude (within versionlock) for the available packages matching the spec. It means that packages represented by <b>package-spec-N</b> will be excluded from transaction operations.</pre>  </dd> 
<dt><b><b>clear</b></b></dt> 
<dd> <pre>Remove all versionlock entries.</pre>  </dd> 
<dt><b><b>delete</b></b></dt> 
<dd> <pre>Remove any matching versionlock entries.</pre>  </dd> 
<dt><b><b>list</b></b></dt> 
<dd> <pre>List the current versionlock entries.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 versionlock add acpi</b></b></dt> 
<dd> <pre>If acpi package is installed, lock it to currently installed version. If it's not installed, lock acpi to any of currently available versions.</pre>  </dd> 
<dt><b><b>dnf5 versionlock list</b></b></dt> 
<dd> <pre>Show current versionlock configuration.</pre>  </dd> 
<dt><b><b>dnf5 versionlock delete acpi</b></b></dt> 
<dd> <pre>Remove any rules for acpi package.</pre>  </dd> 
<dt><b><b>dnf5 versionlock exclude iftop-1.2.3-7.fc38</b></b></dt> 
<dd> <pre>Exclude iftop-1.2.3-7.fc38 release.</pre>  </dd>
</dl><h2>VERSIONLOCK FILE FORMAT</h2>
<p>The versionlock file is a TOML file stored in location <i>/etc/dnf/versionlock.toml</i>. The file must contain the <i>version</i> key, currently supported version is <i>1.0</i>. Then it contains <i>packages</i> - a list of locking entries. Each entry consist of the package name and a list of conditions. The package name specification supports the same glob pattern matching as the shell. All the conditions must be true for a package to match (they are combined using logical AND). All entries are then combined together using logical OR operation.</p> <h3>Example of versionlock file</h3> 
<pre>version = &quot;1.0&quot;
# keep package bash on version 0:5.2.15-5.fc39
[[packages]]
name = &quot;bash&quot;               # name of the package
comment = &quot;description&quot;     # optional description of the entry
[[packages.conditions]]     # conditions for the package &quot;bash&quot;
key = &quot;evr&quot;                 # epoch, evr, and arch keys are supported
comparator = &quot;=&quot;            # &lt;, &lt;=, =, &gt;=, &gt;, and != operators are supported
value = &quot;0:5.2.15-5.fc39&quot;   # pattern to match
# exclude iftop-1.2.3-7.fc38 version (versionlock exclude iftop-1.2.3-7.fc38)
[[packages]]
name = &quot;iftop&quot;
[[packages.conditions]]
key = &quot;evr&quot;
comparator = &quot;!=&quot;
value = &quot;0:1.0-0.31.pre4.fc39&quot;
# keep acpi on major version 3
[[packages]]
name = &quot;acpi&quot;
[[packages.conditions]]
key = &quot;evr&quot;
comparator = &quot;&lt;&quot;
value = &quot;4&quot;
[[packages.conditions]]
key = &quot;evr&quot;
comparator = &quot;&gt;=&quot;
value = &quot;3&quot;
# keep all *nvidia* packages on version 3:570.*
[[packages]]
name = &quot;*nvidia*&quot;
[[packages.conditions]]
key = &quot;evr&quot;
comparator = &quot;&gt;=&quot;
value = &quot;3:570&quot;
[[packages.conditions]]
key = &quot;evr&quot;
comparator = &quot;&lt;&quot;
value = &quot;3:571&quot;
</pre>
<h2>SEE ALSO</h2> <pre><b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
