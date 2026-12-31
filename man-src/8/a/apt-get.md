---
title: "apt-get(8)"
name: "apt-get"
section: "8"
letter: "a"
url: "/docs/linux/man/8-apt-get/"
description: "apt-get – APT package handling utility -- command-line interface"
---

<p>apt-get – APT package handling utility -- command-line interface</p> <h2>SYNOPSIS</h2>
<pre><code>apt-get [-sqdyfmubV] [-o=config_string] [-c=config_file] [-t=target_release] [-a=architecture] {update | upgrade | dselect-upgrade | dist-upgrade | install pkg [{=pkg_version_number | /target_release}]... | remove pkg... | purge pkg... | source pkg [{=pkg_version_number | /target_release}]... | build-dep pkg [{=pkg_version_number | /target_release}]... | download pkg [{=pkg_version_number | /target_release}]... | check | clean | autoclean | autoremove | {-v | --version} | {-h | --help}}</code></pre><h2>DESCRIPTION</h2>
<p><b>apt-get</b> is the command-line tool for handling packages, and may be considered the user's &quot;back-end&quot; to other tools using the APT library. Several &quot;front-end&quot; interfaces exist, such as <b>aptitude</b>(8), <b><a href="/docs/linux/man/8-synaptic/">synaptic</a></b>(8) and <b>wajig</b>(1).</p>
<p>Unless the <b>-h</b>, or <b>--help</b> option is given, one of the commands below must be present.</p>
<p><b>update</b></p>
<p>update is used to resynchronize the package index files from their sources. The indexes of available packages are fetched from the location(s) specified in /etc/apt/sources.list. For example, when using a Debian archive, this command retrieves and scans the Packages.gz files, so that information about new and updated packages is available. An update should always be performed before an upgrade or dist-upgrade. Please be aware that the overall progress meter will be incorrect as the size of the package files cannot be known in advance.</p>
<p><b>upgrade</b></p>
<p>upgrade is used to install the newest versions of all packages currently installed on the system from the sources enumerated in /etc/apt/sources.list. Packages currently installed with new versions available are retrieved and upgraded; under no circumstances are currently installed packages removed, or packages not already installed retrieved and installed. New versions of currently installed packages that cannot be upgraded without changing the install status of another package will be left at their current version. An update must be performed first so that <b>apt-get</b> knows that new versions of packages are available.</p><p>When a package is supplied as an argument, the package will be installed prior to the upgrade action.</p> <p><b>dist-upgrade</b></p>
<p>dist-upgrade in addition to performing the function of upgrade, also intelligently handles changing dependencies with new versions of packages; <b>apt-get</b> has a &quot;smart&quot; conflict resolution system, and it will attempt to upgrade the most important packages at the expense of less important ones if necessary. The dist-upgrade command may therefore remove some packages. The /etc/apt/sources.list file contains a list of locations from which to retrieve desired package files. See also <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5) for a mechanism for overriding the general settings for individual packages.</p><p>When a package is supplied as an argument, the package will be installed prior to the upgrade action.</p> <p><b>dselect-upgrade</b></p>
<p>dselect-upgrade is used in conjunction with the traditional Debian packaging front-end, <b><a href="/docs/linux/man/1-dselect/">dselect</a></b>(1). dselect-upgrade follows the changes made by <b><a href="/docs/linux/man/1-dselect/">dselect</a></b>(1) to the Status field of available packages, and performs the actions necessary to realize that state (for instance, the removal of old and the installation of new packages).</p>
<p><b>install</b></p>
<p>install is followed by one or more packages desired for installation or upgrading. Each package is a package name, not a fully qualified filename (for instance, in a Debian system, apt-utils would be the argument provided, not apt-utils_3.3.3ubuntu0.2_amd64.deb). All packages required by the package(s) specified for installation will also be retrieved and installed. The /etc/apt/sources.list file is used to locate the desired packages. If a hyphen is appended to the package name (with no intervening space), the identified package will be removed if it is installed. Similarly a plus sign can be used to designate a package to install. These latter features may be used to override decisions made by apt-get's conflict resolution system.</p><p>A specific version of a package can be selected for installation by following the package name with an equals and the version of the package to select. This will cause that version to be located and selected for install. Alternatively a specific distribution can be selected by following the package name with a slash and the version of the distribution or the Archive name (stable, testing, unstable).</p>
<p>Both of the version selection mechanisms can downgrade packages and must be used with care.</p>
<p>This is also the target to use if you want to upgrade one or more already-installed packages without upgrading every package you have on your system. Unlike the &quot;upgrade&quot; target, which installs the newest version of all currently installed packages, &quot;install&quot; will install the newest version of only the package(s) specified. Simply provide the name of the package(s) you wish to upgrade, and if a newer version is available, it (and its dependencies, as described above) will be downloaded and installed.</p>
<p>Finally, the <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5) mechanism allows you to create an alternative installation policy for individual packages.</p>
<p>If no package matches the given expression and the expression contains one of '.', '?' or '*' then it is assumed to be a POSIX regular expression, and it is applied to all package names in the database. Any matches are then installed (or removed). Note that matching is done by substring so 'lo.*' matches 'how-lo' and 'lowest'. If this is undesired, anchor the regular expression with a '^' or '$' character, or create a more specific regular expression.</p>
<p>Fallback to regular expressions is deprecated in APT 2.0, has been removed in <b><a href="/docs/linux/man/8-apt/">apt</a></b>(8), except for anchored expressions, and will be removed from <b><a href="/docs/linux/man/8-apt-get/">apt-get</a></b>(8) in a future version. Use <b><a href="/docs/linux/man/7-apt-patterns/">apt-patterns</a></b>(7) instead.</p> <p><b>reinstall</b></p>
<p>reinstall is an alias for install --reinstall.</p>
<p><b>remove</b></p>
<p>remove is identical to install except that packages are removed instead of installed. Note that removing a package leaves its configuration files on the system. If a plus sign is appended to the package name (with no intervening space), the identified package will be installed instead of removed.</p>
<p><b>purge</b></p>
<p>purge is identical to remove except that packages are removed and purged (any configuration files are deleted too).</p>
<p><b>source</b></p>
<p>source causes <b>apt-get</b> to fetch source packages. APT will examine the available packages to decide which source package to fetch. It will then find and download into the current directory the newest available version of that source package while respecting the default release, set with the option APT::Default-Release, the <b>-t</b> option or per package with the pkg/release syntax, if possible.</p><p>The arguments are interpreted as binary and source package names. See the <b>--only-source</b> option if you want to change that.</p>
<p>Source packages are tracked separately from binary packages via deb-src lines in the <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) file. This means that you will need to add such a line for each repository you want to get sources from; otherwise you will probably get either the wrong (too old/too new) source versions or none at all.</p>
<p>If the <b>--compile</b> option is specified then the package will be compiled to a binary .deb using <b>dpkg-buildpackage</b> for the architecture as defined by the <b>--host-architecture</b> option. If <b>--download-only</b> is specified then the source package will not be unpacked.</p>
<p>A specific source version can be retrieved by postfixing the source name with an equals and then the version to fetch, similar to the mechanism used for the package files. This enables exact matching of the source package name and version, implicitly enabling the APT::Get::Only-Source option.</p>
<p>Note that source packages are not installed and tracked in the <b>dpkg</b> database like binary packages; they are simply downloaded to the current directory, like source tarballs.</p> <p><b>build-dep</b></p>
<p>build-dep causes apt-get to install/remove packages in an attempt to satisfy the build dependencies for a source package. By default the dependencies are satisfied to build the package natively. If desired a host-architecture can be specified with the <b>--host-architecture</b> option instead.</p><p>The arguments are interpreted as binary or source package names. See the <b>--only-source</b> option if you want to change that.</p> <p><b>satisfy</b></p>
<p>satisfy causes apt-get to satisfy the given dependency strings. The dependency strings may have build profiles and architecture restriction list as in build dependencies. They may optionally be prefixed with &quot;Conflicts: &quot; to unsatisfy the dependency string. Multiple strings of the same type can be specified.</p><p>Example: apt-get satisfy &quot;foo&quot; &quot;Conflicts: bar&quot; &quot;baz (&gt;&gt; 1.0) | bar (= 2.0), moo&quot;</p>
<p>The legacy operator '&lt;/&gt;' is not supported, use '&lt;=/&gt;=' instead.</p> <p><b>check</b></p>
<p>check is a diagnostic tool; it updates the package cache and checks for broken dependencies.</p>
<p><b>download</b></p>
<p>download will download the given binary package into the current directory. The authenticity of the package data is ensured as usual.</p>
<p><b>clean</b></p>
<p>clean clears out the local repository of retrieved package files. It removes everything but the lock file from /var/cache/apt/archives/ and /var/cache/apt/archives/partial/.</p>
<p><b>autoclean</b> (and the <b>auto-clean</b> alias since 1.1)</p>
<p>Like clean, autoclean clears out the local repository of retrieved package files. The difference is that it only removes package files that can no longer be downloaded, and are largely useless. This allows a cache to be maintained over a long period without it growing out of control. The configuration option APT::Clean-Installed will prevent installed packages from being erased if it is set to off.</p>
<p><b>distclean</b> (and the <b>dist-clean</b> alias)</p>
<p>distclean removes all files under /var/lib/apt/lists except Release, Release.gpg, and InRelease. It can be used for example, when finalizing images distributed to users. The release files are kept for security reasons, to prevent various types of attacks.</p>
<p><b>autoremove</b> (and the <b>auto-remove</b> alias since 1.1)</p>
<p>autoremove is used to remove packages that were automatically installed to satisfy dependencies for other packages and are now no longer needed.</p>
<p><b>autopurge</b></p>
<p>Like autoremove, but autopurge also removes configuration files. This is a shortcut for autoremove --purge.</p>
<p><b>changelog</b></p>
<p>changelog tries to download the changelog of a package and displays it through <b>sensible-pager</b>. By default it displays the changelog for the version that is installed. However, you can specify the same options as for the <b>install</b> command.</p>
<p><b>indextargets</b></p>
<p>Displays by default a deb822 formatted listing of information about all data files (aka index targets) <b>apt-get update</b> would download. Supports a <b>--format</b> option to modify the output format as well as accepts lines of the default output to filter the records by. The command is mainly used as an interface for external tools working with APT to get information as well as filenames for downloaded files so they can use them as well instead of downloading them again on their own. Detailed documentation is omitted here and can instead be found in the file /usr/share/doc/apt/acquire-additional-files.md.gz shipped by the apt-doc package.</p> <h2>OPTIONS</h2>
<p>All command line options may be set using the configuration file, the descriptions indicate the configuration option to set. For boolean options you can override the config file by using something like <b>-f-</b>,<b>--no-f</b>, <b>-f=no</b> or several other variations.</p>
<p><b>--no-install-recommends</b></p>
<p>Do not consider recommended packages as a dependency for installing. Configuration Item: APT::Install-Recommends.</p>
<p><b>--install-suggests</b></p>
<p>Consider suggested packages as a dependency for installing. Configuration Item: APT::Install-Suggests.</p>
<p><b>-d</b>, <b>--download-only</b></p>
<p>Download only; package files are only retrieved, not unpacked or installed. Configuration Item: APT::Get::Download-Only.</p>
<p><b>-f</b>, <b>--fix-broken</b></p>
<p>Fix; attempt to correct a system with broken dependencies in place. This option, when used with install/remove, can omit any packages to permit APT to deduce a likely solution. If packages are specified, these have to completely correct the problem. The option is sometimes necessary when running APT for the first time; APT itself does not allow broken package dependencies to exist on a system. It is possible that a system's dependency structure can be so corrupt as to require manual intervention (which usually means using <b>dpkg --remove</b> to eliminate some of the offending packages). Use of this option together with <b>-m</b> may produce an error in some situations. Configuration Item: APT::Get::Fix-Broken.</p>
<p><b>-m</b>, <b>--ignore-missing</b>, <b>--fix-missing</b></p>
<p>Ignore missing packages; if packages cannot be retrieved or fail the integrity check after retrieval (corrupted package files), hold back those packages and handle the result. Use of this option together with <b>-f</b> may produce an error in some situations. If a package is selected for installation (particularly if it is mentioned on the command line) and it could not be downloaded then it will be silently held back. Configuration Item: APT::Get::Fix-Missing.</p>
<p><b>--no-download</b></p>
<p>Disables downloading of packages. This is best used with <b>--ignore-missing</b> to force APT to use only the .debs it has already downloaded. Configuration Item: APT::Get::Download.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Quiet; produces output suitable for logging, omitting progress indicators. More q's will produce more quiet up to a maximum of 2. You can also use <b>-q=#</b> to set the quiet level, overriding the configuration file. Note that quiet level 2 implies <b>-y</b>; you should never use -qq without a no-action modifier such as -d, --print-uris or -s as APT may decide to do something you did not expect. Configuration Item: quiet.</p>
<p><b>-s</b>, <b>--simulate</b>, <b>--just-print</b>, <b>--dry-run</b>, <b>--recon</b>, <b>--no-act</b></p>
<p>No action; perform a simulation of events that would occur based on the current system state but do not actually change the system. Locking will be disabled (<b>Debug::NoLocking</b>) so the system state could change while <b>apt-get</b> is running. Simulations can also be executed by non-root users which might not have read access to all apt configuration distorting the simulation. A notice expressing this warning is also shown by default for non-root users (<b>APT::Get::Show-User-Simulation-Note</b>). Configuration Item: APT::Get::Simulate.</p><p>Simulated runs print out a series of lines, each representing a <b>dpkg</b> operation: configure (Conf), remove (Remv) or unpack (Inst). Square brackets indicate broken packages, and empty square brackets indicate breaks that are of no consequence (rare).</p> <p><b>-y</b>, <b>--yes</b>, <b>--assume-yes</b></p>
<p>Automatic yes to prompts; assume &quot;yes&quot; as answer to all prompts and run non-interactively. If an undesirable situation, such as changing a held package, trying to install an unauthenticated package or removing an essential package occurs then apt-get will abort. Configuration Item: APT::Get::Assume-Yes.</p>
<p><b>--assume-no</b></p>
<p>Automatic &quot;no&quot; to all prompts. Configuration Item: APT::Get::Assume-No.</p>
<p><b>--no-show-upgraded</b></p>
<p>Do not show a list of all packages that are to be upgraded. Configuration Item: APT::Get::Show-Upgraded.</p>
<p><b>-V</b>, <b>--verbose-versions</b></p>
<p>Show full versions for upgraded and installed packages. Configuration Item: APT::Get::Show-Versions.</p>
<p><b>--no-list-columns</b></p>
<p>Display package lists without arranging them in columns. By default, package lists are printed in the style of the &quot;ls&quot; command. Configuration Item: APT::Get::List-Columns.</p>
<p><b>--comment</b></p>
<p>Add the given value to the Comment: field in history.log Configuration Item: APT::History::Comment.</p>
<p><b>-a</b>, <b>--host-architecture</b></p>
<p>This option controls the architecture packages are built for by <b>apt-get source --compile</b> and how cross-builddependencies are satisfied. By default is it not set which means that the host architecture is the same as the build architecture (which is defined by APT::Architecture). Configuration Item: APT::Get::Host-Architecture.</p>
<p><b>-P</b>, <b>--build-profiles</b></p>
<p>This option controls the activated build profiles for which a source package is built by <b>apt-get source --compile</b> and how build dependencies are satisfied. By default no build profile is active. More than one build profile can be activated at a time by concatenating them with a comma. Configuration Item: APT::Build-Profiles.</p>
<p><b>-b</b>, <b>--compile</b>, <b>--build</b></p>
<p>Compile source packages after downloading them. Configuration Item: APT::Get::Compile.</p>
<p><b>--ignore-hold</b></p>
<p>Ignore package holds; this causes <b>apt-get</b> to ignore a hold placed on a package. This may be useful in conjunction with dist-upgrade to override a large number of undesired holds. Configuration Item: APT::Ignore-Hold.</p>
<p><b>--with-new-pkgs</b></p>
<p>Allow installing new packages when used in conjunction with upgrade. This is useful if the update of an installed package requires new dependencies to be installed. Instead of holding the package back upgrade will upgrade the package and install the new dependencies. Note that upgrade with this option will never remove packages, only allow adding new ones. Configuration Item: APT::Get::Upgrade-Allow-New.</p>
<p><b>--no-upgrade</b></p>
<p>Do not upgrade packages; when used in conjunction with install, no-upgrade will prevent packages on the command line from being upgraded if they are already installed. Configuration Item: APT::Get::Upgrade.</p>
<p><b>--only-upgrade</b></p>
<p>Do not install new packages; when used in conjunction with install, only-upgrade will install upgrades for already installed packages only and ignore requests to install new packages. Configuration Item: APT::Get::Only-Upgrade.</p>
<p><b>--allow-downgrades</b></p>
<p>This is a dangerous option that will cause apt to continue without prompting if it is doing downgrades. It should not be used except in very special situations. Using it can potentially destroy your system! Configuration Item: APT::Get::allow-downgrades. Introduced in APT 1.1.</p>
<p><b>--allow-remove-essential</b></p>
<p>Force yes; this is a dangerous option that will cause apt to continue without prompting if it is removing essentials. It should not be used except in very special situations. Using it can potentially destroy your system! Configuration Item: APT::Get::allow-remove-essential. Introduced in APT 1.1.</p>
<p><b>--allow-change-held-packages</b></p>
<p>Force yes; this is a dangerous option that will cause apt to continue without prompting if it is changing held packages. It should not be used except in very special situations. Using it can potentially destroy your system! Configuration Item: APT::Get::allow-change-held-packages. Introduced in APT 1.1.</p>
<p><b>--force-yes</b></p>
<p>Force yes; this is a dangerous option that will cause apt to continue without prompting if it is doing something potentially harmful. It should not be used except in very special situations. Using force-yes can potentially destroy your system! Configuration Item: APT::Get::force-yes. This is deprecated and replaced by <b>--allow-unauthenticated</b> , <b>--allow-downgrades</b> , <b>--allow-remove-essential</b> , <b>--allow-change-held-packages</b> in 1.1.</p>
<p><b>--print-uris</b></p>
<p>Instead of fetching the files to install their URIs are printed. Each URI will have the path, the destination file name, the size and the expected MD5 hash. Note that the file name to write to will not always match the file name on the remote site! This also works with the source and update commands. When used with the update command the MD5 and size are not included, and it is up to the user to decompress any compressed files. Configuration Item: APT::Get::Print-URIs.</p>
<p><b>--purge</b></p>
<p>Use purge instead of remove for anything that would be removed. An asterisk (&quot;*&quot;) will be displayed next to packages which are scheduled to be purged. <b>remove --purge</b> is equivalent to the <b>purge</b> command. Configuration Item: APT::Get::Purge.</p>
<p><b>--reinstall</b></p>
<p>Re-install packages that are already installed and at the newest version. Configuration Item: APT::Get::ReInstall.</p>
<p><b>--list-cleanup</b></p>
<p>This option is on by default; use --no-list-cleanup to turn it off. When it is on, <b>apt-get</b> will automatically manage the contents of /var/lib/apt/lists to ensure that obsolete files are erased. The only reason to turn it off is if you frequently change your sources list. Configuration Item: APT::Get::List-Cleanup.</p>
<p><b>-S</b>, <b>--snapshot</b></p>
<p>This option controls the snapshot chosen for archives with Snapshot: enable in the source entry. For example, <b>-S 20220102T030405Z</b> selects a snapshot from January 2nd, 2022 at 03:04:05 UTC. Configuration Item: APT::Snapshot; see also the <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) manual page.</p>
<p><b>-t</b>, <b>--target-release</b>, <b>--default-release</b></p>
<p>This option controls the default input to the policy engine; it creates a default pin at priority 990 using the specified release string. This overrides the general settings in /etc/apt/preferences. Specifically pinned packages are not affected by the value of this option. In short, this option lets you have simple control over which distribution packages will be retrieved from. Some common examples might be <b>-t '2.1*'</b>, <b>-t unstable</b> or <b>-t sid</b>. Configuration Item: APT::Default-Release; see also the <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5) manual page.</p>
<p><b>--trivial-only</b></p>
<p>Only perform operations that are 'trivial'. Logically this can be considered related to <b>--assume-yes</b>; where <b>--assume-yes</b> will answer yes to any prompt, <b>--trivial-only</b> will answer no. Configuration Item: APT::Get::Trivial-Only.</p>
<p><b>--mark-auto</b></p>
<p>After successful installation, mark all freshly installed packages as automatically installed, which will cause each of the packages to be removed when no more manually installed packages depend on this package. This is equally to running <b>apt-mark auto</b> for all installed packages. Configuration Item: APT::Get::Mark-Auto.</p>
<p><b>--no-remove</b></p>
<p>If any packages are to be removed apt-get immediately aborts without prompting. Configuration Item: APT::Get::Remove.</p>
<p><b>--auto-remove</b>, <b>--autoremove</b></p>
<p>If the command is either install or remove, then this option acts like running the autoremove command, removing unused dependency packages. Configuration Item: APT::Get::AutomaticRemove.</p>
<p><b>--only-source</b></p>
<p>Only has meaning for the source and build-dep commands. Indicates that the given source names are not to be mapped through the binary table. This means that if this option is specified, these commands will only accept source package names as arguments, rather than accepting binary package names and looking up the corresponding source package. Configuration Item: APT::Get::Only-Source.</p>
<p><b>--diff-only</b>, <b>--dsc-only</b>, <b>--tar-only</b></p>
<p>Download only the diff, dsc, or tar file of a source archive. Configuration Item: APT::Get::Diff-Only, APT::Get::Dsc-Only, and APT::Get::Tar-Only.</p>
<p><b>--arch-only</b></p>
<p>Only process architecture-dependent build-dependencies. Configuration Item: APT::Get::Arch-Only.</p>
<p><b>--indep-only</b></p>
<p>Only process architecture-independent build-dependencies. Configuration Item: APT::Get::Indep-Only.</p>
<p><b>--arch-only</b> <b>--indep-only</b></p>
<p>Only process build-dependencies that are neither architecture-dependent nor architecture-independent; intersection of the previous two options.</p>
<p><b>--allow-unauthenticated</b></p>
<p>Ignore if packages can't be authenticated and don't prompt about it. This can be useful while working with local repositories, but is a huge security risk if data authenticity isn't ensured in another way by the user itself. The usage of the <b>Trusted</b> option for <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) entries should usually be preferred over this global override. Configuration Item: APT::Get::AllowUnauthenticated.</p>
<p><b>--allow-insecure-repositories</b></p>
<p>Allow the update command to acquire unverifiable data from configured sources. APT will otherwise fail at the update command for repositories without valid cryptographically signatures. See also <b><a href="/docs/linux/man/8-apt-secure/">apt-secure</a></b>(8) for details on the concept and the implications. Configuration Item: Acquire::AllowInsecureRepositories.</p>
<p><b>--allow-releaseinfo-change</b></p>
<p>Allow the update command to continue downloading data from a repository which changed its information of the release contained in the repository indicating e.g a new major release. APT will fail at the update command for such repositories until the change is confirmed to ensure the user is prepared for the change. See also <b><a href="/docs/linux/man/8-apt-secure/">apt-secure</a></b>(8) for details on the concept and configuration.</p><p>Specialist options (--allow-releaseinfo-change-<i>field</i>) exist to allow changes only for certain fields like origin, label, codename, suite, version and defaultpin. See also <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5). Configuration Item: Acquire::AllowReleaseInfoChange.</p> <p><b>--show-progress</b></p>
<p>Show user friendly progress information in the terminal window when packages are installed, upgraded or removed. For a machine parsable version of this data see README.progress-reporting in the apt doc directory. Configuration Items: Dpkg::Progress and Dpkg::Progress-Fancy.</p>
<p><b>--with-source</b> <b></b><i>filename</i></p>
<p>Adds the given file as a source for metadata. Can be repeated to add multiple files. See <b>--with-source</b> description in <b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8) for further details.</p>
<p><b>-e</b><b></b><i>any</i>, <b>--error-on=</b><b></b><i>any</i></p>
<p>Fail the update command if any error occured, even a transient one.</p>
<p><b>-U</b>, <b>--update</b></p>
<p>Run the <b>update</b> command before the specified command. This is supported for commands installing, removing, or upgrading packages such as <b>install</b>, <b>remove</b>, <b>safe-upgrade</b>, <b>full-upgrade</b>. This can be useful to ensure a command always installs the latest versions, or, in combination with the <b>--snapshot</b> option to make sure the snapshot is present when install is being run.</p><p>Caveat: Due to technical limitations, locks are acquired individually for each phase, hence an install may fail to acquire locks after successfully executing the update. Until this is resolved, this is merely syntactic sugar for apt update &amp;&amp; apt install</p> <p><b>-h</b>, <b>--help</b></p>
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
<p>/etc/apt/apt.conf</p>
<p>APT configuration file. Configuration Item: Dir::Etc::Main.</p>
<p>/etc/apt/apt.conf.d/</p>
<p>APT configuration file fragments. Configuration Item: Dir::Etc::Parts.</p>
<p>/etc/apt/preferences</p>
<p>Version preferences file. This is where you would specify &quot;pinning&quot;, i.e. a preference to get certain packages from a separate source or from a different version of a distribution. Configuration Item: Dir::Etc::Preferences.</p>
<p>/etc/apt/preferences.d/</p>
<p>File fragments for the version preferences. Configuration Item: Dir::Etc::PreferencesParts.</p>
<p>/var/cache/apt/archives/</p>
<p>Storage area for retrieved package files. Configuration Item: Dir::Cache::Archives.</p>
<p>/var/cache/apt/archives/partial/</p>
<p>Storage area for package files in transit. Configuration Item: Dir::Cache::Archives (partial will be implicitly appended)</p>
<p>/var/lib/apt/lists/</p>
<p>Storage area for state information for each package resource specified in <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5) Configuration Item: Dir::State::Lists.</p>
<p>/var/lib/apt/lists/partial/</p>
<p>Storage area for state information in transit. Configuration Item: Dir::State::Lists (partial will be implicitly appended)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8), <b><a href="/docs/linux/man/8-apt-cdrom/">apt-cdrom</a></b>(8), <b><a href="/docs/linux/man/1-dpkg/">dpkg</a></b>(1), <b><a href="/docs/linux/man/5-sources-list/">sources.list</a></b>(5), <b><a href="/docs/linux/man/5-apt-conf/">apt.conf</a></b>(5), <b><a href="/docs/linux/man/7-apt-patterns/">apt-patterns</a></b>(7), <b><a href="/docs/linux/man/8-apt-config/">apt-config</a></b>(8), <b><a href="/docs/linux/man/8-apt-secure/">apt-secure</a></b>(8), The APT User's guide in /usr/share/doc/apt-doc/, <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5), the APT Howto.</p> <h2>DIAGNOSTICS</h2>
<p><b>apt-get</b> returns zero on normal operation, decimal 100 on error.</p> <h2>BUGS</h2>
<p><b>APT bug page</b>[1]. If you wish to report a bug in APT, please see /usr/share/doc/debian/bug-reporting.txt or the <b>reportbug</b>(1) command.</p> <h2>AUTHORS</h2>
<p><b>Jason Gunthorpe</b></p>

<p><b>APT team</b></p>
 <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>APT bug page</dd>
</dl>
<p>https://bugs.debian.org/src:apt</p>
