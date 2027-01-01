---
title: "rpmverify(8)"
name: "rpmverify"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpmverify/"
description: "rpm – RPM Package Manager"
---

<p>rpm – RPM Package Manager</p> <h2>SYNOPSIS</h2>
<h3>Querying and verifying packages</h3><p>rpm {-q|--query} [select-options] [query-options] [PACKAGE_FILE ...] [PACKAGE_NAME ...]</p><p>rpm {-V|--verify} [select-options] [verify-options] [PACKAGE_NAME ...]</p><h3>Installing, upgrading and removing packages</h3><p>rpm {-i|--install} [transaction-options] [install-options] PACKAGE_FILE ...</p><p>rpm {-U|--upgrade} [transaction-options] [install-options] PACKAGE_FILE ...</p><p>rpm {-F|--freshen} [transaction-options] [install-options] PACKAGE_FILE ...</p><p>rpm --reinstall [transaction-options] [install-options] PACKAGE_FILE ...</p><p>rpm --restore [transaction-options] [select-options] PACKAGE_NAME ...</p><p>rpm {-e|--erase} [transaction-options] [erase-options] PACKAGE_NAME ...</p><h3>Misc operations</h3><p>rpm --querytags</p><p>See rpm-common(8) for operations common to all rpm executables.</p><h2>DESCRIPTION</h2>
<p><b>rpm</b> is a powerful <b>Package Manager</b>, which can be used to build, install, query, verify, update, and erase individual software packages. A <b>package</b> consists of an archive of files and meta-data used to install and erase the archive files. The meta-data includes helper scripts, file attributes, and descriptive information about the package. <b>Packages</b> come in two varieties: binary packages, used to encapsulate software to be installed, and source packages, containing the source code and recipe necessary to produce binary packages.</p> <h2>OPERATIONS</h2> <h3>Querying and verifying packages</h3>
<p><b>-V</b>, <b>--verify</b></p>
<p>Verify package(s), comparing information about the installed files in the package with information about the files taken from the package metadata stored in the <b>rpm</b> database. Among other things, verifying compares the size, digest, permissions, type, owner and group of each file. Any discrepancies are displayed.</p><p><b>-q</b>, <b>--query</b></p><p>Query package files or installed package(s).</p> <h3>Installing, upgrading and removing packages</h3>
<p><b>-i</b>, <b>--install</b></p>
<p>Install new package(s) without considering upgrade scenarios. This is considered special usage, normally installations should be done with <b>--upgrade</b>.</p>
<p><b>-U</b>, <b>--upgrade</b></p>
<p>Install or upgrade package(s) to a newer version. Old and/or obsoleted package(s) are removed after the new package is installed.</p>
<p><b>-F</b>, <b>--freshen</b></p>
<p>Upgrade package(s), but only ones for which an earlier version is installed.</p>
<p><b>--reinstall</b></p>
<p>Reinstall previously installed package(s).</p>
<p><b>--restore</b></p>
<p>Restore file metadata such as timestamp, owner, group, permissions and capabilities of files of installed package(s).</p>
<p><b>-e</b>, <b>--erase</b></p>
<p>Erase installed packages.</p> <h3>Misc operations</h3>
<p><b>--querytags</b></p>
<p>Dump known querytags. Useful with the <b>--queryformat</b> option.</p> <h3>Obsolete compatibility aliases</h3>
<p>These are obsolete <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3) aliases for backwards compatibility only, and their use is discouraged.</p>
<p><b>--initdb</b>, <b>--rebuilddb</b>, <b>--verifydb</b></p>
<p>See <b><a href="/docs/linux/man/8-rpmdb/">rpmdb</a></b>(8).</p>
<p><b>--addsign</b>, <b>--delsign</b>, <b>--resign</b></p>
<p>See <b><a href="/docs/linux/man/1-rpmsign/">rpmsign</a></b>(1).</p>
<p><b>-K</b>, <b>--checksig</b>, <b>--import</b></p>
<p>See <b><a href="/docs/linux/man/8-rpmkeys/">rpmkeys</a></b>(8).</p>
<p><b>--specfile</b></p>
<p>See <b><a href="/docs/linux/man/1-rpmspec/">rpmspec</a></b>(1).</p>
<p>See <b>rpm-common</b>(8) for the operations common to all rpm executables.</p> <h2>ARGUMENTS</h2>
<p><i>PACKAGE_FILE</i></p>
<p>Either an <b>rpm</b> package or an <b>rpm-manifest</b>(5) file. May also be specified as an <b>ftp</b> or <b>http</b> URL, in which case the package will be downloaded before being installed. See <b>FTP/HTTP OPTIONS</b> for information on <b>rpm</b>'s <b>ftp</b> and <b>http</b> client support.</p>
<p><i>PACKAGE_NAME</i></p>
<p>Installed package named <i>PACKAGE_NAME</i>. To specify the package more precisely the package name may be followed by the version or version and release both separated by a dash or an architecture name separated by a dot. See the output of <b>rpm -qa</b> or <b>rpm -qp</b> <i>PACKAGE_FILE</i> as an example.</p> <h2>OPTIONS</h2>
<p>See <b>rpm-common</b>(8) for the options common to all operations.</p> <h2>INSTALL AND UPGRADE OPTIONS</h2>
<p><b>--allfiles</b></p>
<p>Installs or upgrades all the <b>missingok</b> files in the package, regardless if they exist.</p>
<p><b>--badreloc</b></p>
<p>Used with <b>--relocate</b>, permit relocations on all file paths, not just those <i>OLDPATH</i>'s included in the binary package relocation hint(s).</p>
<p><b>--excludepath</b> <i>OLDPATH</i></p>
<p>Don't install files whose name begins with <i>OLDPATH</i>.</p>
<p><b>--excludeartifacts</b></p>
<p>Don't install any files which are marked as artifacts, such as build-id links.</p>
<p><b>--excludeconfigs</b>, <b>--noconfigs</b></p>
<p>Do not install configuration files.</p>
<p><b>--excludedocs</b></p>
<p>Don't install any files which are marked as documentation (which includes man pages and texinfo documents).</p>
<p><b>--force</b></p>
<p>Same as using <b>--replacepkgs</b>, <b>--replacefiles</b>, and <b>--oldpackage</b>.</p>
<p><b>--ignoresize</b></p>
<p>Don't check mount filesystems for sufficient disk space before installing this package.</p>
<p><b>--ignorearch</b></p>
<p>Allow installation or upgrading even if the architectures of the binary package and host don't match.</p>
<p><b>--ignoreos</b></p>
<p>Allow installation or upgrading even if the operating systems of the binary package and host don't match.</p>
<p><b>--includedocs</b></p>
<p>Install documentation files. This is the default behavior.</p>
<p><b>--nocontexts</b></p>
<p>Don't set SELinux contexts for files and scriptlets. Only effective if <b>rpm-plugin-selinux</b>(8) is installed and active.</p>
<p><b>--nocaps</b></p>
<p>Don't set file capabilities.</p>
<p><b>--noverify</b></p>
<p>Don't perform verify package files prior to installation.</p>
<p><b>--nosysusers</b></p>
<p>Don't create <b>rpm-sysusers</b>(7) from packages</p>
<p><b>--oldpackage</b></p>
<p>Allow an upgrade to replace a newer package with an older one.</p>
<p><b>--prefix</b> <i>NEWPATH</i></p>
<p>For relocatable binary packages, translate all file paths that start with the installation prefix in the package relocation hint(s) to <i>NEWPATH</i>.</p>
<p><b>--relocate</b> <i>OLDPATH</i>=<i>NEWPATH</i></p>
<p>For relocatable binary packages, translate all file paths that start with <i>OLDPATH</i> in the package relocation hint(s) to <i>NEWPATH</i>. This option can be used repeatedly if several <i>OLDPATH</i>'s in the package are to be relocated.</p>
<p><b>--replacefiles</b></p>
<p>Install the packages even if they replace files from other, already installed, packages.</p>
<p><b>--replacepkgs</b></p>
<p>Install the packages even if some of them are already installed on this system.</p> <h2>ERASE OPTIONS</h2>
<p><b>--allmatches</b></p>
<p>Remove all versions of the package which match <i>PACKAGE_NAME</i>. Normally an error is issued if <i>PACKAGE_NAME</i> matches multiple packages.</p> <h2>TRANSACTION OPTIONS</h2>
<p>The transaction options are common to <b>--install</b>, <b>--upgrade</b>, <b>--reinstall</b> and <b>--erase</b> operations.</p>
<p><b>--deploops</b></p>
<p>Print dependency loops as warnings.</p>
<p><b>-h</b>, <b>--hash</b></p>
<p>Print 50 hash marks as the package archive is unpacked. Use with <b>-v</b>|<b>--verbose</b> for a nicer display.</p>
<p><b>--justdb</b></p>
<p>Update only the database, not the filesystem.</p>
<p><b>--nodb</b></p>
<p>Update only the filesystem, not the database.</p>
<p><b>--nodeps</b></p>
<p>Don't check dependencies before uninstalling the packages.</p>
<p><b>--noorder</b></p>
<p>Don't reorder the packages for an install. The list of packages would normally be reordered to satisfy dependencies.</p>
<p><b>--noplugins</b></p>
<p>Do not load and execute plugins.</p>
<p><b>--noscripts</b></p>
<p>Disables execution of package scriptlets. Equivalent to</p><p><b>--nopre</b> <b>--nopost</b> <b>--nopreun</b> <b>--nopostun</b> <b>--nopretrans</b> <b>--noposttrans</b> <b>--nopreuntrans</b> <b>--nopostuntrans</b></p> <p><b>--nopre</b> <b>--nopost</b> <b>--nopreun</b> <b>--nopostun</b> <b>--nopretrans</b> <b>--noposttrans</b> <b>--nopreuntrans</b> <b>--nopostuntrans</b></p>
<p>Don't execute the scriptlets of the named type.</p>
<p><b>--notriggers</b></p>
<p>Disable execution of package triggers. Equivalent to</p><p><b>--notriggerprein</b> <b>--notriggerin</b> <b>--notriggerun</b> <b>--notriggerpostun</b></p> <p><b>--notriggerin</b> <b>--notriggerun</b> <b>--notriggerprein</b> <b>--notriggerpostun</b></p>
<p>Disable execution of the trigger scriptlets of the named type.</p>
<p><b>--percent</b></p>
<p>Print percentages as files are unpacked from the package archive. This is intended to make <b>rpm</b> easy to run from other tools.</p>
<p><b>--test</b></p>
<p>Don't really execute anything, just go through the motions. Useful in conjunction with the <b>-vv</b> option for debugging.</p> <h2>QUERY OPTIONS</h2>
<p><b>--qf</b> <i>QUERYFMT</i>, <b>--queryformat</b> <i>QUERYFMT</i></p>
<p>Output format of each queried package, as described by <b>rpm-queryformat</b>(7). If omitted, uses the format defined by <b>%_query_all_fmt</b> in <b>rpm-config</b>(5).</p>
<p>There are three subsets of options for querying: package selection, file selection and information selection.</p> <h2>PACKAGE SELECTION OPTIONS</h2>
<p><b>-a</b>, <b>--all</b> [<i>SELECTOR</i> ...]</p>
<p>Query all installed packages.</p><p>Optional <i>SELECTOR</i>'s in the form of tag=pattern can be provided to narrow the selection, for example name=&quot;b*&quot; to query packages whose name starts with &quot;b&quot;.</p> <p><b>--dupes</b></p>
<p>List duplicated packages.</p>
<p><b>-f</b>, <b>--file</b> <i>FILE</i></p>
<p>Query package owning installed <i>FILE</i>.</p>
<p><b>--filecaps</b></p>
<p>List filenames with POSIX1.e capabilities.</p>
<p><b>--fileclass</b></p>
<p>List filenames with their classes (libmagic classification).</p>
<p><b>--filecolor</b></p>
<p>List filenames with their colors (0 for noarch, 1 for 32bit, 2 for 64 bit).</p>
<p><b>--fileprovide</b></p>
<p>List filenames with their provides.</p>
<p><b>--filerequire</b></p>
<p>List filenames with their requires.</p>
<p><b>-g</b>, <b>--group</b> <i>GROUP</i></p>
<p>Query packages with the group of <i>GROUP</i>.</p>
<p><b>--noglob</b></p>
<p>Do not glob arguments when installing package files.</p>
<p><b>--nomanifest</b></p>
<p>Don't process non-package files as <b>rpm-manifest</b>(5) files.</p>
<p><b>-p</b>, <b>--package</b> <i>PACKAGE_FILE</i></p>
<p>Query an (uninstalled) package <i>PACKAGE_FILE</i>.</p>
<p><b>--path</b> <i>PATH</i></p>
<p>Query package(s) owning <i>PATH</i>, whether the file is installed or not. Multiple packages may own a <i>PATH</i>, but the file is only owned by the package installed last.</p>
<p><b>--querybynumber</b> <i>HDRNUM</i></p>
<p>Query the <i>HDRNUM</i> database entry directly; this is useful only for debugging.</p>
<p><b>--specfile</b> <i>SPECFILE</i></p>
<p>Obsolete, use <b><a href="/docs/linux/man/1-rpmspec/">rpmspec</a></b>(1) instead.</p>
<p><b>--tid</b> <i>TID</i></p>
<p>Query package(s) that have a given <i>TID</i> transaction identifier. A UNIX timestamp is currently used as a transaction identifier. All package(s) installed or erased within a single transaction have a common identifier.</p>
<p><b>--triggeredby</b> <i>PACKAGE_NAME</i></p>
<p>Query packages that are triggered by package(s) <i>PACKAGE_NAME</i>.</p>
<p><b>--whatobsoletes</b> <i>CAPABILITY</i></p>
<p>Query all packages that obsolete <i>CAPABILITY</i> for proper functioning.</p>
<p><b>--whatprovides</b> <i>CAPABILITY</i></p>
<p>Query all packages that provide the <i>CAPABILITY</i> capability.</p>
<p><b>--whatrequires</b> <i>CAPABILITY</i></p>
<p>Query all packages that require <i>CAPABILITY</i> for proper functioning.</p>
<p><b>--whatconflicts</b> <i>CAPABILITY</i></p>
<p>Query all packages that conflict with <i>CAPABILITY</i>.</p>
<p><b>--whatrecommends</b> <i>CAPABILITY</i></p>
<p>Query all packages that recommend <i>CAPABILITY</i>.</p>
<p><b>--whatsuggests</b> <i>CAPABILITY</i></p>
<p>Query all packages that suggest <i>CAPABILITY</i>.</p>
<p><b>--whatsupplements</b> <i>CAPABILITY</i></p>
<p>Query all packages that supplement <i>CAPABILITY</i>.</p>
<p><b>--whatenhances</b> <i>CAPABILITY</i></p>
<p>Query all packages that enhance <i>CAPABILITY</i>.</p> <h2>PACKAGE QUERY OPTIONS</h2>
<p><b>--changelog</b></p>
<p>Display change information for the package.</p>
<p><b>--changes</b></p>
<p>Display change information for the package with full timestamps.</p>
<p><b>--conflicts</b></p>
<p>List capabilities this package conflicts with.</p>
<p><b>--dump</b></p>
<p>Dump file information as follows (implies <b>-l</b>):</p><p>path size mtime digest mode owner group isconfig isdoc rdev symlink</p> <p><b>--enhances</b></p>
<p>List capabilities enhanced by package(s).</p>
<p><b>--filesbypkg</b></p>
<p>List all the files in each selected package.</p>
<p><b>--filetriggers</b></p>
<p>List filetrigger scriptlets from package(s).</p>
<p><b>-i</b>, <b>--info</b></p>
<p>Display package information, including name, version, and description. This uses the <b>--queryformat</b> if one was specified.</p>
<p><b>--last</b></p>
<p>Orders the package listing by install time such that the latest packages are at the top.</p>
<p><b>-l</b>, <b>--list</b></p>
<p>List files in package.</p>
<p><b>--obsoletes</b></p>
<p>List packages this package obsoletes.</p>
<p><b>--provides</b></p>
<p>List capabilities this package provides.</p>
<p><b>--recommends</b></p>
<p>List capabilities recommended by package(s).</p>
<p><b>-R</b>, <b>--requires</b></p>
<p>List capabilities on which this package depends.</p>
<p><b>--suggests</b></p>
<p>List capabilities suggested by package(s).</p>
<p><b>--supplements</b></p>
<p>List capabilities supplemented by package(s).</p>
<p><b>--scripts</b></p>
<p>List the package specific scriptlet(s) that are used as part of the installation and uninstallation processes.</p>
<p><b>-s</b>, <b>--state</b></p>
<p>Display the <b>states</b> of files in the package (implies <b>-l</b>). The state of each file is one of <b>normal</b>, <b>not installed</b>, or <b>replaced</b>.</p>
<p><b>--triggers</b>, <b>--triggerscripts</b></p>
<p>Display the trigger scripts, if any, which are contained in the package.</p>
<p><b>--xml</b></p>
<p>Format package headers as XML.</p> <h2>FILE SELECTION OPTIONS</h2>
<p><b>-A</b>, <b>--artifactfiles</b></p>
<p>Only include artifact files (implies <b>-l</b>).</p>
<p><b>-c</b>, <b>--configfiles</b></p>
<p>Only include configuration files (implies <b>-l</b>).</p>
<p><b>-d</b>, <b>--docfiles</b></p>
<p>Only include documentation files (implies <b>-l</b>).</p>
<p><b>-L</b>, <b>--licensefiles</b></p>
<p>Only include license files (implies <b>-l</b>).</p>
<p><b>--noartifact</b></p>
<p>Exclude artifact files.</p>
<p><b>--noconfig</b></p>
<p>Exclude config files.</p>
<p><b>--noghost</b></p>
<p>Exclude ghost files.</p> <h2>VERIFY OPTIONS</h2>
<p>The package and file selection options are the same as for package querying (including <b>rpm-manifest</b>(5) files as arguments). Other options unique to verify mode are:</p>
<p><b>--nodeps</b></p>
<p>Don't verify dependencies of packages.</p>
<p><b>--nodigest</b></p>
<p>Don't verify package or header digests when reading.</p>
<p><b>--nofiles</b></p>
<p>Don't verify any attributes of package files.</p>
<p><b>--noscripts</b></p>
<p>Don't execute the <b>%verifyscript</b> scriptlet (if any).</p>
<p><b>--nosignature</b></p>
<p>Don't verify package or header signatures when reading.</p>
<p><b>--nolinkto</b> <b>--nofiledigest</b> (formerly <b>--nomd5</b>) <b>--nosize</b> <b>--nomtime</b> <b>--nomode</b> <b>--nordev</b></p>
<p>Don't verify the corresponding file attribute.</p>
<p><b>--nouser</b> <b>--nogroup</b></p>
<p>Don't verify file user/group ownership. Note that only local <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) and <b><a href="/docs/linux/man/5-group/">group</a></b>(5) databases are consulted.</p>
<p><b>--nocaps</b></p>
<p>Don't verify file capabilities.</p> <h2>OUTPUT</h2>
<p><b>--verify</b></p>
<p>The format of the output is a string of 9 <i>result</i> characters a possible <i>attribute</i> from the package, followed by the filename.</p><p>Each of the 9 characters denotes the result of a comparison of attribute(s) of the file to the value of those attribute(s) recorded in the database.</p>
<p>A single &quot;<b>.</b>&quot; (period) means the test passed, while a single &quot;<b>?</b>&quot; (question mark) indicates the test could not be performed (e.g. file permissions prevent reading). Otherwise, the (mnemonically em<b>B</b>oldened) character denotes failure of the corresponding <b>--verify</b> test:</p> 
<table> <tr> <td><b>Result</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>S</b></td> <td>file <b>S</b>ize differs</td> </tr> <tr> <td><b>M</b></td> <td><b>M</b>ode differs (includes permissions and file type)</td> </tr> <tr> <td><b>5</b></td> <td>digest (formerly MD<b>5</b> sum) differs</td> </tr> <tr> <td><b>D</b></td> <td><b>D</b>evice major/minor number mismatch</td> </tr> <tr> <td><b>L</b></td> <td>read<b>L</b>ink(2) path mismatch</td> </tr> <tr> <td><b>U</b></td> <td><b>U</b>ser ownership differs</td> </tr> <tr> <td><b>G</b></td> <td><b>G</b>roup ownership differs</td> </tr> <tr> <td><b>T</b></td> <td>m<b>T</b>ime differs</td> </tr> <tr> <td><b>P</b></td> <td>ca<b>P</b>abilities differ</td> </tr>
</table>

