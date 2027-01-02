---
title: "pacman(8)"
name: "pacman"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pacman/"
description: "pacman – package manager utility"
---

<p>pacman – package manager utility</p> <h2>SYNOPSIS</h2>
<pre><code>pacman &lt;operation&gt; [options] [targets]</code></pre><h2>DESCRIPTION</h2>
<p>Pacman is a package management utility that tracks installed packages on a Linux system. It features dependency support, package groups, install and uninstall scripts, and the ability to sync your local machine with a remote repository to automatically upgrade packages. Pacman packages are a zipped tar format.</p>
<p>Since version 3.0.0, pacman has been the front-end to <b>libalpm</b>(3), the “Arch Linux Package Management” library. This library allows alternative front-ends to be written (for instance, a GUI front-end).</p>
<p>Invoking pacman involves specifying an operation with any potential options and targets to operate on. A <i>target</i> is usually a package name, file name, URL, or a search string. Targets can be provided as command line arguments. Additionally, if stdin is not from a terminal and a single hyphen (-) is passed as an argument, targets will be read from stdin.</p> <h2>OPERATIONS</h2>
<p><b>-D, --database</b></p>
<p>Operate on the package database. This operation allows you to modify certain attributes of the installed packages in pacman’s database. It also allows you to check the databases for internal consistency. See Database Options below.</p>
<p><b>-Q, --query</b></p>
<p>Query the package database. This operation allows you to view installed packages and their files, as well as meta-information about individual packages (dependencies, conflicts, install date, build date, size). This can be run against the local package database or can be used on individual package files. In the first case, if no package names are provided in the command line, all installed packages will be queried. Additionally, various filters can be applied on the package list. See Query Options below.</p>
<p><b>-R, --remove</b></p>
<p>Remove package(s) from the system. Groups can also be specified to be removed, in which case every package in that group will be removed. Files belonging to the specified package will be deleted, and the database will be updated. Most configuration files will be saved with a <i>.pacsave</i> extension unless the <i>--nosave</i> option is used. See Remove Options below.</p>
<p><b>-S, --sync</b></p>
<p>Synchronize packages. Packages are installed directly from the remote repositories, including all dependencies required to run the packages. For example, pacman -S qt will download and install qt and all the packages it depends on. If a package name exists in more than one repository, the repository can be explicitly specified to clarify the package to install: pacman -S testing/qt. You can also specify version requirements: pacman -S &quot;bash&gt;=3.2&quot;. Quotes are needed, otherwise the shell interprets &quot;&gt;&quot; as redirection to a file.</p><p>In addition to packages, groups can be specified as well. For example, if gnome is a defined package group, then pacman -S gnome will provide a prompt allowing you to select which packages to install from a numbered list. The package selection is specified using a space- and/or comma-separated list of package numbers. Sequential packages may be selected by specifying the first and last package numbers separated by a hyphen (-). Excluding packages is achieved by prefixing a number or range of numbers with a caret (^).</p>
<p>Packages that provide other packages are also handled. For example, pacman -S foo will first look for a foo package. If foo is not found, packages that provide the same functionality as foo will be searched for. If any package is found, it will be installed. A selection prompt is provided if multiple packages providing foo are found.</p>
<p>You can also use pacman -Su to upgrade all packages that are out-of-date. See Sync Options below. When upgrading, pacman performs version comparison to determine which packages need upgrading. This behavior operates as follows:</p>
 <pre>Alphanumeric:
  1.0a &lt; 1.0b &lt; 1.0beta &lt; 1.0p &lt; 1.0pre &lt; 1.0rc &lt; 1.0 &lt; 1.0.a &lt; 1.0.1
Numeric:
  1 &lt; 1.0 &lt; 1.1 &lt; 1.1.1 &lt; 1.2 &lt; 2.0 &lt; 3.0.0</pre> <p>Additionally, version strings can have an <i>epoch</i> value defined that will overrule any version comparison, unless the epoch values are equal. This is specified in an epoch:version-rel format. For example, 2:1.0-1 is always greater than 1:3.6-1.</p> <p><b>-T, --deptest</b></p>
