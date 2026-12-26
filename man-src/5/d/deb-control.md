---
title: "deb-control(5)"
name: "deb-control"
section: "5"
letter: "d"
url: "/docs/linux/man/5-deb-control/"
description: "deb-control – Debian binary package control file format"
---

<p>deb-control – Debian binary package control file format</p> <h2>SYNOPSIS</h2>
<pre><code>DEBIAN/control</code></pre><h2>DESCRIPTION</h2>
<p>Each Debian binary package contains a <b>control</b> file in its <b>control</b> member, and its <b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5) format is a subset of the <b>debian/control</b> template source control file in Debian source packages, see <b><a href="/docs/linux/man/5-deb-src-control/">deb-src-control</a></b>(5).</p>
<p>This file contains a number of fields. Each field begins with a tag, such as <b>Package</b> or <b>Version</b> (case insensitive), followed by a colon, and the body of the field (case sensitive unless stated otherwise). Fields are delimited only by field tags. In other words, field text may be multiple lines in length, but the installation tools will generally join lines when processing the body of the field (except in the case of the <b>Description</b> field, see below).</p> <h2>FIELDS</h2>
<dl> 
<dt><b>Package:</b> <i>package-name</i> (required)</dt> 
<dd>The value of this field determines the package name, and is used to generate file names by most installation tools.</dd> 
<dt><b>Package-Type:</b> <b>deb</b>|<b>udeb</b>|<i>type</i></dt> 
<dd>This field defines the type of the package. <b>udeb</b> is for size-constrained packages used by the debian installer. <b>deb</b> is the default value, it is assumed if the field is absent. More types might be added in the future.</dd> 
<dt><b>Version:</b> <i>version-string</i> (required)</dt> 
<dd>Typically, this is the original package's version number in whatever form the program's author uses. It may also include a Debian revision number (for non-native packages). The exact format and sorting algorithm are described in <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7). <p><b>Note</b>: On some vendors, dpkg has been made to permit native sources with non-native versions, making this incoherent and adding to the confusion of the concept, where in addition this tends to be a trap for accidental mistakes.</p> </dd> 
<dt><b>Maintainer:</b> <i>fullname-email</i> (recommended)</dt> 
<dd>Should be in the format “Joe Bloggs &lt;jbloggs@foo.com&gt;”, and is typically the person who created the package, as opposed to the author of the software that was packaged.</dd> 
<dt><b>Description:</b> <i>short-description</i> (recommended)</dt> 
 
