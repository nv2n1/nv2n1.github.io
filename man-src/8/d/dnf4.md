---
title: "dnf4(8)"
name: "dnf4"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf4/"
description: "dnf4 – DNF Command Reference"
---

<p>dnf4 – DNF Command Reference</p> <h2>SYNOPSIS</h2>
<pre><code>dnf [options] &lt;command&gt; [&lt;args&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>DNF &lt;https://github.com/rpm-software-management/dnf/&gt; is the next upcoming major version of YUM &lt;http://yum.baseurl.org/&gt;, a package manager for RPM-based Linux distributions. It roughly maintains CLI compatibility with YUM and defines a strict API for extensions and plugins.</p>
<p>Plugins can modify or extend features of DNF or provide additional CLI commands on top of those mentioned below. If you know the name of such a command (including commands mentioned below), you may find/install the package which provides it using the appropriate virtual provide in the form of <b>dnf-command(&lt;alias&gt;)</b>, where <b>&lt;alias&gt;</b> is the name of the command; e.g. <b>dnf install</b> <b>'dnf-command(versionlock)'</b> installs a <b>versionlock</b> plugin. This approach also applies to specifying dependencies of packages that require a particular DNF command.</p>
<p>Return values:</p> <ul> <li><b>0</b> : Operation was successful.</li> <li><b>1</b> : An error occurred, which was handled by dnf.</li> <li><b>3</b> : An unknown unhandled error occurred during operation.</li> <li><b>100</b>: See check-update</li> <li><b>200</b>: There was a problem with acquiring or releasing of locks.</li>
</ul><p>Available commands:</p> <ul> <li>alias</li> <li>autoremove</li> <li>check</li> <li>check-update</li> <li>clean</li> <li>deplist</li> <li>distro-sync</li> <li>downgrade</li> <li>group</li> <li>help</li> <li>history</li> <li>info</li> <li>install</li> <li>list</li> <li>makecache</li> <li>mark</li> <li>module</li> <li>provides</li> <li>reinstall</li> <li>remove</li> <li>repoinfo</li> <li>repolist</li> <li>repoquery</li> <li>repository-packages</li> <li>search</li> <li>shell</li> <li>swap</li> <li>updateinfo</li> <li>upgrade</li> <li>upgrade-minimal</li>
</ul><p>Additional information:</p> <ul> <li>Options</li> <li>Specifying Packages</li> <li>Specifying Provides</li> <li>Specifying File Provides</li> <li>Specifying Groups</li> <li>Specifying Transactions</li> <li>Metadata Synchronization</li> <li>Configuration Files Replacement Policy</li> <li>Files</li> <li>See Also</li>
</ul><h2>OPTIONS</h2> <dl> 
<dt><b><b>-4</b></b></dt> 
<dd>Resolve to IPv4 addresses only.</dd> 
<dt><b><b>-6</b></b></dt> 
<dd>Resolve to IPv6 addresses only.</dd> 
<dt><b><b>--advisory=&lt;advisory&gt;, --advisories=&lt;advisory&gt;</b></b></dt> 
<dd>Include packages corresponding to the advisory ID, Eg. FEDORA-2201-123. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd> 
<dt><b><b>--allowerasing</b></b></dt> 
<dd>Allow erasing of installed packages to resolve dependencies. This option could be used as an alternative to the <b>yum swap</b> command where packages to remove are not explicitly defined.</dd> 
<dt><b><b>--assumeno</b></b></dt> 
<dd>Automatically answer no for all questions.</dd> 
<dt><b><b>-b, --best</b></b></dt> 
<dd>Try the best available package versions in transactions. Specifically during dnf upgrade, which by default skips over updates that can not be installed for dependency reasons, the switch forces DNF to only consider the latest packages. When running into packages with broken dependencies, DNF will fail giving a reason why the latest version can not be installed. <p>Note that the use of the newest available version is only guaranteed for the packages directly requested (e.g. as a command line arguments), and the solver may use older versions of dependencies to meet their requirements.</p> </dd> 
<dt><b><b>--bugfix</b></b></dt> 
<dd>Include packages that fix a bugfix issue. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd> 
<dt><b><b>--bz=&lt;bugzilla&gt;, --bzs=&lt;bugzilla&gt;</b></b></dt> 
<dd>Include packages that fix a Bugzilla ID, Eg. 123123. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd> 
<dt><b><b>-C, --cacheonly</b></b></dt> 
<dd>Run entirely from system cache, don't update the cache and use it even in case it is expired. <p>DNF uses a separate cache for each user under which it executes. The cache for the root user is called the system cache. This switch allows a regular user read-only access to the system cache, which usually is more fresh than the user's and thus he does not have to wait for metadata sync.</p> </dd> 
<dt><b><b>--color=&lt;color&gt;</b></b></dt> 
<dd>Control whether color is used in terminal output. Valid values are <b>always</b>, <b>never</b> and <b>auto</b> (default).</dd> 
<dt><b><b>--comment=&lt;comment&gt;</b></b></dt> 
<dd>Add a comment to the transaction history.</dd> 
<dt><b><b>-c &lt;config file&gt;, --config=&lt;config file&gt;</b></b></dt> 
<dd>Configuration file location.</dd> 
<dt><b><b>--cve=&lt;cves&gt;, --cves=&lt;cves&gt;</b></b></dt> 
<dd>Include packages that fix a CVE (Common Vulnerabilities and Exposures) ID (&lt;http://cve.mitre.org/about/&gt;), Eg. CVE-2201-0123. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd> 
<dt><b><b>-d &lt;debug level&gt;, --debuglevel=&lt;debug level&gt;</b></b></dt> 
<dd>Debugging output level. This is an integer value between 0 (no additional information strings) and 10 (shows all debugging information, even that not understandable to the user), default is 2. Deprecated, use <b>-v</b> instead.</dd> 
<dt><b><b>--debugsolver</b></b></dt> 
<dd>Dump data aiding in dependency solver debugging into <b>./debugdata</b>.</dd>
</dl><dl> 
<dt><b><b>--disableexcludes={all|main|&lt;repoid&gt;}, --disableexcludepkgs={all|main|&lt;repoid&gt;}</b></b></dt> 
<dd>Disable <b>excludepkgs</b> and <b>includepkgs</b> configuration options. Takes one of the following three options:</dd>
</dl> <ul> <li><b>all</b>, disables all <b>excludepkgs</b> and <b>includepkgs</b> configurations</li> <li><b>main</b>, disables <b>excludepkgs</b> and <b>includepkgs</b> defined in the <b>[main]</b> section</li> <li><b>repoid</b>, disables <b>excludepkgs</b> and <b>includepkgs</b> defined for the given repository</li>
</ul>
<p>Note that the --exclude option appends to the <b>[main]</b> <b>excludepkgs</b> configuration and therefore is disabled when <b>main</b> or <b>all</b> is specified.</p>
<dl> 
<dt><b><b>--disable, --set-disabled</b></b></dt> 
<dd>Disable specified repositories (automatically saves). The option has to be used together with the <b>config-manager</b> command (dnf-plugins-core).</dd>
</dl><dl> 
<dt><b><b>--disableplugin=&lt;plugin names&gt;</b></b></dt> 
<dd>Disable the listed plugins specified by names or globs.</dd> 
<dt><b><b>--disablerepo=&lt;repoid&gt;</b></b></dt> 
<dd>Temporarily disable active repositories for the purpose of the current dnf command. Accepts an id, a comma-separated list of ids, or a glob of ids. This option can be specified multiple times, but is mutually exclusive with <b>--repo</b>.</dd> 
<dt><b><b>--downloaddir=&lt;path&gt;, --destdir=&lt;path&gt;</b></b></dt> 
<dd>Redirect downloaded packages to provided directory. The option has to be used together with the --downloadonly command line option, with the <b>download</b>, <b>modulesync</b>, <b>reposync</b> or <b>system-upgrade</b> commands (dnf-plugins-core).</dd>
</dl><dl> 
<dt><b><b>--downloadonly</b></b></dt> 
<dd>Download the resolved package set without performing any rpm transaction (install/upgrade/erase). <p>Packages are removed after the next successful transaction. This applies also when used together with <b>--destdir</b> option as the directory is considered as a part of the DNF cache. To persist the packages, use the <b>download</b> command instead.</p> </dd> 
<dt><b><b>-e &lt;error level&gt;, --errorlevel=&lt;error level&gt;</b></b></dt> 
<dd>Error output level. This is an integer value between 0 (no error output) and 10 (shows all error messages), default is 3. Deprecated, use <b>-v</b> instead.</dd> 
<dt><b><b>--enable, --set-enabled</b></b></dt> 
<dd>Enable specified repositories (automatically saves). The option has to be used together with the <b>config-manager</b> command (dnf-plugins-core).</dd> 
<dt><b><b>--enableplugin=&lt;plugin names&gt;</b></b></dt> 
<dd>Enable the listed plugins specified by names or globs.</dd> 
<dt><b><b>--enablerepo=&lt;repoid&gt;</b></b></dt> 
<dd>Temporarily enable additional repositories for the purpose of the current dnf command. Accepts an id, a comma-separated list of ids, or a glob of ids. This option can be specified multiple times.</dd> 
<dt><b><b>--enhancement</b></b></dt> 
<dd>Include enhancement relevant packages. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd>
</dl><dl> 
<dt><b><b>-x &lt;package-file-spec&gt;, --exclude=&lt;package-file-spec&gt;</b></b></dt> 
<dd>Exclude packages specified by <b>&lt;package-file-spec&gt;</b> from the operation.</dd> 
<dt><b><b>--excludepkgs=&lt;package-file-spec&gt;</b></b></dt> 
<dd>Deprecated option. It was replaced by the --exclude option.</dd> 
<dt><b><b>--forcearch=&lt;arch&gt;</b></b></dt> 
<dd>Force the use of an architecture. Any architecture can be specified. However, use of an architecture not supported natively by your CPU will require emulation of some kind. This is usually through QEMU. The behavior of <b>--forcearch</b> can be configured by using the arch and ignorearch configuration options with values <b>&lt;arch&gt;</b> and <b>True</b> respectively.</dd> 
<dt><b><b>-h, --help, --help-cmd</b></b></dt> 
<dd>Show the help.</dd>
</dl><dl> 
<dt><b><b>--installroot=&lt;path&gt;</b></b></dt> 
<dd>Specifies an alternative installroot, relative to where all packages will be installed. Think of this like doing <b>chroot &lt;root&gt; dnf</b>, except using <b>--installroot</b> allows dnf to work before the chroot is created. It requires absolute path.</dd>
</dl><ul> <li><i>cachedir</i>, <i>log files</i>, <i>releasever</i>, and <i>gpgkey</i> are taken from or stored in the installroot. <i>Gpgkeys</i> are imported into the installroot from a path relative to the host which can be specified in the repository section of configuration files.</li> <li><i>configuration file</i> and reposdir are searched inside the installroot first. If they are not present, they are taken from the host system. Note: When a path is specified within a command line argument (<b>--config=&lt;config file&gt;</b> in case of <i>configuration file</i> and <b>--setopt=reposdir=&lt;reposdir&gt;</b> for <i>reposdir</i>) then this path is always relative to the host with no exceptions.</li> <li><i>vars</i> are taken from the host system or installroot according to reposdir . When <i>reposdir</i> path is specified within a command line argument, vars are taken from the installroot. When varsdir paths are specified within a command line argument (<b>--setopt=varsdir=&lt;reposdir&gt;</b>) then those path are always relative to the host with no exceptions.</li> <li>The <i>pluginpath</i> and <i>pluginconfpath</i> are relative to the host.</li>
</ul><p>Note: You may also want to use the command-line option <b>--releasever=&lt;release&gt;</b> when creating the installroot, otherwise the <i>$releasever</i> value is taken from the rpmdb within the installroot (and thus it is empty at the time of creation and the transaction will fail). If <b>--releasever=/</b> is used, the releasever will be detected from the host (<b>/</b>) system. The new installroot path at the time of creation does not contain the <i>repository</i>, <i>releasever</i> and <i>dnf.conf</i> files.</p><p>On a modular system you may also want to use the <b>--setopt=module_platform_id=&lt;module_platform_name:stream&gt;</b> command-line option when creating the installroot, otherwise the module_platform_id value will be taken from the <b>/etc/os-release</b> file within the installroot (and thus it will be empty at the time of creation, the modular dependency could be unsatisfied and modules content could be excluded).</p>
<p>Installroot examples:</p> <dl> 
<dt><b><b>dnf --installroot=&lt;installroot&gt; --releasever=&lt;release&gt; install system-release</b></b></dt> 
<dd>Permanently sets the <b>releasever</b> of the system in the <b>&lt;installroot&gt;</b> directory to <b>&lt;release&gt;</b>.</dd> 
<dt><b><b>dnf --installroot=&lt;installroot&gt; --setopt=reposdir=&lt;path&gt; --config /path/dnf.conf upgrade</b></b></dt> 
<dd>Upgrades packages inside the installroot from a repository described by <b>--setopt</b> using configuration from <b>/path/dnf.conf</b>.</dd>
</dl>
<dl> 
<dt><b><b>--newpackage</b></b></dt> 
<dd>Include newpackage relevant packages. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd> 
<dt><b><b>--noautoremove</b></b></dt> 
<dd>Disable removal of dependencies that are no longer used. It sets clean_requirements_on_remove configuration option to <b>False</b>.</dd> 
<dt><b><b>--nobest</b></b></dt> 
<dd>Set best option to <b>False</b>, so that transactions are not limited to best candidates only.</dd> 
<dt><b><b>--nodocs</b></b></dt> 
<dd>Do not install documentation. Sets the rpm flag 'RPMTRANS_FLAG_NODOCS'.</dd> 
<dt><b><b>--nogpgcheck</b></b></dt> 
<dd>Skip checking GPG signatures on packages (if RPM policy allows).</dd> 
<dt><b><b>--noplugins</b></b></dt> 
<dd>Disable all plugins.</dd>
</dl><dl> 
<dt><b><b>--obsoletes</b></b></dt> 
<dd>This option has an effect on an install/update, it enables dnf's obsoletes processing logic. For more information see the obsoletes option. <p>This option also displays capabilities that the package obsoletes when used together with the repoquery command.</p> <p>Configuration Option: obsoletes</p> </dd> 
<dt><b><b>-q, --quiet</b></b></dt> 
<dd>In combination with a non-interactive command, shows just the relevant content. Suppresses messages notifying about the current state or actions of DNF.</dd> 
<dt><b><b>-R &lt;minutes&gt;, --randomwait=&lt;minutes&gt;</b></b></dt> 
<dd>Maximum command wait time.</dd>
</dl><dl> 
<dt><b><b>--refresh</b></b></dt> 
<dd>Set metadata as expired before running the command.</dd> 
<dt><b><b>--releasever=&lt;release&gt;</b></b></dt> 
<dd>Configure DNF as if the distribution release was <b>&lt;release&gt;</b>. This can affect cache paths, values in configuration files and mirrorlist URLs.</dd> 
<dt><b><b>--releasever_major=&lt;major version&gt;</b></b></dt> 
<dd>Override the releasever_major variable, which is usually automatically detected or taken from the part of <b>$releasever</b> before the first <b>.</b>. This option does not affect the <b>$releasever</b> variable.</dd> 
<dt><b><b>--releasever_minor=&lt;minor version&gt;</b></b></dt> 
<dd>Override the releasever_minor variable, which is usually automatically detected or taken from the part of <b>$releasever</b> after the first <b>.</b>. This option does not affect the <b>$releasever</b> variable.</dd>
</dl><dl> 
<dt><b><b>--repofrompath &lt;repo&gt;,&lt;path/url&gt;</b></b></dt> 
<dd>Specify a repository to add to the repositories for this query. This option can be used multiple times.</dd>
</dl><ul> <li>The repository label is specified by <b>&lt;repo&gt;</b>.</li> <li>The path or url to the repository is specified by <b>&lt;path/url&gt;</b>. It is the same path as a baseurl and can be also enriched by the repo variables.</li> <li>The configuration for the repository can be adjusted using --setopt=&lt;repo&gt;.&lt;option&gt;=&lt;value&gt;.</li> <li>If you want to view only packages from this repository, combine this with the <b>--repo=&lt;repo&gt;</b> or <b>--disablerepo=&quot;*&quot;</b> switches.</li>
</ul><dl> 
<dt><b><b>--repo=&lt;repoid&gt;, --repoid=&lt;repoid&gt;</b></b></dt> 
<dd>Enable just specific repositories by an id or a glob. Can be used multiple times with accumulative effect. It is basically a shortcut for <b>--disablerepo=&quot;*&quot; --enablerepo=&lt;repoid&gt;</b> and is mutually exclusive with the <b>--disablerepo</b> option.</dd> 
<dt><b><b>--rpmverbosity=&lt;name&gt;</b></b></dt> 
<dd>RPM debug scriptlet output level. Sets the debug level to <b>&lt;name&gt;</b> for RPM scriptlets. For available levels, see the <b>rpmverbosity</b> configuration option.</dd> 
<dt><b><b>--sec-severity=&lt;severity&gt;, --secseverity=&lt;severity&gt;</b></b></dt> 
<dd>Includes packages that provide a fix for an issue of the specified severity. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd> 
<dt><b><b>--security</b></b></dt> 
<dd>Includes packages that provide a fix for a security issue. Applicable for the <b>install</b>, <b>repoquery</b>, <b>updateinfo</b>, <b>upgrade</b> and <b>offline-upgrade</b> (dnf-plugins-core) commands.</dd>
</dl><dl> 
<dt><b><b>--setopt=&lt;option&gt;=&lt;value&gt;</b></b></dt> 
<dd>Override a configuration option from the configuration file. To override configuration options for repositories, use <b>repoid.option</b> for the <b>&lt;option&gt;</b>. Values for configuration options like <b>excludepkgs</b>, <b>includepkgs</b>, <b>installonlypkgs</b> and <b>tsflags</b> are appended to the original value, they do not override it. However, specifying an empty value (e.g. <b>--setopt=tsflags=</b>) will clear the option.</dd>
</dl><dl> 
<dt><b><b>--skip-broken</b></b></dt> 
<dd>Resolve depsolve problems by removing packages that are causing problems from the transaction. It is an alias for the strict configuration option with value <b>False</b>. Additionally, with the enable and disable module subcommands it allows one to perform an action even in case of broken modular dependencies.</dd> 
<dt><b><b>--showduplicates</b></b></dt> 
<dd>Show duplicate packages in repositories. Applicable for the list and search commands.</dd>
</dl><dl> 
<dt><b><b>--transient</b></b></dt> 
<dd>Applicable only on bootc (bootable containers) systems. Perform transactions using a transient overlay which will be lost on the next reboot. See also the persistence configuration option.</dd>
</dl><dl> 
<dt><b><b>-v, --verbose</b></b></dt> 
<dd>Verbose operation, show debug messages.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Show DNF version and exit.</dd> 
<dt><b><b>-y, --assumeyes</b></b></dt> 
<dd>Automatically answer yes for all questions.</dd>
</dl><p>List options are comma-separated. Command-line options override respective settings from configuration files.</p> <h2>COMMANDS</h2>
<p>For an explanation of <b>&lt;package-spec&gt;</b>, <b>&lt;package-file-spec&gt;</b> and <b>&lt;package-name-spec&gt;</b> see Specifying Packages.</p>
<p>For an explanation of <b>&lt;provide-spec&gt;</b> see Specifying Provides.</p>
<p>For an explanation of <b>&lt;group-spec&gt;</b> see Specifying Groups.</p>
<p>For an explanation of <b>&lt;module-spec&gt;</b> see Specifying Modules.</p>
<p>For an explanation of <b>&lt;transaction-spec&gt;</b> see Specifying Transactions.</p> <h3>Alias Command</h3>
<pre>Command: <b>alias</b></pre>

<p>Allows the user to define and manage a list of aliases (in the form <b>&lt;name=value&gt;</b>), which can be then used as dnf commands to abbreviate longer command sequences. For examples on using the alias command, see Alias Examples. For examples on the alias processing, see Alias Processing Examples.</p>
<p>To use an alias (name=value), the name must be placed as the first &quot;command&quot; (e.g. the first argument that is not an option). It is then replaced by its value and the resulting sequence is again searched for aliases. The alias processing stops when the first found command is not a name of any alias.</p>
<p>In case the processing would result in an infinite recursion, the original arguments are used instead.</p>
<p>Also, like in shell aliases, if the result starts with a <b>\</b>, the alias processing will stop.</p>
<p>All aliases are defined in configuration files in the <b>/etc/dnf/aliases.d/</b> directory in the [aliases] section, and aliases created by the alias command are written to the <b>USER.conf</b> file. In case of conflicts, the <b>USER.conf</b> has the highest priority, and alphabetical ordering is used for the rest of the configuration files.</p>
<p>Optionally, there is the <b>enabled</b> option in the <b>[main]</b> section defaulting to True. This can be set for each file separately in the respective file, or globally for all aliases in the <b>ALIASES.conf</b> file.</p>
<p><b>dnf alias [options] [list] [&lt;name&gt;...]</b></p> <p>List aliases with their final result. The <b>[&lt;alias&gt;...]</b> parameter further limits the result to only those aliases matching it.</p><p><b>dnf alias [options] add &lt;name=value&gt;...</b></p> <p>Create new aliases.</p><p><b>dnf alias [options] delete &lt;name&gt;...</b></p> <p>Delete aliases.</p><h3>Alias Examples</h3> <dl> 
<dt><b><b>dnf alias list</b></b></dt> 
<dd>Lists all defined aliases.</dd> 
<dt><b><b>dnf alias add rm=remove</b></b></dt> 
<dd>Adds a new command alias called <b>rm</b> which works the same as the <b>remove</b> command.</dd> 
<dt><b><b>dnf alias add upgrade=&quot;\upgrade --skip-broken --disableexcludes=all --obsoletes&quot;</b></b></dt> 
<dd>Adds a new command alias called <b>upgrade</b> which works the same as the <b>upgrade</b> command, with additional options. Note that the original <b>upgrade</b> command is prefixed with a <b>\</b> to prevent an infinite loop in alias processing.</dd>
</dl><h3>Alias Processing Examples</h3>
<p>If there are defined aliases <b>in=install</b> and <b>FORCE=&quot;--skip-broken --disableexcludes=all&quot;</b>:</p> <ul> <li><b>dnf FORCE in</b> will be replaced with <b>dnf --skip-broken --disableexcludes=all install</b></li> <li><b>dnf in FORCE</b> will be replaced with <b>dnf install FORCE</b> (which will fail)</li>
</ul><p>If there is defined alias <b>in=install</b>:</p> <ul> <li><b>dnf in</b> will be replaced with <b>dnf install</b></li> <li><b>dnf --repo updates in</b> will be replaced with <b>dnf --repo updates in</b> (which will fail)</li>
</ul><h3>Autoremove Command</h3>
<pre>Command: <b>autoremove</b>
Aliases for explicit NEVRA matching: <b>autoremove-n</b>, <b>autoremove-na</b>, <b>autoremove-nevra</b></pre>

<p><b>dnf [options] autoremove</b></p> <p>Removes all packages from the system that were originally installed as dependencies of user-installed packages, but which are no longer required by any such package.</p><p><b>dnf [options] autoremove &lt;spec&gt;...</b></p> <p>This is an alias for the Remove Command command with clean_requirements_on_remove set to <b>True</b>. It removes the specified packages from the system along with any packages depending on the packages being removed. Each <b>&lt;spec&gt;</b> can be either a <b>&lt;package-spec&gt;</b>, which specifies a package directly, or a <b>@&lt;group-spec&gt;</b>, which specifies an (environment) group which contains it. It also removes any dependencies that are no longer needed.</p><p>There are also a few specific autoremove commands <b>autoremove-n</b>, <b>autoremove-na</b> and <b>autoremove-nevra</b> that allow the specification of an exact argument in the NEVRA (name-epoch:version-release.architecture) format.</p>
<p>This command by default does not force a sync of expired metadata. See also Metadata Synchronization.</p> <h3>Check Command</h3>
<pre>Command: <b>check</b></pre>

<p><b>dnf [options] check [--dependencies] [--duplicates] [--obsoleted] [--provides]</b></p> <p>Checks the local packagedb and produces information on any problems it finds. You can limit the checks to be performed by using the <b>--dependencies</b>, <b>--duplicates</b>, <b>--obsoleted</b> and <b>--provides</b> options (the default is to check everything).</p><h3>Check-Update Command</h3>
<pre>Command: <b>check-update</b>
Aliases: <b>check-upgrade</b></pre>
 <dl> 
<dt><b><b>dnf [options] check-update [--changelogs] [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Non-interactively checks if updates of the specified packages are available. If no <b>&lt;package-file-spec&gt;</b> is given, checks whether any updates at all are available for your system. DNF exit code will be 100 when there are updates available and a list of the updates will be printed, 0 if not and 1 if an error occurs. If <b>--changelogs</b> option is specified, also changelog delta of packages about to be updated is printed. <p>Please note that having a specific newer version available for an installed package (and reported by <b>check-update</b>) does not imply that subsequent <b>dnf upgrade</b> will install it. The difference is that <b>dnf upgrade</b> has restrictions (like package dependencies being satisfied) to take into account.</p> <p>The output is affected by the autocheck_running_kernel configuration option.</p> </dd>
</dl><h3>Clean Command</h3>
<pre>Command: <b>clean</b></pre>

<p>Performs cleanup of temporary files kept for repositories. This includes any such data left behind from disabled or removed repositories as well as for different distribution release versions.</p> <dl> 
<dt><b><b>dnf clean dbcache</b></b></dt> 
<dd>Removes cache files generated from the repository metadata. This forces DNF to regenerate the cache files the next time it is run.</dd> 
<dt><b><b>dnf clean expire-cache</b></b></dt> 
<dd>Marks the repository metadata expired. DNF will re-validate the cache for each repository the next time it is used.</dd> 
<dt><b><b>dnf clean metadata</b></b></dt> 
<dd>Removes repository metadata. Those are the files which DNF uses to determine the remote availability of packages. Using this option will make DNF download all the metadata the next time it is run.</dd> 
<dt><b><b>dnf clean packages</b></b></dt> 
<dd>Removes any cached packages from the system.</dd> 
<dt><b><b>dnf clean all</b></b></dt> 
<dd>Does all of the above.</dd>
</dl><h3>Deplist Command</h3> <dl> 
<dt><b><b>dnf [options] deplist [&lt;select-options&gt;] [&lt;query-options&gt;] [&lt;package-spec&gt;]</b></b></dt> 
<dd>Deprecated alias for dnf repoquery --deplist.</dd>
</dl><h3>Distro-Sync Command</h3>
<pre>Command: <b>distro-sync</b>
Aliases: <b>dsync</b>
Deprecated aliases: <b>distrosync</b>, <b>distribution-synchronization</b></pre>
 <dl> 
<dt><b><b>dnf distro-sync [&lt;package-spec&gt;...]</b></b></dt> 
<dd>As necessary upgrades, downgrades or keeps selected installed packages to match the latest version available from any enabled repository. If no package is given, all installed packages are considered. <p>See also Configuration Files Replacement Policy.</p> </dd>
</dl><h3>Downgrade Command</h3>
<pre>Command: <b>downgrade</b>
Aliases: <b>dg</b></pre>
 <dl> 
<dt><b><b>dnf [options] downgrade &lt;package-spec&gt;...</b></b></dt> 
<dd>Downgrades the specified packages to the highest installable package of all known lower versions if possible. When version is given and is lower than version of installed package then it downgrades to target version.</dd>
</dl><h3>Group Command</h3>
<pre>Command: <b>group</b>
Aliases: <b>grp</b>
Deprecated aliases: <b>groups</b>, <b>grouplist</b>, <b>groupinstall</b>, <b>groupupdate</b>, <b>groupremove</b>, <b>grouperase</b>, <b>groupinfo</b></pre>

<p>Groups are virtual collections of packages. DNF keeps track of groups that the user selected (&quot;marked&quot;) installed and can manipulate the comprising packages with simple commands.</p> <dl> 
<dt><b><b>dnf [options] group [summary] &lt;group-spec&gt;</b></b></dt> 
<dd>Display overview of how many groups are installed and available. With a spec, limit the output to the matching groups. <b>summary</b> is the default groups subcommand.</dd> 
<dt><b><b>dnf [options] group info &lt;group-spec&gt;</b></b></dt> 
<dd>Display package lists of a group. Shows which packages are installed or available from a repository when <b>-v</b> is used.</dd> 
<dt><b><b>dnf [options] group install [--with-optional] &lt;group-spec&gt;...</b></b></dt> 
<dd>Mark the specified group installed and install packages it contains. Also include <i>optional</i> packages of the group if <b>--with-optional</b> is specified. All <i>Mandatory</i> and <i>Default</i> packages will be installed whenever possible. Conditional packages are installed if they meet their requirement. If the group is already (partially) installed, the command installs the missing packages from the group. Depending on the value of obsoletes configuration option group installation takes obsoletes into account.</dd>
</dl><dl> 
<dt><b><b>dnf [options] group list &lt;group-spec&gt;...</b></b></dt> 
<dd>List all matching groups, either among installed or available groups. If nothing is specified, list all known groups. <b>--installed</b> and <b>--available</b> options narrow down the requested list. Records are ordered by the <i>display_order</i> tag defined in comps.xml file. Provides a list of all hidden groups by using option <b>--hidden</b>. Provides group IDs when the <b>-v</b> or <b>--ids</b> options are used.</dd> 
<dt><b><b>dnf [options] group remove &lt;group-spec&gt;...</b></b></dt> 
<dd>Mark the group removed and remove those packages in the group from the system which do not belong to another installed group and were not installed explicitly by the user.</dd> 
<dt><b><b>dnf [options] group upgrade &lt;group-spec&gt;...</b></b></dt> 
<dd>Upgrades the packages from the group and upgrades the group itself. The latter comprises of installing packages that were added to the group by the distribution and removing packages that got removed from the group as far as they were not installed explicitly by the user.</dd>
</dl><p>Groups can also be marked installed or removed without physically manipulating any packages:</p> <dl> 
<dt><b><b>dnf [options] group mark install &lt;group-spec&gt;...</b></b></dt> 
<dd>Mark the specified group installed. No packages will be installed by this command, but the group is then considered installed.</dd> 
<dt><b><b>dnf [options] group mark remove &lt;group-spec&gt;...</b></b></dt> 
<dd>Mark the specified group removed. No packages will be removed by this command.</dd>
</dl><p>See also Configuration Files Replacement Policy.</p> <h3>Help Command</h3>
<pre>Command: <b>help</b></pre>
 <dl> 
<dt><b><b>dnf help [&lt;command&gt;]</b></b></dt> 
<dd>Displays the help text for all commands. If given a command name then only displays help for that particular command.</dd>
</dl><h3>History Command</h3>
<pre>Command: <b>history</b>
Aliases: <b>hist</b></pre>

<p>The history command allows the user to view what has happened in past transactions and act according to this information (assuming the <b>history_record</b> configuration option is set).</p> <dl> 
<dt><b><b>dnf history [list] [--reverse] [&lt;spec&gt;...]</b></b></dt> 
<dd>The default history action is listing information about given transactions in a table. Each <b>&lt;spec&gt;</b> can be either a <b>&lt;transaction-spec&gt;</b>, which specifies a transaction directly, or a <b>&lt;transaction-spec&gt;..&lt;transaction-spec&gt;</b>, which specifies a range of transactions, or a <b>&lt;package-name-spec&gt;</b>, which specifies a transaction by a package which it manipulated. When no transaction is specified, list all known transactions. <p>Note that transient transactions (see --transient) will be listed even though they do not make persistent changes to files under <b>/usr</b> or to the RPM database.</p> <p>The &quot;Action(s)&quot; column lists each type of action taken in the transaction. The possible values are:</p> </dd>
</dl> <ul> <li>Install (I): a new package was installed on the system</li> <li>Downgrade (D): an older version of a package replaced the previously-installed version</li> <li>Obsolete (O): an obsolete package was replaced by a new package</li> <li>Upgrade (U): a newer version of the package replaced the previously-installed version</li> <li>Remove (E): a package was removed from the system</li> <li>Reinstall (R): a package was reinstalled with the same version</li> <li>Reason change (C): a package was kept in the system but its reason for being installed changed</li>
</ul>
<p>The &quot;Altered&quot; column lists the number of actions taken in each transaction, possibly followed by one or two of the following symbols:</p> <ul> <li><b>&gt;</b>: The RPM database was changed, outside DNF, after the transaction</li> <li><b>&lt;</b>: The RPM database was changed, outside DNF, before the transaction</li> <li><b>*</b>: The transaction aborted before completion</li> <li><b>#</b>: The transaction completed, but with a non-zero status</li> <li><b>E</b>: The transaction completed successfully, but had warning/error output</li>
</ul>

<dl> 
<dt><b><b>--reverse</b></b></dt> 
<dd>The order of <b>history list</b> output is printed in reverse order.</dd>
</dl>
<dl> 
<dt><b><b>dnf history info [&lt;spec&gt;...]</b></b></dt> 
<dd>Describe the given transactions. The meaning of <b>&lt;spec&gt;</b> is the same as in the History List Command. When no transaction is specified, describe what happened during the latest transaction.</dd>
</dl><dl> 
<dt><b><b>dnf history redo &lt;transaction-spec&gt;|&lt;package-file-spec&gt;</b></b></dt> 
<dd>Repeat the specified transaction. Uses the last transaction (with the highest ID) if more than one transaction for given &lt;package-file-spec&gt; is found. If it is not possible to redo some operations due to the current state of RPMDB, it will not redo the transaction.</dd>
</dl><dl> 
<dt><b><b>dnf history replay [--ignore-installed] [--ignore-extras] [--skip-unavailable] &lt;filename&gt;</b></b></dt> 
<dd>Replay a transaction stored in file <b>&lt;filename&gt;</b> by History Store Command. The replay will perform the exact same operations on the packages as in the original transaction and will return with an error if case of any differences in installed packages or their versions. See also the Transaction JSON Format specification of the file format.</dd>
</dl> <dl> 
<dt><b><b>--ignore-installed</b></b></dt> 
<dd>Don't check for the installed packages being in the same state as those recorded in the transaction. E.g. in case there is an upgrade <b>foo-1.0</b> -&gt; <b>foo-2.0</b> stored in the transaction, but there is <b>foo-1.1</b> installed on the target system.</dd> 
<dt><b><b>--ignore-extras</b></b></dt> 
<dd>Don't check for extra packages pulled into the transaction on the target system. E.g. the target system may not have some dependency, which was installed on the source system. The replay errors out on this by default, as the transaction would not be the same.</dd> 
<dt><b><b>--skip-unavailable</b></b></dt> 
<dd>In case some packages stored in the transaction are not available on the target system, skip them instead of erroring out.</dd>
</dl>
<dl> 
<dt><b><b>dnf history rollback &lt;transaction-spec&gt;|&lt;package-file-spec&gt;</b></b></dt> 
<dd>Undo all transactions performed after the specified transaction. Uses the last transaction (with the highest ID) if more than one transaction for given &lt;package-file-spec&gt; is found. If it is not possible to undo some transactions due to the current state of RPMDB, it will not undo any transaction.</dd>
</dl><dl> 
<dt><b><b>dnf history store [--output &lt;output-file&gt;] &lt;transaction-spec&gt;</b></b></dt> 
<dd>Store a transaction specified by <b>&lt;transaction-spec&gt;</b>. The transaction can later be replayed by the History Replay Command. <p>Warning: The stored transaction format is considered unstable and may change at any time. It will work if the same version of dnf is used to store and replay (or between versions as long as it stays the same).</p> <p><b>-o &lt;output-file&gt;, --output=&lt;output-file&gt;</b> Store the serialized transaction into <b>&lt;output-file</b>. Default is <b>transaction.json</b>.</p> </dd> 
<dt><b><b>dnf history undo &lt;transaction-spec&gt;|&lt;package-file-spec&gt;</b></b></dt> 
<dd>Perform the opposite operation to all operations performed in the specified transaction. Uses the last transaction (with the highest ID) if more than one transaction for given &lt;package-file-spec&gt; is found. If it is not possible to undo some operations due to the current state of RPMDB, it will not undo the transaction.</dd> 
<dt><b><b>dnf history userinstalled</b></b></dt> 
<dd>Show all packages installed by user, installed from a group or a module profile, and packages installed outside of DNF. I.e. it lists packages that will stay on the system when Autoremove Command or Remove Command along with <i>clean_requirements_on_remove</i> configuration option set to True is executed. Note the same results can be accomplished with <b>dnf repoquery --userinstalled</b>, and the repoquery command is more powerful in formatting of the output.</dd>
</dl><p>This command by default does not force a sync of expired metadata, except for the redo, rollback, and undo subcommands. See also Metadata Synchronization and Configuration Files Replacement Policy.</p> <h3>Info Command</h3>
<pre>Command: <b>info</b>
Aliases: <b>if</b></pre>
 <dl> 
<dt><b><b>dnf [options] info [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Lists description and summary information about installed and available packages.</dd>
</dl><p>The info command limits the displayed packages the same way as the list command.</p>
<p>This command by default does not force a sync of expired metadata. See also Metadata Synchronization.</p> <h3>Install Command</h3>
<pre>Command: <b>install</b>
Aliases: <b>in</b>
Aliases for explicit NEVRA matching: <b>install-n</b>, <b>install-na</b>, <b>install-nevra</b>
Deprecated aliases: <b>localinstall</b></pre>
 <dl> 
<dt><b><b>dnf [options] install &lt;spec&gt;...</b></b></dt> 
<dd>Makes sure that the given packages and their dependencies are installed on the system. Each <b>&lt;spec&gt;</b> can be either a &lt;package-spec&gt;, or a @&lt;module-spec&gt;, or a @&lt;group-spec&gt;. See Install Examples. If a given package or provide cannot be (and is not already) installed, the exit code will be non-zero. If the <b>&lt;spec&gt;</b> matches both a @&lt;module-spec&gt; and a @&lt;group-spec&gt;, only the module is installed. <p>When &lt;package-spec&gt; to specify the exact version of the package is given, DNF will install the desired version, no matter which version of the package is already installed. The former version of the package will be removed in the case of non-installonly package.</p> <p>On the other hand if &lt;package-spec&gt; specifies only a name, DNF also takes into account packages obsoleting it when picking which package to install. This behaviour is specific to the install command. Note that this can lead to seemingly unexpected results if a package has multiple versions and some older version is being obsoleted. It creates a split in the upgrade-path and both ways are considered correct, the resulting package is picked simply by lexicographical order.</p> </dd>
</dl><p>There are also a few specific install commands <b>install-n</b>, <b>install-na</b> and <b>install-nevra</b> that allow the specification of an exact argument in the NEVRA format. As a consequence, &lt;spec&gt; will be not matched with provides and file provides.</p>
<p>See also Configuration Files Replacement Policy.</p> <h3>Install Examples</h3> <dl> 
<dt><b><b>dnf install tito</b></b></dt> 
<dd>Install the <b>tito</b> package (tito is the package name).</dd> 
<dt><b><b>dnf install ~/Downloads/tito-0.6.2-1.fc22.noarch.rpm</b></b></dt> 
<dd>Install a local rpm file tito-0.6.2-1.fc22.noarch.rpm from the ~/Downloads/ directory.</dd> 
<dt><b><b>dnf install tito-0.5.6-1.fc22</b></b></dt> 
<dd>Install the package with a specific version. If the package is already installed it will automatically try to downgrade or upgrade to the specific version.</dd> 
<dt><b><b>dnf --best install tito</b></b></dt> 
<dd>Install the latest available version of the package. If the package is already installed it will try to automatically upgrade to the latest version. If the latest version of the package cannot be installed, the installation will fail.</dd> 
<dt><b><b>dnf install vim</b></b></dt> 
<dd>DNF will automatically recognize that vim is not a package name, but will look up and install a package that provides vim with all the required dependencies. Note: Package name match has precedence over package provides match.</dd> 
<dt><b><b>dnf install https://kojipkgs.fedoraproject.org//packages/tito/0.6.0/1.fc22/noarch/tito-0.6.0-1.fc22.noarch.rpm</b></b></dt> 
<dd>Install a package directly from a URL.</dd> 
<dt><b><b>dnf install '@docker'</b></b></dt> 
<dd>Install all default profiles of module 'docker' and their RPMs. Module streams get enabled accordingly.</dd> 
<dt><b><b>dnf install '@Web Server'</b></b></dt> 
<dd>Install the 'Web Server' environmental group.</dd> 
<dt><b><b>dnf install /usr/bin/rpmsign</b></b></dt> 
<dd>Install a package that provides the /usr/bin/rpmsign file.</dd> 
<dt><b><b>dnf -y install tito --setopt=install_weak_deps=False</b></b></dt> 
<dd>Install the <b>tito</b> package (tito is the package name) without weak deps. Weak deps are not required for core functionality of the package, but they enhance the original package (like extended documentation, plugins, additional functions, etc.).</dd> 
<dt><b><b>dnf install --advisory=FEDORA-2018-b7b99fe852 \*</b></b></dt> 
<dd>Install all packages that belong to the &quot;FEDORA-2018-b7b99fe852&quot; advisory.</dd>
</dl><h3>List Command</h3>
<pre>Command: <b>list</b>
Aliases: <b>ls</b></pre>

<p>Prints lists of packages depending on the packages' relation to the system. A package is <b>installed</b> if it is present in the RPMDB, and it is <b>available</b> if it is not installed but is present in a repository that DNF knows about.</p>
<p>The list command also limits the displayed packages according to specific criteria, e.g. to only those that update an installed package (respecting the repository priority). The exclude option in the configuration file can influence the result, but if the --disableexcludes command line option is used, it ensures that all installed packages will be listed.</p> <dl> 
<dt><b><b>dnf [options] list [--all] [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Lists all packages, present in the RPMDB, in a repository or both.</dd> 
<dt><b><b>dnf [options] list --installed [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Lists installed packages.</dd> 
<dt><b><b>dnf [options] list --available [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Lists available packages.</dd> 
<dt><b><b>dnf [options] list --extras [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Lists extras, that is packages installed on the system that are not available in any known repository.</dd> 
<dt><b><b>dnf [options] list --obsoletes [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages installed on the system that are obsoleted by packages in any known repository.</dd> 
<dt><b><b>dnf [options] list --recent [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages recently added into the repositories.</dd> 
<dt><b><b>dnf [options] list --upgrades [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List upgrades available for the installed packages.</dd> 
<dt><b><b>dnf [options] list --autoremove</b></b></dt> 
<dd>List packages which will be removed by the <b>dnf autoremove</b> command.</dd>
</dl><p>This command by default does not force a sync of expired metadata. See also Metadata Synchronization.</p> <h3>Makecache Command</h3>
<pre>Command: <b>makecache</b>
Aliases: <b>mc</b></pre>
 <dl> 
<dt><b><b>dnf [options] makecache</b></b></dt> 
<dd>Downloads and caches metadata for enabled repositories. Tries to avoid downloading whenever possible (e.g. when the local metadata hasn't expired yet or when the metadata timestamp hasn't changed).</dd> 
<dt><b><b>dnf [options] makecache --timer</b></b></dt> 
<dd>Like plain <b>makecache</b>, but instructs DNF to be more resource-aware, meaning it will not do anything if running on battery power, it will terminate immediately if it's too soon after the last successful <b>makecache</b> run (see <b><a href="/docs/linux/man/5-dnf-conf/">dnf.conf</a>(5)</b>, metadata_timer_sync), and if the first mirror in a repository mirrorlist fails, it will not try to synchronize the metadata from more mirrors for that repository.</dd>
</dl><h3>Mark Command</h3>
<pre>Command: <b>mark</b></pre>
 <dl> 
<dt><b><b>dnf mark install &lt;package-spec&gt;...</b></b></dt> 
<dd>Marks the specified packages as installed by user. This can be useful if any package was installed as a dependency and is desired to stay on the system when Autoremove Command or Remove Command along with <i>clean_requirements_on_remove</i> configuration option set to <b>True</b> is executed.</dd> 
<dt><b><b>dnf mark remove &lt;package-spec&gt;...</b></b></dt> 
<dd>Unmarks the specified packages as installed by user. Whenever you as a user don't need a specific package you can mark it for removal. The package stays installed on the system but will be removed when Autoremove Command or Remove Command along with <i>clean_requirements_on_remove</i> configuration option set to <b>True</b> is executed. You should use this operation instead of Remove Command if you're not sure whether the package is a requirement of other user installed packages on the system.</dd> 
<dt><b><b>dnf mark group &lt;package-spec&gt;...</b></b></dt> 
<dd>Marks the specified packages as installed by group. This can be useful if any package was installed as a dependency or a user and is desired to be protected and handled as a group member like during group remove.</dd>
</dl><h3>Module Command</h3>
<pre>Command: <b>module</b></pre>

<p><b>Warning:</b></p> <p>Modularity is deprecated, and functionality will be removed in a future release of DNF5.</p><p>Modularity overview is available at man page dnf.modularity(7). Module subcommands take &lt;module-spec&gt;... arguments that specify modules or profiles.</p> <dl> 
<dt><b><b>dnf [options] module install &lt;module-spec&gt;...</b></b></dt> 
<dd>Install module profiles, including their packages. In case no profile was provided, all default profiles get installed. Module streams get enabled accordingly. <p>This command cannot be used for switching module streams. Use the dnf module switch-to command for that.</p> </dd> 
<dt><b><b>dnf [options] module update &lt;module-spec&gt;...</b></b></dt> 
<dd>Update packages associated with an active module stream, optionally restricted to a profile. If the <i>profile_name</i> is provided, only the packages referenced by that profile will be updated.</dd>
</dl><dl> 
<dt><b><b>dnf [options] module switch-to &lt;module-spec&gt;...</b></b></dt> 
<dd>Switch to or enable a module stream, change versions of installed packages to versions provided by the new stream, and remove packages from the old stream that are no longer available. It also updates installed profiles if they are available for the new stream. When a profile was provided, it installs that profile and does not update any already installed profiles. <p>This command can be used as a stronger version of the dnf module enable command, which not only enables modules, but also does a <i>distrosync</i> to all modular packages in the enabled modules.</p> <p>It can also be used as a stronger version of the dnf module install command, but it requires to specify profiles that are supposed to be installed, because <i>switch-to</i> command does not use <i>default</i> <i>profiles</i>. The <i>switch-to</i> command doesn't only install profiles, it also makes a <i>distrosync</i> to all modular packages in the installed module.</p> </dd> 
<dt><b><b>dnf [options] module remove &lt;module-spec&gt;...</b></b></dt> 
<dd>Remove installed module profiles, including packages that were installed with the dnf module install command. Will not remove packages required by other installed module profiles or by other user-installed packages. In case no profile was provided, all installed profiles get removed.</dd> 
<dt><b><b>dnf [options] module remove --all &lt;module-spec&gt;...</b></b></dt> 
<dd>Remove installed module profiles, including packages that were installed with the dnf module install command. With --all option it additionally removes all packages whose names are provided by specified modules. Packages required by other installed module profiles and packages whose names are also provided by any other module are not removed.</dd>
</dl><dl> 
<dt><b><b>dnf [options] module enable &lt;module-spec&gt;...</b></b></dt> 
<dd>Enable a module stream and make the stream RPMs available in the package set. <p>Modular dependencies are resolved, dependencies checked and also recursively enabled. In case of modular dependency issue the operation will be rejected. To perform the action anyway please use --skip-broken option.</p> <p>This command cannot be used for switching module streams. Use the dnf module switch-to command for that.</p> </dd>
</dl><dl> 
<dt><b><b>dnf [options] module disable &lt;module-name&gt;...</b></b></dt> 
<dd>Disable a module. All related module streams will become unavailable. Consequently, all installed profiles will be removed and the module RPMs will become unavailable in the package set. In case of modular dependency issue the operation will be rejected. To perform the action anyway please use --skip-broken option.</dd>
</dl><dl> 
<dt><b><b>dnf [options] module reset &lt;module-name&gt;...</b></b></dt> 
<dd>Reset module state so it's no longer enabled or disabled. Consequently, all installed profiles will be removed and only RPMs from the default stream will be available in the package set.</dd>
</dl><dl> 
<dt><b><b>dnf [options] module provides &lt;package-name-spec&gt;...</b></b></dt> 
<dd>Lists all modular packages matching <b>&lt;package-name-spec&gt;</b> from all modules (including disabled), along with the modules and streams they belong to.</dd> 
<dt><b><b>dnf [options] module list [--all] [module_name...]</b></b></dt> 
<dd>Lists all module streams, their profiles and states (enabled, disabled, default).</dd> 
<dt><b><b>dnf [options] module list --enabled [module_name...]</b></b></dt> 
<dd>Lists module streams that are enabled.</dd> 
<dt><b><b>dnf [options] module list --disabled [module_name...]</b></b></dt> 
<dd>Lists module streams that are disabled.</dd> 
<dt><b><b>dnf [options] module list --installed [module_name...]</b></b></dt> 
<dd>List module streams with installed profiles.</dd> 
<dt><b><b>dnf [options] module info &lt;module-spec&gt;...</b></b></dt> 
<dd>Print detailed information about given module stream.</dd> 
<dt><b><b>dnf [options] module info --profile &lt;module-spec&gt;...</b></b></dt> 
<dd>Print detailed information about given module profiles.</dd> 
<dt><b><b>dnf [options] module repoquery &lt;module-spec&gt;...</b></b></dt> 
<dd>List all available packages belonging to selected modules.</dd> 
<dt><b><b>dnf [options] module repoquery --available &lt;module-spec&gt;...</b></b></dt> 
<dd>List all available packages belonging to selected modules.</dd> 
<dt><b><b>dnf [options] module repoquery --installed &lt;module-spec&gt;...</b></b></dt> 
<dd>List all installed packages with same name like packages belonging to selected modules.</dd>
</dl><h3>Provides Command</h3>
<pre>Command: <b>provides</b>
Aliases: <b>prov</b>, <b>whatprovides</b>, <b>wp</b></pre>
 <dl> 
<dt><b><b>dnf [options] provides &lt;provide-spec&gt;</b></b></dt> 
<dd>Finds the packages providing the given <b>&lt;provide-spec&gt;</b>. This is useful when one knows a filename and wants to find what package (installed or not) provides this file. The <b>&lt;provide-spec&gt;</b> is gradually looked for at following locations:</dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The <b>&lt;provide-spec&gt;</b> is matched with all file provides of any available package:</dd>
</dl> 
<pre>$ dnf provides /usr/bin/gzip
gzip-1.9-9.fc29.x86_64 : The GNU data compression program
Matched from:
Filename    : /usr/bin/gzip
</pre>
<dl> 
<dt>2.</dt> 
<dd>Then all provides of all available packages are searched:</dd>
</dl> 
<pre>$ dnf provides &quot;gzip(x86-64)&quot;
gzip-1.9-9.fc29.x86_64 : The GNU data compression program
Matched from:
Provide     : gzip(x86-64) = 1.9-9.fc29
</pre>
<dl> 
<dt>3.</dt> 
<dd>DNF assumes that the <b>&lt;provide-spec&gt;</b> is a system command, prepends it with <b>/usr/bin/</b>, <b>/usr/sbin/</b> prefixes (one at a time) and does the file provides search again. For legacy reasons (packages that didn't do UsrMove) also <b>/bin</b> and <b>/sbin</b> prefixes are being searched:</dd>
</dl> 
<pre>$ dnf provides zless
gzip-1.9-9.fc29.x86_64 : The GNU data compression program
Matched from:
Filename    : /usr/bin/zless
</pre>
<dl> 
<dt>4.</dt> 
<dd>If this last step also fails, DNF returns &quot;Error: No Matches found&quot;.</dd>
</dl>
<p>This command by default does not force a sync of expired metadata. See also Metadata Synchronization.</p> <h3>Reinstall Command</h3>
<pre>Command: <b>reinstall</b>
Aliases: <b>rei</b></pre>
 <dl> 
<dt><b><b>dnf [options] reinstall &lt;package-spec&gt;...</b></b></dt> 
<dd>Installs the specified packages, fails if some of the packages are either not installed or not available (i.e. there is no repository where to download the same RPM).</dd>
</dl><h3>Remove Command</h3>
<pre>Command: <b>remove</b>
Aliases: <b>rm</b>
Aliases for explicit NEVRA matching: <b>remove-n</b>, <b>remove-na</b>, <b>remove-nevra</b>
Deprecated aliases: <b>erase</b>, <b>erase-n</b>, <b>erase-na</b>, <b>erase-nevra</b></pre>
 <dl> 
<dt><b><b>dnf [options] remove &lt;package-spec&gt;...</b></b></dt> 
<dd>Removes the specified packages from the system along with any packages depending on the packages being removed. Each <b>&lt;spec&gt;</b> can be either a <b>&lt;package-spec&gt;</b>, which specifies a package directly, or a <b>@&lt;group-spec&gt;</b>, which specifies an (environment) group which contains it. If <b>clean_requirements_on_remove</b> is enabled (the default), also removes any dependencies that are no longer needed.</dd> 
<dt><b><b>dnf [options] remove --duplicates</b></b></dt> 
<dd>Removes older versions of duplicate packages. To ensure the integrity of the system it reinstalls the newest package. In some cases the command cannot resolve conflicts. In such cases the dnf shell command with <b>remove --duplicates</b> and <b>upgrade</b> dnf-shell sub-commands could help.</dd> 
<dt><b><b>dnf [options] remove --oldinstallonly</b></b></dt> 
<dd>Removes old installonly packages, keeping only latest versions and version of running kernel.</dd>
</dl><p>There are also a few specific remove commands <b>remove-n</b>, <b>remove-na</b> and <b>remove-nevra</b> that allow the specification of an exact argument in the NEVRA format. As a consequence, &lt;spec&gt; will be not matched with provides and file provides.</p> <h3>Remove Examples</h3> <dl> 
<dt><b><b>dnf remove acpi tito</b></b></dt> 
<dd>Remove the <b>acpi</b> and <b>tito</b> packages.</dd> 
<dt><b><b>dnf remove $(dnf repoquery --extras --exclude=tito,acpi)</b></b></dt> 
<dd>Remove packages not present in any repository, but don't remove the <b>tito</b> and <b>acpi</b> packages (they still might be removed if they depend on some of the removed packages).</dd> 
<dt><b><b>dnf remove --duplicates</b></b></dt> 
<dd>Remove older versions of duplicated packages (an equivalent of yum's <i>package-cleanup --cleandups</i>).</dd>
</dl><h3>Repoinfo Command</h3>
<pre>Command: <b>repoinfo</b></pre>

<p>An alias for the repolist command that provides more detailed information like <b>dnf repolist -v</b>.</p> <h3>Repolist Command</h3>
<pre>Command: <b>repolist</b></pre>
 <dl> 
<dt><b><b>dnf [options] repolist [--enabled|--disabled|--all]</b></b></dt> 
<dd>Depending on the exact command lists enabled, disabled or all known repositories. Lists all enabled repositories by default. Provides more detailed information when <b>-v</b> option is used.</dd>
</dl><p>This command by default does not force a sync of expired metadata. See also Metadata Synchronization.</p> <h3>Repoquery Command</h3>
<pre>Command: <b>repoquery</b>
Aliases: <b>rq</b>
Aliases for explicit NEVRA matching: <b>repoquery-n</b>, <b>repoquery-na</b>, <b>repoquery-nevra</b></pre>
 <dl> 
<dt><b><b>dnf [options] repoquery [&lt;select-options&gt;] [&lt;query-options&gt;] [&lt;package-file-spec&gt;]</b></b></dt> 
<dd>Searches available DNF repositories for selected packages and displays the requested information about them. It is an equivalent of <b>rpm -q</b> for remote repositories.</dd> 
<dt><b><b>dnf [options] repoquery --groupmember &lt;package-spec&gt;...</b></b></dt> 
<dd>List groups that contain &lt;package-spec&gt;.</dd> 
<dt><b><b>dnf [options] repoquery --querytags</b></b></dt> 
<dd>Provides the list of tags recognized by the --queryformat repoquery option.</dd>
</dl><p>There are also a few specific repoquery commands <b>repoquery-n</b>, <b>repoquery-na</b> and <b>repoquery-nevra</b> that allow the specification of an exact argument in the NEVRA format (does not affect arguments of options like --whatprovides &lt;arg&gt;, ...). As a consequence, &lt;spec&gt; will be not matched with file provides.</p> <h3>Select Options</h3>
<p>Together with <b>&lt;package-file-spec&gt;</b>, control what packages are displayed in the output. If <b>&lt;package-file-spec&gt;</b> is given, limits the resulting set of packages to those matching the specification. All packages are considered if no <b>&lt;package-file-spec&gt;</b> is specified.</p> <dl> 
<dt><b><b>&lt;package-file-spec&gt;</b></b></dt> 
<dd>Package specification in the NEVRA format (name[-[epoch:]version[-release]][.arch]) or a file provide. See Specifying Packages.</dd> 
<dt><b><b>-a</b>, <b>--all</b></b></dt> 
<dd>Query all packages (for rpmquery compatibility, also a shorthand for repoquery '*' or repoquery without arguments).</dd> 
<dt><b><b>--arch &lt;arch&gt;[,&lt;arch&gt;...], --archlist &lt;arch&gt;[,&lt;arch&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages of selected architectures (default is all architectures). In some cases the result is affected by the basearch of the running system, therefore to run repoquery for an arch incompatible with your system use the <b>--forcearch=&lt;arch&gt;</b> option to change the basearch.</dd> 
<dt><b><b>--duplicates</b></b></dt> 
<dd>Limit the resulting set to installed duplicate packages (i.e. more package versions for the same name and architecture). Installonly packages are excluded from this set.</dd> 
<dt><b><b>--unneeded</b></b></dt> 
<dd>Limit the resulting set to leaves packages that were installed as dependencies so they are no longer needed. This switch lists packages that are going to be removed after executing the <b>dnf autoremove</b> command.</dd> 
<dt><b><b>--available</b></b></dt> 
<dd>Limit the resulting set to available packages only (set by default).</dd> 
<dt><b><b>--disable-modular-filtering</b></b></dt> 
<dd>Disables filtering of modular packages, so that packages of inactive module streams are included in the result.</dd> 
<dt><b><b>--extras</b></b></dt> 
<dd>Limit the resulting set to packages that are not present in any of the available repositories.</dd> 
<dt><b><b>-f &lt;file&gt;</b>, <b>--file &lt;file&gt;</b></b></dt> 
<dd>Limit the resulting set only to the package that owns <b>&lt;file&gt;</b>.</dd> 
<dt><b><b>--installed</b></b></dt> 
<dd>Limit the resulting set to installed packages only. The exclude option in the configuration file might influence the result, but if the command line option --disableexcludes is used, it ensures that all installed packages will be listed.</dd> 
<dt><b><b>--installonly</b></b></dt> 
<dd>Limit the resulting set to installed installonly packages.</dd> 
<dt><b><b>--latest-limit &lt;number&gt;</b></b></dt> 
<dd>Limit the resulting set to &lt;number&gt; of latest packages for every package name and architecture. If &lt;number&gt; is negative, skip &lt;number&gt; of latest packages. For a negative &lt;number&gt; use the <b>--latest-limit=&lt;number&gt;</b> syntax.</dd> 
<dt><b><b>--recent</b></b></dt> 
<dd>Limit the resulting set to packages that were recently edited.</dd> 
<dt><b><b>--repo &lt;repoid&gt;</b></b></dt> 
<dd>Limit the resulting set only to packages from a repository identified by <b>&lt;repoid&gt;</b>. Can be used multiple times with accumulative effect.</dd> 
<dt><b><b>--unsatisfied</b></b></dt> 
<dd>Report unsatisfied dependencies among installed packages (i.e. missing requires and existing conflicts).</dd> 
<dt><b><b>--upgrades</b></b></dt> 
<dd>Limit the resulting set to packages that provide an upgrade for some already installed package.</dd> 
<dt><b><b>--userinstalled</b></b></dt> 
<dd>Limit the resulting set to packages installed by the user. The exclude option in the configuration file might influence the result, but if the command line option --disableexcludes is used, it ensures that all installed packages will be listed.</dd>
</dl><dl> 
<dt><b><b>--whatdepends &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that require, enhance, recommend, suggest or supplement any of <b>&lt;capabilities&gt;</b>.</dd> 
<dt><b><b>--whatconflicts &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that conflict with any of <b>&lt;capabilities&gt;</b>.</dd> 
<dt><b><b>--whatenhances &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that enhance any of <b>&lt;capabilities&gt;</b>. Use --whatdepends if you want to list all depending packages.</dd> 
<dt><b><b>--whatobsoletes &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that obsolete any of <b>&lt;capabilities&gt;</b>.</dd> 
<dt><b><b>--whatprovides &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that provide any of <b>&lt;capabilities&gt;</b>.</dd> 
<dt><b><b>--whatrecommends &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that recommend any of <b>&lt;capabilities&gt;</b>. Use --whatdepends if you want to list all depending packages.</dd> 
<dt><b><b>--whatrequires &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that require any of <b>&lt;capabilities&gt;</b>. Use --whatdepends if you want to list all depending packages.</dd> 
<dt><b><b>--whatsuggests &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that suggest any of <b>&lt;capabilities&gt;</b>. Use --whatdepends if you want to list all depending packages.</dd> 
<dt><b><b>--whatsupplements &lt;capability&gt;[,&lt;capability&gt;...]</b></b></dt> 
<dd>Limit the resulting set only to packages that supplement any of <b>&lt;capabilities&gt;</b>. Use --whatdepends if you want to list all depending packages.</dd> 
<dt><b><b>--alldeps</b></b></dt> 
<dd>This option is stackable with <b>--whatrequires</b> or --whatdepends only. Additionally it adds all packages requiring the package features to the result set (used as default).</dd> 
<dt><b><b>--exactdeps</b></b></dt> 
<dd>This option is stackable with <b>--whatrequires</b> or --whatdepends only. Limit the resulting set only to packages that require <b>&lt;capability&gt;</b> specified by --whatrequires.</dd> 
<dt><b><b>--srpm</b></b></dt> 
<dd>Operate on the corresponding source RPM.</dd>
</dl><h3>Query Options</h3>
<p>Set what information is displayed about each package.</p>
<p>The following are mutually exclusive, i.e. at most one can be specified. If no query option is given, matching packages are displayed in the standard NEVRA notation.</p> <dl> 
<dt><b><b>-i, --info</b></b></dt> 
<dd>Show detailed information about the package.</dd> 
<dt><b><b>-l, --list</b></b></dt> 
<dd>Show the list of files in the package.</dd> 
<dt><b><b>-s, --source</b></b></dt> 
<dd>Show the package source RPM name.</dd> 
<dt><b><b>--changelogs</b></b></dt> 
<dd>Print the package changelogs.</dd> 
<dt><b><b>--conflicts</b></b></dt> 
<dd>Display capabilities that the package conflicts with. Same as <b>--qf &quot;%{conflicts}</b>.</dd> 
<dt><b><b>--depends</b></b></dt> 
<dd>Display capabilities that the package depends on, enhances, recommends, suggests or supplements.</dd> 
<dt><b><b>--enhances</b></b></dt> 
<dd>Display capabilities enhanced by the package. Same as <b>--qf &quot;%{enhances}&quot;&quot;</b>.</dd> 
<dt><b><b>--location</b></b></dt> 
<dd>Show a location where the package could be downloaded from.</dd> 
<dt><b><b>--obsoletes</b></b></dt> 
<dd>Display capabilities that the package obsoletes. Same as <b>--qf &quot;%{obsoletes}&quot;</b>.</dd> 
<dt><b><b>--provides</b></b></dt> 
<dd>Display capabilities provided by the package. Same as <b>--qf &quot;%{provides}&quot;</b>.</dd> 
<dt><b><b>--recommends</b></b></dt> 
<dd>Display capabilities recommended by the package. Same as <b>--qf &quot;%{recommends}&quot;</b>.</dd> 
<dt><b><b>--requires</b></b></dt> 
<dd>Display capabilities that the package depends on. Same as <b>--qf &quot;%{requires}&quot;</b>.</dd> 
<dt><b><b>--requires-pre</b></b></dt> 
<dd>Display capabilities that the package depends on for running a <b>%pre</b> script. Same as <b>--qf &quot;%{requires-pre}&quot;</b>.</dd> 
<dt><b><b>--suggests</b></b></dt> 
<dd>Display capabilities suggested by the package. Same as <b>--qf &quot;%{suggests}&quot;</b>.</dd> 
<dt><b><b>--supplements</b></b></dt> 
<dd>Display capabilities supplemented by the package. Same as <b>--qf &quot;%{supplements}&quot;</b>.</dd> 
<dt><b><b>--tree</b></b></dt> 
<dd>Display a recursive tree of packages with capabilities specified by one of the following supplementary options: <b>--whatrequires</b>, <b>--requires</b>, <b>--conflicts</b>, <b>--enhances</b>, <b>--suggests</b>, <b>--provides</b>, <b>--supplements</b>, <b>--recommends</b>.</dd>
</dl><dl> 
<dt><b><b>--deplist</b></b></dt> 
<dd>Produce a list of all direct dependencies and what packages provide those dependencies for the given packages. The result only shows the newest providers (which can be changed by using --verbose).</dd> 
<dt><b><b>--nvr</b></b></dt> 
<dd>Show found packages in the name-version-release format. Same as <b>--qf &quot;%{name}-%{version}-%{release}&quot;</b>.</dd> 
<dt><b><b>--nevra</b></b></dt> 
<dd>Show found packages in the name-epoch:version-release.architecture format. Same as <b>--qf &quot;%{name}-%{epoch}:%{version}-%{release}.%{arch}&quot;</b> (default).</dd> 
<dt><b><b>--envra</b></b></dt> 
<dd>Show found packages in the epoch:name-version-release.architecture format. Same as <b>--qf &quot;%{epoch}:%{name}-%{version}-%{release}.%{arch}&quot;</b></dd>
</dl><dl> 
<dt><b><b>--qf &lt;format&gt;</b>, <b>--queryformat &lt;format&gt;</b></b></dt> 
<dd>Custom display format. <b>&lt;format&gt;</b> is the string to output for each matched package. Every occurrence of <b>%{&lt;tag&gt;}</b> within is replaced by the corresponding attribute of the package. The list of recognized tags can be displayed by running <b>dnf repoquery --querytags</b>.</dd> 
<dt><b><b>--recursive</b></b></dt> 
<dd>Query packages recursively. Has to be used with <b>--whatrequires &lt;REQ&gt;</b> (optionally with <b>--alldeps</b>, but not with <b>--exactdeps</b>) or with <b>--requires &lt;REQ&gt; --resolve</b>.</dd> 
<dt><b><b>--resolve</b></b></dt> 
<dd>resolve capabilities to originating package(s).</dd>
</dl><h3>Repoquery Examples</h3> <dl> 
<dt><b><b>dnf repoquery 'light*'</b></b></dt> 
<dd>Display NEVRAs of all available packages matching <b>light*</b></dd> 
<dt><b><b>dnf repoquery-na 'light*.noarch'</b></b></dt> 
<dd>Display NEVRAs of all available packages matching name <b>light*</b> and architecture <b>noarch</b> (accepts only arguments in the &quot;&lt;name&gt;.&lt;arch&gt;&quot; format)</dd> 
<dt><b><b>dnf repoquery --requires lighttpd</b></b></dt> 
<dd>Display requires of all lighttpd packages</dd> 
<dt><b><b>dnf repoquery --requires python --resolve</b></b></dt> 
<dd>Display packages providing the requires of python packages</dd> 
<dt><b><b>dnf repoquery --source lighttpd</b></b></dt> 
<dd>Display source rpm of lighttpd package</dd> 
<dt><b><b>dnf repoquery --file /etc/lighttpd/lighttpd.conf</b></b></dt> 
<dd>Display package name that owns the given file</dd> 
<dt><b><b>dnf repoquery --queryformat '%{name}.%{arch} : %{reponame}' lighttpd</b></b></dt> 
<dd>Display name, architecture and the containing repository of all lighttpd packages</dd> 
<dt><b><b>dnf repoquery --whatprovides webserver</b></b></dt> 
<dd>Display all available packages providing &quot;webserver&quot;</dd> 
<dt><b><b>dnf repoquery --whatprovides webserver --arch i686</b></b></dt> 
<dd>Display all available packages providing &quot;webserver&quot; but only for &quot;i686&quot; architecture</dd> 
<dt><b><b>dnf repoquery --duplicates</b></b></dt> 
<dd>Display duplicate packages</dd> 
<dt><b><b>dnf repoquery --disablerepo=&quot;*&quot; --enablerepo=&quot;*-source&quot; --arch=src --whatrequires &lt;provide&gt;</b></b></dt> 
<dd>Display source packages that require a &lt;provide&gt; for a build</dd>
</dl><h3>Repository-Packages Command</h3>
<pre>Command: <b>repository-packages</b>
Deprecated aliases: <b>repo-pkgs</b>, <b>repo-packages</b>, <b>repository-pkgs</b></pre>

<p>The repository-packages command allows the user to run commands on top of all packages in the repository named <b>&lt;repoid&gt;</b>. However, any dependency resolution takes into account packages from all enabled repositories. The <b>&lt;package-file-spec&gt;</b> and <b>&lt;package-spec&gt;</b> specifications further limit the candidates to only those packages matching at least one of them.</p>
<p>The <b>info</b> subcommand lists description and summary information about packages depending on the packages' relation to the repository. The <b>list</b> subcommand just prints lists of those packages.</p> <dl> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; check-update [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>Non-interactively checks if updates of the specified packages in the repository are available. DNF exit code will be 100 when there are updates available and a list of the updates will be printed.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info [--all] [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List all related packages.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info --installed [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages installed from the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info --available [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages available in the repository but not currently installed on the system.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info --extras [&lt;package-file-specs&gt;...]</b></b></dt> 
<dd>List packages installed from the repository that are not available in any repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info --obsoletes [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages in the repository that obsolete packages installed on the system.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info --recent [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages recently added into the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; info --upgrades [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages in the repository that upgrade packages installed on the system.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; install [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Install packages matching <b>&lt;package-spec&gt;</b> from the repository. If <b>&lt;package-spec&gt;</b> isn't specified at all, install all packages from the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list [--all] [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List all related packages.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list --installed [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages installed from the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list --available [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages available in the repository but not currently installed on the system.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list --extras [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages installed from the repository that are not available in any repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list --obsoletes [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages in the repository that obsolete packages installed on the system.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list --recent [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages recently added into the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; list --upgrades [&lt;package-file-spec&gt;...]</b></b></dt> 
<dd>List packages in the repository that upgrade packages installed on the system.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; move-to [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Reinstall all those packages that are available in the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; reinstall [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Run the <b>reinstall-old</b> subcommand. If it fails, run the <b>move-to</b> subcommand.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; reinstall-old [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Reinstall all those packages that were installed from the repository and simultaneously are available in the repository.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; remove [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Remove all packages installed from the repository along with any packages depending on the packages being removed. If <b>clean_requirements_on_remove</b> is enabled (the default) also removes any dependencies that are no longer needed.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; remove-or-distro-sync [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Select all packages installed from the repository. Upgrade, downgrade or keep those of them that are available in another repository to match the latest version available there and remove the others along with any packages depending on the packages being removed. If <b>clean_requirements_on_remove</b> is enabled (the default) also removes any dependencies that are no longer needed.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; remove-or-reinstall [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Select all packages installed from the repository. Reinstall those of them that are available in another repository and remove the others along with any packages depending on the packages being removed. If <b>clean_requirements_on_remove</b> is enabled (the default) also removes any dependencies that are no longer needed.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; upgrade [&lt;package-spec&gt;...]</b></b></dt> 
<dd>Update all packages to the highest resolvable version available in the repository. When versions are specified in the <b>&lt;package-spec&gt;</b>, update to these versions.</dd> 
<dt><b><b>dnf [options] repository-packages &lt;repoid&gt; upgrade-to [&lt;package-specs&gt;...]</b></b></dt> 
<dd>A deprecated alias for the upgrade subcommand.</dd>
</dl><h3>Search Command</h3>
<pre>Command: <b>search</b>
Aliases: <b>se</b></pre>
 <dl> 
<dt><b><b>dnf [options] search [--all] &lt;keywords&gt;...</b></b></dt> 
<dd>Search package metadata for keywords. Keywords are matched as case-insensitive substrings, globbing is supported. By default lists packages that match all requested keys (AND operation). Keys are searched in package names and summaries. If the <b>--all</b> option is used, lists packages that match at least one of the keys (an OR operation). In addition the keys are searched in the package descriptions and URLs. The result is sorted from the most relevant results to the least.</dd>
</dl><p>This command by default does not force a sync of expired metadata. See also Metadata Synchronization.</p> <h3>Shell Command</h3>
<pre>Command: <b>shell</b>
Aliases: <b>sh</b></pre>
 <dl> 
<dt><b><b>dnf [options] shell [filename]</b></b></dt> 
<dd>Open an interactive shell for conducting multiple commands during a single execution of DNF. These commands can be issued manually or passed to DNF from a file. The commands are much the same as the normal DNF command line options. There are a few additional commands documented below.</dd>
</dl> <dl> 
<dt><b><b>config [conf-option] [value]</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Set a configuration option to a requested value. If no value is given it prints the current value.</dd>
</dl>
<dl> 
<dt><b><b>repo [list|enable|disable] [repo-id]</b></b></dt> 

</dl> <ul> <li>list: list repositories and their status</li> <li>enable: enable repository</li> <li>disable: disable repository</li>
</ul>
<dl> 
<dt><b><b>transaction [list|reset|solve|run]</b></b></dt> 

</dl> <ul> <li>list: resolve and list the content of the transaction</li> <li>reset: reset the transaction</li> <li>run: resolve and run the transaction</li>
</ul>
<p>Note that all local packages must be used in the first shell transaction subcommand (e.g. <i>install /tmp/nodejs-1-1.x86_64.rpm /tmp/acpi-1-1.noarch.rpm</i>) otherwise an error will occur. Any <i>disable</i>, <i>enable</i>, and <i>reset</i> module operations (e.g. <i>module enable nodejs</i>) must also be performed before any other shell transaction subcommand is used.</p><h3>Swap Command</h3>
<pre>Command: <b>swap</b></pre>

<p><b>dnf [options] swap &lt;remove-spec&gt; &lt;install-spec&gt;</b></p> <p>Remove <b>remove-spec</b> and install <b>install-spec</b> in one transaction. Each <b>&lt;spec&gt;</b> can be either a &lt;package-spec&gt;, which specifies a package directly, or a <b>@&lt;group-spec&gt;</b>, which specifies an (environment) group which contains it. Automatic conflict solving is provided in DNF by the --allowerasing option that provides the functionality of the swap command automatically.</p><h3>Updateinfo Command</h3>
<pre>Command: <b>updateinfo</b>
Aliases: <b>upif</b>
Deprecated aliases: <b>list-updateinfo</b>, <b>list-security</b>, <b>list-sec</b>, <b>info-updateinfo</b>, <b>info-security</b>, <b>info-sec</b>, <b>summary-updateinfo</b></pre>
 <dl> 
<dt><b><b>dnf [options] updateinfo [--summary|--list|--info] [&lt;availability&gt;] [&lt;spec&gt;...]</b></b></dt> 
<dd>Display information about update advisories. <p>Depending on the output type, DNF displays just counts of advisory types (omitted or <b>--summary</b>), list of advisories (<b>--list</b>) or detailed information (<b>--info</b>). The <b>-v</b> option extends the output. When used with <b>--info</b>, the information is even more detailed. When used with <b>--list</b>, an additional column with date of the last advisory update is added.</p> <p><b>&lt;availability&gt;</b> specifies whether advisories about newer versions of installed packages (omitted or <b>--available</b>), advisories about equal and older versions of installed packages (<b>--installed</b>), advisories about newer versions of those installed packages for which a newer version is available (<b>--updates</b>) or advisories about any versions of installed packages (<b>--all</b>) are taken into account. Most of the time, <b>--available</b> and <b>--updates</b> displays the same output. The outputs differ only in the cases when an advisory refers to a newer version but there is no enabled repository which contains any newer version.</p> <p>Note, that <b>--available</b> takes only the latest installed versions of packages into account. In case of the kernel packages (when multiple version could be installed simultaneously) also packages of the currently running version of kernel are added.</p> <p>To print only advisories referencing a CVE or a bugzilla use <b>--with-cve</b> or <b>--with-bz</b> options. When these switches are used also the output of the <b>--list</b> is altered - the ID of the CVE or the bugzilla is printed instead of the one of the advisory.</p> <p>If given and if neither ID, type (<b>bugfix</b>, <b>enhancement</b>, <b>security</b>/<b>sec</b>) nor a package name of an advisory matches <b>&lt;spec&gt;</b>, the advisory is not taken into account. The matching is case-sensitive and in the case of advisory IDs and package names, globbing is supported.</p> <p>Output of the <b>--summary</b> option is affected by the autocheck_running_kernel configuration option.</p> </dd>
</dl><h3>Upgrade Command</h3>
<pre>Command: <b>upgrade</b>
Aliases: <b>up</b>
Deprecated aliases: <b>update</b>, <b>upgrade-to</b>, <b>update-to</b>, <b>localupdate</b></pre>
 <dl> 
<dt><b><b>dnf [options] upgrade</b></b></dt> 
<dd>Updates each package to the latest version that is both available and resolvable.</dd> 
<dt><b><b>dnf [options] upgrade &lt;package-spec&gt;...</b></b></dt> 
<dd>Updates each specified package to the latest available version. Updates dependencies as necessary. When versions are specified in the <b>&lt;package-spec&gt;</b>, update to these versions.</dd> 
<dt><b><b>dnf [options] upgrade @&lt;spec&gt;...</b></b></dt> 
<dd>Alias for the <i>dnf module update</i> command.</dd>
</dl><p>If the main <b>obsoletes</b> configure option is true or the <b>--obsoletes</b> flag is present, dnf will include package obsoletes in its calculations. For more information see obsoletes.</p>
<p>See also Configuration Files Replacement Policy.</p> <h3>Upgrade-Minimal Command</h3>
<pre>Command: <b>upgrade-minimal</b>
Aliases: <b>up-min</b>
Deprecated aliases: <b>update-minimal</b></pre>
 <dl> 
<dt><b><b>dnf [options] upgrade-minimal</b></b></dt> 
<dd>Updates each package to the nearest available version that provides a bugfix, enhancement or a fix for a security issue (security).</dd> 
<dt><b><b>dnf [options] upgrade-minimal &lt;package-spec&gt;...</b></b></dt> 
<dd>Updates each specified package to the nearest available version that provides a bugfix, enhancement or a fix for security issue (security). Updates dependencies as necessary.</dd>
</dl><h2>SPECIFYING PACKAGES</h2>
<p>Many commands take a <b>&lt;package-spec&gt;</b> parameter that selects a package for the operation. The <b>&lt;package-spec&gt;</b> argument is matched against package NEVRAs, provides and file provides.</p>
<p><b>&lt;package-file-spec&gt;</b> is similar to <b>&lt;package-spec&gt;</b>, except provides matching is not performed. Therefore, <b>&lt;package-file-spec&gt;</b> is matched only against NEVRAs and file provides.</p>
<p><b>&lt;package-name-spec&gt;</b> is matched against NEVRAs only.</p> <h3>Globs</h3>
<p>Package specification supports the same glob pattern matching that shell does, in all three above mentioned packages it matches against (NEVRAs, provides and file provides).</p>
<p>The following patterns are supported:</p> <dl> 
<dt><b><b>*</b></b></dt> 
<dd>Matches any number of characters.</dd> 
<dt><b><b>?</b></b></dt> 
<dd>Matches any single character.</dd> 
<dt><b><b>[]</b></b></dt> 
<dd>Matches any one of the enclosed characters. A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, is matched. If the first character following the <b>[</b> is a <b>!</b> or a <b>^</b> then any character not enclosed is matched.</dd>
</dl><p>Note: Curly brackets (<b>{}</b>) are not supported. You can still use them in shells that support them and let the shell do the expansion, but if quoted or escaped, dnf will not expand them.</p> <h3>NEVRA Matching</h3>
<p>When matching against NEVRAs, partial matching is supported. DNF tries to match the spec against the following list of NEVRA forms (in decreasing order of priority):</p> <ul> <li><b>name-[epoch:]version-release.arch</b></li> <li><b>name.arch</b></li> <li><b>name</b></li> <li><b>name-[epoch:]version-release</b></li> <li><b>name-[epoch:]version</b></li>
</ul><p>Note that <b>name</b> can in general contain dashes (e.g. <b>package-with-dashes</b>).</p>
<p>The first form that matches any packages is used and the remaining forms are not tried. If none of the forms match any packages, an attempt is made to match the <b>&lt;package-spec&gt;</b> against full package NEVRAs. This is only relevant if globs are present in the <b>&lt;package-spec&gt;</b>.</p>
<p><b>&lt;package-spec&gt;</b> matches NEVRAs the same way <b>&lt;package-name-spec&gt;</b> does, but in case matching NEVRAs fails, it attempts to match against provides and file provides of packages as well.</p>
<p>You can specify globs as part of any of the five NEVRA components. You can also specify a glob pattern to match over multiple NEVRA components (in other words, to match across the NEVRA separators). In that case, however, you need to write the spec to match against full package NEVRAs, as it is not possible to split such spec into NEVRA forms.</p> <h3>Specifying NEVRA Matching Explicitly</h3>
<p>Some commands (<b>autoremove</b>, <b>install</b>, <b>remove</b> and <b>repoquery</b>) also have aliases with suffixes <b>-n</b>, <b>-na</b> and <b>-nevra</b> that allow to explicitly specify how to parse the arguments:</p> <ul> <li>Command <b>install-n</b> only matches against <b>name</b>.</li> <li>Command <b>install-na</b> only matches against <b>name.arch</b>.</li> <li>Command <b>install-nevra</b> only matches against <b>name-[epoch:]version-release.arch</b>.</li>
</ul><h2>SPECIFYING PROVIDES</h2>
<p><b>&lt;provide-spec&gt;</b> in command descriptions means the command operates on packages providing the given spec. This can either be an explicit provide, an implicit provide (i.e. name of the package) or a file provide. The selection is case-sensitive and globbing is supported.</p> <h3>Specifying File Provides</h3>
<p>If a spec starts with either <b>/</b> or <b>*/</b>, it is considered as a potential file provide.</p> <h2>SPECIFYING GROUPS</h2>
<p><b>&lt;group-spec&gt;</b> allows one to select (environment) groups a particular operation should work on. It is a case insensitive string (supporting globbing characters) that is matched against a group's ID, canonical name and name translated into the current LC_MESSAGES locale (if possible).</p> <h2>SPECIFYING MODULES</h2>
<p><b>&lt;module-spec&gt;</b> allows one to select modules or profiles a particular operation should work on.</p>
<p>It is in the form of <b>NAME:STREAM:VERSION:CONTEXT:ARCH/PROFILE</b> and supported partial forms are the following:</p> <ul> <li><b>NAME</b></li> <li><b>NAME:STREAM</b></li> <li><b>NAME:STREAM:VERSION</b></li> <li><b>NAME:STREAM:VERSION:CONTEXT</b></li> <li>all above combinations with <b>::ARCH</b> (e.g. <b>NAME::ARCH</b>)</li> <li><b>NAME:STREAM:VERSION:CONTEXT:ARCH</b></li> <li>all above combinations with <b>/PROFILE</b> (e.g. <b>NAME/PROFILE</b>)</li>
</ul><p>In case stream is not specified, the enabled or the default stream is used, in this order. In case profile is not specified, the system default profile or the 'default' profile is used.</p> <h2>SPECIFYING TRANSACTIONS</h2>
<p><b>&lt;transaction-spec&gt;</b> can be in one of several forms. If it is an integer, it specifies a transaction ID. Specifying <b>last</b> is the same as specifying the ID of the most recent transaction. The last form is <b>last-&lt;offset&gt;</b>, where <b>&lt;offset&gt;</b> is a positive integer. It specifies offset-th transaction preceding the most recent transaction.</p> <h2>PACKAGE FILTERING</h2>
<p>Package filtering filters packages out from the available package set, making them invisible to most of dnf commands. They cannot be used in a transaction. Packages can be filtered out by either Exclude Filtering or Modular Filtering.</p> <h3>Exclude Filtering</h3>
<p>Exclude Filtering is a mechanism used by a user or by a DNF plugin to modify the set of available packages. Exclude Filtering can be modified by either includepkgs or excludepkgs configuration options in configuration files. The --disableexcludes command line option can be used to override excludes from configuration files. In addition to user-configured excludes, plugins can also extend the set of excluded packages. To disable excludes from a DNF plugin you can use the --disableplugin command line option.</p>
<p>To disable all excludes for e.g. the install command you can use the following combination of command line options:</p>
<p><b>dnf --disableexcludes=all --disableplugin=&quot;*&quot; install bash</b></p> <h3>Modular Filtering</h3>
<p>Please see the modularity documentation for details on how Modular Filtering works.</p>
<p>With modularity, only RPM packages from <b>active</b> module streams are included in the available package set. RPM packages from <b>inactive</b> module streams, as well as non-modular packages with the same name or provides as a package from an <b>active</b> module stream, are filtered out. Modular filtering is not applied to packages added from the command line, installed packages, or packages from repositories with <b>module_hotfixes=true</b> in their <b>.repo</b> file.</p>
<p>Disabling of modular filtering is not recommended, because it could cause the system to get into a broken state. To disable modular filtering for a particular repository, specify <b>module_hotfixes=true</b> in the <b>.repo</b> file or use <b>--setopt=&lt;repo_id&gt;.module_hotfixes=true</b>.</p>
<p>To discover the module which contains an excluded package use dnf module provides.</p> <h2>METADATA SYNCHRONIZATION</h2>
<p>Correct operation of DNF depends on having access to up-to-date data from all enabled repositories but contacting remote mirrors on every operation considerably slows it down and costs bandwidth for both the client and the repository provider. The metadata_expire (see <b><a href="/docs/linux/man/5-dnf-conf/">dnf.conf</a>(5)</b>) repository configuration option is used by DNF to determine whether a particular local copy of repository data is due to be re-synced. It is crucial that the repository providers set the option well, namely to a value where it is guaranteed that if particular metadata was available in time <b>T</b> on the server, then all packages it references will still be available for download from the server in time <b>T + metadata_expire</b>.</p>
<p>To further reduce the bandwidth load, some of the commands where having up-to-date metadata is not critical (e.g. the <b>list</b> command) do not look at whether a repository is expired and whenever any version of it is locally available to the user's account, it will be used. For non-root use, see also the <b>--cacheonly</b> switch. Note that in all situations the user can force synchronization of all enabled repositories with the <b>--refresh</b> switch.</p> <h2>CONFIGURATION FILES REPLACEMENT POLICY</h2>
<p>The updated packages could replace the old modified configuration files with the new ones or keep the older files. Neither of the files are actually replaced. To the conflicting ones RPM gives additional suffix to the origin name. Which file should maintain the true name after transaction is not controlled by package manager but is specified by each package itself, following packaging guideline.</p> <h2>FILES</h2> <dl> 
<dt><b><b>Cache Files</b></b></dt> 
<dd>/var/cache/dnf</dd> 
<dt><b><b>Main Configuration</b></b></dt> 
<dd>/etc/dnf/dnf.conf</dd> 
<dt><b><b>Repository</b></b></dt> 
<dd>/etc/yum.repos.d/</dd>
</dl><h2>SEE ALSO</h2> <ul> <li><b><a href="/docs/linux/man/5-dnf-conf/">dnf.conf</a>(5)</b>, DNF Configuration Reference</li> <li><b>dnf-PLUGIN(8)</b> for documentation on DNF plugins.</li> <li><b>dnf.modularity(7)</b>, Modularity overview.</li> <li><b>dnf-transaction-json(5)</b>, Stored Transaction JSON Format Specification.</li> <li>DNF &lt;https://github.com/rpm-software-management/dnf/&gt; project homepage (&lt;https://github.com/rpm-software-management/dnf/&gt;)</li> <li>How to report a bug (&lt;https://github.com/rpm-software-management/dnf/wiki/Bug-Reporting&gt;)</li> <li>YUM &lt;http://yum.baseurl.org/&gt; project homepage (&lt;http://yum.baseurl.org/&gt;)</li>
</ul><h2>Author</h2>
<p>See AUTHORS in DNF source distribution.</p> <h2>Copyright</h2>
<p>2012-2020, Red Hat, Licensed under GPLv2+</p>
