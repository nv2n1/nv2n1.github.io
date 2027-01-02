---
title: "dnf5.conf(5)"
name: "dnf5-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf5-conf/"
description: "dnf5.conf – DNF5 Configuration Reference"
---

<p>dnf5.conf – DNF5 Configuration Reference</p> <h2>DESCRIPTION</h2>
<p><i>DNF5</i> by default uses the global configuration file at /etc/dnf/dnf.conf.</p>
<p>The configuration file has INI format consisting of section declaration and name=value options below each on separate line. There are two types of sections in the configuration files: main and repository. Main section defines all global configuration options and should be only one.</p>
<p>The repository sections define the configuration for each (remote or local) repository. The section name of the repository in brackets serve as repo ID reference and should be unique across configuration files. The allowed characters of repo ID string are lower and upper case alphabetic letters, digits, -, _, . and :. The minimal repository configuration file should aside from repo ID consists of baseurl, metalink or mirrorlist option definition.</p> <h2>[MAIN] OPTIONS</h2> <dl> 
<dt><b><b>allow_downgrade</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 allows downgrading packages while resolving dependencies.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>allow_vendor_change</b></b></dt> 
<dd>boolean <p>If disabled, DNF5 will stick to the original vendor during RPM upgrades or downgrades. This preference, however, can be fine-tuned using Vendor change policies.</p> <p>Default: <b>True</b>.</p> <p><b>Warning:</b></p> </dd>
</dl> <p>This option is currently not supported for <i>downgrade</i> and <i>distro-sync</i> commands</p><dl> 
<dt><b><b>assumeno</b></b></dt> 
<dd>boolean <p>If enabled DNF5 will assume <b>No</b> where it would normally prompt for confirmation from user input</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>assumeyes</b></b></dt> 
<dd>boolean <p>If enabled DNF5 will assume <b>Yes</b> where it would normally prompt for confirmation from user input (see also defaultyes).</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>best</b></b></dt> 
<dd>boolean <p>If <b>True</b>, instructs the solver to either use a package with the highest available version or fail. If <b>False</b>, do not fail if the latest version cannot be installed and go with the lower version.</p> <p>Default: <b>True</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This option in particular can be overridden by a distribution-specific configuration. For more details see drop-in configuration directories.</p><dl> 
<dt><b><b>cachedir</b></b></dt> 
<dd>string <p>Path to a directory used by various DNF5 subsystems for storing cache data including repositories metadata and downloaded packages. Has a reasonable root-writable default depending on the distribution. DNF5 needs to be able to create files and directories at this location.</p> <p>Regular user default: <b>~/.cache/libdnf5</b>.</p> <p>For superuser the value is overwritten by system_cachedir option.</p> </dd>
</dl><dl> 
<dt><b><b>cacheonly</b></b></dt> 
<dd>string <p>Can be <b>all</b>, <b>metadata</b>, <b>none</b>.</p> <p>If set to <b>all</b> DNF5 will run entirely from system cache, will not update the cache and will use the system cache even if it is expired.</p> <p>If set to <b>metadata</b> DNF5 will cache metadata only.</p> <p>Default: <b>none</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>API Notes: Must be set before repository objects are created. Plugins must set this in the pre_config hook. Later changes are ignored.</p><dl> 
<dt><b><b>check_config_file_age</b></b></dt> 
<dd>boolean <p>If enabled DNF5 should automatically expire metadata of repos, which are older than their corresponding configuration file (usually the dnf.conf file and the foo.repo file).</p> <p>Default: <b>True</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>Expire of metadata is also affected by metadata age. See also</p><p>metadata_expire.</p>
<dl> 
<dt><b><b>clean_requirements_on_remove</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will remove dependencies that are no longer used during <b>dnf remove</b>. A package only qualifies for removal via <b>clean_requirements_on_remove</b> if it was installed through DNF5 but not on explicit user request, i.e. it was pulled in as a dependency.</p> <p>installonlypkgs are never automatically removed.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>debugdir</b></b></dt> 
<dd>string <p>Location where libsolv debug files will be created when enabled by debug_solver.</p> <p>Default <i>./debugdata</i>.</p> </dd>
</dl><dl> 
<dt><b><b>debug_solver</b></b></dt> 
<dd>boolean <p>If enabled, libsolv debug files will be created when solving the transaction. The debug files are created in the debugdir directory.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>defaultyes</b></b></dt> 
<dd>boolean <p>If enabled, the default answer to user confirmation prompts will be <b>Yes</b>. Not to be confused with assumeyes which will not prompt at all.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>destdir</b></b></dt> 
<dd>string <p>Redirect downloaded packages to provided directory.</p> <p>Default: &lt;package repository cachedir&gt;/packages</p> </dd>
</dl><dl> 
<dt><b><b>exclude_from_weak</b></b></dt> 
<dd>list <p>Prevent installing packages as weak dependencies (recommends or supplements). The packages can be specified by a name or a glob and separated by a comma.</p> <p>Defaults to [].</p> </dd>
</dl><dl> 
<dt><b><b>exclude_from_weak_autodetect</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will autodetect unmet weak dependencies (recommends or supplements) of packages installed on the system. Providers of these weak dependencies will not be installed by dnf as weak dependencies any more (they will still be installed if pulled in as a regular dependency).</p> <p>Defaults to true.</p> </dd>
</dl><dl> 
<dt><b><b>excludeenvs</b></b></dt> 
<dd>list <p>Exclude environments, specified by an id or a glob and separated by a comma, from all operations.</p> <p>Can be disabled using <b>disable_excludes</b> config option.</p> <p>Default: <b>[]</b>.</p> </dd>
</dl><dl> 
<dt><b><b>excludegroups</b></b></dt> 
<dd>list <p>Exclude groups, specified by an id or a glob and separated by a comma, from all operations.</p> <p>Can be disabled using <b>disable_excludes</b> config option.</p> <p>Default: <b>[]</b>.</p> </dd>
</dl><p><b>gpgcheck</b></p> <p>Due to compatibility <b>gpgcheck</b> option is supported as well but <b>pkg_gpgcheck</b> is preferred. The meaning of <b>gpgcheck</b> is controlled by the gpgcheck_policy option.</p><p>Default: <b>pkg_gpgcheck</b> value.</p>
<dl> 
<dt><b><b>gpgcheck_policy</b></b></dt> 
<dd><b>legacy</b>, <b>full</b>, or <b>all</b> <p>Controls how the <b>gpgcheck</b> option expands when explicitly set in a configuration section.</p> </dd>
</dl> <dl> 
<dt><b><b>legacy</b></b></dt> 
<dd><b>gpgcheck=1</b> sets only <b>pkg_gpgcheck=1</b>. This preserves the original DNF behavior.</dd> 
<dt><b><b>full</b></b></dt> 
<dd><b>gpgcheck=1</b> sets both <b>pkg_gpgcheck=1</b> and <b>repo_gpgcheck=1</b>.</dd> 
<dt><b><b>all</b></b></dt> 
<dd><b>gpgcheck=1</b> sets <b>pkg_gpgcheck=1</b>, <b>repo_gpgcheck=1</b>, and <b>localpkg_gpgcheck=1</b>.</dd>
</dl>
<p>Explicitly setting <b>pkg_gpgcheck</b>, <b>repo_gpgcheck</b>, or <b>localpkg_gpgcheck</b> in the same configuration section overrides the policy for that specific option.</p>
<p>The policy is a global setting defined in <b>[main]</b> and affects all repository sections that use <b>gpgcheck</b>.</p>
<p>Default: <b>legacy</b>.</p><dl> 
<dt><b><b>group_package_types</b></b></dt> 
<dd>list <p>List of the following: <b>optional</b>, <b>default</b>, <b>mandatory</b> or <b>conditional</b>.</p> <p>Tells DNF5 which type of packages in groups will be installed when 'group install &lt;group-spec&gt;' or 'install @&lt;group-spec&gt;' is called.</p> <p>Default: <b>default, mandatory, conditional</b>.</p> </dd>
</dl><dl> 
<dt><b><b>ignorearch</b></b></dt> 
<dd>boolean <p>If enabled, RPM will allow attempts to install packages incompatible with the CPU's architecture.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>installonlypkgs</b></b></dt> 
<dd>list <p>List of provide names of packages that should only ever be installed, never upgraded. Kernels in particular fall into this category. These packages are never removed by <b>dnf autoremove</b> even if they were installed as dependencies (see clean_requirements_on_remove for auto removal details). This option append the list values to the default installonlypkgs list used by DNF5. The number of kept package versions is regulated by installonly_limit.</p> </dd>
</dl><dl> 
<dt><b><b>installonly_limit</b></b></dt> 
<dd>integer <p>Number of installonly packages allowed to be installed concurrently.</p> <p><b>1</b> is explicitly not allowed since it complicates kernel upgrades due to protection of the running kernel from removal.</p> <p>Minimum is <b>2</b>.</p> <p><b>0</b> means unlimited number of installonly packages.</p> <p>Default: <b>3</b>.</p> </dd>
</dl><dl> 
<dt><b><b>installroot</b></b></dt> 
<dd>string <p>The root of the filesystem for all packaging operations. It requires an absolute path. See also --installroot commandline option.</p> <p>Default: <b>/</b>.</p> </dd>
</dl><dl> 
<dt><b><b>install_weak_deps</b></b></dt> 
<dd>boolean <p>If enabled, when a new package is about to be installed, all packages linked by weak dependency relation (Recommends or Supplements flags) with this package will be pulled into the transaction.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>keepcache</b></b></dt> 
<dd>boolean <p>If enabled, keeps downloaded packages in the cache. If disabled cache will persist until the next successful transaction even if no packages have been installed.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>logdir</b></b></dt> 
<dd>string <p>Directory where the log files will be stored.</p> <p>Regular user default: <b>~/.local/state</b>.</p> <p>Superuser default: <b>/var/log</b>.</p> </dd>
</dl><dl> 
<dt><b><b>log_rotate</b></b></dt> 
<dd>integer <p>Log files are rotated <b>log_rotate</b> times before being removed. If <b>log_rotate</b> is <b>0</b>, the rotation is not performed.</p> <p>Default: <b>4</b>.</p> </dd>
</dl><dl> 
<dt><b><b>log_size</b></b></dt> 
<dd>storage size <p>Log files are rotated when they grow bigger than <b>log_size</b> bytes. If <b>log_size</b> is <b>0</b>, the rotation is not performed.</p> <p>The size applies for individual log files, not the sum of all log files. See also log_rotate.</p> <p>Default: <b>1M</b>.</p> </dd>
</dl><dl> 
<dt><b><b>module_platform_id</b></b></dt> 
<dd>string <p>Set this to <b>$name:$stream</b> to override <b>PLATFORM_ID</b> detected from <b>/etc/os-release</b>. It is necessary to perform a system upgrade and switch to a new platform.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>module_stream_switch</b></b></dt> 
<dd>boolean <p>If enabled, allows switching enabled streams of a module.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>multilib_policy</b></b></dt> 
<dd>string <p>Controls how multilib packages are treated during install operations.</p> <p>Can either be <b>best</b> for the depsolver to prefer packages which best match the system's architecture, or <b>all</b> to install packages for all available architectures.</p> <p>Default: <b>best</b>.</p> </dd>
</dl><dl> 
<dt><b><b>obsoletes</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 uses obsoletes processing logic, which means it checks whether any dependencies of given package are no longer required and removes them.</p> <p>Useful when doing distribution level upgrades.</p> <p>It has effect during install/upgrade processes.</p> <p>Command-line option: --obsoletes</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>optional_metadata_types</b></b></dt> 
<dd>list <p>List of the following: <b>comps</b>, <b>filelists</b>, <b>other</b>, <b>presto</b>, <b>updateinfo</b>, <b>all</b></p> <p>Specifies the types of metadata to load in addition to the essential <b>primary</b> and <b>modules</b> metadata, which are always loaded. Note that individual DNF commands may extend this list at runtime.</p> <p>Note: The list includes only metadata types recognized by DNF. However, a repository's metadata may include various other types (e.g., AppStream or metadata stored as databases instead of XML files). The special value <b>all</b> represents all metadata types present in the repository, including those unknown to DNF.</p> <p>Default: <b>comps,updateinfo</b></p> </dd>
</dl><dl> 
<dt><b><b>persistdir</b></b></dt> 
<dd>string <p>Directory where DNF5 stores its persistent data between runs.</p> <p>Default: <b>/var/lib/dnf</b>.</p> </dd>
</dl><dl> 
<dt><b><b>persistence</b></b></dt> 
<dd>string <p>Whether changes should persist across system reboots. Passing <b>--transient</b> (see transient option) will override this setting to <b>transient</b>. Valid values are:</p> </dd>
</dl> <ul> <li><b>auto</b>: Changes will persist across reboots, unless the target is a running bootc system and the system is already in an unlocked state (i.e. <b>/usr</b> is writable).</li> <li><b>transient</b>: Changes will be lost on the next reboot. Only applicable on bootc systems. Beware that changes to <b>/etc</b> and <b>/var</b> will persist, depending on the configuration of your bootc system. See also &lt;https://bootc.dev/bootc//man/bootc-usr-overlay.8.html&gt;.</li> <li><b>persist</b>: Changes will persist across reboots.</li>
</ul>
<p>Default: <b>auto</b>.</p><dl> 
<dt><b><b>pluginconfpath</b></b></dt> 
<dd>list <p>List of directories that are searched for libdnf5 plugin configurations to load.</p> <p>All configuration files found in these directories, that are named same as a plugin, are parsed.</p> <p>Default: <b>/etc/dnf/libdnf5-plugins</b>.</p> </dd>
</dl><dl> 
<dt><b><b>pluginpath</b></b></dt> 
<dd>list <p>List of directories that are searched for libdnf5 plugins to load. Plugins found in <i>any of the directories</i> in this configuration option are used.</p> <p>Default: <b>/usr/lib64/libdnf5/plugins/</b></p> </dd>
</dl><dl> 
<dt><b><b>plugins</b></b></dt> 
<dd>boolean <p>If enabled, libdnf5 plugins are enabled.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>protected_packages</b></b></dt> 
<dd>list <p>This append list option contains names of packages that DNF5 should never completely remove.</p> <p>They are protected via Obsoletes as well as user/plugin removals.</p> <p>An entry prefixed with <b>glob:</b>, such as <b>glob:/path/to/dir/*.conf</b>, expands to all matching files and reads one package per line from each.</p> <p>Default: <b>dnf5,glob:/etc/dnf/protected.d/*.conf</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>DNF5 will protect also the package corresponding to the running version of the kernel. See also protect_running_kernel option.</p><dl> 
<dt><b><b>protect_running_kernel</b></b></dt> 
<dd>boolean <p>Controls whether the package corresponding to the running version of kernel is protected from removal.</p> <p>Default: <b>True</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>YUM compatibility option</p><dl> 
<dt><b><b>recent</b></b></dt> 
<dd>integer <p>Sets the time period in days used for the <b>--recent</b> option in the repoquery, info and list commands.</p> <p>Default: 7</p> </dd>
</dl><dl> 
<dt><b><b>reposdir</b></b></dt> 
<dd>list <p>Repository configuration files locations.</p> <p>The behavior of <b>reposdir</b> could differ when it is used along with --installroot option.</p> <p>Default: [<b>/etc/yum.repos.d</b>, <b>/etc/distro.repos.d</b>, <b>/usr/share/dnf5/repos.d</b>]</p> </dd>
</dl><dl> 
<dt><b><b>skip_broken</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will skip uninstallable packages instead of failing while resolving dependencies.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>skip_system_repo_lock</b></b></dt> 
<dd>boolean <p>Skip acquiring a lock on the system repository (equivalent to the RPM database). The lock is used to prevent processes from reading the system repository while another process is running a transaction. Unprivileged users are allowed to acquire a read lock on the system repository, so <b>skip_system_repo_lock=true</b> may be used to ignore their lock.</p> </dd>
</dl><dl> 
<dt><b><b>skip_unavailable</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will skip unavailable packages instead of failing while preparing rpm transactions.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><p><b>system_cachedir</b></p> <p>string</p><p>For superuser overwrites the cachedir option value.</p>
<p>Allows one to differentiate user and superuser cachedir.</p>
<p>Default: <b>/var/cache/libdnf5</b>.</p>
<dl> 
<dt><b><b>system_state_dir</b></b></dt> 
<dd>string <p>System state files location. See <b>dnf5-system-state(7)</b>, system state for details.</p> <p>Default: <b>/usr/lib/sysimage/libdnf5</b>.</p> </dd>
</dl><p><b>transaction_history_dir</b></p> <p>string</p><p>History database location.</p>
<p>By default it has the same value as system_state_dir.</p>
<dl> 
<dt><b><b>tsflags</b></b></dt> 
<dd>list <p>List of strings adding extra flags for the RPM transaction.</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">tsflag value</td> <td>RPM Transaction Flag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>noscripts</b></td> <td><b>RPMTRANS_FLAG_NOSCRIPTS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>test</b></td> <td><b>RPMTRANS_FLAG_TEST</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>notriggers</b></td> <td><b>RPMTRANS_FLAG_NOTRIGGERS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nodocs</b></td> <td><b>RPMTRANS_FLAG_NODOCS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>justdb</b></td> <td><b>RPMTRANS_FLAG_JUSTDB</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nocontexts</b></td> <td><b>RPMTRANS_FLAG_NOCONTEXTS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nocaps</b></td> <td><b>RPMTRANS_FLAG_NOCAPS</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nocrypto</b></td> <td><b>RPMTRANS_FLAG_NOFILEDIGEST</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>deploops</b></td> <td><b>RPMTRANS_FLAG_DEPLOOPS</b></td> </tr> <tr> <td style="border-right-style: solid;"><b>noplugins</b></td> <td><b>RPMTRANS_FLAG_NOPLUGINS</b></td> </tr> </table> <p>The <b>nocrypto</b> option will also set the <b>_RPMVSF_NOSIGNATURES</b> and <b>_RPMVSF_NODIGESTS</b> VS flags.</p> <p>The <b>test</b> option provides a transaction check without performing the transaction. It includes downloading of packages, OpenPGP keys check (including permanent import of additional keys if necessary), and rpm check to prevent file conflicts.</p> <p>The <b>noplugins</b> option disables use of rpm plugins.</p> <p>Default: empty.</p> </dd>
</dl><p><b>use_host_config</b></p> <p>Use configuration files and variable definitions from the host system rather than the installroot. See <b>dnf5-installroot(7)</b> for more info.</p><p>Default: <b>False</b>.</p>
<dl> 
<dt><b><b>usr_drift_protected_paths</b></b></dt> 
<dd>list <p>List of paths that are likely to cause problems when their contents drift with respect to <b>/usr</b>, e.g. <b>/etc/pam.d/*</b>. If a transient transaction would modify these paths, DNF5 aborts the operation and prints an error.</p> <p>When using <b>persistence=transient</b> on bootc systems, a transient overlay is created on <b>/usr</b>, and any changes DNF5 makes to <b>/usr</b> will be discarded on reboot. However, other paths such as <b>/etc</b> and <b>/var</b> are (often) not backed by a transient overlay, so changes to them will persist across reboots. Usually, this &quot;filesystem drift&quot; is fine, but it can cause problems in certain situations. For example, a configuration file in <b>/etc</b> that's shared by multiple packages might reference a <b>.so</b> file under <b>/usr/lib64</b> that no longer exists.</p> <p>If any paths are protected by this option, DNF5 will download filelist metadata from repositories before resolving transient transactions.</p> <p>An entry prefixed with <b>glob:</b>, such as <b>glob:/path/to/dir/*.conf</b>, expands to all matching files and reads one path per line from each. Both the glob pattern in the option list entry and the individual paths listed within the files (e.g. <b>/etc/pam.d/*</b>) may contain globs.</p> <p>Default: <b>glob:/etc/dnf/usr-drift-protected-paths.d/*.conf</b>.</p> </dd>
</dl><dl> 
<dt><b><b>varsdir</b></b></dt> 
<dd>list <p>List of directories where variables definition files are looked for.</p> <p>See variable files in Configuration reference.</p> <p>Default: <b>/etc/dnf/vars</b>.</p> </dd>
</dl><dl> 
<dt><b><b>zchunk</b></b></dt> 
<dd>boolean <p>If enabled, repository metadata are compressed using the zchunk format (if available).</p> <p>Default: <b>True</b>.</p> </dd>
</dl><h2>[MAIN] OPTIONS - COLORS</h2> <dl> 
<dt><b><b>color_list_available_upgrade</b></b></dt> 
<dd>color <p>Color of available packages that are newer than installed packages. The option is used during list operations.</p> <p>Default: <b>bold,blue</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_downgrade</b></b></dt> 
<dd>color <p>Color of available packages that are older than installed packages. The option is used during list operations.</p> <p>Default: <b>dim,magenta</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_reinstall</b></b></dt> 
<dd>color <p>Color of available packages that are identical to installed versions and are available for reinstalls. The option is used during list operations.</p> <p>Default: <b>bold,green</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_install</b></b></dt> 
<dd>color <p>Color of packages that are available for installation and none of their versions in installed. The option is used during list operations.</p> <p>Default: <b>bold,cyan</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_update_installed</b></b></dt> 
<dd>color <p>Color of removed packages. This option is used during displaying transactions.</p> <p>Default: <b>dim,red</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_update_local</b></b></dt> 
<dd>color <p>Color of local packages that are installed from the @commandline repository. This option is used during displaying transactions.</p> <p>Default: <b>dim,green</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_update_remote</b></b></dt> 
<dd>color <p>Color of packages that are installed/upgraded/downgraded from remote repositories. This option is used during displaying transactions.</p> <p>Default: <b>bold,green</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_search_match</b></b></dt> 
<dd>color <p>Color of patterns matched in search output.</p> <p>Default: <b>bold,magenta</b>.</p> </dd>
</dl><h2>REPO OPTIONS</h2> <dl> 
<dt><b><b>baseurl</b></b></dt> 
<dd>list <p>List of URLs for the repository.</p> <p>Default [].</p> <p>URLs are tried in the listed order (equivalent to yum’s “failovermethod=priority” behaviour).</p> </dd>
</dl><dl> 
<dt><b><b>cost</b></b></dt> 
<dd>integer <p>The relative cost of accessing this repository, defaulting to 1000. This value is compared when the priorities of two repositories are the same. The repository with the lowest cost is picked. It is useful to make the library prefer on-disk repositories to remote ones.</p> </dd>
</dl><dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>boolean <p>Include this repository as a package source.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>gpgkey</b></b></dt> 
<dd>list <p>URLs of a OpenPGP key files that can be used for signing metadata and packages of this repository. If a file can not be verified using the already imported keys, import of keys from this option is attempted and the keys are then used for verification.</p> <p>Default: <b>[]</b></p> </dd>
</dl><dl> 
<dt><b><b>metalink</b></b></dt> 
<dd>string <p>URL of a metalink for the repository.</p> <p>Default: <b>None</b>.</p> </dd>
</dl><dl> 
<dt><b><b>mirrorlist</b></b></dt> 
<dd>string <p>URL of a mirrorlist for the repository.</p> <p>Default: <b>None</b>.</p> </dd>
</dl><dl> 
<dt><b><b>name</b></b></dt> 
<dd>string <p>A human-readable name of the repository. Defaults to the ID of the repository.</p> </dd>
</dl><dl> 
<dt><b><b>priority</b></b></dt> 
<dd>integer <p>The priority value of this repository. If there is more than one candidate package for a particular operation, the one from a repo with the lowest priority value is picked, possibly despite being less convenient otherwise (e.g. by being a lower version).</p> <p>Default: 99</p> </dd>
</dl><dl> 
<dt><b><b>type</b></b></dt> 
<dd>string <p>Type of repository metadata. Supported values are: <b>rpm-md</b>. Aliases for <b>rpm-md</b>: <b>rpm</b>, <b>repomd</b>, <b>rpmmd</b>, <b>yum</b>, <b>YUM</b>.</p> <p>Default: empty.</p> </dd>
</dl><h2>SOURCE AND DEBUGINFO REPOSITORY NAMES</h2>
<p>For a given repository with an identifier in the form &quot;&lt;ID&gt;-rpms&quot;, its corresponding source repository is expected to have an identifier in the form &quot;&lt;ID&gt;-source-rpms&quot; and debuginfo repository an identifier in the form &quot;&lt;ID&gt;-debug-rpms&quot;. Otherwise (if the repository identifier doesn't have the &quot;-rpms&quot; suffix), the source repository is expected to have an identifier in the form &quot;&lt;ID&gt;-source&quot; and debuginfo repository an identifier in the form &quot;&lt;ID&gt;-debuginfo&quot;.</p>
<p>For example, for repository &quot;fedora&quot;, the source repository is &quot;fedora-source&quot; and debuginfo repository is &quot;fedora-debuginfo&quot;. For repository &quot;fedora-rpms&quot;, the source repository is &quot;fedora-source-rpms&quot; and debuginfo repository is &quot;fedora-debug-rpms&quot;.</p> <h2>REPO VARIABLES</h2>
<p>Right side of every repo option can be enriched by the following variables:</p>
<p><b>$arch</b></p> <p>Refers to the system’s CPU architecture e.g, aarch64, i586, i686 and x86_64.</p><p><b>$basearch</b></p> <p>Refers to the base architecture of the system. For example, i686 and i586 machines both have a base architecture of i386, and AMD64 and Intel64 machines have a base architecture of x86_64.</p><p><b>$releasever</b></p> <p>Refers to the release version of operating system which DNF5 derives from information available in RPMDB.</p><p>In addition to these hard coded variables, user-defined ones can also be used. They can be defined either via variable files, or by using special environmental variables. The names of these variables must be prefixed with DNF_VAR_ and they can only consist of alphanumeric characters and underscores:</p> 
<pre>$ DNF_VAR_MY_VARIABLE=value
</pre>
<p>To use such variable in your repository configuration remove the prefix. E.g.:</p> 
<pre>[myrepo]
baseurl=https://example.site/pub/fedora/$MY_VARIABLE/releases/$releasever
</pre>
<p>Note that it is not possible to override the <b>arch</b> and <b>basearch</b> variables using either variable files or environmental variables.</p>
<p>Although users are encouraged to use named variables, the numbered environmental variables <b>DNF0</b> - <b>DNF9</b> are still supported:</p> 
<pre>$ DNF1=value
[myrepo]
baseurl=https://example.site/pub/fedora/$DNF1/releases/$releasever
</pre>
<h2>OPTIONS FOR BOTH [MAIN] AND REPO</h2>
<p>Some options can be applied in either the main section, per repository, or in a combination. The value provided in the main section is used for all repositories as the default value, which repositories can then override in their configuration.</p> <dl> 
<dt><b><b>bandwidth</b></b></dt> 
<dd>storage size <p>Total bandwidth available for downloading, in bytes per second. Used for both metadata and package downloads. This value is only used when the throttle option is set as a percentage. When <b>throttle</b> is set as an absolute value, <b>bandwidth</b> is ignored.</p> <p>Default: <b>0</b> (no limit).</p> </dd>
</dl><dl> 
<dt><b><b>build_cache</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will save libsolv cache generated from downloaded metadata to cachedir. These solv files are loaded during subsequent runs which significantly speeds up DNF5.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>countme</b></b></dt> 
<dd>boolean <p>When enabled, one (and only one) HTTP GET request for the metalink file will be selected at random every week to carry a special URL flag.</p> <p>This flag allows the repository provider to estimate the number of systems consuming the repository, by counting such requests over a week's time. This method is more accurate than just counting unique IP addresses (which is subject to both overcounting and undercounting due to short DHCP leases and NAT, respectively).</p> <p>This is <i>not</i> an out-of-band HTTP request made for this purpose alone. Only requests initiated by DNF during normal operation, such as to check for metadata updates, can get this flag.</p> <p>The flag is a simple &quot;countme=N&quot; parameter appended to the metalink URL where N is an integer representing the age &quot;bucket&quot; this system belongs to. Four buckets are defined, based on how many full weeks have passed since the installation of a system:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">bucket</td> <td>system age</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>first week</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>first month (2 - 4 weeks)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>first 6 months (5 - 24 weeks)</td> </tr> <tr> <td style="border-right-style: solid;">4</td> <td>more than 6 months (&gt; 24 weeks)</td> </tr> </table> <p>This number is meant to help distinguish short-lived (throwaway) machines from long-term installs and get a better picture of how systems are used over time.</p> <p>To determine a system's installation time (&quot;epoch&quot;), the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a>(5)</b> file's modification time is used as the single source of truth. This file is semantically tied to the system's lifetime as it's typically populated at installation time or during the first boot by an installer tool or init system (such as <b><a href="/docs/linux/man/1-systemd/">systemd</a>(1)</b>), respectively, and remains unchanged.</p> <p>If the file is empty or missing (such as in containers), the time of the very first request made using the expanded metalink URL (i.e. with any repository variables such as <b>$releasever</b> substituted) that carried the flag is declared as the epoch.</p> <p>If no metalink URL is defined for this repository but a mirrorlist URL is, the latter is used for this purpose instead.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>disable_excludes</b></b></dt> 
<dd>list <p>Used to disable package, group and environment filtering. It can include a list of repository IDs (globs allowed) for which repository-specific package excludes are ignored. If it contains the special value <b>main</b>, excludes from the main configuration files are bypassed. If it contains the special value <b>*</b>, no excludes filtering is applied at all.</p> </dd>
</dl><dl> 
<dt><b><b>enablegroups</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will allow the use of package groups.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>excludepkgs</b></b></dt> 
<dd>list <p>Exclude packages of this repository, specified by a name or a glob and separated by a comma, from all operations.</p> <p>Can be disabled using <b>disable_excludes</b> config option.</p> <p>Default: <b>[]</b>.</p> </dd>
</dl><dl> 
<dt><b><b>fastestmirror</b></b></dt> 
<dd>boolean <p>If enabled, TCP socket latency is used to find the closest available mirror. A mirror is then selected at random with less than twice the lowest latency for load balancing purposes. This overrides the order provided by the mirrorlist/metalink file itself, and does not take into consideration mirrorlist parameters such as mirror bandwidth nor preferred mirrors for client IP addresses.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>pkg_gpgcheck</b></b></dt> 
<dd>boolean <p>Whether to perform OpenPGP signature check on packages found in this repository.</p> <p>The default is False.</p> <p>Doesn't apply for packages passed directly as arguments, as they are not in any repository, see localpkg_gpgcheck.</p> </dd>
</dl><dl> 
<dt><b><b>includepkgs</b></b></dt> 
<dd>list <p>Include packages of this repository, specified by a name or a glob and separated by a comma, in all operations.</p> <p>Inverse of excludepkgs, DNF5 will exclude any package in the repository that doesn't match this list.</p> <p>This works in conjunction with excludepkgs and doesn't override it, so if you 'excludepkgs=*.i386' and 'includepkgs=python*' then only packages starting with python that do not have an i386 arch will be seen by DNF5 in this repo.</p> <p>Can be disabled using <b>disable_excludes</b> config option.</p> <p>Default: <b>[]</b>.</p> </dd>
</dl><dl> 
<dt><b><b>ip_resolve</b></b></dt> 
<dd>ip address <p>Determines how DNF5 resolves host names. Set this to <b>4</b>, <b>IPv4</b>, <b>6</b>, <b>IPv6</b> to resolve to IPv4 or IPv6 addresses only.</p> <p>Default: <b>whatever</b>.</p> </dd>
</dl><dl> 
<dt><b><b>localpkg_gpgcheck</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will perform a OpenPGP signature check on local packages (packages in a file, not in a repository).</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>max_parallel_downloads</b></b></dt> 
<dd>integer <p>Maximum number of simultaneous downloads. Max is <b>20</b>.</p> <p>Default: <b>3</b>.</p> </dd>
</dl><dl> 
<dt><b><b>max_downloads_per_mirror</b></b></dt> 
<dd>integer <p>Maximum number of simultaneous downloads per mirror. Max is <b>20</b>.</p> <p>Default: <b>3</b>.</p> </dd>
</dl><dl> 
<dt><b><b>metadata_expire</b></b></dt> 
<dd>time in seconds <p>The period after which the remote repository is checked for metadata update and in the positive case the local metadata cache is updated. It can be <b>-1</b> or <b>never</b> to make the repo never considered expired.</p> <p>Expire of metadata can be also triggered by change of timestamp of configuration files (<b>dnf.conf</b>, <b>&lt;repo&gt;.repo</b>).</p> <p>See also check_config_file_age.</p> <p>Default: <b>60 * 60 * 48</b>, 48 hours.</p> </dd>
</dl><dl> 
<dt><b><b>minrate</b></b></dt> 
<dd>storage size <p>Sets the low speed threshold in bytes per second. If the server is sending data at the same or slower speed than this value for at least timeout option seconds, DNF5 aborts the connection.</p> <p>Default: <b>1000</b>.</p> </dd>
</dl><dl> 
<dt><b><b>password</b></b></dt> 
<dd>string <p>The password used to connect to a repository with basic HTTP authentication.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>proxy</b></b></dt> 
<dd>string <p>URL of a proxy server to connect through.</p> <p>Set to an empty string in the repository configuration to disable proxy setting inherited from the main section. The expected format of this option is <b>&lt;scheme&gt;://&lt;ip-or-hostname&gt;[:port]</b>. (For backward compatibility, '_none_' can be used instead of the empty string.)</p> <p>Default: empty.</p> <p><b>Note:</b></p> </dd>
</dl> <p>The curl environment variables (such as <b>http_proxy</b>) are effective if this option is unset (or '_none_' is set in the repository configuration). See the <b>curl</b> man page for details.</p><dl> 
<dt><b><b>proxy_username</b></b></dt> 
<dd>string <p>The username to use for connecting to the proxy server.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_password</b></b></dt> 
<dd>string <p>The password to use for connecting to the proxy server.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_auth_method</b></b></dt> 
<dd>string <p>The authentication method used by the proxy server. Valid values are</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">method</td> <td>meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>basic</b></td> <td>HTTP Basic authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>digest</b></td> <td>HTTP Digest authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>negotiate</b></td> <td>HTTP Negotiate (SPNEGO) authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ntlm</b></td> <td>HTTP NTLM authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>digest_ie</b></td> <td>HTTP Digest authentication with an IE flavor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ntlm_wb</b></td> <td>NTLM delegating to winbind helper</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>none</b></td> <td>None auth method</td> </tr> <tr> <td style="border-right-style: solid;"><b>any</b></td> <td>All suitable methods</td> </tr> </table> <p>Default: <b>any</b>.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslcacert</b></b></dt> 
<dd>string <p>Path to the file containing the certificate authorities to verify proxy SSL certificates.</p> <p>Default: empty, uses system default.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslclientcert</b></b></dt> 
<dd>string <p>Path to the SSL client certificate used to connect to proxy server.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslclientkey</b></b></dt> 
<dd>string <p>Path to the SSL client key used to connect to proxy server.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslverify</b></b></dt> 
<dd>boolean <p>If enabled, proxy SSL certificates are verified. If the client can not be authenticated, connecting fails and the repository is not used any further. If <b>False</b>, SSL connections can be used, but certificates are not verified.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>repo_gpgcheck</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will perform OpenPGP signature check on this repository's metadata.</p> <p><b>Note:</b></p> </dd>
</dl> <p>OpenPGP keys for this check are stored separately from OpenPGP keys used in package signature verification. Furthermore, they are also stored separately for each repository.</p><p>This means that DNF5 may ask to import the same key multiple times. For example, when a key was already imported for package signature verification and this option is turned on, it may be needed to import it again for the repository.</p>
<p>Default: <b>False</b>.</p><dl> 
<dt><b><b>skip_if_unavailable</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will continue running and disable the repository that couldn't be synchronized for any reason. This option doesn't affect skipping of unavailable packages after dependency resolution. To check inaccessibility of repository use it in combination with refresh command line option.</p> <p>Default: <b>False</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>This option in particular can be overridden by a distribution-specific configuration. For more details see drop-in configuration directories.</p><dl> 
<dt><b><b>sslcacert</b></b></dt> 
<dd>string <p>Path to the file containing the certificate authorities to verify SSL certificates.</p> <p>Default: empty, uses system default.</p> </dd>
</dl><dl> 
<dt><b><b>sslclientcert</b></b></dt> 
<dd>string <p>Path to the SSL client certificate used to connect to remote sites.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>sslclientkey</b></b></dt> 
<dd>string <p>Path to the SSL client key used to connect to remote sites.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>sslverify</b></b></dt> 
<dd>boolean <p>If enabled, remote SSL certificates are verified. If the client can not be authenticated, connecting fails and the repository is not used any further. If disabled, SSL connections can be used, but certificates are not verified.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>throttle</b></b></dt> 
<dd>storage size <p>Limits the downloading speed, in bytes per second. Applied to both metadata and package downloads. It can be an absolute value (e.g. <b>5M</b> for 5 MiB/s) or a percentage (e.g. <b>60%</b>). When given as a percentage, the actual speed limit is calculated relative to the bandwidth option value. <b>0</b> means no throttling. The resulting speed limit must not be lower than minrate.</p> <p>Default: <b>0</b>.</p> </dd>
</dl><dl> 
<dt><b><b>timeout</b></b></dt> 
<dd>time in seconds <p>Number of seconds to wait for a connection before timing out. Used in combination with minrate option option.</p> <p>Default: <b>30</b>.</p> </dd>
</dl><dl> 
<dt><b><b>username</b></b></dt> 
<dd>string <p>The username to use for connecting to repo with basic HTTP authentication.</p> <p>Default: empty.</p> </dd>
</dl><dl> 
<dt><b><b>user_agent</b></b></dt> 
<dd>string <p>The User-Agent string to include in HTTP requests sent by DNF5.</p> <p>Default:</p> </dd>
</dl> 
<pre>libdnf (NAME VERSION_ID; VARIANT_ID; OS.BASEARCH)
</pre>
<p><b>Note:</b></p> <p><b>NAME</b>, <b>VERSION_ID</b> and <b>VARIANT_ID</b> are OS identifiers read from the <b><a href="/docs/linux/man/5-os-release/">os-release</a>(5)</b> file, and <b>OS</b> and <b>BASEARCH</b> are the canonical OS name and base architecture, respectively. Example:</p> 
<pre>libdnf (Fedora 39; server; Linux.x86_64)
</pre>
<h2>TYPES OF OPTIONS</h2> <dl> 
<dt><b><b>boolean</b></b></dt> 
<dd>Data type with only two possible values. <p>One of following options can be used: <b>1</b>, <b>0</b>, <b>True</b>, <b>False</b>, <b>yes</b>, <b>no</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color</b></b></dt> 
<dd>String describing color and modifiers separated with a comma, for example <b>red,bold</b>.</dd>
</dl> <ul> <li>Colors: <b>black</b>, <b>blue</b>, <b>cyan</b>, <b>green</b>, <b>magenta</b>, <b>red</b>, <b>white</b>, <b>yellow</b>.</li> <li>Modifiers: <b>bold</b>, <b>blink</b>, <b>dim</b>, <b>normal</b>, <b>reverse</b>, <b>underline</b>.</li>
</ul>
<dl> 
<dt><b><b>integer</b></b></dt> 
<dd>Whole number that can be written without a fractional component.</dd>
</dl><dl> 
<dt><b><b>ip address type</b></b></dt> 
<dd>String describing ip address types. <p>One of the following options can be used: <b>4</b>, <b>IPv4</b>, <b>6</b>, <b>IPv6</b>.</p> </dd>
</dl><dl> 
<dt><b><b>list</b></b></dt> 
<dd>String representing one or more strings separated by space or comma characters. The backslash <b>'\'</b> can be used to escape any character, allowing it to be included literally in the individual strings. <p>Example: <b>'item1,item2\,with\,commas,item3\ with\ spaces item4'</b></p> </dd>
</dl><dl> 
<dt><b><b>storage size</b></b></dt> 
<dd>String representing storage sizes in bytes formed by an integer and a unit. <p>Valid units are <b>k</b>, <b>M</b>, <b>G</b>.</p> </dd>
</dl><dl> 
<dt><b><b>string</b></b></dt> 
<dd>It is a sequence of symbols or digits without any whitespace character.</dd>
</dl><dl> 
<dt><b><b>time in seconds</b></b></dt> 
<dd>String representing time units in seconds. Can be set to <b>-1</b> or <b>never</b>.</dd>
</dl><h2>DROP-IN CONFIGURATION DIRECTORIES</h2>
<p><i>DNF5</i> loads configuration options that are defined in the main configuration file, user configuration files and distribution configuration files.</p>
<p>The configuration files are processed following this order:</p> <dl> 
<dt>1.</dt> 
<dd>Configuration files are alphabetically sorted in a list of names from the distribution configuration directory and the user configuration directory. If a file with the same name is present in both directories, only the file from the user configuration directory is added to the list. The distribution file is then masked by the user file.</dd> 
<dt>2.</dt> 
<dd>Options are retrieved in order from the list The configuration from the next file overrides the previous one. The last option wins.</dd>
</dl><h3>Example of configuration files</h3>
<p>User configuration files:</p> <ul> <li>/etc/dnf/dnf.conf</li> <li>/etc/dnf/libdnf5.conf.d/20-user-settings.conf</li> <li>/etc/dnf/libdnf5.conf.d/60-something.conf</li> <li>/etc/dnf/libdnf5.conf.d/80-user-settings.conf</li>
</ul><p>Distribution configuration files:</p> <ul> <li>/usr/share/dnf5/libdnf.conf.d/50-something.conf</li> <li>/usr/share/dnf5/libdnf.conf.d/60-something.conf</li> <li>/usr/share/dnf5/libdnf.conf.d/90-something.conf</li>
</ul><p>Resulting file loading order by default (/usr/share/dnf5/libdnf.conf.d/60-something.conf is skipped, masked by the user file /etc/dnf/libdnf5.conf.d/60-something.conf):</p> <dl> 
<dt>1.</dt> 
<dd>/etc/dnf/libdnf5.conf.d/20-user-settings.conf</dd> 
<dt>2.</dt> 
<dd>/usr/share/dnf5/libdnf.conf.d/50-something.conf</dd> 
<dt>3.</dt> 
<dd>/etc/dnf/libdnf5.conf.d/60-something.conf</dd> 
<dt>4.</dt> 
<dd>/etc/dnf/libdnf5.conf.d/80-user-settings.conf</dd> 
<dt>5.</dt> 
<dd>/usr/share/dnf5/libdnf.conf.d/90-something.conf</dd> 
<dt>6.</dt> 
<dd>/etc/dnf/dnf.conf</dd>
</dl><h3>Files and directories</h3> <dl> 
<dt><b><b>User Configuration Directory</b></b></dt> 
<dd>/etc/dnf/libdnf5.conf.d/</dd>
</dl><dl> 
<dt><b><b>User Configuration Files</b></b></dt> 
<dd>/etc/dnf/libdnf5.conf.d/20-user-settings.conf</dd>
</dl><dl> 
<dt><b><b>Distribution Configuration Directory</b></b></dt> 
<dd>/usr/share/dnf5/libdnf.conf.d/</dd>
</dl><dl> 
<dt><b><b>Distribution Configuration Files</b></b></dt> 
<dd>/usr/share/dnf5/libdnf.conf.d/50-something.conf</dd>
</dl><h2>DROP-IN REPO DIRECTORIES</h2>
<p>After the repository configurations are loaded other repo configurations can be overloaded from the directories user repos override directory and distribution repos override directory.</p>
<p>The format of the files inside the directories is the same as the format of the repository configuration files. The options in the overridden files can modify existing repos but cannot create new repositories.</p>
<p>Override files support globs in the repository ID in order to support bulk modifications of repository parameters.</p>
<p>The repository overrides are processed following this order:</p> <dl> 
<dt>1.</dt> 
<dd>Files from <b>/usr/share/dnf5/repos.override.d/</b> and <b>/etc/dnf/repos.override.d/</b> are loaded in an alphabetically sorted list. In case files have the same name, the file from <b>/etc/dnf/repos.override.d/</b> is used. This implies the list has only unique filenames. This also implies that the repository configuration files can be simply masked by creating a file with the same name in the <b>/etc</b> override directory.</dd> 
<dt>2.</dt> 
<dd>The options from the files are applied in the order they are loaded. The last option wins.</dd>
</dl><p><b>Note:</b></p> <p>See also the documentation for Config-manager Command to see where the overrides are used.</p><h3>Example configuration</h3> 
<pre># Enable `skip_if_unavailable` for all repositories
[*]
skip_if_unavailable = true
# And then disable `skip_if_unavailable` for repositories with id prefix &quot;fedora&quot;
[fedora*]
skip_if_unavailable = false
</pre>
<h3>Example of configuration files</h3>
<p>This example shows the order in which override files are processed.</p>
<p>Files with user repos overrides:</p> <ul> <li>/etc/dnf/repos.override.d/20-user-overrides.repo</li> <li>/etc/dnf/repos.override.d/60-something2.repo</li> <li>/etc/dnf/repos.override.d/80-user-overrides.repo</li> <li>/etc/dnf/repos.override.d/99-config-manager.repo</li>
</ul><p>Files with distribution repos overrides:</p> <ul> <li>/usr/share/dnf5/repos.override.d/50-something2.repo</li> <li>/usr/share/dnf5/repos.override.d/60-something2.repo</li> <li>/usr/share/dnf5/repos.override.d/90-something2.repo</li>
</ul><p>Resulting file processing order:</p> <dl> 
<dt>1.</dt> 
<dd>/etc/dnf/repos.override.d/20-user-overrides.repo</dd> 
<dt>2.</dt> 
<dd>/usr/share/dnf5/repos.override.d/50-something2.repo</dd> 
<dt>3.</dt> 
<dd>/etc/dnf/repos.override.d/60-something2.repo</dd> 
<dt>4.</dt> 
<dd>/etc/dnf/repos.override.d/80-user-overrides.repo</dd> 
<dt>5.</dt> 
<dd>/usr/share/dnf5/repos.override.d/90-something2.repo</dd> 
<dt>6.</dt> 
<dd>/etc/dnf/repos.override.d/99-config-manager.repo</dd>
</dl><h3>Files and directories</h3> <dl> 
<dt><b><b>User Repos Override Directory</b></b></dt> 
<dd>/etc/dnf/repos.override.d/</dd>
</dl><dl> 
<dt><b><b>User Repos Override Files</b></b></dt> 
<dd>/etc/dnf/repos.override.d/20-user-overrides.repo</dd>
</dl><dl> 
<dt><b><b>Distribution Repos Override Directory</b></b></dt> 
<dd>/usr/share/dnf5/repos.override.d/</dd>
</dl><dl> 
<dt><b><b>Distribution Repos Override Files</b></b></dt> 
<dd>/usr/share/dnf5/repos.override.d/50-something2.repo</dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><b>Main Configuration File</b></b></dt> 
<dd>/etc/dnf/dnf.conf</dd>
</dl><dl> 
<dt><b><b>Cache Files</b></b></dt> 
<dd>/var/cache/libdnf5</dd>
</dl><dl> 
<dt><b><b>Repository Files</b></b></dt> 
<dd>/etc/yum.repos.d/</dd>
</dl><dl> 
<dt><b><b>Variables</b></b></dt> 
<dd>Any property named file in <b>/etc/dnf/vars</b> is turned into a variable named after the filename (or overrides any of the above variables but those set from commandline). Filenames may contain only alphanumeric characters and underscores and be in lowercase. Variables are also read from <b>/etc/yum/vars</b> for YUM compatibility reasons.</dd>
</dl><h2>DIRECTORIES</h2> <h3>Repository Directories</h3>
<p>Directories are listed in the order in which they are processed.</p>
<p><b>Note:</b></p> <p>Unlike overrides that modify an existing repository configuration, the configuration in these directories defines new repositories. It is not possible to define repositories with the same ID. If multiple repositories with the same ID are defined only the first configuration will be loaded. Loading the next one will log an error.</p><dl> 
<dt><b><b>YUM Repositories Directory</b></b></dt> 
<dd>/etc/yum.repos.d/</dd>
</dl><dl> 
<dt><b><b>Distribution Repositories Directory in /etc</b></b></dt> 
<dd>/etc/distro.repos.d/</dd> 
<dt><b><b>Distribution Repositories Directory in /usr</b></b></dt> 
<dd>/usr/share/dnf5/repos.d/</dd>
</dl><h3>Variables Directories</h3> <dl> 
<dt><b><b>Variables Directory</b></b></dt> 
<dd>/etc/dnf/vars/</dd>
</dl><dl> 
<dt><b><b>Distribution Variables Directory</b></b></dt> 
<dd>/usr/share/dnf5/vars.d/</dd>
</dl><h2>SEE ALSO</h2> <ul> <li><b>dnf5(8)</b>, DNF5 Command Reference</li> <li><b>dnf5.conf-vendorpolicy(5)</b>, DNF5 Vendor Change Policy File Reference</li> <li><b>dnf5.conf-todo(5)</b>, Options that are documented/implemented in DNF but not in DNF5</li> <li><b>dnf5.conf-deprecated(5)</b>, Config Options that are deprecated in DNF5</li>
</ul><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