<dt> <i>long-description</i></dt> 
<dd>The format for the package description is a short brief summary on the first line (after the <b>Description</b> field). The following lines should be used as a longer, more detailed description. Each line of the long description must be preceded by a space, and blank lines in the long description must contain a single ‘<b>.</b>’ following the preceding space.</dd> 
<dt><b>Section:</b> <i>section</i></dt> 
<dd>This is a general field that gives the package a category based on the software that it installs. Some common sections are <b>utils</b>, <b>net</b>, <b>mail</b>, <b>text</b>, <b>x11</b>, etc. <p>The accepted values are based on the specific distribution policy.</p> </dd> 
<dt><b>Priority:</b> <i>priority</i></dt> 
<dd>Sets the importance of this package in relation to the system as a whole. The known priorities are <b>required</b>, <b>important</b>, <b>standard</b>, <b>optional</b>, <b>extra</b>, and <b>unknown</b>, but other values can be used as well. <p>How to apply these values depends on the specific distribution policy.</p> </dd> 
<dt><b>Installed-Size:</b> <i>size</i></dt> 
<dd>The approximate total size of the package's installed files, in KiB units. The algorithm to compute the size is described in <b><a href="/docs/linux/man/5-deb-substvars/">deb-substvars</a></b>(5).</dd> 
<dt><b>Protected:</b> <b>yes</b>|<b>no</b></dt> 
<dd>This field is usually only needed when the answer is <b>yes</b>. It denotes a package that is required mostly for proper booting of the system or used for custom system-local meta-packages. <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) or any other installation tool will not allow a <b>Protected</b> package to be removed (at least not without using one of the force options). <p>Supported since dpkg 1.20.1.</p> </dd> 
<dt><b>Essential:</b> <b>yes</b>|<b>no</b></dt> 
<dd>This field is usually only needed when the answer is <b>yes</b>. It denotes a package that is required for the packaging system, for proper operation of the system in general or during boot (although the latter should be converted to <b>Protected</b> field instead). <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1) or any other installation tool will not allow an <b>Essential</b> package to be removed (at least not without using one of the force options).</dd> 
<dt><b>Build-Essential:</b> <b>yes</b>|<b>no</b></dt> 
<dd>This field is usually only needed when the answer is <b>yes</b>, and is commonly injected by the archive software. It denotes a package that is required when building other packages.</dd> 
<dt><b>Architecture:</b> <b>all</b>|<i>arch</i> (required)</dt> 
<dd>The architecture specifies on which type of machine this package runs. <p>Common architectures are <b>amd64</b>, <b>armel</b>, <b>i386</b>, <b>powerpc</b>, etc. Note that the special <b>all</b> value is meant for packages that are architecture independent (such as shell and Perl scripts or documentation).</p> <p><b>Note:</b> Architecture wildcards are not allowed in this context.</p> <p>An architecture name must start with an alphanumeric character (“0-9a-zA-Z”), and then gets followed by alphanumeric and dash (‘-’) characters.</p> </dd> 
<dt><b>Origin:</b> <i>name</i></dt> 
<dd>The name of the distribution this package is originating from.</dd> 
<dt><b>Bugs:</b> <i>url</i></dt> 
<dd>The <i>url</i> of the bug tracking system for this package. The current used format is <i>bts-type</i><b>://</b><i>bts-address</i>, like <b>debbugs://bugs.debian.org</b>.</dd> 
<dt><b>Homepage:</b> <i>url</i></dt> 
<dd>The upstream project home page <i>url</i>.</dd> 
<dt><b>Tag:</b> <i>tag-list</i></dt> 
<dd>List of tags describing the qualities of the package. The description and list of supported tags can be found in the <b>debtags</b> package.</dd> 
<dt><b>Multi-Arch:</b> <b>no</b>|<b>same</b>|<b>foreign</b>|<b>allowed</b></dt> 
<dd>This field is used to indicate how this package should behave on a multi-arch installations.</dd>
</dl> <dl> 
<dt><b>no</b></dt> 
<dd>This value is the default when the field is omitted, in which case adding the field with an explicit <b>no</b> value is generally not needed.</dd> 
<dt><b>same</b></dt> 
<dd>This package is co-installable with itself, but it must not be used to satisfy the dependency of any package of a different architecture from itself.</dd> 
<dt><b>foreign</b></dt> 
<dd>This package is not co-installable with itself, but should be allowed to satisfy a non-arch-qualified dependency of a package of a different arch from itself (if a dependency has an explicit arch-qualifier then the value <b>foreign</b> is ignored).</dd> 
<dt><b>allowed</b></dt> 
<dd>This allows reverse-dependencies to indicate in their <b>Depends</b> field that they accept this package from a foreign architecture by qualifying the package name with <b>:any</b>, but has no effect otherwise.</dd>
</dl> 
<dl> 
<dt><b>Source:</b> <i>source-name</i> [<b>(</b><i>source-version</i><b>)</b>]</dt> 
<dd>The name of the source package that this binary package came from, if it is different than the name of the package itself. If the source version differs from the binary version, then the <i>source-name</i> will be followed by a <i>source-version</i> in parenthesis. This can happen for example on a binary-only non-maintainer upload, or when setting a different binary version via «<b>dpkg-gencontrol -v</b>».</dd> 
<dt><b>Subarchitecture:</b> <i>value</i></dt> 
 
<dt><b>Kernel-Version:</b> <i>value</i></dt> 
 
