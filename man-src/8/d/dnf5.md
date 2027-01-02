---
title: "dnf5(8)"
name: "dnf5"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5/"
description: "dnf5 – DNF5 Package Management Utility"
---

<p>dnf5 – DNF5 Package Management Utility</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 &lt;command&gt; [options] [&lt;args&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>DNF5 &lt;https://github.com/rpm-software-management/dnf5/&gt; is the new version of DNF &lt;https://github.com/rpm-software-management/dnf/&gt;, a package manager for RPM-based Linux distributions. It has been completely rewritten in C++ aiming for better performance and reducing external dependencies.</p> <h2>COMMANDS</h2>
<p>Here is the list of the available commands. For more details see the separate man page for the specific command, f.e. <b>man dnf5 install</b>.</p> <dl> 
<dt><b>advisory</b></dt> 
<dd> <pre>Manage advisories.</pre>  </dd> 
<dt><b>autoremove</b></dt> 
<dd> <pre>Remove unneeded packages.</pre>  </dd> 
<dt><b>check</b></dt> 
<dd> <pre>Check for problems in the package database.</pre>  </dd> 
<dt><b>check-upgrade</b></dt> 
<dd> <pre>Check for available package upgrades.</pre>  </dd> 
<dt><b>clean</b></dt> 
<dd> <pre>Remove or invalidate cached data.</pre>  </dd> 
<dt><b>distro-sync</b></dt> 
<dd> <pre>Upgrade or downgrade installed packages to the latest available version.</pre>  </dd> 
<dt><b>downgrade</b></dt> 
<dd> <pre>Downgrade packages.</pre>  </dd> 
<dt><b>download</b></dt> 
<dd> <pre>Download packages.</pre>  </dd> 
<dt><b>environment</b></dt> 
<dd> <pre>Manage comps environments.</pre>  </dd> 
<dt><b>group</b></dt> 
<dd> <pre>Manage comps groups.</pre>  </dd> 
<dt><b>history</b></dt> 
<dd> <pre>Manage transaction history.</pre>  </dd> 
<dt><b>info</b></dt> 
<dd> <pre>Provide detailed information about installed or available packages.</pre>  </dd> 
<dt><b>install</b></dt> 
<dd> <pre>Install packages.</pre>  </dd> 
<dt><b>leaves</b></dt> 
<dd> <pre>List groups of leaf packages.</pre>  </dd> 
<dt><b>list</b></dt> 
<dd> <pre>List installed or available packages.</pre>  </dd> 
<dt><b>makecache</b></dt> 
<dd> <pre>Generate the metadata cache.</pre>  </dd> 
<dt><b>mark</b></dt> 
<dd> <pre>Change the reason of an installed package.</pre>  </dd> 
<dt><b>module</b></dt> 
<dd> <pre>Manage modules.</pre>  </dd> 
<dt><b>offline</b></dt> 
<dd> <pre>Manage offline transactions.</pre>  </dd> 
<dt><b>provides</b></dt> 
<dd> <pre>Find what package provides the given value.</pre>  </dd> 
<dt><b>reinstall</b></dt> 
<dd> <pre>Reinstall packages.</pre>  </dd> 
<dt><b>remove</b></dt> 
<dd> <pre>Remove packages.</pre>  </dd> 
<dt><b>replay</b></dt> 
<dd> <pre>Replay stored transactions.</pre>  </dd> 
<dt><b>repo</b></dt> 
<dd> <pre>Manage repositories.</pre>  </dd> 
<dt><b>repoquery</b></dt> 
<dd> <pre>Search for packages in repositories.</pre>  </dd> 
<dt><b>search</b></dt> 
<dd> <pre>Search for packages using keywords.</pre>  </dd> 
<dt><b>swap</b></dt> 
<dd> <pre>Remove software and install another in the single transaction.</pre>  </dd> 
<dt><b>system-upgrade</b></dt> 
<dd> <pre>Upgrade the system to a new major release.</pre>  </dd> 
<dt><b>upgrade</b></dt> 
<dd> <pre>Upgrade packages.</pre>  </dd> 
<dt><b>versionlock</b></dt> 
<dd> <pre>Protect packages from updates to newer versions.</pre>  </dd>
</dl><h3>Plugin commands</h3>
<p>Here is the list of the commands available as plugins. These are available after installing the <b>dnf5-plugins</b> package.</p> <dl> 
<dt><b>automatic</b></dt> 
<dd> <pre>Alternative CLI to <b>dnf upgrade</b> suitable to be executed automatically and regularly from systemd timers, cron jobs and similar.</pre>  </dd> 
<dt><b>builddep</b></dt> 
<dd> <pre>Install missing dependencies for building an RPM package.</pre>  </dd> 
<dt><b>changelog</b></dt> 
<dd> <pre>Show package changelogs.</pre>  </dd> 
<dt><b>config-manager</b></dt> 
<dd> <pre>Manages main configuration, repositories configuration, and variables.</pre>  </dd> 
<dt><b>copr</b></dt> 
<dd> <pre>Manage Copr repositories (add-ons provided by users/community/third-party).</pre>  </dd> 
<dt><b>needs-restarting</b></dt> 
<dd> <pre>Determine whether the system should be rebooted.</pre>  </dd> 
<dt><b>repoclosure</b></dt> 
<dd> <pre>Display a list of unresolved dependencies for repositories.</pre>  </dd> 
<dt><b>reposync</b></dt> 
<dd> <pre>Synchronize packages and metadata of a remote DNF repository to a local directory.</pre>  </dd>
</dl><h2>OPTIONS</h2>
<p>Following options are applicable in the general context for any <b>dnf5</b> command:</p> <dl> 
<dt><b><b>--assumeno</b></b></dt> 
<dd> <pre>Automatically answer no for all questions.</pre>  </dd>
</dl><dl> 
<dt><b><b>--allow-vendor-change</b></b></dt> 
<dd> <pre>Allow automatic package replacements from different vendors for RPM upgrades or downgrades.</pre>  </dd>
</dl><dl> 
<dt><b><b>--best</b></b></dt> 
<dd> <pre>Try the best available package versions in transactions.</pre>  <p>Specifically during dnf upgrade, which by default skips over updates that can not be installed for dependency reasons, the switch forces <b>DNF5</b> to only consider the latest packages. When running into packages with broken dependencies, <b>DNF5</b> will fail giving the reason why the latest version can not be installed.</p> <p>Note that the use of the newest available version is only guaranteed for the packages directly requested (e.g. as a command line arguments), and the solver may use older versions of dependencies to meet their requirements.</p> </dd> 
<dt><b><b>-C, --cacheonly</b></b></dt> 
<dd> <pre>Use only cached data for working with packages and repository metadata.
Cache won't be updated, even if it is expired.</pre>  </dd> 
<dt><b><b>--comment=COMMENT</b></b></dt> 
<dd> <pre>Add a comment to the transaction history.</pre>  </dd>
</dl><dl> 
<dt><b><b>--config=CONFIG_FILE_PATH</b></b></dt> 
<dd> <pre>Define configuration file location.</pre>  </dd> 
<dt><b><b>--debugsolver</b></b></dt> 
<dd> <pre>Dump additional data from solver for debugging purposes.
Data are saved in <b>./debugdata</b>.</pre>  </dd> 
<dt><b><b>--disable-plugin=PLUGIN_NAME,...</b></b></dt> 
<dd> <pre>Disable specified libdnf5 library plugins for the purpose of the current <b>DNF5</b> command.
This is a list option which can be specified multiple times.
Accepted values are names, or a glob of names.</pre>  </dd> 
<dt><b><b>--disable-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Temporarily disable active repositories for the purpose of the current <b>DNF5</b> command.
This is a list option which can be specified multiple times.
Accepted values are ids, or a glob of ids.</pre>  </dd> 
<dt><b><b>--dump-main-config</b></b></dt> 
<dd> <pre>Print main configuration values to stdout.</pre>  </dd>
</dl><dl> 
<dt><b><b>--dump-repo-config=REPO_ID,...</b></b></dt> 
<dd> <pre>Print repository configuration values to stdout.
This is a list option which can be specified multiple times.
Accepted values are ids, or a glob of ids.</pre>  </dd> 
<dt><b><b>--dump-variables</b></b></dt> 
<dd> <pre>Print variable values to stdout.</pre>  </dd> 
<dt><b><b>--enable-plugin=PLUGIN_NAME,...</b></b></dt> 
<dd> <pre>Enable specified libdnf5 library plugins for the purpose of the current <b>DNF5</b> command.
This is a list option which can be specified multiple times.
Accepted values are names, or a glob of names.</pre>  </dd> 
<dt><b><b>--enable-repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Temporarily enable additional repositories for the purpose of the current <b>DNF5</b> command.
This is a list option which can be specified multiple times.
Accepted values are ids, or a glob of ids.</pre>  </dd> 
<dt><b><b>--forcearch=ARCH</b></b></dt> 
<dd> <pre>Force the use of a specific architecture.
See <b>dnf5-forcearch(7)</b> for more info.</pre>  </dd>
</dl><dl> 
<dt><b><b>-h, --help</b></b></dt> 
<dd> <pre>Show the help.</pre>  </dd> 
<dt><b><b>--installroot=ABSOLUTE_PATH</b></b></dt> 
<dd> <pre>Setup installroot path.
Absolute path is required.
See <b>dnf5-installroot(7)</b> for more info.</pre>  </dd>
</dl><dl> 
<dt><b><b>--no-allow-vendor-change</b></b></dt> 
<dd> <pre>Do not allow automatic package replacements from different vendors for RPM upgrades or downgrades.
The behavior of this option can be fine-tuned with vendor change policy configuration.
See <b>dnf5.conf-vendorpolicy(5)</b> for more info.</pre>  </dd>
</dl><dl> 
<dt><b><b>--no-best</b></b></dt> 
<dd> <pre>Do not limit the transaction to the best candidates only.</pre>  </dd> 
<dt><b><b>--no-docs</b></b></dt> 
<dd> <pre>Do not install any files that are marked as a documentation (which includes man pages and texinfo documents).
It sets the <b>RPMTRANS_FLAG_NODOCS</b> flag.</pre>  </dd> 
<dt><b><b>--no-gpgchecks</b></b></dt> 
<dd> <pre>Skip checking OpenPGP signatures on packages (if <b>RPM</b> policy allows that).</pre>  </dd> 
<dt><b><b>--no-plugins</b></b></dt> 
<dd> <pre>Disable all libdnf5 plugins.</pre>  </dd> 
<dt><b><b>-q, --quiet</b></b></dt> 
<dd>In combination with a non-interactive command, shows just the relevant content. Suppresses messages notifying about the current state or actions of <b>DNF5</b>.</dd>
</dl><dl> 
<dt><b><b>--refresh</b></b></dt> 
<dd> <pre>Force refreshing metadata before running the command.</pre>  </dd> 
<dt><b><b>--color=&lt;color&gt;</b></b></dt> 
<dd> <pre>Control whether color is used in terminal output. Valid values are <b>always</b>, <b>never</b> and <b>auto</b> (default).</pre>  </dd> 
<dt><b><b>--repo=REPO_ID,...</b></b></dt> 
<dd> <pre>Enable just specified repositories.
This is a list option which can be specified multiple times.
Accepted values are ids, or a glob of ids.</pre>  </dd> 
<dt><b><b>--repofrompath=REPO_ID,REPO_PATH</b></b></dt> 
<dd>Specify a repository to add to the repositories only for this run. Can be used multiple times. <p>The new repository id is specified by <b>REPO_ID</b> and its baseurl by <b>REPO_PATH</b>. Variables in both values are substituted before creating the repo.</p> <p>The configuration of the new repository can be adjusted using options <b>--setopt=REPO_ID.option=value</b>.</p> <p>If you want only packages from this repository to be available, combine this option with <b>--repo=REPO_ID</b> switch.</p> </dd> 
<dt><b><b>--releasever=RELEASEVER</b></b></dt> 
<dd>Override the value of the distribution release (the <b>releasever</b> variable) in configuration files. This can affect cache paths, values in configuration files and mirrorlist URLs. Whenever <b>releasever</b> is set, <b>releasever_major</b> and <b>releasever_minor</b> will also be set by splitting <b>releasever</b> on the first <b>.</b>.</dd> 
<dt><b><b>--releasever-major=RELEASEVER_MAJOR</b></b></dt> 
<dd>Override the <b>releasever_major</b> variable, which is usually automatically detected or taken from the part of <b>$releasever</b> before the first <b>.</b>. Does not affect the setting of the <b>releasever</b> variable. Must be specified after <b>--releasever</b> on the command line, otherwise the major part of the <b>--releasever</b> will take precedent.</dd> 
<dt><b><b>--releasever-minor=RELEASEVER_MINOR</b></b></dt> 
<dd>Override the <b>releasever_minor</b> variable, which is usually automatically detected or taken from the part of <b>$releasever</b> after the first <b>.</b>. Does not affect the setting of the <b>releasever</b> variable. Must be specified after <b>--releasever</b> on the command line, otherwise the minor part of the <b>--releasever</b> will take precedent.</dd> 
<dt><b><b>--setopt=[REPO_ID.]OPTION=VALUE</b></b></dt> 
<dd> <pre>Override a configuration option from the configuration file.
The <b>REPO_ID</b> parameter is used to override options for repositories.</pre>  <p>Values for the options like <b>excludepkgs</b>, <b>includepkgs</b>, <b>installonlypkgs</b> and <b>tsflags</b> are appended to the original value, they do not override it. However, specifying an empty value (e.g. <b>--setopt=tsflags=</b>) will clear the option.</p> </dd> 
<dt><b><b>--setvar=VAR_NAME=VALUE</b></b></dt> 
<dd> <pre>Override a <b>DNF5</b> variable value, like <b>arch</b>, <b>releasever</b>, etc.</pre>  </dd> 
<dt><b><b>--skip-file-locks</b></b></dt> 
<dd> <pre>Skip acquiring file locks, such as the lock on the system repository.
See skip_system_repo_lock for more info.</pre>  </dd> 
<dt><b><b>--show-new-leaves</b></b></dt> 
<dd> <pre>Show newly installed leaf packages and packages that became leaves after a transaction.</pre>  </dd>
</dl><dl> 
<dt><b><b>--use-host-config</b></b></dt> 
<dd> <pre>Use configuration files and variable definitions from the host system rather than the installroot.
See <b>dnf5-installroot(7)</b> for more info.</pre>  </dd>
</dl><dl> 
<dt><b><b>--version</b></b></dt> 
<dd> <pre>Display the version of the dnf5 application and libdnf5 library, along with successfully loaded plugins and their versions, and then exit.</pre>  </dd>
</dl><dl> 
<dt><b><b>-y, --assumeyes</b></b></dt> 
<dd> <pre>Automatically answer yes for all questions.</pre>  </dd> 
<dt><b><b>-x PACKAGE-SPEC-N,..., --exclude=PACKAGE-SPEC-N,...</b></b></dt> 
<dd> <pre>Exclude packages specified in <b>PACKAGE-SPEC-N</b> arguments from the transaction.
This is a list option.</pre>  </dd>
</dl><h2>SPECIAL ARGUMENTS</h2> <dl> 
<dt><b><b>--</b></b></dt> 
<dd> <pre>Stop parsing command line options. All remaining arguments will be treated as positional arguments.</pre>  </dd>
</dl><h2>METADATA SYNCHRONIZATION</h2>
<p>Correct operation of <b>DNF5</b> depends on having an access to up-to-date data from the all enabled repositories, but contacting remote mirrors on every operation considerably slows it down and costs bandwidth for both the client and the repository provider. The <b>metadata_expire</b> repository configuration option is used by <b>DNF5</b> to determine whether a particular local copy of repository data is due to be re-synced. It is crucial that the repository providers set the option well, namely to a value where it is guaranteed that if particular metadata was available in time <b>T</b> on the server, then all packages it references will still be available for download from the server in time <b>T + metadata_expire</b>.</p>
<p>To further reduce the bandwidth load, some of the commands where having up-to-date metadata is not critical (e.g. the <b>group list</b> command) do not look at whether a repository is expired and whenever any version of it is locally available to the user's account, it will be used.</p>
<p>Refer to the <b>dnf5-caching(7)</b> for more info regarding metadata and packages caching.</p> <h2>CONFIGURATION FILES REPLACEMENT POLICY</h2>
<p>The updated packages could replace the old modified configuration files with the new ones or keep the older files. Neither of the files are actually replaced. To the conflicting ones <b>RPM</b> gives additional suffix to the origin name. Which file should maintain the true name after transaction is not controlled by package manager, but is specified by each package itself, following packaging guideline.</p> <h2>EXIT CODES</h2>
<p>The <b>dnf5</b> command in general exits with the following return values:</p> <dl> 
<dt><b><i>0</i></b></dt> 
<dd> <pre>Operation was successful.</pre>  </dd> 
<dt><b><i>1</i></b></dt> 
<dd> <pre>An error occurred during processing of the command.</pre>  </dd> 
<dt><b><i>2</i></b></dt> 
<dd> <pre>An error occurred during parsing the arguments.</pre>  </dd>
</dl><p>Other exit codes could be returned by the specific command itself, see its documentation for more info.</p> <h2>FILES</h2> <dl> 
<dt><b><b>Cache Files</b></b></dt> 
<dd>/var/cache/libdnf5/</dd> 
<dt><b><b>Main Configuration</b></b></dt> 
<dd>/etc/dnf/dnf.conf</dd> 
<dt><b><b>Repository Configuration</b></b></dt> 
<dd>/etc/yum.repos.d/</dd> 
<dt><b><b>Repository Persistence</b></b></dt> 
<dd>/var/lib/dnf/</dd> 
<dt><b><b>System State</b></b></dt> 
<dd>/usr/lib/sysimage/libdnf5/</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b><b>DNF5_FORCE_INTERACTIVE</b></b></dt> 
<dd>Override interactivity of the connected standard input/output. Set to <i>0</i> to pretend that the input/output is not connected to an interactive terminal and DNF5 should not ask any questions. Set to <i>1</i> to force DNF5 to ask questions even if the terminal is non-interactive. See --assumeno and --assumeyes options.</dd> 
<dt><b><b>DNF5_PLUGINS_DIR</b></b></dt> 
<dd>Override a directory with DNF5 application plugins. Set it to an empty string to disable loading the application plugins.</dd> 
<dt><b><b>LIBDNF_PLUGINS_CONFIG_DIR</b></b></dt> 
<dd>Override a directory with libdnf5 plugin's configuration files.</dd> 
<dt><b><b>SOURCE_DATE_EPOCH</b></b></dt> 
<dd>Specifies a timestamp given as number of seconds since UNIX epoch. When set, transaction timestamps in the history database are set to the specified time instead of the current time. Additionally, packages are ordered to ensure consistent transaction order.</dd>
</dl><p><b>TEMP</b>, <b>TEMPDIR</b>, <b>TMP</b>, <b>TMPDIR</b></p> <p>Override a path to a directory for temporary files. The directory must exist. Default value is <i>/tmp</i>.</p><h2>SEE ALSO</h2> <dl> 
<dt><b>Commands:</b></dt> 
<dd> <pre><b>dnf5-advisory(8)</b>, Advisory command
<b>dnf5-autoremove(8)</b>, Autoremove command
<b>dnf5-check(8)</b>, Check command
<b>dnf5-check-upgrade(8)</b>, Check-Upgrade command
<b>dnf5-clean(8)</b>, Clean command
<b>dnf5-distro-sync(8)</b>, Distro-Sync command
<b>dnf5-downgrade(8)</b>, Downgrade command
<b>dnf5-download(8)</b>, Download command
<b>dnf5-environment(8)</b>, Environment command
<b>dnf5-group(8)</b>, Group command
<b>dnf5-history(8)</b>, History command,
<b>dnf5-info(8)</b>, Info command
<b>dnf5-install(8)</b>, Install command
<b>dnf5-leaves(8)</b>, Leaves command
<b>dnf5-list(8)</b>, List command
<b>dnf5-makecache(8)</b>, Makecache command
<b>dnf5-mark(8)</b>, Mark command
<b>dnf5-module(8)</b>, Module command
<b>dnf5-offline(8)</b>, Offline command
<b>dnf5-provides(8)</b>, Provides command
<b>dnf5-reinstall(8)</b>, Reinstall command
<b>dnf5-remove(8)</b>, Remove command
<b>dnf5-repo(8)</b>, Repo command
<b>dnf5-repoquery(8)</b>, Repoquery command
<b>dnf5-search(8)</b>, Search command
<b>dnf5-swap(8)</b>, Swap command
<b>dnf5-system-upgrade(8)</b>, System-Upgrade command
<b>dnf5-upgrade(8)</b>, Upgrade command
<b>dnf5-versionlock(8)</b>, Versionlock command</pre>  </dd> 
<dt><b>Application Plugins:</b></dt> 
<dd> <pre><b>dnf5-automatic(8)</b>, Automatic command
<b>dnf5-builddep(8)</b>, Builddep command
<b>dnf5-changelog(8)</b>, Changelog command
<b>dnf5-config-manager(8)</b>, Config-manager command
<b>dnf5-copr(8)</b>, Copr command
<b>dnf5-needs-restarting(8)</b>, Needs-Restarting command
<b>dnf5-repoclosure(8)</b>, Repoclosure command
<b>dnf5-repomanage(8)</b>, Repomanage command
<b>dnf5-reposync(8)</b>, Reposync command</pre>  </dd> 
<dt><b>Library Plugins:</b></dt> 
<dd> <pre><b>libdnf5-actions(8)</b>, Actions plugin
<b>libdnf5-expired-pgp-keys(8)</b>, Expired PGP keys plugin
<b>libdnf5-local(8)</b>, Local plugin</pre>  </dd> 
<dt><b>Configuration:</b></dt> 
<dd> <pre><b>dnf5.conf(5)</b>, DNF5 Configuration Reference
<b>dnf5.conf-vendorpolicy(5)</b>, DNF5 Vendor Change Policy File Reference</pre>  </dd> 
<dt><b>Miscellaneous:</b></dt> 
<dd> <pre><b>dnf5-aliases(7)</b>, Aliases for command line arguments
<b>dnf5-caching(7)</b>, Caching
<b>dnf5-comps(7)</b>, Comps groups and environments
<b>dnf5-filtering(7)</b>, Packages filtering,
<b>dnf5-forcearch(7)</b>, Forcearch parameter
<b>dnf5-installroot(7)</b>, Installroot parameter
<b>dnf5-modularity(7)</b>, Modularity overview,
<b>dnf5-specs(7)</b>, Patterns specification
<b>dnf5-system-state(7)</b>, System state</pre>  </dd> 
<dt><b>Project homepage:</b></dt> 
<dd> <pre>&lt;https://github.com/rpm-software-management/dnf5&gt;</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
