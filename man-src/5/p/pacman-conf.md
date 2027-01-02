---
title: "pacman.conf(5)"
name: "pacman-conf"
section: "5"
letter: "p"
url: "/docs/linux/man/5-pacman-conf/"
description: "pacman.conf – pacman package manager configuration file"
---

<p>pacman.conf – pacman package manager configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/pacman.conf</code></pre><h2>DESCRIPTION</h2>
<p>Pacman, using <b>libalpm</b>(3), will attempt to read pacman.conf each time it is invoked. This configuration file is divided into sections or repositories. Each section defines a package repository that pacman can use when searching for packages in <i>--sync</i> mode. The exception to this is the options section, which defines global options.</p>
<p>Comments are only supported by beginning a line with the hash (#) symbol. Comments cannot begin in the middle of a line.</p> <h2>EXAMPLE</h2> <pre>#
# pacman.conf
#
[options]
NoUpgrade = etc/passwd etc/group etc/shadow
NoUpgrade = etc/fstab
[core]
Include = /etc/pacman.d/core
[custom]
Server = file:///home/pkgs</pre> 
<p><br/>
<b>Note</b></p><p>Each directive must be in CamelCase. If the case isn’t respected, the directive won’t be recognized. For example. noupgrade or NOUPGRADE will not work.</p>
 <h2>OPTIONS</h2>
<p><b>RootDir =</b> /path/to/root/dir</p>
<p>Set the default root directory for pacman to install to. This option is used if you want to install a package on a temporary mounted partition which is &quot;owned&quot; by another system, or for a chroot install. <b>NOTE</b>: If database path or log file are not specified on either the command line or in <b>pacman.conf</b>(5), their default location will be inside this root path.</p>
<p><b>DBPath =</b> /path/to/db/dir</p>
<p>Overrides the default location of the toplevel database directory. The default is /var/lib/pacman/. Most users will not need to set this option. <b>NOTE</b>: if specified, this is an absolute path and the root path is not automatically prepended.</p>
<p><b>CacheDir =</b> /path/to/cache/dir</p>
<p>Overrides the default location of the package cache directory. The default is /var/cache/pacman/pkg/. Multiple cache directories can be specified, and they are tried in the order they are listed in the config file. If a file is not found in any cache directory, it will be downloaded to the first cache directory with write access. <b>NOTE</b>: this is an absolute path, the root path is not automatically prepended.</p>
<p><b>HookDir =</b> /path/to/hook/dir</p>
<p>Add directories to search for alpm hooks in addition to the system hook directory (/usr/share/libalpm/hooks/). The default is /etc/pacman.d/hooks. Multiple directories can be specified with hooks in later directories taking precedence over hooks in earlier directories. <b>NOTE</b>: this is an absolute path, the root path is not automatically prepended. For more information on the alpm hooks, see <b>alpm-hooks</b>(5).</p>
<p><b>GPGDir =</b> /path/to/gpg/dir</p>
<p>Overrides the default location of the directory containing configuration files for GnuPG. The default is /etc/pacman.d/gnupg/. This directory should contain two files: pubring.gpg and trustdb.gpg. pubring.gpg holds the public keys of all packagers. trustdb.gpg contains a so-called trust database, which specifies that the keys are authentic and trusted. <b>NOTE</b>: this is an absolute path, the root path is not automatically prepended.</p>
<p><b>LogFile =</b> /path/to/log/file</p>
<p>Overrides the default location of the pacman log file. The default is /var/log/pacman.log. This is an absolute path and the root directory is not prepended.</p>
<p><b>HoldPkg =</b> package ...</p>
<p>If a user tries to <i>--remove</i> a package that’s listed in HoldPkg, pacman will ask for confirmation before proceeding. Shell-style glob patterns are allowed.</p>
<p><b>IgnorePkg =</b> package ...</p>
<p>Instructs pacman to ignore any upgrades for this package when performing a <i>--sysupgrade</i>. Shell-style glob patterns are allowed.</p>
<p><b>IgnoreGroup =</b> group ...</p>
<p>Instructs pacman to ignore any upgrades for all packages in this group when performing a <i>--sysupgrade</i>. Shell-style glob patterns are allowed.</p>
<p><b>Include =</b> /path/to/config/file</p>
<p>Include another configuration file. This file can include repositories or general configuration options. Wildcards in the specified paths will get expanded based on <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) rules.</p>
<p><b>Architecture =</b> auto &amp;| i686 &amp;| x86_64 | ...</p>
<p>If set, pacman will only allow installation of packages with the given architectures (e.g. <i>i686</i>, <i>x86_64</i>, etc). The special value <i>auto</i> will use the system architecture, provided via “uname -m”. If unset, no architecture checks are made. <b>NOTE</b>: Packages with the special architecture <i>any</i> can always be installed, as they are meant to be architecture independent.</p>
<p><b>XferCommand =</b> /path/to/command %u [%o]</p>
<p>If set, an external program will be used to download all remote files. All instances of %u will be replaced with the download URL. If present, instances of %o will be replaced with the local filename, plus a “.part” extension, which allows programs like wget to do file resumes properly.</p><p>This option is useful for users who experience problems with built-in HTTP/FTP support, or need the more advanced proxy support that comes with utilities like wget.</p> <p><b>NoUpgrade =</b> file ...</p>
<p>All files listed with a NoUpgrade directive will never be touched during a package install/upgrade, and the new files will be installed with a <i>.pacnew</i> extension. These files refer to files in the package archive, so do not include the leading slash (the RootDir) when specifying them. Shell-style glob patterns are allowed. It is possible to invert matches by prepending a file with an exclamation mark. Inverted files will result in previously blacklisted files being whitelisted again. Subsequent matches will override previous ones. A leading literal exclamation mark or backslash needs to be escaped.</p>
<p><b>NoExtract =</b> file ...</p>
<p>All files listed with a NoExtract directive will never be extracted from a package into the filesystem. This can be useful when you don’t want part of a package to be installed. For example, if your httpd root uses an <i>index.php</i>, then you would not want the <i>index.html</i> file to be extracted from the <i>apache</i> package. These files refer to files in the package archive, so do not include the leading slash (the RootDir) when specifying them. Shell-style glob patterns are allowed. It is possible to invert matches by prepending a file with an exclamation mark. Inverted files will result in previously blacklisted files being whitelisted again. Subsequent matches will override previous ones. A leading literal exclamation mark or backslash needs to be escaped.</p>
<p><b>CleanMethod =</b> KeepInstalled &amp;| KeepCurrent</p>
<p>If set to KeepInstalled (the default), the <i>-Sc</i> operation will clean packages that are no longer installed (not present in the local database). If set to KeepCurrent, <i>-Sc</i> will clean outdated packages (not present in any sync database). The second behavior is useful when the package cache is shared among multiple machines, where the local databases are usually different, but the sync databases in use could be the same. If both values are specified, packages are only cleaned if not installed locally and not present in any known sync database.</p>
<p><b>SigLevel =</b> ...</p>
<p>Set the default signature verification level. For more information, see Package and Database Signature Checking below.</p>
<p><b>LocalFileSigLevel =</b> ...</p>
<p>Set the signature verification level for installing packages using the &quot;-U&quot; operation on a local file. Uses the value from SigLevel as the default.</p>
<p><b>RemoteFileSigLevel =</b> ...</p>
<p>Set the signature verification level for installing packages using the &quot;-U&quot; operation on a remote file URL. Uses the value from SigLevel as the default.</p>
<p><b>UseSyslog</b></p>
<p>Log action messages through syslog(). This will insert log entries into /var/log/messages or equivalent.</p>
<p><b>Color</b></p>
<p>Automatically enable colors only when pacman’s output is on a tty.</p>
<p><b>NoProgressBar</b></p>
<p>Disables progress bars. This is useful for terminals which do not support escape characters.</p>
<p><b>CheckSpace</b></p>
<p>Performs an approximate check for adequate available disk space before installing packages.</p>
<p><b>VerbosePkgLists</b></p>
<p>Displays name, version and size of target packages formatted as a table for upgrade, sync and remove operations.</p>
<p><b>DisableDownloadTimeout</b></p>
<p>Disable defaults for low speed limit and timeout on downloads. Use this if you have issues downloading files with proxy and/or security gateway.</p>
<p><b>ParallelDownloads =</b> ...</p>
<p>Specifies number of concurrent download streams. The value needs to be a positive integer. If this config option is not set then only one download stream is used (i.e. downloads happen sequentially).</p>
<p><b>DownloadUser =</b> username</p>
<p>Specifies the user to switch to for downloading files. If this config option is not set then the downloads are done as the user running pacman.</p>
<p><b>DisableSandbox</b></p>
<p>Completely disables the sandbox applied to the process of downloading files on Linux systems. Equivalent to jointly specifying DisableSandboxFilesystem and DisableSandboxSyscalls.</p>
<p><b>DisableSandboxFilesystem</b></p>
<p>Disable the filesystem restrictions part of the sandbox applied to the process downloading files on Linux systems. Useful if experiencing Landlock related failures while downloading files when running a Linux kernel that does not support this feature.</p>
<p><b>DisableSandboxSyscalls</b></p>
<p>Disable the syscall filtering part of the sandbox applied to the process downloading files on Linux systems. Useful if experiencing seccomp related failures while downloading files when running a Linux kernel that does not support this feature.</p> <h2>REPOSITORY SECTIONS</h2>
<p>Each repository section defines a section name and at least one location where the packages can be found. The section name is defined by the string within square brackets (the two above are <i>core</i> and <i>custom</i>). Repository names must be unique and the name <i>local</i> is reserved for the database of installed packages. Locations are defined with the <i>Server</i> directive and follow a URL naming structure. If you want to use a local directory, you can specify the full path with a “file://” prefix, as shown above.</p>
<p>A common way to define DB locations utilizes the <i>Include</i> directive. For each repository defined in the configuration file, a single <i>Include</i> directive can contain a file that lists the servers for that repository.</p>
 <pre>[core]