<dt><b>Installer-Menu-Item:</b> <i>value</i></dt> 
<dd>These fields are used by the debian-installer and are usually not needed. For more details about them, see &lt;https://salsa.debian.org/installer-team/debian-installer/-/raw/master/doc/devel/modules.txt&gt;.</dd> 
<dt><b>Depends:</b> <i>package-list</i></dt> 
<dd>List of packages that are required for this package to provide a non-trivial amount of functionality. The package maintenance software will not allow a package to be installed if the packages listed in its <b>Depends</b> field aren't installed (at least not without using the force options). In an installation, the postinst scripts of packages listed in <b>Depends</b> fields are run before those of the packages which depend on them. On the opposite, in a removal, the prerm script of a package is run before those of the packages listed in its <b>Depends</b> field.</dd> 
<dt><b>Pre-Depends:</b> <i>package-list</i></dt> 
<dd>List of packages that must be installed <b>and</b> configured before this one can be installed. This is usually used in the case where this package requires another package for running its preinst script.</dd> 
<dt><b>Recommends:</b> <i>package-list</i></dt> 
<dd>Lists packages that would be found together with this one in all but unusual installations. The package maintenance software will warn the user if they install a package without those listed in its <b>Recommends</b> field.</dd> 
<dt><b>Suggests:</b> <i>package-list</i></dt> 
<dd>Lists packages that are related to this one and can perhaps enhance its usefulness, but without which installing this package is perfectly reasonable.</dd>
</dl>
<p>The syntax of <b>Depends</b>, <b>Pre-Depends</b>, <b>Recommends</b> and <b>Suggests</b> fields is a list of groups of alternative packages. Each group is a list of packages separated by vertical bar (or “pipe”) symbols, ‘<b>|</b>’. The groups are separated by commas. Commas are to be read as “AND”, and pipes as “OR”, with pipes binding more tightly. Each package name is optionally followed by an architecture qualifier appended after a colon ‘<b>:</b>’, optionally followed by a version number specification in parentheses.</p>
<p>An architecture qualifier name can be a real Debian architecture name (since dpkg 1.16.5) or <b>any</b> (since dpkg 1.16.2). If omitted, the default is the current binary package architecture. A real Debian architecture name will match exactly that architecture for that package name, <b>any</b> will match any architecture for that package name if the package has been marked as <b>Multi-Arch: allowed</b>.</p>
<p>A version number may start with a ‘<b>&gt;&gt;</b>’, in which case any later version will match, and may specify or omit the Debian packaging revision (separated by a hyphen). Accepted version relationships are ‘<b>&gt;&gt;</b>’ for greater than, ‘<b>&lt;&lt;</b>’ for less than, ‘<b>&gt;=</b>’ for greater than or equal to, ‘<b>&lt;=</b>’ for less than or equal to, and ‘<b>=</b>’ for equal to.</p>
<dl> 
<dt><b>Breaks:</b> <i>package-list</i></dt> 
<dd>Lists packages that this one breaks, for example by exposing bugs when the named packages rely on this one. The package maintenance software will not allow broken packages to be configured; generally the resolution is to upgrade the packages named in a <b>Breaks</b> field.</dd> 
<dt><b>Conflicts:</b> <i>package-list</i></dt> 
<dd>Lists packages that conflict with this one, for example by containing files with the same names. The package maintenance software will not allow conflicting packages to be installed at the same time. Two conflicting packages should each include a <b>Conflicts</b> line mentioning the other.</dd> 
<dt><b>Replaces:</b> <i>package-list</i></dt> 
<dd>List of packages files from which this one replaces. This is used for allowing this package to overwrite the files of another package and is usually used with the <b>Conflicts</b> field to force removal of the other package, if this one also has the same files as the conflicted package.</dd>
</dl>
<p>The syntax of <b>Breaks</b>, <b>Conflicts</b> and <b>Replaces</b> is a list of package names, separated by commas (and optional whitespace). In the <b>Breaks</b> and <b>Conflicts</b> fields, the comma should be read as “OR”. An optional architecture qualifier can also be appended to the package name with the same syntax as above, but the default is <b>any</b> instead of the binary package architecture. An optional version can also be given with the same syntax as above for the <b>Breaks</b>, <b>Conflicts</b> and <b>Replaces</b> fields.</p>
<dl> 
<dt><b>Enhances:</b> <i>package-list</i></dt> 
<dd>This is a list of packages that this one enhances. It is similar to <b>Suggests</b> but in the opposite direction.</dd> 
<dt><b>Provides:</b> <i>package-list</i></dt> 
<dd>This is a list of virtual packages that this one provides. Usually this is used in the case of several packages all providing the same service. For example, sendmail and exim can serve as a mail server, so they provide a common package (“mail-transport-agent”) on which other packages can depend. This will allow sendmail or exim to serve as a valid option to satisfy the dependency. This prevents the packages that depend on a mail server from having to know the package names for all of them, and using ‘<b>|</b>’ to separate the list.</dd>
</dl>
<p>The syntax of <b>Provides</b> is a list of package names, separated by commas (and optional whitespace). An optional architecture qualifier can also be appended to the package name with the same syntax as above. If omitted, the default is the current binary package architecture. An optional exact (equal to) version can also be given with the same syntax as above (honored since dpkg 1.17.11).</p>
<dl> 
<dt><b>Built-Using:</b> <i>package-list</i></dt> 
<dd>This dependency field lists extra source packages that were used during the build of this binary package, for license compliance purposes. This is an indication to the archive maintenance software that these extra source packages must be kept whilst this binary package is maintained. This field must be a comma-separated list of source package names with strict ‘<b>=</b>’ version relationships enclosed within parenthesis. Note that the archive maintenance software is likely to refuse to accept an upload which declares a <b>Built-Using</b> relationship which cannot be satisfied within the archive.</dd> 
<dt><b>Static-Built-Using:</b> <i>package-list</i></dt> 
<dd>This dependency field lists extra source packages that were used during the build of this binary package, for static building purposes (for example linking against static libraries, builds for source-centered languages such as Go or Rust, usage of header-only C/C++ libraries, injecting data blobs into code, etc.). This is useful to track whether this package might need to be rebuilt when source packages listed here have been updated, for example due to security updates. This field must be a comma-separated list of source package names with strict ‘<b>=</b>’ version relationships enclosed within parenthesis. <p>Supported since dpkg 1.21.3.</p> </dd> 
<dt><b>Built-For-Profiles:</b> <i>profile-list</i> (obsolete)</dt> 
<dd>This field used to specify a whitespace separated list of build profiles that this binary packages was built with (since dpkg 1.17.2 until 1.18.18). The information previously found in this field can now be found in the <b>.buildinfo</b> file, which supersedes it.</dd> 
<dt><b>Auto-Built-Package:</b> <i>reason-list</i></dt> 
<dd>This field specifies a whitespace separated list of reasons why this package was auto-generated. Binary packages marked with this field will not appear in the <i>debian/control</i> template source control file. The only currently used reason is <b>debug-symbols</b>.</dd> 
<dt><b>Build-Ids:</b> <i>elf-build-id-list</i></dt> 
<dd>This field specifies a whitespace separated list of ELF build-ids. These are unique identifiers for semantically identical ELF objects, for each of these within the package. <p>The format or the way to compute each build-id is not defined by design.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<pre> Package: grep
 Version: 3.11-3
 Essential: yes
 Priority: required
 Section: utils
 Maintainer: Anibal Monsalve Salazar &lt;anibal@debian.org&gt;
 Architecture: sparc
 Multi-Arch: foreign
 Pre-Depends: libc6 (&gt;= 2.34), libpcre2-8-0 (&gt;= 10.32)
 Provides: rgrep
 Conflicts: rgrep
 Installed-Size. 1267
 Homepage: https://www.gnu.org/software/grep/
 Description: GNU grep, egrep and fgrep
  The GNU family of grep utilities may be the &quot;fastest grep in the west&quot;.
  GNU grep is based on a fast lazy-state deterministic matcher (about
  twice as fast as stock Unix egrep) hybridized with a Boyer-Moore-Gosper
  search for a fixed string that eliminates impossible text from being
  considered by the full regexp matcher without necessarily having to
  look at every character. The result is typically many times faster
  than Unix grep or egrep. (Regular expressions containing backreferencing
  will run more slowly, however).
</pre> <h2>BUGS</h2>
<p>The <b>Build-Ids</b> field uses a rather generic name out of its original context within an ELF object, which serves a very specific purpose and executable format.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-deb822/">deb822</a></b>(5), <b><a href="/docs/linux/man/5-deb-src-control/">deb-src-control</a></b>(5), <b><a href="/docs/linux/man/5-deb/">deb</a></b>(5), <b><a href="/docs/linux/man/7-deb-version/">deb-version</a></b>(7), <b>debtags</b>(1), <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/1-dpkg-deb/">dpkg-deb</a></b>(1).</p>
