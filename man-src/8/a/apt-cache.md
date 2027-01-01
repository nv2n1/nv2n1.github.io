---
title: "apt-cache(8)"
name: "apt-cache"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-cache/"
description: "apt-cache – query the APT cache"
---

<p>apt-cache – query the APT cache</p> <h2>SYNOPSIS</h2>
<pre><code>apt-cache [-agipns] [-o=config_string] [-c=config_file] {gencaches | showpkg pkg... | showsrc pkg... | stats | dump | dumpavail | unmet | search regex... | show pkg [{=pkg_version_number | /target_release}]... | depends pkg [{=pkg_version_number | /target_release}]... | rdepends pkg [{=pkg_version_number | /target_release}]... | pkgnames [prefix] | dotty pkg [{=pkg_version_number | /target_release}]... | xvcg pkg [{=pkg_version_number | /target_release}]... | policy [pkg...] | madison pkg... | {-v | --version} | {-h | --help}}</code></pre><h2>DESCRIPTION</h2>
<p><b>apt-cache</b> performs a variety of operations on APT's package cache. <b>apt-cache</b> does not manipulate the state of the system but does provide operations to search and generate interesting output from the package metadata. The metadata is acquired and updated via the 'update' command of e.g. <b>apt-get</b>, so that it can be outdated if the last update is too long ago, but in exchange <b>apt-cache</b> works independently of the availability of the configured sources (e.g. offline).</p>
<p>Unless the <b>-h</b>, or <b>--help</b> option is given, one of the commands below must be present.</p>
<p><b>gencaches</b></p>
<p>gencaches creates APT's package cache. This is done implicitly by all commands needing this cache if it is missing or outdated.</p>
<p><b>showpkg</b> <b></b><i>pkg</i><b>...</b></p>
<p>showpkg displays information about the packages listed on the command line. Remaining arguments are package names. The available versions and reverse dependencies of each package listed are listed, as well as forward dependencies for each version. Forward (normal) dependencies are those packages upon which the package in question depends; reverse dependencies are those packages that depend upon the package in question. Thus, forward dependencies must be satisfied for a package, but reverse dependencies need not be. For instance, <b>apt-cache showpkg libreadline2</b> would produce output similar to the following:</p> <pre>Package: libreadline2
Versions: 2.1-12(/var/state/apt/lists/foo_Packages),
Reverse Depends: 
  libreadlineg2,libreadline2
  libreadline2-altdev,libreadline2
Dependencies:
2.1-12 - libc5 (2 5.4.0-0) ncurses3.0 (0 (null))
Provides:
2.1-12 - 
Reverse Provides: </pre>
<p>Thus it may be seen that libreadline2, version 2.1-12, depends on libc5 and ncurses3.0 which must be installed for libreadline2 to work. In turn, libreadlineg2 and libreadline2-altdev depend on libreadline2. If libreadline2 is installed, libc5 and ncurses3.0 (and ldso) must also be installed; libreadlineg2 and libreadline2-altdev do not have to be installed. For the specific meaning of the remainder of the output it is best to consult the apt source code.</p>
<p><b>stats</b></p>
<p>stats displays some statistics about the cache. No further arguments are expected. Statistics reported are:</p>
<p>•Total package names is the number of package names found in the cache.</p>

<p>•Normal packages is the number of regular, ordinary package names; these are packages that bear a one-to-one correspondence between their names and the names used by other packages for them in dependencies. The majority of packages fall into this category.</p>

<p>•Pure virtual packages is the number of packages that exist only as a virtual package name; that is, packages only &quot;provide&quot; the virtual package name, and no package actually uses the name. For instance, &quot;mail-transport-agent&quot; in the Debian system is a pure virtual package; several packages provide &quot;mail-transport-agent&quot;, but there is no package named &quot;mail-transport-agent&quot;.</p>

<p>•Single virtual packages is the number of packages with only one package providing a particular virtual package. For example, in the Debian system, &quot;X11-text-viewer&quot; is a virtual package, but only one package, xless, provides &quot;X11-text-viewer&quot;.</p>