<table> <tr> <td><b>Attribute</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>a</b></td> <td><b>%artifact</b> - an implicit side-effect file (eg. build-id links)</td> </tr> <tr> <td><b>c</b></td> <td><b>%config</b>uration file</td> </tr> <tr> <td><b>d</b></td> <td><b>%doc</b>umentation file</td> </tr> <tr> <td><b>g</b></td> <td><b>%ghost</b> file</td> </tr> <tr> <td><b>l</b></td> <td><b>%license</b> file</td> </tr> <tr> <td><b>m</b></td> <td><b>%missingok</b> - file missing is not a verify failure</td> </tr> <tr> <td><b>n</b></td> <td>%config(<b>noreplace</b>) - do not replace (a %config file)</td> </tr> <tr> <td><b>r</b></td> <td><b>%readme</b> file</td> </tr> <tr> <td><b>s</b></td> <td><b>rpm-spec</b>(5) file in a source package</td> </tr>
</table>
 <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a nonzero failure code otherwise.</p> <h2>EXAMPLES</h2>
<p><b>rpm -Uvh hello-2.0-1.noarch.rpm</b></p>
<p>Install or upgrade <i>hello-2.0-1.noarch.rpm</i> package with verbose output and progress meters. <b>-Uvh</b> is probably the most common of all the <b>rpm</b> operations.</p>
<p><b>rpm -Uvh --excludedocs --root /srv/test mydist-23.mft</b></p>
<p>Install packages described by the <i>mydist-23.mft</i> <b>rpm-manifest</b>(5) file into the alternative system root at <i>/srv/test</i>, excluding all documentation files.</p>
<p><b>rpm -Fvh *.rpm</b></p>
<p>Freshen installed packages from a local directory, with verbose output and progress meters.</p>
<p><b>rpm -i kernel-6.15.4-200.x86_64.rpm</b></p>
<p>Install <i>kernel-6.15.4-200.x86_64.rpm</i> package quietly. On some Linux distributions, different kernel versions are intended to be installed in parallel like this, <i>without</i> erasing older ones to ensure there's a bootable kernel in case of problems. It's one of the few cases where <b>-i</b> is the right thing to use.</p>
<p><b>rpm -evh --allmatches libhello</b></p>
<p>Erase all versions of package <b>libhello</b> on the system, with verbose output and progress meters. Typically there is only one version of a package installed at a time, but in some cases it's possible to have different versions or different architectures of a package installed in parallel, in which case <b>--allmatches</b> can be handy.</p>
<p><b>rpm -vh --reinstall hello-2.0-1.noarch.rpm</b></p>
<p>Reinstall previously installed <i>hello-2.0-1.noarch.rpm</i> package, with verbose output and progress labels. Useful if eg. the files of a package get corrupted or erased accidentally.</p>
<p><b>rpm -v --restore --all</b></p>
<p>Restore permissions of files in all installed packages to their packaged specifications, with verbose output.</p>
<p><b>rpm --verify --noconfig openssh-server</b></p>
<p>Verify the integrity of the installed <b>openssh-server</b> package, ignoring changes in configuration.</p>
<p><b>rpm -qa</b></p>
<p>List all installed packages, using the default formatting.</p>
<p><b>rpm -qlv --noartifact glibc</b></p>
<p>List the files of the <b>glibc</b> package in style similar to <b><a href="/docs/linux/man/1-ls/">ls</a></b>(1) command output with <b>ls -l</b>, omitting &quot;artifact&quot; files such as build-id's which are not usually the main interest.</p>
<p><b>rpm -q --qf &quot;[%{filenames} %{filedigests}\n]&quot; openssh-server</b></p>
<p>List filenames and their corresponding digests of installed <b>openssh-server</b> package.</p>
<p><b>rpm -qp --scripts --triggers --filetriggers myserver-1.0-1.x86_64.rpm</b></p>
<p>Show all scriptlets and triggers from the <i>myserver-1.0-1.x86_64.rpm</i> package file. Before installing unknown packages, at least do this!</p>
<p><b>rpm --target ppc64le --eval &quot;%optflags&quot;</b></p>
<p>Print the expansion of the <b>%optflags</b> macro for the <b>ppc64le</b> architecture.</p> <h2>FILES</h2>
<p>See <b>rpm-common</b>(8), <b>rpm-config</b>(5) and <b>rpm-rpmrc</b>(5).</p> <h2>SEE ALSO</h2>
<p><b>rpm-common</b>(8), <b><a href="/docs/linux/man/3-popt/">popt</a></b>(3), <b><a href="/docs/linux/man/1-rpm2cpio/">rpm2cpio</a></b>(1), <b><a href="/docs/linux/man/1-rpmbuild/">rpmbuild</a></b>(1), <b><a href="/docs/linux/man/8-rpmdb/">rpmdb</a></b>(8), <b><a href="/docs/linux/man/8-rpmkeys/">rpmkeys</a></b>(8), <b><a href="/docs/linux/man/1-rpmsign/">rpmsign</a></b>(1), <b><a href="/docs/linux/man/1-rpmspec/">rpmspec</a></b>(1), <b>rpm-queryformat</b>(7) <b>rpm-manifest</b>(5) <b>rpm-version</b>(7) <b>rpm-plugins</b>(8)</p>
<p><b>rpm --help</b> - as <b>rpm</b> supports customizing the options via popt aliases it's impossible to guarantee that what's described in the manual matches what's available.</p>
<p><b>http://www.rpm.org/</b></p>