<p>Check dependencies; this is useful in scripts such as makepkg to check installed packages. This operation will check each dependency specified and return a list of dependencies that are not currently satisfied on the system. This operation accepts no other options. Example usage: pacman -T qt &quot;bash&gt;=3.2&quot;.</p>
<p><b>-U, --upgrade</b></p>
<p>Upgrade or add package(s) to the system and install the required dependencies from sync repositories. Either a URL or file path can be specified. This is a “remove-then-add” process. See Upgrade Options below; also see Handling Config Files for an explanation on how pacman takes care of configuration files.</p>
<p><b>-F, --files</b></p>
<p>Query the files database. This operation allows you to look for packages owning certain files or display files owned by certain packages. Only packages that are part of your sync databases are searched. See File Options below.</p>
<p><b>-V, --version</b></p>
<p>Display version and exit.</p>
<p><b>-h, --help</b></p>
<p>Display syntax for the given operation. If no operation was supplied, then the general syntax is shown.</p> <h2>OPTIONS</h2>
<p><b>-b, --dbpath</b> &lt;path&gt;</p>
<p>Specify an alternative database location (the default is /var/lib/pacman). This should not be used unless you know what you are doing. <b>NOTE</b>: If specified, this is an absolute path, and the root path is not automatically prepended.</p>
<p><b>-r, --root</b> &lt;path&gt;</p>
<p>Specify an alternative installation root (default is /). This should not be used as a way to install software into /usr/local instead of /usr. <b>NOTE</b>: If database path or log file are not specified on either the command line or in <b>pacman.conf</b>(5), their default location will be inside this root path. <b>NOTE</b>: This option is not suitable for performing operations on a mounted guest system. See <i>--sysroot</i> instead.</p>
<p><b>-v, --verbose</b></p>
<p>Output paths such as the Root, Conf File, DB Path, Cache Dirs, etc.</p>
<p><b>--arch</b> &lt;arch&gt;</p>
<p>Specify an alternate architecture.</p>
<p><b>--cachedir</b> &lt;dir&gt;</p>
<p>Specify an alternative package cache location (the default is /var/cache/pacman/pkg). Multiple cache directories can be specified, and they are tried in the order they are passed to pacman. <b>NOTE</b>: This is an absolute path, and the root path is not automatically prepended. If DownloadUser is set in <b>pacman.conf</b>(5), then the specified user must have permission to access the cache directory.</p>
<p><b>--color</b> &lt;when&gt;</p>
<p>Specify when to enable coloring. Valid options are <i>always</i>, <i>never</i>, or <i>auto</i>. <i>always</i> forces colors on; <i>never</i> forces colors off; and <i>auto</i> only automatically enables colors when outputting onto a tty.</p>
<p><b>--config</b> &lt;file&gt;</p>
<p>Specify an alternate configuration file.</p>
<p><b>--debug</b></p>
<p>Display debug messages. When reporting bugs, this option is recommended to be used.</p>
<p><b>--gpgdir</b> &lt;dir&gt;</p>
<p>Specify a directory of files used by GnuPG to verify package signatures (the default is /etc/pacman.d/gnupg). This directory should contain two files: pubring.gpg and trustdb.gpg. pubring.gpg holds the public keys of all packagers. trustdb.gpg contains a so-called trust database, which specifies that the keys are authentic and trusted. <b>NOTE</b>: This is an absolute path, and the root path is not automatically prepended.</p>
<p><b>--hookdir</b> &lt;dir&gt;</p>
<p>Specify a alternative directory containing hook files (the default is /etc/pacman.d/hooks). Multiple hook directories can be specified with hooks in later directories taking precedence over hooks in earlier directories. <b>NOTE</b>: This is an absolute path, and the root path is not automatically prepended.</p>
<p><b>--logfile</b> &lt;file&gt;</p>
<p>Specify an alternate log file. This is an absolute path, regardless of the installation root setting.</p>
<p><b>--noconfirm</b></p>
<p>Bypass any and all “Are you sure?” messages. It’s not a good idea to do this unless you want to run pacman from a script.</p>
<p><b>--confirm</b></p>
<p>Cancels the effects of a previous <i>--noconfirm</i>.</p>
<p><b>--disable-download-timeout</b></p>
<p>Disable defaults for low speed limit and timeout on downloads. Use this if you have issues downloading files with proxy and/or security gateway.</p>
<p><b>--sysroot</b> &lt;dir&gt;</p>
<p>Specify an alternative system root. This path will be prepended to all other configuration directories and any repository servers beginning with file://. Any paths or URLs passed as targets will not be modified. This allows mounted guest systems to be properly operated on.</p>
<p><b>--disable-sandbox</b></p>
<p>Completely disables the sandbox applied to the process of downloading files on Linux systems. Equivalent to jointly specifying --disable-sandbox-filesystem and --disable-sandbox-syscalls.</p>
<p><b>--disable-sandbox-filesystem</b></p>
<p>Disable the filesystem restrictions part of the sandbox applied to the process downloading files on Linux systems. Useful if experiencing Landlock related failures while downloading files when running a Linux kernel that does not support this feature.</p>
<p><b>--disable-sandbox-syscalls</b></p>
<p>Disable the syscall filtering part of the sandbox applied to the process downloading files on Linux systems. Useful if experiencing seccomp related failures while downloading files when running a Linux kernel that does not support this feature.</p> <h2>TRANSACTION OPTIONS (APPLY TO -S, -R AND -U)</h2>
<p><b>-d, --nodeps</b></p>
<p>Skips dependency version checks. Package names are still checked. Normally, pacman will always check a package’s dependency fields to ensure that all dependencies are installed and there are no package conflicts in the system. Specify this option twice to skip all dependency checks.</p>
<p><b>--assume-installed</b> &lt;package=version&gt;</p>
<p>Add a virtual package &quot;package&quot; with version &quot;version&quot; to the transaction to satisfy dependencies. This allows disabling the specific dependency checks without affecting all dependency checks. To disable all dependency checking, see the <i>--nodeps</i> option.</p>
<p><b>--dbonly</b></p>
<p>Adds/removes the database entry only, leaving all files in place.</p>
<p><b>--noprogressbar</b></p>
<p>Do not show a progress bar when downloading files. This can be useful for scripts that call pacman and capture the output.</p>
<p><b>--noscriptlet</b></p>
<p>If an install scriptlet exists, do not execute it. Do not use this unless you know what you are doing.</p>
<p><b>-p, --print</b></p>
<p>Only print the targets instead of performing the actual operation (sync, remove or upgrade). Use <i>--print-format</i> to specify how targets are displayed. The default format string is &quot;%l&quot;, which displays URLs with <i>-S</i>, file names with <i>-U</i>, and pkgname-pkgver with <i>-R</i>.</p>
<p><b>--print-format</b> &lt;format&gt;</p>
<p>Specify a printf-like format to control the output of the <i>--print</i> operation. The possible attributes are: &quot;%a&quot; for arch, &quot;%b&quot; for builddate, &quot;%d&quot; for description, &quot;%e&quot; for pkgbase, &quot;%f&quot; for filename, &quot;%g&quot; for base64 encoded PGP signature, &quot;%h&quot; for sha256sum, &quot;%m&quot; for md5sum, &quot;%n&quot; for pkgname, &quot;%p&quot; for packager, &quot;%v&quot; for pkgver, &quot;%l&quot; for location, &quot;%r&quot; for repository, &quot;%s&quot; for size, &quot;%C&quot; for checkdepends, &quot;%D&quot; for depends, &quot;%G&quot; for groups, &quot;%H&quot; for conflicts, &quot;%L&quot; for licenses, &quot;%M&quot; for makedepends, &quot;%O&quot; for optional depends, &quot;%P&quot; for provides and &quot;%R&quot; for replaces. Implies <i>--print</i>.</p> <h2>UPGRADE OPTIONS (APPLY TO -S AND -U)</h2>
<p><b>-w, --downloadonly</b></p>
<p>Retrieve all packages from the server, but do not install/upgrade anything.</p>
<p><b>--asdeps</b></p>
<p>Install packages non-explicitly; in other words, fake their install reason to be installed as a dependency. This is useful for makepkg and other build-from-source tools that need to install dependencies before building the package.</p>
<p><b>--asexplicit</b></p>
<p>Install packages explicitly; in other words, fake their install reason to be explicitly installed. This is useful if you want to mark a dependency as explicitly installed so it will not be removed by the <i>--recursive</i> remove operation.</p>
<p><b>--ignore</b> &lt;package&gt;</p>
<p>Directs pacman to ignore upgrades of package even if there is one available. Multiple packages can be specified by separating them with a comma.</p>
<p><b>--ignoregroup</b> &lt;group&gt;</p>
<p>Directs pacman to ignore upgrades of all packages in <i>group</i>, even if there is one available. Multiple groups can be specified by separating them with a comma.</p>
<p><b>--needed</b></p>
<p>Do not reinstall the targets that are already up-to-date.</p>
<p><b>--overwrite</b> &lt;glob&gt;</p>
<p>Bypass file conflict checks and overwrite conflicting files. If the package that is about to be installed contains files that are already installed and match <i>glob</i>, this option will cause all those files to be overwritten. Using <i>--overwrite</i> will not allow overwriting a directory with a file or installing packages with conflicting files and directories. Multiple patterns can be specified by separating them with a comma. May be specified multiple times. Patterns can be negated, such that files matching them will not be overwritten, by prefixing them with an exclamation mark. Subsequent matches will override previous ones. A leading literal exclamation mark or backslash needs to be escaped.</p> <h2>QUERY OPTIONS (APPLY TO -Q)</h2>
<p><b>-c, --changelog</b></p>
<p>View the ChangeLog of a package if it exists.</p>
<p><b>-d, --deps</b></p>
<p>Restrict or filter output to packages installed as dependencies. This option can be combined with <i>-t</i> for listing real orphans - packages that were installed as dependencies but are no longer required by any installed package.</p>
<p><b>-e, --explicit</b></p>
<p>Restrict or filter output to explicitly installed packages. This option can be combined with <i>-t</i> to list explicitly installed packages that are not required by any other package.</p>
<p><b>-g, --groups</b></p>
<p>Display all packages that are members of a named group. If a name is not specified, list all grouped packages.</p>
<p><b>-i, --info</b></p>
<p>Display information on a given package. The <i>-p</i> option can be used if querying a package file instead of the local database. Passing two <i>--info</i> or <i>-i</i> flags will also display the list of backup files and their modification states.</p>
<p><b>-k, --check</b></p>
<p>Check that all files owned by the given package(s) are present on the system. If packages are not specified or filter flags are not provided, check all installed packages. Specifying this option twice will perform more detailed file checking (including permissions, file sizes, and modification times) for packages that contain the needed mtree file.</p>
<p><b>-l, --list</b></p>
<p>List all files owned by a given package. Multiple packages can be specified on the command line.</p>
<p><b>-m, --foreign</b></p>
<p>Restrict or filter output to packages that were not found in the sync database(s). Typically these are packages that were downloaded manually and installed with <i>--upgrade</i>.</p>
<p><b>-n, --native</b></p>
<p>Restrict or filter output to packages that are found in the sync database(s). This is the inverse filter of <i>--foreign</i>.</p>
<p><b>-o, --owns</b> &lt;file&gt;</p>
<p>Search for packages that own the specified file(s). The path can be relative or absolute, and one or more files can be specified.</p>
<p><b>-p, --file</b></p>
<p>Signifies that the package supplied on the command line is a file and not an entry in the database. The file will be decompressed and queried. This is useful in combination with <i>--info</i> and <i>--list</i>.</p>
<p><b>-q, --quiet</b></p>
<p>Show less information for certain query operations. This is useful when pacman’s output is processed in a script. Search will only show package names and not version, group, and description information; owns will only show package names instead of &quot;file is owned by pkg&quot; messages; group will only show package names and omit group names; list will only show files and omit package names; check will only show pairs of package names and missing files; a bare query will only show package names rather than names and versions.</p>
<p><b>-s, --search</b> &lt;regexp&gt;</p>
<p>Search each locally-installed package for names or descriptions that match regexp. When including multiple search terms, only packages with descriptions matching ALL of those terms are returned.</p>
<p><b>-t, --unrequired</b></p>
<p>Restrict or filter output to print only packages neither required nor optionally required by any currently installed package. Specify this option twice to include packages which are optionally, but not directly, required by another package.</p>
<p><b>-u, --upgrades</b></p>
<p>Restrict or filter output to packages that are out-of-date on the local system. Only package versions are used to find outdated packages; replacements are not checked here. This option works best if the sync database is refreshed using <i>-Sy</i>.</p> <h2>REMOVE OPTIONS (APPLY TO -R)</h2>
<p><b>-c, --cascade</b></p>
<p>Remove all target packages, as well as all packages that depend on one or more target packages. This operation is recursive and must be used with care, since it can remove many potentially needed packages.</p>
<p><b>-n, --nosave</b></p>
<p>Instructs pacman to ignore file backup designations. Normally, when a file is removed from the system, the database is checked to see if the file should be renamed with a <i>.pacsave</i> extension.</p>
<p><b>-s, --recursive</b></p>
<p>Remove each target specified including all of their dependencies, provided that (A) they are not required by other packages; and (B) they were not explicitly installed by the user. This operation is recursive and analogous to a backwards <i>--sync</i> operation, and it helps keep a clean system without orphans. If you want to omit condition (B), pass this option twice.</p>
<p><b>-u, --unneeded</b></p>
<p>Removes targets that are not required by any other packages. This is mostly useful when removing a group without using the <i>-c</i> option, to avoid breaking any dependencies.</p> <h2>SYNC OPTIONS (APPLY TO -S)</h2>
<p><b>-c, --clean</b></p>
<p>Remove packages that are no longer installed from the cache as well as currently unused sync databases to free up disk space. When pacman downloads packages, it saves them in a cache directory. In addition, databases are saved for every sync DB you download from and are not deleted even if they are removed from the configuration file <b>pacman.conf</b>(5). Use one <i>--clean</i> switch to only remove packages that are no longer installed; use two to remove all files from the cache. In both cases, you will have a yes or no option to remove packages and/or unused downloaded databases.</p><p>If you use a network shared cache, see the <i>CleanMethod</i> option in <b>pacman.conf</b>(5).</p> <p><b>-g, --groups</b></p>
<p>Display all the members for each package group specified. If no group names are provided, all groups will be listed; pass the flag twice to view all groups and their members.</p>
<p><b>-i, --info</b></p>
<p>Display information on a given sync database package. Passing two <i>--info</i> or <i>-i</i> flags will also display those packages in all repositories that depend on this package.</p>
<p><b>-l, --list</b></p>
<p>List all packages in the specified repositories. Multiple repositories can be specified on the command line.</p>
<p><b>-q, --quiet</b></p>
<p>Show less information for certain sync operations. This is useful when pacman’s output is processed in a script. Search will only show package names and not repository, version, group, and description information; list will only show package names and omit databases and versions; group will only show package names and omit group names.</p>
<p><b>-s, --search</b> &lt;regexp&gt;</p>
<p>This will search each package in the sync databases for names or descriptions that match regexp. When you include multiple search terms, only packages with descriptions matching ALL of those terms will be returned.</p>
<p><b>-u, --sysupgrade</b></p>
<p>Upgrades all packages that are out-of-date. Each currently-installed package will be examined and upgraded if a newer package exists. A report of all packages to upgrade will be presented, and the operation will not proceed without user confirmation. Dependencies are automatically resolved at this level and will be installed/upgraded if necessary.</p><p>Pass this option twice to enable package downgrades; in this case, pacman will select sync packages whose versions do not match with the local versions. This can be useful when the user switches from a testing repository to a stable one.</p>
<p>Additional targets can also be specified manually, so that <i>-Su foo</i> will do a system upgrade and install/upgrade the &quot;foo&quot; package in the same operation.</p> <p><b>-y, --refresh</b></p>
<p>Download a fresh copy of the master package databases <i>(repo.db)</i> from the server(s) defined in <b>pacman.conf</b>(5). This should typically be used each time you use <i>--sysupgrade</i> or <i>-u</i>. Passing two <i>--refresh</i> or <i>-y</i> flags will force a refresh of all package databases, even if they appear to be up-to-date.</p> <h2>DATABASE OPTIONS (APPLY TO -D)</h2>
<p><b>--asdeps</b> &lt;package&gt;</p>
<p>Mark a package as non-explicitly installed; in other words, set their install reason to be installed as a dependency.</p>
<p><b>--asexplicit</b> &lt;package&gt;</p>
<p>Mark a package as explicitly installed; in other words, set their install reason to be explicitly installed. This is useful if you want to keep a package installed even when it was initially installed as a dependency of another package.</p>
<p><b>-k, --check</b></p>
<p>Check the local package database is internally consistent. This will check all required files are present and that installed packages have the required dependencies, do not conflict and that multiple packages do not own the same file. Specifying this option twice will perform a check on the sync databases to ensure all specified dependencies are available.</p>
<p><b>-q, --quiet</b></p>
<p>Suppress messages on successful completion of database operations.</p> <h2>FILE OPTIONS (APPLY TO -F)</h2>
<p><b>-y, --refresh</b></p>
<p>Download fresh package file databases <i>(repo.files)</i> from the server. Use twice to force a refresh even if databases are up to date.</p>
<p><b>-l, --list</b></p>
<p>List the files owned by the queried package.</p>
<p><b>-x, --regex</b></p>
<p>Interpret each query as a regular expression.</p>
<p><b>-q, --quiet</b></p>
<p>Show less information for certain file operations. This is useful when pacman’s output is processed in a script, however, you may want to use <i>--machinereadable</i> instead.</p>
<p><b>--machinereadable</b></p>
<p>Print each match in a machine readable output format. The format is <i>repository\0pkgname\0pkgver\0path\n</i> with <i>\0</i> being the NULL character and <i>\n</i> a linefeed.</p> <h2>HANDLING CONFIG FILES</h2>
<p>Pacman uses the same logic as <i>rpm</i> to determine action against files that are designated to be backed up. During an upgrade, three MD5 hashes are used for each backup file to determine the required action: one for the original file installed, one for the new file that is about to be installed, and one for the actual file existing on the file system. After comparing these three hashes, the following scenarios can result:</p>
<p>original=X, current=X, new=X</p>
<p>All three files are the same, so overwrites are not an issue. Install the new file.</p>
<p>original=X, current=X, new=Y</p>
<p>The current file is the same as the original, but the new one differs. Since the user did not ever modify the file, and the new one may contain improvements or bug fixes, install the new file.</p>
<p>original=X, current=Y, new=X</p>
<p>Both package versions contain the exact same file, but the one on the file system has been modified. Leave the current file in place.</p>
<p>original=X, current=Y, new=Y</p>
<p>The new file is identical to the current file. Install the new file.</p>
<p>original=X, current=Y, new=Z</p>
<p>All three files are different, so install the new file with a <i>.pacnew</i> extension and warn the user. The user must then manually merge any necessary changes into the original file.</p>
<p>original=NULL, current=Y, new=Z</p>
<p>The package was not previously installed, and the file already exists on the file system. Install the new file with a <i>.pacnew</i> extension and warn the user. The user must then manually merge any necessary changes into the original file.</p> <h2>EXAMPLES</h2>
<p>pacman -Ss ne.hack</p>
<p>Search for regexp &quot;ne.hack&quot; in package database.</p>
<p>pacman -S gpm</p>
<p>Download and install gpm including dependencies.</p>
<p>pacman -U /home/user/ceofhack-0.6-1-x86_64.pkg.tar.gz</p>
<p>Install ceofhack-0.6-1 package from a local file.</p>
<p>pacman -Syu</p>
<p>Update package list and upgrade all packages afterwards.</p>
<p>pacman -Syu gpm</p>
<p>Update package list, upgrade all packages, and then install gpm if it wasn’t already installed.</p> <h2>CONFIGURATION</h2>
<p>See <b>pacman.conf</b>(5) for more details on configuring pacman using the <i>pacman.conf</i> file.</p> <h2>SEE ALSO</h2>
<p><b>alpm-hooks</b>(5), <b>libalpm</b>(3), <b>makepkg</b>(8), <b>pacman.conf</b>(5)</p>
<p>See the pacman website at https://archlinux.org/pacman/ for current information on pacman and its related tools.</p> <h2>BUGS</h2>
<p>Bugs? You must be kidding; there are no bugs in this software. But if we happen to be wrong, please report them to the issue tracker at https://gitlab.archlinux.org/pacman/pacman/-/issues with specific information such as your command-line, the nature of the bug, and even the package database if it helps.</p> <h2>AUTHORS</h2>
<p>Current maintainers:</p>

<p>•Allan McRae &lt;allan@archlinux.org&gt;</p>

<p>•Andrew Gregory &lt;andrew.gregory.8@gmail.com&gt;</p>

<p>•Morgan Adamiec &lt;morganamilo@archlinux.org&gt;</p>
<p>Past major contributors:</p>

<p>•Judd Vinet &lt;jvinet@zeroflux.org&gt;</p>

<p>•Aurelien Foret &lt;aurelien@archlinux.org&gt;</p>

<p>•Aaron Griffin &lt;aaron@archlinux.org&gt;</p>

<p>•Dan McGee &lt;dan@archlinux.org&gt;</p>

<p>•Xavier Chantry &lt;shiningxc@gmail.com&gt;</p>

<p>•Nagy Gabor &lt;ngaba@bibl.u-szeged.hu&gt;</p>

<p>•Dave Reisner &lt;dreisner@archlinux.org&gt;</p>

<p>•Eli Schwartz &lt;eschwartz@archlinux.org&gt;</p>
<p>For additional contributors, use git shortlog -s on the pacman.git repository.</p>
