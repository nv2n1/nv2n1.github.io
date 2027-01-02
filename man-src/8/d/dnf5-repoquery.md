---
title: "dnf5-repoquery(8)"
name: "dnf5-repoquery"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-repoquery/"
description: "dnf5-repoquery – Repoquery Command"
---

<p>dnf5-repoquery – Repoquery Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 repoquery [options] [&lt;package-spec-NIF&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>repoquery</b> command in <b>DNF5</b> is used for querying packages by matching various input criteria from the user. Arguments defined in <b>spec</b> list are used as <b>&lt;package-file-spec&gt;</b>.</p> <h2>OPTIONS</h2> <dl> 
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
<dt><b><b>--arch=ARCH,...</b></b></dt> 
<dd> <pre>Limit to packages of these architectures.
This is a list option.</pre>  </dd> 
<dt><b><b>--available</b></b></dt> 
<dd> <pre>Query available packages.
This is the default behavior.
Can be combined with <b>--installed</b> to query both installed and available packages.</pre>  </dd>
</dl><dl> 
<dt><b><b>--bugfix</b></b></dt> 
<dd> <pre>Include content contained in bugfix advisories.</pre>  </dd>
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
<dt><b><b>--disable-modular-filtering</b></b></dt> 
<dd> <pre>Include packages of inactive module streams.</pre>  </dd> 
<dt><b><b>--duplicates</b></b></dt> 
<dd> <pre>Limit to installed duplicate packages (i.e. more package versions for  the  same  name and architecture).
Installonly packages are excluded from this set.</pre>  </dd>
</dl><dl> 
<dt><b><b>--enhancement</b></b></dt> 
<dd> <pre>Include content contained in enhancement advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--exactdeps</b></b></dt> 
<dd> <pre>Limit to packages that require &lt;capability&gt; specified by --whatrequires or --whatdepends.
This option is stackable with --whatrequires or --whatdepends only.</pre>  </dd> 
<dt><b><b>--extras</b></b></dt> 
<dd> <pre>Limit to installed packages that are not present in any available repository.</pre>  </dd> 
<dt><b><b>-f, --file=FILE,...</b></b></dt> 
<dd> <pre>Limit to packages that own these files.
This is a list option.</pre>  </dd> 
<dt><b><b>--installed</b></b></dt> 
<dd> <pre>Query installed packages.
Can be combined with <b>--available</b> to query both installed and available packages.</pre>  </dd>
</dl><dl> 
<dt><b><b>--installed-from-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Filters installed packages by the ID of the repository they were installed from.</pre>  </dd>
</dl><dl> 
<dt><b><b>--installonly</b></b></dt> 
<dd> <pre>Limit to installed installonly packages.</pre>  </dd> 
<dt><b><b>--latest-limit=N</b></b></dt> 
<dd> <pre>Limit to N latest packages for a given name.arch (or all except N latest if N is negative).</pre>  </dd> 
<dt><b><b>--leaves</b></b></dt> 
<dd> <pre>Limit to groups of installed packages not required by other installed packages.</pre>  </dd>
</dl><dl> 
<dt><b><b>--newpackage</b></b></dt> 
<dd> <pre>Include content contained in newpackage advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--providers-of=PACKAGE_ATTRIBUTE</b></b></dt> 
<dd> <pre>After filtering is finished get selected attribute of packages and output packages that provide it.
The outputted packages are limited by <b>--available</b>, <b>--installed</b> and <b>--arch</b> options.
Supports: conflicts, depends, enhances, obsoletes, provides, recommends, requires, requires_pre, suggests, supplements.</pre>  </dd> 
<dt><b><b>--recent</b></b></dt> 
<dd> <pre>Limit to only recently changed packages.</pre>  </dd> 
<dt><b><b>--recursive</b></b></dt> 
<dd> <pre>This option is stackable with --whatrequires or --providers-of=requires only.
When used with --whatrequires: it extends the output with packages that require anything provided by outputted packages.
When used with --providers-of=requires: it extends the output with packages that provide anything required by outputted packages.
It repeats the output extension as long as new packages are being added.
The added packages are limited by <b>--available</b>, <b>--installed</b> and <b>--arch</b> options.</pre>  </dd>
</dl><dl> 
<dt><b><b>--security</b></b></dt> 
<dd> <pre>Include content contained in security advisories.</pre>  </dd>
</dl><dl> 
<dt><b><b>--srpm</b></b></dt> 
<dd> <pre>After filtering is finished use packages' corresponding source RPMs for output.
Enables source repositories.</pre>  </dd> 
<dt><b><b>--unneeded</b></b></dt> 
<dd> <pre>Limit to unneeded installed packages (i.e. packages that were installed as dependencies but are no longer needed).
This switch lists packages that are going to be removed after executing the <i>autoremove</i> command.</pre>  </dd> 
<dt><b><b>--upgrades</b></b></dt> 
<dd> <pre>Limit to available packages that provide an upgrade for some already installed package.</pre>  </dd> 
<dt><b><b>--userinstalled</b></b></dt> 
<dd> <pre>Limit to packages that are not installed as dependencies or weak dependencies.
This means limit to packages that were installed at the user request or indirectly as a part of a module profile or comps group. Additionally it returns packages with unknown reason.
The result may be influenced by the &quot;exclude&quot; option in the configuration file.
To get an exact reason of the installation, use <b>--queryformat '%{name} %{reason}\n'</b> option.</pre>  </dd> 
<dt><b><b>--whatconflicts=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that conflict with any of &lt;capabilities&gt;.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatdepends=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that require, enhance, recommend, suggest or supplement any of &lt;capabilities&gt;.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatenhances=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that enhance any of &lt;capabilities&gt;. Use --whatdepends if you want to list all depending packages.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatobsoletes=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that obsolete any of &lt;capabilities&gt;.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatprovides=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that provide any of &lt;capabilities&gt;. Capabilities specifying a file provide are also matched against file provides.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatrecommends=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that recommend any of &lt;capabilities&gt;. Use --whatdepends if you want to list all depending packages.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatrequires=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that require any of &lt;capabilities&gt;. Use --whatdepends if you want to list all depending packages.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatsuggests=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that suggest any of &lt;capabilities&gt;. Use --whatdepends if you want to list all depending packages.
This is a list option.</pre>  </dd> 
<dt><b><b>--whatsupplements=CAPABILITY,...</b></b></dt> 
<dd> <pre>Limit to packages that supplement any of &lt;capabilities&gt;. Use --whatdepends if you want to list all depending packages.
This is a list option.</pre>  </dd>
</dl><h2>FORMATTING OPTIONS</h2>
<p>Set what information is displayed about each package. The following are mutually exclusive, i.e. at most one can be specified. If no formatting option is given, selected packages are displayed in <b>&quot;%{full_nevra}&quot;</b> queryformat.</p> <dl> 
<dt><b><b>--conflicts</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{conflicts}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--depends</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{depends}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--enhances</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{enhances}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--files</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{files}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--obsoletes</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{obsoletes}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--provides</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{provides}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--recommends</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{recommends}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--requires</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{requires}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--requires-pre</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{requires_pre}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--sourcerpm</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{sourcerpm}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--suggests</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{suggests}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--supplements</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{supplements}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>--location</b></b></dt> 
<dd> <pre>Like <b>--qf &quot;%{location}&quot;</b> but deduplicated and sorted per line.</pre>  </dd> 
<dt><b><b>-i, --info</b></b></dt> 
<dd> <pre>Show detailed information about the package.</pre>  </dd> 
<dt><b><b>--changelogs</b></b></dt> 
<dd> <pre>Print the package changelogs.</pre>  </dd> 
<dt><b><b>--querytags</b></b></dt> 
<dd> <pre>Display available tags for --queryformat.</pre>  </dd> 
<dt><b><b>--queryformat=&lt;format&gt;</b></b></dt> 
<dd> <pre>Display format for packages. The <b>&lt;format&gt;</b> string can contain tags (<b>%{&lt;tag&gt;}</b>) which are replaced with corresponding attributes of the package.
Default is <b>&quot;%{full_nevra}&quot;</b>. The <b>&lt;format&gt;</b> string is expanded and deduplicated for each package.
* <b>arch</b> - Display architecture of the package.
* <b>buildtime</b> - Display buildtime of the package in Unix time.
* <b>conflicts</b> - Display capabilities that the package conflicts with. Separated by new lines.
* <b>debug_name</b> - Display name of debuginfo package of the package.
* <b>depends</b> - Display capabilities that the package depends on, enhances, recommends, suggests or supplements. Separated by new lines.
* <b>description</b> - Display description of the package.
* <b>downloadsize</b> - Display download size of the package.
* <b>enhances</b> - Display capabilities enhanced by the package. Separated by new lines.
* <b>epoch</b> - Display epoch of the package.
* <b>evr</b> - Display epoch:version-release of the package. Epoch 0 is omitted.
* <b>files</b> - Show files in the package. Separated by new lines.
* <b>from_repo</b> - Display id of repository the package is installed from. Empty for not installed packages.
* <b>full_nevra</b> - Display name-epoch:version-release.arch of the package. Even epoch 0 is included.
* <b>group</b> - Display group of the package. This is not Comps group.
* <b>location</b> - Display location of the package.
* <b>installsize</b> - Display install size of the package.
* <b>installtime</b> - Display install time of the package.
* <b>license</b> - Display license of the package.
* <b>name</b> - Display name of the package.
* <b>obsoletes</b> - Display capabilities obsoleted by the package. Separated by new lines.
* <b>packager</b> - Display packager of the package.
* <b>prereq_ignoreinst</b> - Display safe to remove requires_pre requirements of an installed package. Empty for not installed packages. Separated by new lines.
* <b>provides</b> - Display capabilities provided by the package. Separated by new lines.
* <b>reason</b> - Display reason why the packages was installed.
* <b>recommends</b> - Display capabilities recommended by the package. Separated by new lines.
* <b>regular_requires</b> - Display capabilities required by the package without its <b>%pre</b>, <b>%post</b>, <b>%preun</b> and <b>%postun</b> requirements. Separated by new lines.
* <b>release</b> - Display release of the package.
* <b>repoid</b> - Display id of repository the package is in.
* <b>reponame</b> - Display name of repository the package is in.
* <b>requires</b> - Display capabilities required by the package (combines regular_requires and requires_pre).
* <b>requires_pre</b> - For an installed package display capabilities that it depends on to run its <b>%pre</b>, <b>%post</b>, <b>%preun</b> and <b>%postun</b> scripts. For not installed package display just <b>%pre</b> and <b>$post</b> requirements. Separated by new lines.
* <b>source_debug_name</b> - Display name of debuginfo package for source package of the package.
* <b>source_name</b> - Display source RPM name of the package.
* <b>sourcerpm</b> - Display source RPM of the package.
* <b>suggests</b> - Display capabilities suggested by the package. Separated by new lines.
* <b>summary</b> - Display summary of the package.
* <b>supplements</b> - Display capabilities supplemented by the package. Separated by new lines.
* <b>url</b> - Display url of the package.
* <b>vendor</b> - Display vendor of the package.
* <b>version</b> - Display version of the package.
The <b>&lt;format&gt;</b> string can also contain <b>\n</b> which will be replaced with a newline character on the output.</pre>  </dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 repoquery /etc/koji.conf</b></b></dt> 
<dd> <pre>List packages which provide the given file.</pre>  </dd> 
<dt><b><b>dnf5 repoquery *http*</b></b></dt> 
<dd> <pre>List packages containing the <b>http</b> inside their name.</pre>  </dd> 
<dt><b><b>dnf5 repoquery --installed --security</b></b></dt> 
<dd> <pre>List installed packages included in any security advisories.</pre>  </dd>
</dl><h2>SEE ALSO</h2> <pre><b>dnf5-advisory(8)</b>, Advisory command
<b>dnf5-leaves(8)</b>, Leaves command
<b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