<p>•Mixed virtual packages is the number of packages that either provide a particular virtual package or have the virtual package name as the package name. For instance, in the Debian system, &quot;debconf&quot; is both an actual package, and provided by the debconf-tiny package.</p>

<p>•Missing is the number of package names that were referenced in a dependency but were not provided by any package. Missing packages may be an evidence if a full distribution is not accessed, or if a package (real or virtual) has been dropped from the distribution. Usually they are referenced from Conflicts or Breaks statements.</p>

<p>•Total distinct versions is the number of package versions found in the cache. If more than one distribution is being accessed (for instance, &quot;stable&quot; and &quot;unstable&quot;), this value can be considerably larger than the number of total package names.</p>

<p>•Total dependencies is the number of dependency relationships claimed by all of the packages in the cache.</p>
 <p><b>showsrc</b> <b></b><i>pkg</i><b>...</b></p>
<p>showsrc displays all the source package records that match the given package names. All versions are shown, as well as all records that declare the name to be a binary package. Use <b>--only-source</b> to display only source package names.</p>
<p><b>dump</b></p>
<p>dump shows a short listing of every package in the cache. It is primarily for debugging.</p>
<p><b>dumpavail</b></p>
<p>dumpavail prints out an available list to stdout. This is suitable for use with <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) and is used by the <b><a href="/docs/linux/man/1-dselect/">dselect</a></b>(1) method.</p>
<p><b>unmet</b></p>
<p>unmet displays a summary of all unmet dependencies in the package cache.</p>
<p><b>show</b> <b></b><i>pkg</i><b>...</b></p>
<p>show performs a function similar to <b>dpkg --print-avail</b>; it displays the package records for the named packages.</p>
<p><b>search</b> <b></b><i>regex</i><b>...</b></p>
<p>search performs a full text search on all available package lists for the POSIX regex pattern given, see <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7). It searches the package names and the descriptions for an occurrence of the regular expression and prints out the package name and the short description, including virtual package names. If <b>--full</b> is given then output identical to show is produced for each matched package, and if <b>--names-only</b> is given then the long description is not searched, only the package name and provided packages are.</p><p>Separate arguments can be used to specify multiple search patterns that are and'ed together.</p> <p><b>depends</b> <b></b><i>pkg</i><b>...</b></p>
<p>depends shows a listing of each dependency a package has and all the possible other packages that can fulfill that dependency.</p>
<p><b>rdepends</b> <b></b><i>pkg</i><b>...</b></p>
<p>rdepends shows a listing of each reverse dependency a package has.</p>
<p><b>pkgnames</b> [<i>prefix</i>]</p>
<p>This command prints the name of each package APT knows. The optional argument is a prefix match to filter the name list. The output is suitable for use in a shell tab complete function and the output is generated extremely quickly. This command is best used with the <b>--generate</b> option.</p><p>Note that a package which APT knows of is not necessarily available to download, installable or installed, e.g. virtual packages are also listed in the generated list.</p> <p><b>dotty</b> <b></b><i>pkg</i><b>...</b></p>
<p>dotty takes a list of packages on the command line and generates output suitable for use by dotty from the <b>GraphViz</b>[1] package. The result will be a set of nodes and edges representing the relationships between the packages. By default the given packages will trace out all dependent packages; this can produce a very large graph. To limit the output to only the packages listed on the command line, set the APT::Cache::GivenOnly option.</p><p>The resulting nodes will have several shapes; normal packages are boxes, pure virtual packages are triangles, mixed virtual packages are diamonds, missing packages are hexagons. Orange boxes mean recursion was stopped (leaf packages), blue lines are pre-depends, green lines are conflicts.</p>
<p>Caution, dotty cannot graph larger sets of packages.</p> <p><b>xvcg</b> <b></b><i>pkg</i><b>...</b></p>
<p>The same as dotty, only for xvcg from the <b>VCG tool</b>[2].</p>
<p><b>policy</b> [<i>pkg</i>...]</p>
<p>policy is meant to help debug issues relating to the preferences file. With no arguments it will print out the priorities of each source. Otherwise it prints out detailed information about the priority selection of the named package.</p>
<p><b>madison</b> <b></b><i>pkg</i><b>...</b></p>
<p>apt-cache's madison command attempts to mimic the output format and a subset of the functionality of the Debian archive management tool, madison. It displays available versions of a package in a tabular format. Unlike the original madison, it can only display information for the architecture for which APT has retrieved package lists (APT::Architecture).</p> <h2>OPTIONS</h2>
<p>All command line options may be set using the configuration file, the descriptions indicate the configuration option to set. For boolean options you can override the config file by using something like <b>-f-</b>,<b>--no-f</b>, <b>-f=no</b> or several other variations.</p>
<p><b>-p</b>, <b>--pkg-cache</b></p>
<p>Select the file to store the package cache. The package cache is the primary cache used by all operations. Configuration Item: Dir::Cache::pkgcache.</p>
<p><b>-s</b>, <b>--src-cache</b></p>
<p>Select the file to store the source cache. The source is used only by gencaches and it stores a parsed version of the package information from remote sources. When building the package cache the source cache is used to avoid reparsing all of the package files. Configuration Item: Dir::Cache::srcpkgcache.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet; produces output suitable for logging, omitting progress indicators. More q's will produce more quietness up to a maximum of 2. You can also use <b>-q=#</b> to set the quietness level, overriding the configuration file. Configuration Item: quiet.</p>
<p><b>-i</b>, <b>--important</b></p>
<p>Print only important dependencies; for use with unmet and depends. Causes only Depends and Pre-Depends relations to be printed. Configuration Item: APT::Cache::Important.</p>
<p><b>--no-pre-depends</b>, <b>--no-depends</b>, <b>--no-recommends</b>, <b>--no-suggests</b>, <b>--no-conflicts</b>, <b>--no-breaks</b>, <b>--no-replaces</b>, <b>--no-enhances</b></p>
<p>Per default the <b>depends</b> and <b>rdepends</b> print all dependencies. This can be tweaked with these flags which will omit the specified dependency type. Configuration Item: APT::Cache::Show<i>DependencyType</i> e.g. APT::Cache::ShowRecommends.</p>
<p><b>--implicit</b></p>
<p>Per default <b>depends</b> and <b>rdepends</b> print only dependencies explicitly expressed in the metadata. With this flag it will also show dependencies implicitly added based on the encountered data. A Conflicts: foo e.g. expresses implicitly that this package also conflicts with the package foo from any other architecture. Configuration Item: APT::Cache::ShowImplicit.</p>
<p><b>-f</b>, <b>--full</b></p>
<p>Print full package records when searching. Configuration Item: APT::Cache::ShowFull.</p>
<p><b>-a</b>, <b>--all-versions</b></p>
<p>Print full records for all available versions. This is the default; to turn it off, use <b>--no-all-versions</b>. If <b>--no-all-versions</b> is specified, only the candidate version will be displayed (the one which would be selected for installation). This option is only applicable to the show command. Configuration Item: APT::Cache::AllVersions.</p>
<p><b>-g</b>, <b>--generate</b></p>
<p>Perform automatic package cache regeneration, rather than use the cache as it is. This is the default; to turn it off, use <b>--no-generate</b>. Configuration Item: APT::Cache::Generate.</p>
<p><b>--names-only</b>, <b>-n</b></p>
<p>Only search on the package and provided package names, not the long descriptions. Configuration Item: APT::Cache::NamesOnly.</p>
<p><b>--all-names</b></p>
<p>Make pkgnames print all names, including virtual packages and missing dependencies. Configuration Item: APT::Cache::AllNames.</p>
<p><b>--recurse</b></p>
<p>Make depends and rdepends recursive so that all packages mentioned are printed once. Configuration Item: APT::Cache::RecurseDepends.</p>
<p><b>--installed</b></p>
<p>Limit the output of depends and rdepends to packages which are currently installed. Configuration Item: APT::Cache::Installed.</p>
<p><b>--with-source</b> <b></b><i>filename</i></p>
<p>Adds the given file as a source for metadata. Can be repeated to add multiple files. Supported are currently *.deb, *.dsc, *.changes, Sources and Packages files as well as source package directories. Files are matched based on their name only, not their content!</p><p>Sources and Packages can be compressed in any format apt supports as long as they have the correct extension. If you need to store multiple of these files in one directory you can prefix a name of your choice with the last character being an underscore (&quot;_&quot;). Example: my.example_Packages.xz</p>
<p>Note that these sources are treated as trusted (see <b><a href="/docs/linux/man/8-apt-secure/">apt-secure</a></b>(8)). Configuration Item: APT::Sources::With.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Show a short usage summary.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the program version.</p>
<p><b>--audit</b></p>
<p>Show audit (and notice) messages. This overrides the quiet option, but only for notice messages, not progress ones.</p>
<p><b>-c</b>, <b>--config-file</b></p>
<p>Configuration File; Specify a configuration file to use. The program will read the default configuration file and then this configuration file. If configuration settings need to be set before the default configuration files are parsed specify a file with the <b>APT_CONFIG</b> environment variable. See <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for syntax information.</p>
<p><b>-o</b>, <b>--option</b></p>
<p>Set a Configuration Option; This will set an arbitrary configuration option. The syntax is <b>-o Foo::Bar=bar</b>. <b>-o</b> and <b>--option</b> can be used multiple times to set different options.</p>
<p><b>--cli-version</b></p>
<p>Requests a specific CLI version. This is a pattern that takes a MAJOR.MINOR version. You may omit the MINOR version, in which case the latest supported minor level will be used.</p><p>Version tracks are presented as follows: The version 3.2 has equivalent versions 0.32, 1.22, and 2.12, implementing new features for their specified major versions.</p>
<p>A special case is the X.9 version pattern: A version like 2.9 is followed by 3.0, but 2.10 follows directly on 2.8; given that we use odd version numbers as development series (2.9 is the 3.0 development series).</p>
<p>This feature has been introduced in APT 3.1.10, and replaces the binary-specific configuration. You may use the <b>APT::Version</b> to similar effect on older binaries, for example, use <b>-o APT::Version=2</b> to make <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) behave like the 2.x series.</p>
<p>The default value is the current APT version for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and 0.(10 * major + minor) for the classic commands. The 0.X series is soft-deprecated and the other commands will roll over to the 2.x series in the future.</p> <p><b>--no-color</b>, <b>--color</b></p>
<p>Turn colors on or off. Colors are on by default on supported terminals for <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8) and can also be disabled using the <b>NO_COLOR</b> or <b>APT_NO_COLOR</b> environment variables, or further configured by the <b>APT::Color</b> configuration option and scope, see <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5) for information on that.</p> <h2>FILES</h2>
<p>/etc/apt/sources.list</p>
<p>Locations to fetch packages from. Configuration Item: Dir::Etc::SourceList.</p>
<p>/etc/apt/sources.list.d/</p>
<p>File fragments for locations to fetch packages from. Configuration Item: Dir::Etc::SourceParts.</p>
<p>/var/lib/apt/lists/</p>
<p>Storage area for state information for each package resource specified in <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) Configuration Item: Dir::State::Lists.</p>
<p>/var/lib/apt/lists/partial/</p>
<p>Storage area for state information in transit. Configuration Item: Dir::State::Lists (partial will be implicitly appended)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5), <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8), <b><a href="/docs/linux/man/7-apt-patterns/">apt-patterns</a></b>(7)</p> <h2>DIAGNOSTICS</h2>
<p><b>apt-cache</b> returns zero on normal operation, decimal 100 on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[3]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>GraphViz</dd>
</dl>
<p>https://graphviz.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>VCG tool</dd>
</dl>
<p>https://www.rw.cdl.uni-saarland.de/people/sander/private/html/gsvcg1.html</p>
<dl> 
<dt> 3.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