# use this server first
Server = ftp://ftp.archlinux.org/$repo/os/$arch
# next use servers as defined in the mirrorlist below
Include = /etc/pacman.d/mirrorlist</pre> <p>The order of repositories in the configuration files matters; repositories listed first will take precedence over those listed later in the file when packages in two repositories have identical names, regardless of version number.</p>
<p><b>Include =</b> path</p>
<p>Include another config file. This file can include repositories or general configuration options. Wildcards in the specified paths will get expanded based on <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) rules.</p>
<p><b>CacheServer =</b> url</p>
<p>A full URL to a location where the packages, and signatures (if available) for this repository can be found. Cache servers will be tried before any non-cache servers, will not be removed from the server pool for 404 download errors, and will not be used for database files.</p>
<p><b>Server =</b> url</p>
<p>A full URL to a location where the database, packages, and signatures (if available) for this repository can be found.</p><p>During parsing, pacman will define the $repo variable to the name of the current section. This is often utilized in files specified using the <i>Include</i> directive so all repositories can use the same mirrorfile. pacman also defines the $arch variable to the first (or only) value of the Architecture option, so the same mirrorfile can even be used for different architectures.</p> <p><b>SigLevel =</b> ...</p>
<p>Set the signature verification level for this repository. For more information, see Package and Database Signature Checking below.</p>
<p><b>Usage =</b> ...</p>
<p>Set the usage level for this repository. This option takes a list of tokens which must be at least one of the following:</p><p><b>Sync</b></p>
<p>Enables refreshes for this repository.</p>
<p><b>Search</b></p>
<p>Enables searching for this repository.</p>
<p><b>Install</b></p>
<p>Enables installation of packages from this repository during a <i>--sync</i> operation.</p>
<p><b>Upgrade</b></p>
<p>Allows this repository to be a valid source of packages when performing a <i>--sysupgrade</i>.</p>
<p><b>All</b></p>
<p>Enables all of the above features for the repository. This is the default if not specified.</p><p>Note that an enabled repository can be operated on explicitly, regardless of the Usage level set.</p> <h2>PACKAGE AND DATABASE SIGNATURE CHECKING</h2>
<p>The <i>SigLevel</i> directive is valid in both the [options] and repository sections. If used in [options], it sets a default value for any repository that does not provide the setting.</p>

