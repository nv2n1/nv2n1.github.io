---
title: "dnf4.conf(5)"
name: "dnf4-conf"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf4-conf/"
description: "dnf4.conf – DNF Configuration Reference"
---

<p>dnf4.conf – DNF Configuration Reference</p> <h2>DESCRIPTION</h2>
<p>DNF &lt;https://github.com/rpm-software-management/dnf/&gt; by default uses the global configuration file at <b>/etc/dnf/dnf.conf</b> and all *.repo files found under <b>/etc/yum.repos.d</b>. The latter is typically used for repository configuration and takes precedence over global configuration.</p>
<p>The configuration file has INI format consisting of section declaration and <b>name=value</b> options below each on separate line. There are two types of sections in the configuration files: main and repository. Main section defines all global configuration options and should be only one.</p>
<p>The repository sections define the configuration for each (remote or local) repository. The section name of the repository in brackets serve as repo ID reference and should be unique across configuration files. The allowed characters of repo ID string are lower and upper case alphabetic letters, digits, <b>-</b>, <b>_</b>, <b>.</b> and <b>:</b>. The minimal repository configuration file should aside from repo ID consists of baseurl, metalink or mirrorlist option definition.</p> <h2>DISTRIBUTION-SPECIFIC CONFIGURATION</h2>
<p>Configuration options, namely best and skip_if_unavailable, can be set in the DNF configuration file by your distribution to override the DNF defaults.</p> <h2>[MAIN] OPTIONS</h2> <dl> 
<dt><b><b>allow_vendor_change</b></b></dt> 
<dd>boolean <p>If disabled dnf will stick to vendor when upgrading or downgrading rpms. Default is <b>True</b></p> <p><b>Warning:</b></p> </dd>
</dl> <p>This option is currently not supported for <i>downgrade</i> and <i>distro-sync</i> commands</p><dl> 
<dt><b><b>arch</b></b></dt> 
<dd>string <p>The architecture used for installing packages. By default this is auto-detected. Often used together with ignorearch option.</p> </dd>
</dl><dl> 
<dt><b><b>assumeno</b></b></dt> 
<dd>boolean <p>If enabled dnf will assume <b>No</b> where it would normally prompt for confirmation from user input. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>assumeyes</b></b></dt> 
<dd>boolean <p>If enabled dnf will assume <b>Yes</b> where it would normally prompt for confirmation from user input (see also defaultyes). Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>autocheck_running_kernel</b></b></dt> 
<dd>boolean <p>Automatic check whether there is installed newer kernel module with security update than currently running kernel. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>basearch</b></b></dt> 
<dd>string <p>The base architecture used for installing packages. By default this is auto-detected.</p> </dd>
</dl><dl> 
<dt><b><b>best</b></b></dt> 
<dd>boolean <p><b>True</b> instructs the solver to either use a package with the highest available version or fail. On <b>False</b>, do not fail if the latest version cannot be installed and go with the lower version. The default is <b>False</b>. Note this option in particular can be set in your configuration file by your distribution. Also note that the use of the highest available version is only guaranteed for the packages directly requested and not for their dependencies.</p> </dd>
</dl><dl> 
<dt><b><b>cachedir</b></b></dt> 
<dd>string <p>Path to a directory used by various DNF subsystems for storing cache data. Has a reasonable root-writable default depending on the distribution. DNF needs to be able to create files and directories at this location.</p> </dd>
</dl><dl> 
<dt><b><b>cacheonly</b></b></dt> 
<dd>boolean <p>If set to <b>True</b> DNF will run entirely from system cache, will not update the cache and will use it even in case it is expired. Default is <b>False</b>.</p> <p>API Notes: Must be set before repository objects are created. Plugins must set this in the pre_config hook. Later changes are ignored.</p> </dd>
</dl><dl> 
<dt><b><b>check_config_file_age</b></b></dt> 
<dd>boolean <p>Specifies whether dnf should automatically expire metadata of repos, which are older than their corresponding configuration file (usually the dnf.conf file and the foo.repo file). Default is <b>True</b> (perform the check). Expire of metadata is also affected by metadata age. See also metadata_expire.</p> </dd>
</dl><dl> 
<dt><b><b>clean_requirements_on_remove</b></b></dt> 
<dd>boolean <p>Remove dependencies that are no longer used during <b>dnf remove</b>. A package only qualifies for removal via <b>clean_requirements_on_remove</b> if it was installed through DNF but not on explicit user request, i.e. it was pulled in as a dependency. The default is True. (installonlypkgs are never automatically removed.)</p> </dd>
</dl><dl> 
<dt><b><b>config_file_path</b></b></dt> 
<dd>string <p>Path to the default main configuration file. Default is <b>/etc/dnf/dnf.conf</b>.</p> </dd>
</dl><dl> 
<dt><b><b>debuglevel</b></b></dt> 
<dd>integer <p>Debug messages output level, in the range 0 to 10. The higher the number the more debug output is put to stdout. Default is 2.</p> </dd>
</dl><dl> 
<dt><b><b>debug_solver</b></b></dt> 
<dd>boolean <p>Controls whether the libsolv debug files should be created when solving the transaction. The debug files are created in the <i>./debugdata</i> directory. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>defaultyes</b></b></dt> 
<dd>boolean <p>If enabled the default answer to user confirmation prompts will be <b>Yes</b>. Not to be confused with assumeyes which will not prompt at all. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>diskspacecheck</b></b></dt> 
<dd>boolean <p>Controls whether rpm should check available disk space during the transaction. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>errorlevel</b></b></dt> 
<dd>integer <p>Error messages output level, in the range 0 to 10. The higher the number the more error output is put to stderr. Default is 3. This is deprecated in DNF and overwritten by --verbose commandline option.</p> </dd>
</dl><dl> 
<dt><b><b>exclude_from_weak</b></b></dt> 
<dd>list <p>Prevent installing packages as weak dependencies (recommends or supplements). The packages can be specified by a name or a glob and separated by a comma. Defaults to <b>[]</b>.</p> </dd>
</dl><dl> 
<dt><b><b>exclude_from_weak_autodetect</b></b></dt> 
<dd>boolean <p>If enabled, dnf will autodetect unmet weak dependencies (recommends or supplements) of packages installed on the system. Providers of these weak dependencies will not be installed by dnf as weak dependencies any more (they will still be installed if pulled in as a regular dependency). Defaults to <b>true</b>.</p> </dd>
</dl><dl> 
<dt><b><b>exit_on_lock</b></b></dt> 
<dd>boolean <p>Should the dnf client exit immediately when something else has the lock. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>gpgkey_dns_verification</b></b></dt> 
<dd>boolean <p>Should the dnf attempt to automatically verify GPG verification keys using the DNS system. This option requires the unbound python module (python3-unbound) to be installed on the client system. This system has two main features. The first one is to check if any of the already installed keys have been revoked. Automatic removal of the key is not yet available, so it is up to the user, to remove revoked keys from the system. The second feature is automatic verification of new keys when a repository is added to the system. In interactive mode, the result is written to the output as a suggestion to the user. In non-interactive mode (i.e. when -y is used), this system will automatically accept keys that are available in the DNS and are correctly signed using DNSSEC. It will also accept keys that do not exist in the DNS system and their NON-existence is cryptographically proven using DNSSEC. This is mainly to preserve backward compatibility. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>group_package_types</b></b></dt> 
<dd>list <p>List of the following: optional, default, mandatory. Tells dnf which type of packages in groups will be installed when 'groupinstall' is called. Default is: <b>default, mandatory</b>.</p> </dd>
</dl><dl> 
<dt><b><b>ignorearch</b></b></dt> 
<dd>boolean <p>If set to <b>True</b>, RPM will allow attempts to install packages incompatible with the CPU's architecture. Defaults to <b>False</b>. Often used together with arch option.</p> </dd>
</dl><dl> 
<dt><b><b>installonlypkgs</b></b></dt> 
<dd>list <p>List of provide names of packages that should only ever be installed, never upgraded. Kernels in particular fall into this category. These packages are never removed by <b>dnf autoremove</b> even if they were installed as dependencies (see clean_requirements_on_remove for auto removal details). This option append the list values to the default installonlypkgs list used by DNF. The number of kept package versions is regulated by installonly_limit.</p> </dd>
</dl><dl> 
<dt><b><b>installonly_limit</b></b></dt> 
<dd>integer <p>Number of installonly packages allowed to be installed concurrently. Defaults to 3. The minimal number of installonly packages is 2. Value 0 means unlimited number of installonly packages. Value 1 is explicitly not allowed since it complicates kernel upgrades due to protection of the running kernel from removal.</p> </dd>
</dl><dl> 
<dt><b><b>installroot</b></b></dt> 
<dd>string <p>The root of the filesystem for all packaging operations. It requires an absolute path. See also --installroot commandline option.</p> </dd>
</dl><dl> 
<dt><b><b>install_weak_deps</b></b></dt> 
<dd>boolean <p>When this option is set to True and a new package is about to be installed, all packages linked by weak dependency relation (Recommends or Supplements flags) with this package will be pulled into the transaction. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>keepcache</b></b></dt> 
<dd>boolean <p>Keeps downloaded packages in the cache when set to True. Even if it is set to False and packages have not been installed they will still persist until next successful transaction. The default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>logdir</b></b></dt> 
<dd>string <p>Directory where the log files will be stored. Default is <b>/var/log</b>.</p> </dd>
</dl><dl> 
<dt><b><b>logfilelevel</b></b></dt> 
<dd>integer <p>Log file messages output level, in the range 0 to 10. The higher the number the more debug output is put to logs. Default is 9.</p> <p>This option controls dnf.log, dnf.librepo.log and hawkey.log. Although dnf.librepo.log and hawkey.log are affected only by setting the logfilelevel to 10.</p> </dd>
</dl><dl> 
<dt><b><b>log_compress</b></b></dt> 
<dd>boolean <p>When set to <b>True</b>, log files are compressed when they are rotated. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>log_rotate</b></b></dt> 
<dd>integer <p>Log files are rotated <b>log_rotate</b> times before being removed. If <b>log_rotate</b> is <b>0</b>, the rotation is not performed. Default is <b>4</b>.</p> </dd>
</dl><dl> 
<dt><b><b>log_size</b></b></dt> 
<dd>storage size <p>Log files are rotated when they grow bigger than log_size bytes. If log_size is 0, the rotation is not performed. The default is 1 MB. Valid units are 'k', 'M', 'G'.</p> <p>The size applies for individual log files, not the sum of all log files. See also log_rotate.</p> </dd>
</dl><dl> 
<dt><b><b>metadata_timer_sync</b></b></dt> 
<dd>time in seconds <p>The minimal period between two consecutive <b>makecache timer</b> runs. The command will stop immediately if it's less than this time period since its last run. Does not affect simple <b>makecache</b> run. Use <b>0</b> to completely disable automatic metadata synchronizing. The default corresponds to three hours. The value is rounded to the next commenced hour.</p> </dd>
</dl><dl> 
<dt><b><b>module_obsoletes</b></b></dt> 
<dd>boolean <p>This option controls whether dnf should apply modular obsoletes when possible. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>module_platform_id</b></b></dt> 
<dd>string <p>Set this to $name:$stream to override PLATFORM_ID detected from <b>/etc/os-release</b>. It is necessary to perform a system upgrade and switch to a new platform.</p> </dd>
</dl><dl> 
<dt><b><b>module_stream_switch</b></b></dt> 
<dd>boolean <p>This option controls whether it's possible to switch enabled streams of a module. Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>multilib_policy</b></b></dt> 
<dd>string <p>Controls how multilib packages are treated during install operations. Can either be <b>&quot;best&quot;</b> (the default) for the depsolver to prefer packages which best match the system's architecture, or <b>&quot;all&quot;</b> to install packages for all available architectures.</p> </dd>
</dl><dl> 
<dt><b><b>obsoletes</b></b></dt> 
<dd>boolean <p>This option only has affect during an install/update. It enables dnf's obsoletes processing logic, which means it makes dnf check whether any dependencies of given package are no longer required and removes them. Useful when doing distribution level upgrades. Default is 'true'.</p> <p>Command-line option: --obsoletes</p> </dd>
</dl><dl> 
<dt><b><b>optional_metadata_types</b></b></dt> 
<dd>list <p>List of metadata types to be loaded in addition to <b>primary</b>, <b>modules</b>, <b>comps</b>, <b>updateinfo</b> and <b>presto</b>, which are loaded always.</p> <p>Note that the list can be extended by individual commands to explicitly request loading specific metadata type.</p> <p>Currently only <b>filelists</b> value is supported. Default is an empty list.</p> </dd>
</dl><dl> 
<dt><b><b>persistdir</b></b></dt> 
<dd>string <p>Directory where DNF stores its persistent data between runs. Default is <b>&quot;/var/lib/dnf&quot;</b>.</p> </dd>
</dl><dl> 
<dt><b><b>persistence</b></b></dt> 
<dd>string <p>Whether changes should persist across system reboots. Default is <b>auto</b>. Passing --transient will override this setting to <b>transient</b>. Valid values are:</p> </dd>
</dl> <ul> <li><b>auto</b>: Changes will persist across reboots, unless the target is a running bootc system and the system is already in an unlocked state (i.e. <b>/usr</b> is writable).</li> <li><b>transient</b>: Changes will be lost on the next reboot. Only applicable on bootc systems. Beware that changes to <b>/etc</b> and <b>/var</b> will persist, depending on the configuration of your bootc system. See also &lt;https://bootc-dev.github.io/bootc/man/bootc-usr-overlay.html&gt;.</li> <li><b>persist</b>: Changes will persist across reboots.</li>
</ul>
<dl> 
<dt><b><b>pluginconfpath</b></b></dt> 
<dd>list <p>List of directories that are searched for plugin configurations to load. All configuration files found in these directories, that are named same as a plugin, are parsed. The default path is <b>/etc/dnf/plugins</b>.</p> </dd>
</dl><dl> 
<dt><b><b>pluginpath</b></b></dt> 
<dd>list <p>List of directories that are searched for plugins to load. Plugins found in <i>any of the directories</i> in this configuration option are used. The default contains a Python version-specific path.</p> </dd>
</dl><dl> 
<dt><b><b>plugins</b></b></dt> 
<dd>boolean <p>Controls whether the plugins are enabled. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>protected_packages</b></b></dt> 
<dd>list <p>List of packages that DNF should never completely remove. They are protected via Obsoletes as well as user/plugin removals.</p> <p>The default is: <b>dnf</b>, <b>glob:/etc/yum/protected.d/*.conf</b> and <b>glob:/etc/dnf/protected.d/*.conf</b>. So any packages which should be protected can do so by including a file in <b>/etc/dnf/protected.d</b> with their package name in it.</p> <p>DNF will protect also the package corresponding to the running version of the kernel. See also protect_running_kernel option.</p> </dd>
</dl><dl> 
<dt><b><b>protect_running_kernel</b></b></dt> 
<dd>boolean <p>Controls whether the package corresponding to the running version of kernel is protected from removal. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>releasever</b></b></dt> 
<dd>string <p>Used for substitution of <b>$releasever</b> in the repository configuration.</p> <p>The <b>$releasever_major</b> and <b>$releasever_minor</b> variables will be automatically derived from <b>$releasever</b> by splitting it on the first <b>.</b>. For example, if <b>$releasever</b> is set to <b>1.23</b>, then <b>$releasever_major</b> will be <b>1</b> and <b>$releasever_minor</b> will be <b>23</b>.</p> <p><b>$releasever_major</b> and <b>$releasever_minor</b> can also be set by the distribution.</p> <p>See also repo variables.</p> </dd>
</dl><dl> 
<dt><b><b>reposdir</b></b></dt> 
<dd>list <p>DNF searches for repository configuration files in the paths specified by <b>reposdir</b>. The behavior of <b>reposdir</b> could differ when it is used along with --installroot option.</p> </dd>
</dl><dl> 
<dt><b><b>rpmverbosity</b></b></dt> 
<dd>string <p>RPM debug scriptlet output level. One of: <b>critical</b>, <b>emergency</b>, <b>error</b>, <b>warn</b>, <b>info</b> or <b>debug</b>. Default is <b>info</b>.</p> </dd>
</dl><dl> 
<dt><b><b>strict</b></b></dt> 
<dd>boolean <p>If disabled, all unavailable packages or packages with broken dependencies given to DNF command will be skipped without raising the error causing the whole operation to fail. Currently works for install command only. The default is True.</p> </dd>
</dl><dl> 
<dt><b><b>tsflags</b></b></dt> 
<dd>list <p>List of strings adding extra flags for the RPM transaction.</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">tsflag value</td> <td>RPM Transaction Flag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">noscripts</td> <td>RPMTRANS_FLAG_NOSCRIPTS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">test</td> <td>RPMTRANS_FLAG_TEST</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">notriggers</td> <td>RPMTRANS_FLAG_NOTRIGGERS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nodocs</td> <td>RPMTRANS_FLAG_NODOCS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">justdb</td> <td>RPMTRANS_FLAG_JUSTDB</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nocontexts</td> <td>RPMTRANS_FLAG_NOCONTEXTS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nocaps</td> <td>RPMTRANS_FLAG_NOCAPS</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">nocrypto</td> <td>RPMTRANS_FLAG_NOFILEDIGEST</td> </tr> <tr> <td style="border-right-style: solid;">deploops</td> <td>RPMTRANS_FLAG_DEPLOOPS</td> </tr> </table> <p>The <b>nocrypto</b> option will also set the <b>_RPMVSF_NOSIGNATURES</b> and <b>_RPMVSF_NODIGESTS</b> VS flags. The <b>test</b> option provides a transaction check without performing the transaction. It includes downloading of packages, gpg keys check (including permanent import of additional keys if necessary), and rpm check to prevent file conflicts. The <b>nocaps</b> is supported with rpm-4.14 or later. When <b>nocaps</b> is used but rpm doesn't support it, DNF only reports it as an invalid tsflag.</p> </dd>
</dl><dl> 
<dt><b><b>upgrade_group_objects_upgrade</b></b></dt> 
<dd>boolean <p>Set this to False to disable the automatic running of <b>group upgrade</b> when running the <b>upgrade</b> command. Default is <b>True</b> (perform the operation).</p> </dd>
</dl><dl> 
<dt><b><b>usr_drift_protected_paths</b></b></dt> 
<dd>list <p>List of paths that are likely to cause problems when their contents drift with respect to <b>/usr</b>, e.g. <b>/etc/pam.d/*</b>. If a transient transaction would modify these paths, DNF aborts the operation and prints an error. Supports globs. Defaults to <b>glob:/etc/dnf/usr-drift-protected-paths.d/*.conf</b>. So a list of paths can be protected by creating a <b>.conf</b> file in <b>/etc/dnf/usr-drift-protected-paths.d/</b> containing one path (or glob pattern) per line.</p> <p>When using <b>persistence=transient</b> on bootc systems, a transient overlay is created on <b>/usr</b>, and any changes DNF makes to <b>/usr</b> will be discarded on reboot. However, other paths such as <b>/etc</b> and <b>/var</b> are (often) not backed by a transient overlay, so changes to them will persist across reboots. Usually, this &quot;filesystem drift&quot; is fine, but it can cause problems in certain situations. For example, a configuration file in <b>/etc</b> that's shared by multiple packages might reference a <b>.so</b> file under <b>/usr/lib64</b> that no longer exists.</p> </dd>
</dl><dl> 
<dt><b><b>varsdir</b></b></dt> 
<dd>list <p>List of directories where variables definition files are looked for. Defaults to <b>&quot;/etc/dnf/vars&quot;, &quot;/etc/yum/vars&quot;</b>. See variable files in Configuration reference.</p> </dd> 
<dt><b><b>zchunk</b></b></dt> 
<dd>boolean <p>Enables or disables the use of repository metadata compressed using the zchunk format (if available). Default is <b>True</b>.</p> </dd>
</dl><h2>[MAIN] OPTIONS - COLORS</h2> <dl> 
<dt><b><b>color</b></b></dt> 
<dd>string <p>Controls if DNF uses colored output on the command line. Possible values: &quot;auto&quot;, &quot;never&quot;, &quot;always&quot;. Default is &quot;auto&quot;.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_downgrade</b></b></dt> 
<dd>color <p>Color of available packages that are older than installed packages. The option is used during list operations. Default is magenta.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_install</b></b></dt> 
<dd>color <p>Color of packages that are available for installation and none of their versions in installed. The option is used during list operations. Default is bold,cyan.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_reinstall</b></b></dt> 
<dd>color <p>Color of available packages that are identical to installed versions and are available for reinstalls. Default is bold,underline,green. The option is used during list operations.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_available_upgrade</b></b></dt> 
<dd>color <p>Color of available packages that are newer than installed packages. Default is bold,blue. The option is used during list operations.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_extra</b></b></dt> 
<dd>color <p>Color of installed packages that do not have any version among available packages. The option is used during list operations. Default is bold,red.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_newer</b></b></dt> 
<dd>color <p>Color of installed packages that are newer than any version among available packages. The option is used during list operations. Default is bold,yellow.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_older</b></b></dt> 
<dd>color <p>Color of installed packages that are older than any version among available packages. The option is used during list operations. Default is yellow.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_reinstall</b></b></dt> 
<dd>color <p>Color of installed packages that are among available packages and can be reinstalled. The option is used during list operations. Default is cyan.</p> </dd>
</dl><dl> 
<dt><b><b>color_search_match</b></b></dt> 
<dd>color <p>Color of patterns matched in search output. Default is bold,magenta.</p> </dd>
</dl><dl> 
<dt><b><b>color_update_installed</b></b></dt> 
<dd>color <p>Color of removed packages. Default is red. This option is used during displaying transactions.</p> </dd>
</dl><dl> 
<dt><b><b>color_update_local</b></b></dt> 
<dd>color <p>Color of local packages that are installed from the @commandline repository. This option is used during displaying transactions. Default is green.</p> </dd>
</dl><dl> 
<dt><b><b>color_update_remote</b></b></dt> 
<dd>color <p>Color of packages that are installed/upgraded/downgraded from remote repositories. This option is used during displaying transactions. Default is bold,green.</p> </dd>
</dl><h2>REPO OPTIONS</h2> <dl> 
<dt><b><b>baseurl</b></b></dt> 
<dd>list <p>List of URLs for the repository. Defaults to <b>[]</b>.</p> <p>URLs are tried in the listed order (equivalent to yum's &quot;failovermethod=priority&quot; behaviour).</p> </dd>
</dl><dl> 
<dt><b><b>cost</b></b></dt> 
<dd>integer <p>The relative cost of accessing this repository, defaulting to 1000. This value is compared when the priorities of two repositories are the same. The repository with <i>the lowest cost</i> is picked. It is useful to make the library prefer on-disk repositories to remote ones.</p> </dd>
</dl><dl> 
<dt><b><b>enabled</b></b></dt> 
<dd>boolean <p>Include this repository as a package source. The default is True.</p> </dd>
</dl><dl> 
<dt><b><b>gpgkey</b></b></dt> 
<dd>list of strings <p>URLs of a GPG key files that can be used for signing metadata and packages of this repository, empty by default. If a file can not be verified using the already imported keys, import of keys from this option is attempted and the keys are then used for verification.</p> </dd>
</dl><dl> 
<dt><b><b>metalink</b></b></dt> 
<dd>string <p>URL of a metalink for the repository. Defaults to <b>None</b>.</p> </dd>
</dl><dl> 
<dt><b><b>mirrorlist</b></b></dt> 
<dd>string <p>URL of a mirrorlist for the repository. Defaults to <b>None</b>.</p> </dd>
</dl><dl> 
<dt><b><b>module_hotfixes</b></b></dt> 
<dd>boolean <p>Set this to True to disable module RPM filtering and make all RPMs from the repository available. The default is False. This allows user to create a repository with cherry-picked hotfixes that are included in a package set on a modular system.</p> </dd>
</dl><dl> 
<dt><b><b>name</b></b></dt> 
<dd>string <p>A human-readable name of the repository. Defaults to the ID of the repository.</p> </dd>
</dl><dl> 
<dt><b><b>priority</b></b></dt> 
<dd>integer <p>The priority value of this repository, default is 99. If there is more than one candidate package for a particular operation, the one from a repo with <i>the lowest priority value</i> is picked, possibly despite being less convenient otherwise (e.g. by being a lower version).</p> </dd>
</dl><dl> 
<dt><b><b>type</b></b></dt> 
<dd>string <p>Type of repository metadata. Supported values are: <b>rpm-md</b>. Aliases for <b>rpm-md</b>: <b>rpm</b>, <b>repomd</b>, <b>rpmmd</b>, <b>yum</b>, <b>YUM</b>.</p> </dd>
</dl><h2>SOURCE AND DEBUGINFO REPOSITORY NAMES</h2>
<p>For a given repository with an identifier in the form &quot;&lt;ID&gt;-rpms&quot;, its corresponding source repository is expected to have an identifier in the form &quot;&lt;ID&gt;-source-rpms&quot; and debuginfo repository an identifier in the form &quot;&lt;ID&gt;-debug-rpms&quot;. Otherwise (if the repository identifier doesn't have the &quot;-rpms&quot; suffix), the source repository is expected to have an identifier in the form &quot;&lt;ID&gt;-source&quot; and debuginfo repository an identifier in the form &quot;&lt;ID&gt;-debuginfo&quot;.</p>
<p>For example, for repository &quot;fedora&quot;, the source repository is &quot;fedora-source&quot; and debuginfo repository is &quot;fedora-debuginfo&quot;. For repository &quot;fedora-rpms&quot;, the source repository is &quot;fedora-source-rpms&quot; and debuginfo repository is &quot;fedora-debug-rpms&quot;.</p> <h2>REPO VARIABLES</h2>
<p>Right side of every repo option can be enriched by the following variables:</p>
<p><b>$arch</b></p> <p>Refers to the system’s CPU architecture e.g, aarch64, i586, i686 and x86_64.</p><p><b>$basearch</b></p> <p>Refers to the base architecture of the system. For example, i686 and i586 machines both have a base architecture of i386, and AMD64 and Intel64 machines have a base architecture of x86_64.</p><p><b>$releasever</b></p> <p>Refers to the release version of operating system which DNF derives from information available in RPMDB.</p><p><b>$releasever_major</b></p> <p>Major version of <b>$releasever</b>, i.e. the component of <b>$releasever</b> occurring before the first <b>.</b>.</p><p><b>$releasever_minor</b></p> <p>Minor version of <b>$releasever</b>, i.e. the component of <b>$releasever</b> occurring after the first <b>.</b>.</p><p>In addition to these hard coded variables, user-defined ones can also be used. They can be defined either via variable files, or by using special environmental variables. The names of these variables must be prefixed with DNF_VAR_ and they can only consist of alphanumeric characters and underscores:</p> 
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
<p>A limited form of shell-like parameter expansion is supported for variables.</p>
<p><b>${my_variable:-word}</b> If <b>my_variable</b> is unset or empty, then <b>word</b> will be substituted. Otherwise, the value of <b>my_variable</b> will be substituted.</p>
<p><b>${my_variable:+word}</b> If <b>my_variable</b> is set and not empty, then <b>word</b> will be substituted. Otherwise, the empty string will be substituted.</p>
<p>Parameter expansions can be nested up to a maximum depth of 32. For example:</p> 
<pre>${my_defined_variable:+${my_undefined_variable:-foobar}}
</pre>
<p>will evaluate to <b>foobar</b>.</p> <h2>OPTIONS FOR BOTH [MAIN] AND REPO</h2>
<p>Some options can be applied in either the main section, per repository, or in a combination. The value provided in the main section is used for all repositories as the default value, which repositories can then override in their configuration.</p> <dl> 
<dt><b><b>bandwidth</b></b></dt> 
<dd>storage size <p>Total bandwidth available for downloading. Meaningful when used with the throttle option. Storage size is in bytes by default but can be specified with a unit of storage. Valid units are 'k', 'M', 'G'.</p> </dd>
</dl><dl> 
<dt><b><b>countme</b></b></dt> 
<dd>boolean <p>When enabled, one (and only one) HTTP GET request for the metalink file will be selected at random every week to carry a special URL flag.</p> <p>This flag allows the repository provider to estimate the number of systems consuming the repository, by counting such requests over a week's time. This method is more accurate than just counting unique IP addresses (which is subject to both overcounting and undercounting due to short DHCP leases and NAT, respectively).</p> <p>This is <i>not</i> an out-of-band HTTP request made for this purpose alone. Only requests initiated by DNF during normal operation, such as to check for metadata updates, can get this flag.</p> <p>The flag is a simple &quot;countme=N&quot; parameter appended to the metalink URL where N is an integer representing the age &quot;bucket&quot; this system belongs to. Four buckets are defined, based on how many full weeks have passed since the installation of a system:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">bucket</td> <td>system age</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>first week</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">2</td> <td>first month (2 - 4 weeks)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">3</td> <td>first 6 months (5 - 24 weeks)</td> </tr> <tr> <td style="border-right-style: solid;">4</td> <td>more than 6 months (&gt; 24 weeks)</td> </tr> </table> <p>This number is meant to help distinguish short-lived (throwaway) machines from long-term installs and get a better picture of how systems are used over time.</p> <p>To determine a system's installation time (&quot;epoch&quot;), the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a>(5)</b> file's modification time is used as the single source of truth. This file is semantically tied to the system's lifetime as it's typically populated at installation time or during the first boot by an installer tool or init system (such as <b><a href="/docs/linux/man/1-systemd/">systemd</a>(1)</b>), respectively, and remains unchanged.</p> <p>If the file is empty or missing (such as in containers), the time of the very first request made using the expanded metalink URL (i.e. with any repository variables such as <b>$releasever</b> substituted) that carried the flag is declared as the epoch.</p> <p>If no metalink URL is defined for this repository but a mirrorlist URL is, the latter is used for this purpose instead.</p> <p>Default is False.</p> </dd>
</dl><dl> 
<dt><b><b>deltarpm</b></b></dt> 
<dd>boolean <p>When enabled, DNF will save bandwidth by downloading much smaller delta RPM files, rebuilding them to RPM locally. However, this is quite CPU and I/O intensive. Default is False. It requires <i>/usr/bin/applydeltarpm</i> on the system.</p> </dd>
</dl><dl> 
<dt><b><b>deltarpm_percentage</b></b></dt> 
<dd>integer <p>When the relative size of delta vs pkg is larger than this, delta is not used. Default value is 75 (Deltas must be at least 25% smaller than the pkg). Use <i>0</i> to turn off delta rpm processing. Local repositories (with &lt;file://&gt; baseurl) have delta rpms turned off by default.</p> </dd>
</dl><dl> 
<dt><b><b>enablegroups</b></b></dt> 
<dd>boolean <p>Determines whether DNF will allow the use of package groups for this repository. Default is True (package groups are allowed).</p> </dd>
</dl><dl> 
<dt><b><b>excludepkgs</b></b></dt> 
<dd>list <p>Exclude packages of this repository, specified by a name or a glob and separated by a comma, from all operations. Can be disabled using <b>--disableexcludes</b> command line switch. Defaults to <b>[]</b>.</p> </dd>
</dl><dl> 
<dt><b><b>fastestmirror</b></b></dt> 
<dd>boolean <p>If enabled, TCP socket latency is used to find the closest available mirror. A mirror is then selected at random with less than twice the lowest latency for load balancing purposes. This overrides the order provided by the mirrorlist/metalink file itself, and does not take into consideration mirrorlist parameters such as mirror bandwidth nor preferred mirrors for client IP addresses.</p> </dd>
</dl><dl> 
<dt><b><b>gpgcheck</b></b></dt> 
<dd>boolean <p>Whether to perform GPG signature check on packages found in this repository. The default is False.</p> <p>This option can only be used to strengthen the active RPM security policy set with the <b>%_pkgverify_level</b> macro (see the <b>/usr/lib/rpm/macros</b> file for details). That means, if the macro is set to 'signature' or 'all' and this option is False, it will be overridden to True during DNF runtime, and a warning will be printed. To squelch the warning, make sure this option is True for every enabled repository, and also enable localpkg_gpgcheck.</p> </dd>
</dl><dl> 
<dt><b><b>includepkgs</b></b></dt> 
<dd>list <p>Include packages of this repository, specified by a name or a glob and separated by a comma, in all operations. Inverse of excludepkgs, DNF will exclude any package in the repository that doesn't match this list. This works in conjunction with <b>excludepkgs</b> and doesn't override it, so if you 'excludepkgs=*.i386' and 'includepkgs=python*' then only packages starting with python that do not have an i386 arch will be seen by DNF in this repo. Can be disabled using <b>--disableexcludes</b> command line switch. Defaults to <b>[]</b>.</p> </dd>
</dl><dl> 
<dt><b><b>ip_resolve</b></b></dt> 
<dd>IP address type <p>Determines how DNF resolves host names. Set this to '4'/'IPv4' or '6'/'IPv6' to resolve to IPv4 or IPv6 addresses only. By default, DNF resolves to either addresses.</p> </dd>
</dl><dl> 
<dt><b><b>localpkg_gpgcheck</b></b></dt> 
<dd>boolean <p>Whether to perform a GPG signature check on local packages (packages in a file, not in a repository). The default is False. This option is subject to the active RPM security policy (see gpgcheck for more details).</p> </dd>
</dl><dl> 
<dt><b><b>max_parallel_downloads</b></b></dt> 
<dd>integer <p>Maximum number of simultaneous package downloads. Defaults to 3. Maximum of 20.</p> </dd>
</dl><dl> 
<dt><b><b>metadata_expire</b></b></dt> 
<dd>time in seconds <p>The period after which the remote repository is checked for metadata update and in the positive case the local metadata cache is updated. The default corresponds to 48 hours. Set this to <b>-1</b> or <b>never</b> to make the repo never considered expired. Expire of metadata can be also triggered by change of timestamp of configuration files (<b>dnf.conf</b>, <b>&lt;repo&gt;.repo</b>). See also check_config_file_age.</p> </dd>
</dl><dl> 
<dt><b><b>minrate</b></b></dt> 
<dd>storage size <p>This sets the low speed threshold in bytes per second. If the server is sending data at the same or slower speed than this value for at least timeout option seconds, DNF aborts the connection. The default is 1000. Valid units are 'k', 'M', 'G'.</p> </dd>
</dl><dl> 
<dt><b><b>password</b></b></dt> 
<dd>string <p>The password to use for connecting to a repository with basic HTTP authentication. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>proxy</b></b></dt> 
<dd>string <p>URL of a proxy server to connect through. Set to an empty string in the repository configuration to disable proxy setting inherited from the main section. The expected format of this option is <b>&lt;scheme&gt;://&lt;ip-or-hostname&gt;[:port]</b>. (For backward compatibility, '_none_' can be used instead of the empty string.)</p> <p>Note: The curl environment variables (such as <b>http_proxy</b>) are effective if this option is unset (or '_none_' is set in the repository configuration). See the <b>curl</b> man page for details.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_username</b></b></dt> 
<dd>string <p>The username to use for connecting to the proxy server. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_password</b></b></dt> 
<dd>string <p>The password to use for connecting to the proxy server. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_auth_method</b></b></dt> 
<dd>string <p>The authentication method used by the proxy server. Valid values are</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">method</td> <td>meaning</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">basic</td> <td>HTTP Basic authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">digest</td> <td>HTTP Digest authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">negotiate</td> <td>HTTP Negotiate (SPNEGO) authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ntlm</td> <td>HTTP NTLM authentication</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">digest_ie</td> <td>HTTP Digest authentication with an IE flavor</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ntlm_wb</td> <td>NTLM delegating to winbind helper</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">none</td> <td>None auth method</td> </tr> <tr> <td style="border-right-style: solid;">any</td> <td>All suitable methods</td> </tr> </table> <p>Defaults to <b>any</b></p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslcacert</b></b></dt> 
<dd>string <p>Path to the file containing the certificate authorities to verify proxy SSL certificates. Empty by default - uses system default.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslverify</b></b></dt> 
<dd>boolean <p>When enabled, proxy SSL certificates are verified. If the client can not be authenticated, connecting fails and the repository is not used any further. If <b>False</b>, SSL connections can be used, but certificates are not verified. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslclientcert</b></b></dt> 
<dd>string <p>Path to the SSL client certificate used to connect to proxy server. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>proxy_sslclientkey</b></b></dt> 
<dd>string <p>Path to the SSL client key used to connect to proxy server. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>repo_gpgcheck</b></b></dt> 
<dd>boolean <p>Whether to perform GPG signature check on this repository's metadata. The default is False. Note that GPG keys for this check are stored separately from GPG keys used in package signature verification. Furthermore, they are also stored separately for each repository.</p> <p>This means that dnf may ask to import the same key multiple times. For example, when a key was already imported for package signature verification and this option is turned on, it may be needed to import it again for the repository.</p> </dd>
</dl><dl> 
<dt><b><b>retries</b></b></dt> 
<dd>integer <p>Set the number of total retries for downloading packages. The number is accumulative, so e.g. for <i>retries=10</i>, dnf will fail after any package download fails for eleventh time. Setting this to <i>0</i> makes dnf try forever. Default is <i>10</i>.</p> </dd>
</dl><dl> 
<dt><b><b>skip_if_unavailable</b></b></dt> 
<dd>boolean <p>If enabled, DNF will continue running and disable the repository that couldn't be synchronized for any reason. This option doesn't affect skipping of unavailable packages after dependency resolution. To check inaccessibility of repository use it in combination with refresh command line option. The default is <b>False</b>. Note this option in particular can be set in your configuration file by your distribution.</p> </dd>
</dl><dl> 
<dt><b><b>sslcacert</b></b></dt> 
<dd>string <p>Path to the file containing the certificate authorities to verify SSL certificates. Empty by default - uses system default.</p> </dd>
</dl><dl> 
<dt><b><b>sslverify</b></b></dt> 
<dd>boolean <p>When enabled, remote SSL certificates are verified. If the client can not be authenticated, connecting fails and the repository is not used any further. If <b>False</b>, SSL connections can be used, but certificates are not verified. Default is <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>sslverifystatus</b></b></dt> 
<dd>boolean <p>When enabled, revocation status of the server certificate is verified using the &quot;Certificate Status Request&quot; TLS extension (aka. OCSP stapling). Default is <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>sslclientcert</b></b></dt> 
<dd>string <p>Path to the SSL client certificate used to connect to remote sites. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>sslclientkey</b></b></dt> 
<dd>string <p>Path to the SSL client key used to connect to remote sites. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>throttle</b></b></dt> 
<dd>storage size <p>Limits the downloading speed. It might be an absolute value or a percentage, relative to the value of the bandwidth option option. <b>0</b> means no throttling (the default). The absolute value is in bytes by default but can be specified with a unit of storage. Valid units are 'k', 'M', 'G'.</p> </dd>
</dl><dl> 
<dt><b><b>timeout</b></b></dt> 
<dd>time in seconds <p>Number of seconds to wait for a connection before timing out. Used in combination with minrate option option. Defaults to 30 seconds.</p> </dd>
</dl><dl> 
<dt><b><b>username</b></b></dt> 
<dd>string <p>The username to use for connecting to repo with basic HTTP authentication. Empty by default.</p> </dd>
</dl><dl> 
<dt><b><b>user_agent</b></b></dt> 
<dd>string <p>The User-Agent string to include in HTTP requests sent by DNF. Defaults to</p> </dd>
</dl> 
<pre>libdnf (NAME VERSION_ID; VARIANT_ID; OS.BASEARCH)
</pre>
<p>where NAME, VERSION_ID and VARIANT_ID are OS identifiers read from the <b><a href="/docs/linux/man/5-os-release/">os-release</a>(5)</b> file, and OS and BASEARCH are the canonical OS name and base architecture, respectively. Example:</p> 
<pre>libdnf (Fedora 31; server; Linux.x86_64)
</pre>
<h2>TYPES OF OPTIONS</h2> <dl> 
<dt><b><b>boolean</b></b></dt> 
<dd>This is a data type with only two possible values. <p>One of following options can be used: 1, 0, True, False, yes, no</p> </dd>
</dl><dl> 
<dt><b><b>integer</b></b></dt> 
<dd>It is a whole number that can be written without a fractional component.</dd>
</dl><dl> 
<dt><b><b>list</b></b></dt> 
<dd>It is an option that could represent one or more strings separated by space or comma characters.</dd>
</dl><dl> 
<dt><b><b>string</b></b></dt> 
<dd>It is a sequence of symbols or digits without any whitespace character.</dd>
</dl><dl> 
<dt><b><b>color</b></b></dt> 
<dd>A string describing color and modifiers separated with a comma, for example &quot;red,bold&quot;.</dd>
</dl> <ul> <li>Colors: black, blue, cyan, green, magenta, red, white, yellow</li> <li>Modifiers: bold, blink, dim, normal, reverse, underline</li>
</ul>
<h2>FILES</h2> <dl> 
<dt><b><b>Cache Files</b></b></dt> 
<dd>/var/cache/dnf</dd>
</dl><dl> 
<dt><b><b>Main Configuration File</b></b></dt> 
<dd>/etc/dnf/dnf.conf</dd>
</dl><dl> 
<dt><b><b>Repository</b></b></dt> 
<dd>/etc/yum.repos.d/</dd>
</dl><dl> 
<dt><b><b>Variables</b></b></dt> 
<dd>Any properly named file in /etc/dnf/vars is turned into a variable named after the filename (or overrides any of the above variables but those set from commandline). Filenames may contain only alphanumeric characters and underscores and be in lowercase. Variables are also read from /etc/yum/vars for YUM compatibility reasons.</dd>
</dl><h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd><b><a href="/docs/linux/man/8-dnf/">dnf</a>(8)</b>, DNF Command Reference</dd>
</dl><h2>Author</h2>
<p>See AUTHORS in DNF source distribution.</p> <h2>Copyright</h2>
<p>2012-2020, Red Hat, Licensed under GPLv2+</p>
