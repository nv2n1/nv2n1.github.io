---
title: "germinate(1)"
name: "germinate"
section: "1"
letter: "g"
url: "/docs/linux/man/1-germinate/"
description: "germinate – expand dependencies in a list of seed packages"
---

<p><code>germinate</code> – expand dependencies in a list of seed packages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>germinate</code></td> <td>[<code>-v</code>] [<code>-S</code> <var>source</var>] [<code>-s</code> <var>dist</var>] [<code>-m</code> <var>mirror</var>] [<code>-d</code> <var>dist</var>,...] [<code>-a</code> <var>arch</var>] [<code>-c</code> <var>component</var>,...] [<code>--vcs</code>={<code>auto</code>|<code>bzr</code>|<code>git</code>}] [<code>--no-rdepends</code>] [<code>--no-installer</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>germinate</code> is a program to help with the maintenance of large software distributions. It takes a list of seed packages and a mirror of the distribution, and produces outputs with the seed packages and their dependencies and build-dependencies expanded out in full.</p> <h3>Seeds</h3>
<p>The contents of the Ubuntu distribution, and others, are managed by means of <i>seeds</i>. At their simplest, these are lists of packages which are considered important to have in the main component of the distribution, without explicitly listing all their dependencies and build-dependencies.</p>
<p>Seed lists are typically divided up by category: a <code>base</code> or <code>minimal</code> seed might list the core set of packages required to make the system run at all, while a <code>desktop</code> seed might list the set of packages installed as part of a default desktop installation. <code>germinate</code> takes these seeds, adds their dependency trees, and produces an <i>output</i> for each seed which contains a dependency-expanded list of package names. These outputs may be handed on to archive maintenance or CD-building tools.</p>
<p>Some seeds may <i>inherit</i> from other seeds: they rely on those seeds to be installed. For example, a <code>desktop</code> seed will typically inherit from a <code>minimal</code> seed. <code>germinate</code> understands these inheritance relationships. If a package in the <code>desktop</code> seed depends on ‘foo’, but ‘foo’ is already part of the <code>minimal</code> seed or dependency list, then ‘foo’ will not be added to the <code>desktop</code> output.</p>
<p>Seeds are stored in text files downloaded from a given URL. Lines not beginning with ‘ * ’ (wiki-style list markup) are ignored.</p>
<p>Seed entries may simply consist of a package name, or may include any of the following special syntax:</p>
<dl> 
<dt>%</dt> 
<dd>Seed entries beginning with ‘%’ expand to all binaries from the given source package.</dd> 
<dt>...|...</dt> 
<dd>Seed entries may list alternatives to the seeded package to allow metapackages to list them, and users to use those alternatives without having to remove the metapackages.</dd> 
<dt>[...]</dt> 
<dd>Seed entries may be followed with ‘ [<var>arch1</var> <var>arch2 ...</var>]’ to indicate that they should only be used on the given architectures, or with ‘ [!<var>arch1</var> !<var>arch2 ...</var>]’ to indicate that they should not be used on the given architectures.</dd> 
<dt>(...)</dt> 
<dd>Seed entries in parentheses indicate that the seed should be treated as a recommendation of metapackages generated from this seed, rather than as a dependency.</dd> 
<dt>!</dt> 
<dd>Seed entries beginning with ‘!’ cause the given package to be blocklisted from the given seed and any seeds from which it inherits; this may be followed by ‘%’ as above to blocklist all binaries from the given source package. Note that this may result in uninstallable packages whose dependencies have been blocklisted, so use this feature sparingly. The purpose of a blocklist is to make it obvious when a package that is not supposed to be installed ends up in <code>germinate</code>'s output, so that package relationships can be fixed to stop that happening. It is not intended for the purpose of working around buggy package relationships, and attempts to do so will not work because <code>apt</code> has no way to know about blocklist entries in seeds.</dd> 
<dt>snap:name</dt> 
<dd>Seed entries beginning with ‘snap:’ are <i>snap</i> packages. These are different from <i>deb</i> packages in that they do not have (build-)dependencies, cannot be recommended, and do not end up in any resulting metapackages. (If you try to recommend a snap package, it will be ignored completely.) Snaps specified in seeds will be output in a <i>.snaps</i> file named after the corresponding seed, as software processing the output of <code>germinate</code> will typically need to treat snaps differently from debs. <code>germinate</code> will not check remotely to see if a given snap is available, therefore seeds are expected to explicitly list all architectures a snap is to be seeded on. ‘snap:’ entries can also be suffixed with &quot;/classic&quot; to indicate that the snaps need to be installed with classic confinement on end-user systems.</dd> 
<dt>key: value</dt> 
<dd>Some seeds also contain headers at the top of the file, in “key: value” format. For the most part, these are not parsed by <code>germinate</code> itself. The Ubuntu <code>tasksel</code> package uses keys beginning with ‘Task-’ to define fields of similar names in its .desc files. germinate-update-metapackage(1) uses some of these headers to reduce the need for fragile configuration; see its documentation for further details.</dd>
</dl>
<p>A STRUCTURE file alongside the seeds lists their inheritance relationships. It may also include lines beginning with ‘include’, causing other collections of seeds to be included as if they were part of the collection currently being germinated, or lines beginning with ‘feature’, which set flags for the processing of seeds. Features may also be set on a per-seed basis using lines beginning with ‘ * Feature:’ in the seed file.</p>
<p>The following flags are currently defined:</p>
<dl> 
<dt>follow-build-depends</dt> 
<dd>Follow Build-Depends fields. This flag is only recognised in individual seed files, not in STRUCTURE.</dd> 
<dt>follow-build-depends-all</dt> 
<dd>Follow Build-Depends fields for Architecture: all packages. This has no effect if <code>no-follow-build-depends</code> is set.</dd> 
<dt>follow-recommends</dt> 
<dd>Treat Recommends fields as if they were Depends.</dd> 
<dt>no-follow-build-depends</dt> 
<dd>Do not follow Build-Depends fields.</dd> 
<dt>no-follow-build-depends-all</dt> 
<dd>Do not follow Build-Depends fields for Architecture: all packages, even though Build-Depends are followed for other packages.</dd> 
<dt>no-follow-recommends</dt> 
<dd>Do not treat Recommends fields as if they were Depends. This flag is only recognised in individual seed files, not in STRUCTURE.</dd>
</dl> <h3>Build-dependencies and ‘supported’</h3>
<p>There is typically no need for a default desktop installation to contain all the compilers and development libraries needed to build itself from source; if nothing else, it would consume much more space. Nevertheless, it is normally a requirement for the maintainers of a distribution to support all the packages necessary to build that distribution.</p>
<p><code>germinate</code> therefore does not add all the packages that result from following build-dependencies of seed packages and of their dependencies (the “build-dependency tree”) to every output, unless they are also in the seed or in the dependency list. Instead, it adds them to the output for the last seed in the STRUCTURE file, conventionally called <code>supported</code>.</p>
<p>Like any other seed, the supported seed may contain its own list of packages. It is common to provide support for many software packages which are not in the default installation, such as debugging libraries, optimised kernels, alternative language support, and the like.</p> <h3>Outputs</h3>
<p>The output files are named after the seed to which they correspond. An additional output file is needed for supported, namely ‘supported+build-depends’, which contains the supported list and the build-depends lists of the other seeds all joined together. An ‘all’ output is produced to represent the entire archive.</p>
<p>Some other files are produced for occasional use by experts. See the README file for full details on these.</p> <h2>OPTIONS</h2>
<dl> 
<dt><code>-v</code>, <code>--verbose</code></dt> 
<dd>Be more verbose when processing seeds.</dd> 
<dt><code>-S</code>, <code>--seed-source</code> <var>source</var>,...</dt> 
<dd>Fetch seeds from the specified sources. The default is https://ubuntu-archive-team.ubuntu.com/seeds/, or http://bazaar.launchpad.net/~ubuntu-core-dev/ubuntu-seeds/ if the <code>--vcs</code>=bzr option is used, or git://git.launchpad.net/~ubuntu-core-dev/ubuntu-seeds/+git/ if the <code>--vcs</code>=git option is used. You may use file:// URLs here to fetch seeds from the local file system; for example, if your seeds are stored in /home/username/seeds/debian.unstable, then you would use the options <code>-S</code> <var>file:///home/username/seeds/</var> <code>-s</code> <var>debian.unstable</var>.</dd> 
<dt><code>-s</code>, <code>--seed-dist</code> <var>dist</var></dt> 
<dd>Fetch seeds for distribution <var>dist</var>. The default is <code>ubuntu.resolute</code>. <p>When fetching seeds from git, the part after the rightmost ‘.’ character, if any, is treated as the branch name to check out; this rather strange style is for backward compatibility.</p> </dd> 
<dt><code>-m</code>, <code>--mirror</code> <var>mirror</var></dt> 
<dd>Get package lists from <var>mirror</var>. The default is http://archive.ubuntu.com/ubuntu/. May be supplied multiple times; the newest version of each package across all archives will win.</dd> 
<dt><code>--source-mirror</code> <var>mirror</var></dt> 
<dd>Get source package lists from <var>mirror</var>. The default is to use package lists mirrors. May be supplied multiple times; the newest version of each source package across all archives will win.</dd> 
<dt><code>-d</code>, <code>--dist</code> <var>dist</var>,...</dt> 
<dd>Operate on the specified distributions. The default is <code>resolute</code>. Listing multiple distributions may be useful, for example, when examining both a released distribution and its security updates.</dd> 
<dt><code>-a</code>, <code>--arch</code> <var>arch</var></dt> 
<dd>Operate on architecture <var>arch</var>. The default is <code>amd64</code>.</dd> 
<dt><code>-c</code>, <code>--components</code> <var>component</var>,...</dt> 
<dd>Operate on the specified components. The default is <code>main</code>.</dd> 
<dt><code>-C</code>, <code>--apt-config</code> <var>conf</var></dt> 
<dd>Use apt with APT_CONFIG set to the supplied value to find the package and source indices to operate on. Overrides any values passed for <code>--mirror</code>, <code>--source-mirror</code>, <code>--dist</code>, <code>-or</code> <code>--components</code>.</dd> 
<dt><code>--vcs</code>={<code>auto</code>|<code>bzr</code>|<code>git</code>}</dt> 
<dd>Check out seeds from a version control system rather than fetching them directly from a URL. Requires <code>bzr</code> or <code>git</code>, as appropriate, to be installed. For <code>bzr</code>, use the branch found at <var>seed-source</var>/<var>seed-dist</var>; for <code>git</code>, remove the part after the rightmost ‘.’ character of <var>seed-dist</var> and use it as the branch name to check out from <var>seed-source</var>/<var>remainder-of-seed-dist</var>. For <code>auto</code>, guess the version control system to use from <var>seed-source</var> (trying both in ambiguous cases) and then proceed as above.</dd> 
<dt><code>--bzr</code></dt> 
<dd>Check out seeds from the <code>bzr</code> branch found at <var>seed-source</var>/<var>seed-dist</var> rather than fetching them directly from a URL. Requires <code>bzr</code> to be installed. This option is deprecated and is retained for backward compatibility; use <code>--vcs</code>=bzr instead.</dd> 
<dt><code>--no-rdepends</code></dt> 
<dd>Disable reverse-dependency calculations. These calculations cause a large number of small files to be written out in the rdepends/ directory, and may take some time.</dd> 
<dt><code>--no-installer</code></dt> 
<dd>Do not consider debian-installer udeb packages. While generally not the desired outcome, sometimes you might wish to omit consideration of installer packages when processing your seeds, perhaps if sending the output directly to the package manager on an already-installed system.</dd> 
<dt><code>--seed-packages</code> <var>parent</var>/<var>pkg</var>,...</dt> 
<dd>Treat each <var>pkg</var> as a seed by itself, inheriting from <var>parent</var> (i.e. assuming that all packages in the <var>parent</var> seed are already installed while calculating the additional dependencies of <var>pkg</var>). This allows the use of <code>germinate</code> to calculate the dependencies of individual extra packages. For example, <code>--seed-packages</code> <var>desktop</var>/<var>epiphany-browser</var> will create an epiphany-browser output file listing the additional packages that need to be installed over and above the <var>desktop</var> seed in order to install <var>epiphany-browser</var>.</dd> 
<dt><code>--always-follow-build-depends</code></dt> 
<dd>Always follow Build-Depends in all seeds, regardless of seed feature flags.</dd>
</dl> <h2>BUGS</h2>
<p>The wiki-style markup in seeds was inherited from an early implementation, and is a wart.</p>
<p><code>germinate</code> can sometimes be confused by complicated situations involving the order in which it encounters dependencies on virtual packages. Explicit entries in seeds may be required to work around this.</p>
<p>Handling of installer packages (udebs) is complicated, poorly documented, and doesn't always work quite right: in particular, packages aren't demoted to the supported seed when they should be.</p> <h2>AUTHORS</h2>
<p>Scott James Remnant ⟨scott@canonical.com⟩ <br/> Colin Watson ⟨cjwatson@canonical.com⟩</p>
<p><code>germinate</code> is copyright © 2004, 2005, 2006, 2007, 2008 Canonical Ltd. See the GNU General Public License version 2 or later for copying conditions. A copy of the GNU General Public License is available in /usr/share/common-licenses/GPL.</p>