<p>•If set to <b>Never</b>, no signature checking will take place.</p>

<p>•If set to <b>Optional</b> , signatures will be checked when present, but unsigned databases and packages will also be accepted.</p>

<p>•If set to <b>Required</b>, signatures will be required on all packages and databases.</p>
<p>Alternatively, you can get more fine-grained control by combining some of the options and prefixes described below. All options in a config file are processed in top-to-bottom, left-to-right fashion, where later options override and/or supplement earlier ones. If <i>SigLevel</i> is specified in a repository section, the starting value is that from the [options] section, or the built-in system default as shown below if not specified.</p>
<p>The options are split into two main groups, described below. Terms used such as “marginally trusted” are terms used by GnuPG, for more information please consult <b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1).</p>
<p>When to Check</p>
<p>These options control if and when signature checks should take place.</p><p><b>Never</b></p>
<p>All signature checking is suppressed, even if signatures are present.</p>
<p><b>Optional</b></p>
<p>Signatures are checked if present; absence of a signature is not an error. An invalid signature is a fatal error, as is a signature from a key not in the keyring.</p>
<p><b>Required</b> (default)</p>
<p>Signatures are required; absence of a signature or an invalid signature is a fatal error, as is a signature from a key not in the keyring.</p> <p>What is Allowed</p>
<p>These options control what signatures are viewed as permissible. Note that neither of these options allows acceptance of invalid or expired signatures, or those from revoked keys.</p><p><b>TrustedOnly</b> (default)</p>
<p>If a signature is checked, it must be in the keyring and fully trusted; marginal trust does not meet this criteria.</p>
<p><b>TrustAll</b></p>
<p>If a signature is checked, it must be in the keyring, but is not required to be assigned a trust level (e.g., unknown or marginal trust).</p> <p>Options in both groups can additionally be prefixed with either <b>Package</b> or <b>Database</b>, which will cause it to only take effect on the specified object type. For example, PackageTrustAll would allow marginal and unknown trust level signatures for packages.</p>
<p>The built-in default is the following:</p>
 <pre>SigLevel = Required TrustedOnly</pre> <h2>USING YOUR OWN REPOSITORY</h2>
<p>If you have numerous custom packages of your own, it is often easier to generate your own custom local repository than install them all with the <i>--upgrade</i> option. All you need to do is generate a compressed package database in the directory with these packages so pacman can find it when run with <i>--refresh</i>.</p>
 <pre>repo-add /home/pkgs/custom.db.tar.gz /home/pkgs/*.pkg.tar.gz</pre> <p>The above command will generate a compressed database named <i>/home/pkgs/custom.db.tar.gz</i>. Note that the database must be of the form defined in the configuration file and <i>{ext}</i> is a valid compression type as documented in <b>repo-add</b>(8). That’s it! Now configure your custom section in the configuration file as shown in the config example above. Pacman will now use your package repository. If you add new packages to the repository, remember to re-generate the database and use pacman’s <i>--refresh</i> option.</p>
<p>For more information on the repo-add command, see “repo-add --help” or <b>repo-add</b>(8).</p> <h2>SEE ALSO</h2>
<p><b>pacman</b>(8), <b>libalpm</b>(3)</p>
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
