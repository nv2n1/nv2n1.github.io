---
title: "zypp.conf(5)"
name: "zypp-conf"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zypp-conf/"
description: "zypp.conf – General configuration for libzypp based package management tools"
---

<p>zypp.conf – General configuration for libzypp based package management tools</p> <h2>SYNOPSIS</h2>
<p>System configuration files /etc/zypp/zypp.conf /etc/zypp/zypp.conf.d/*.conf. Vendor configuration files /usr/etc/zypp/zypp.conf /usr/etc/zypp/zypp.conf.d/*.conf.</p><h2>DESCRIPTION</h2>
<p>These files contain the basic configuration data for libzypp, the package management library used by processes like e.g. <b>zypper</b>(8), <b>YAST</b>(8) or PackageKit’s zypp backend. Many configuration values can be amended by processes according to command line options or other needs. Otherwise values defined here are used as default. When these file does not specify a particular parameter libzypp’s builtin defaults are used.</p>
<p>The file format supports multiple sections, each of which can contain multiple key-value assignments. A section is introduced by a line containing the section name enclosed in square brackets, like <br/>          <b>[name]</b> <br/> A key-value assignment is a single line that has the name of the key, an equals sign, and a setting for the value, like <br/>          <b>key = vlaue</b> <br/> Leading and trailing whitespace is ignored, as whitespace surrounding the equals sign.</p>
<p><i>Note:</i> Key-value <i>assignments outside any section</i> are bound to an unnamed section and <i>may not be recognized</i>.</p>
<p>Lookup of section and key names is case-sensitive.</p>
<p>Any line starting with <b>#</b> is ignored, as is any blank line.</p>
<p>Where a Boolean value is expected, any of <b>1</b>, <b>0</b>, <b>yes</b>, <b>no</b>, <b>on</b>, <b>off</b>, <b>true</b> or <b>false</b> can be used. Comparisons here are case-insensitive.</p>
<p>See the <b>FILES</b> section to learn how the different configuration files are merged. We’d recommend maintaining the system configuration by using drop-in files in <i>/etc/zypp/zypp.conf.d/</i> rather than overriding the vendor configuration with an own <i>/etc/zypp/zypp.conf</i>. But both is possible. Just make sure your <i>/etc/zypp/zypp.conf</i> contains appropriate settings for the keys defined in <i>/usr/etc/zypp/zypp.conf</i>. At the time of this writing these are just <b>multiversion</b> and <b>multiversion.kernels</b>.</p> <h2>SECTIONS</h2>
<p>The following sections are known, and can contain the given key assignments. Libzypp’s builtin default value for a key is given in parenthesis, like <br/>          <b>key</b> (<i>value</i>) <br/> For some keys there is no fix builtin default value, but the best value is chosen according to the concrete task to be performed. While it is possible to prescribe a fix value, it’s often the best decision <i>not to define this key at all</i>. This is indicated by showing <i>&lt;UNSET&gt;</i> as default value like <br/>          <b>key</b> (<i>&lt;UNSET&gt;</i>) <br/> Many of the defaults set here can be overridden via <b>zypper</b> command line options. This is especially true for the resolver related defaults. See the <b>zypper</b>(8) man page for more details.</p> <h3><b>[main]</b></h3>
<p><b>lock_timeout</b> (<i>0 sec</i>)</p>
<p>If zypp is locked by another process this is the number of seconds to wait for the lock to become available. If the lock can not be acquired within the specified time an exception is raised. A negative value will wait forever.</p><p>The environment variable <b>ZYPP_LOCK_TIMEOUT</b> can be used to override this setting. <b>ZYPP_LOCK_TIMEOUT=-1</b> is sometimes set by unattended running scripts to delay a <b>zypper</b> command rather than failing if the lock is not available.</p> <p><b>cachedir</b> (<i>/var/cache/zypp</i>)</p>
<p>Path where the caches are kept.</p>
<p><b>metadatadir</b> (<b>{cachedir}</b>/<i>raw</i>)</p>
<p>Path where the downloaded repo metadata are kept.</p>
<p><b>solvfilesdir</b> (<b>{cachedir}</b>/<i>solv</i>)</p>
<p>Path where the repo .solv file caches are kept.</p>
<p><b>packagesdir</b> (<b>{cachedir}</b>/<i>packages</i>)</p>
<p>Path where the downloaded packages are kept.</p>
<p><b>configdir</b> (<i>/etc/zypp</i>)</p>
<p>Path where the remaining configuration files are kept.</p>
<p><b>reposdir</b> (<b>{configdir}</b>/<i>repos.d</i>)</p>
<p>Path where the known repositories .repo files are kept.</p>
<p><b>servicesdir</b> (<b>{configdir}</b>/<i>services.d</i>)</p>
<p>Path where the known services .service files are kept.</p>
<p><b>varsdir</b> (<b>{configdir}</b>/<i>vars.d</i>)</p>
<p>Path where custom repo variable definitions are kept.</p><p>A custom repo variable is defined by creating a file inside the <b>varsdir</b> directory. The variable name equals the file name. The file’s first line (up to, but not including, the newline character) defines the variables value. See section <b>Variable substitution</b> in the <b>zypper</b>(8) man page for more details.</p> <p><b>vendordir</b> (<b>{configdir}</b>/<i>vendors.d</i>)</p>
<p>Path where vendor equivalence description files are kept.</p><p>Each file in this directory defines a comma-separated list of equivalent vendor string prefixes (case-insensitive comparison):</p>
 <pre>-------------------- file begin ----------------
[main]
vendors = MyVendor,AlternateName
-------------------- file end ------------------</pre> <p>By this vendor strings starting with &quot;MyVendor&quot; or &quot;AlternateName&quot; are considered to be equivalent. Packages from equivalent vendors may replace each other without being considered as a <i>vendor change</i>.</p>
<p><i>Note:</i> Within the &quot;opensuse*&quot; namespace exact matches (case-insensitive) are required. &quot;vendors = suse,opensuse&quot; will allow switching between &quot;suse*&quot; and &quot;opensuse&quot;, but not e.g. &quot;opensuse build service&quot;.</p> <p><b>repo.add.probe</b> (<i>false</i>)</p>
<p>Whether repository URLs should be probed when added (e.g. via <b>zypper addrepo</b>). If <i>false</i>, the repository URL is checked upon the first refresh.</p>
<p><b>repo.refresh.delay</b> (<i>10 min</i>)</p>
<p>The amount of time in minutes that must pass before another repo auto-refresh is attempted.</p><p>A value of <b>0</b> means the repository will always be checked. To get the opposite effect, disable <i>autorefresh</i> for the repository. This option has no effect for explicitly user-requested refresh requests.</p> <p><b>repo.refresh.locales</b> (<i>en</i>)</p>
<p>A list of locales for which translated package descriptions should be downloaded in case they are available and the repo supports this. Not all repo formats support downloading specific translations only.</p><p>The concrete list is in fact controlled via <b>zypper</b>'s <b>locales</b>, <b>addlocale</b> and <b>removelocale</b> commands. The locales defined here are just sticky.</p> <p><b>download.max_concurrent_connections</b> (<i>5</i>)</p>
<p>Maximum number of concurrent connections to use per transfer.</p>
<p><b>download.min_download_speed</b> (<i>0 B/sec</i>)</p>
<p>Sets the minimum download speed (in Byte per second) until the connection is dropped. <b>0</b> means no limit.</p><p>This can be useful to prevent security attacks on hosts by providing updates at very low speeds.</p> <p><b>download.max_download_speed</b> (<i>0 B/sec</i>)</p>
<p>Sets the maximum download speed (in Byte per second). <b>0</b> means no limit.</p>
<p><b>download.max_silent_tries</b> (<i>1</i>)</p>
<p>[<i>Beware!</i>] The number of media backend internal attempts to download a file from a server before reporting an error back to the application if failing. Setting this to <b>0</b> will silently retry forever! It’s mainly used in some CI and Test environments but actually makes little sense in real life.</p>
<p><b>download.connect_timeout</b> (<i>60 sec</i>)</p>
<p>Maximum time in seconds that you allow the connection phase to the server to take. This timeout only limits the connection phase, it has no impact once libcurl has connected.</p>
<p><b>download.transfer_timeout</b> (<i>180 sec</i>)</p>
<p>Maximum time in seconds that you allow a transfer operation to take. This is useful for preventing your batch jobs from hanging for hours due to slow networks or links going down. Limiting operations to less than a few minutes risk aborting perfectly normal operations.</p>
<p><b>download.use_deltarpm</b> (<i>false</i>) (<i>true</i> on SUSE-15.6 and older)</p>
<p>[<i>Legacy!</i>] Whether to consider using a .delta.rpm when downloading a package. If your network connection is not too slow, you may benefit from explicitly <i>disabling</i> .delta.rpm usage on SUSE-15.6 and older. Newer distributions do no longer offer .delta.rpms at all, so the default was changed to prevent overhead.</p>
<p><b>download.use_deltarpm.always</b> (<i>false</i>)</p>
<p>[<i>Legacy!</i>] Whether to consider using a .delta.rpm even if the full .rpm is locally available. This option has no effect unless <b>download.use_deltarpm</b> is set true. Used for testing only.</p>
<p><b>download.media_preference</b> (<i>download</i>)</p>
<p>Hint which media to prefer when installing packages (<i>download</i> vs. <i>volatile</i> aka. CD/DVD).</p><p>Note that this just a hint. First of all the solver will choose the <i>best</i> package according to its repos priority, version and architecture. But if there is a choice, we will prefer packages from the desired media.</p>
<p>Packages available locally are always preferred. The question is whether you prefer packages being downloaded via FTP/HTTP/HTTPS (<i>download</i>), rather than being prompted to insert a CD/DVD (<i>volatile</i>), in case they are available on both media.</p> <p><b>download.media_mountdir</b> (<i>/var/adm/mount</i>)</p>
<p>Path where media are preferably mounted or downloaded.</p><p>The media backend will try to organize media mount points and download areas below this directory, unless a different location is requested by the application. If the directory is not accessible and read/writable for a specific user, the fallback is to use <i>/var/tmp</i>.</p> <p><b>download.use_geoip_mirror</b> (<i>true</i>)</p>
<p>Whether to use the geoip feature of <b>download.opensuse.org</b>.</p><p>The media backend may rewrite download requests to the geographically closest available mirror. Which exact mirror is used will be determined by requesting a &quot;geoip&quot; file from download.opensuse.org via a HTTP GET request to <i></i> &lt;https://download.opensuse.org/geoip&gt; , the server will use the clients IP to determine the closest mirror if available.</p>
<p>Some specific files are however excluded from this redirection due to security reasons, especially the repo metadata index and it’s key and checksum files: <b>repomd.xml{,.key,.asc}</b>.</p> <p><b>gpgcheck</b> (<i>on</i>)</p>
<p><b>repo_gpgcheck</b> (<i>&lt;UNSET&gt;, depending on</i> <b>{gpgcheck}</b>)
<br/>
<b>pkg_gpgcheck</b> (<i>&lt;UNSET&gt;, depending on</i> <b>{gpgcheck}</b>)</p><p>Default signature checking of repo metadata and downloaded rpm packages.</p> <p><i>Note:</i> Explicitly setting <b>gpgcheck</b>, <b>repo_gpgcheck</b> and/or <b>pkg_gpgcheck</b> in a repositories .repo file will overwrite these defaults for this specific repo. The <b>zypper addrepo</b> and <b>modifyrepo</b> commands provide several gpgcheck related options to tune the behavior. See the <b>zypper</b>(8) man page for details. <br/>
</p> <p>If <b>gpgcheck</b> is <i>on</i> (the recommended default) we will check the signature of repo metadata. Using unsigned repos needs to be confirmed.</p>
<p>Packages from signed repos are accepted if their checksum matches the checksum stated in the repo metadata.</p>
<p>Packages from unsigned repos need a valid gpg signature. Using unsigned packages needs to be confirmed.</p>
<p>The above default behavior can be tuned by explicitly setting <b>repo_gpgcheck</b> and/or <b>pkg_gpgcheck</b>. But in general it’s recommended to relax the settings on a per repo basis, rather than relaxing the global defaults.:</p> <p><b>repo_gpgcheck</b> = <i>on</i> is the same as the default behavior. <br/>
</p> <p><b>repo_gpgcheck</b> = <i>off</i> will silently accept unsigned repos. It will <b>NOT</b> turn off signature checking on the whole. Nevertheless, it’s not a secure setting. <br/>
</p> <p><b>pkg_gpgcheck</b> = <i>on</i> will enforce the package signature checking and the need to confirm unsigned packages for all repos (signed and unsigned). <br/>
</p> <p><b>pkg_gpgcheck</b> = <i>off</i> will silently accept unsigned packages. It will <b>NOT</b> turn off signature checking on the whole. Nevertheless, it’s not a secure setting. <br/>
</p> <p>If <b>gpgCheck</b> is <i>off</i> (not recommended), no checks are performed. You can still enable them individually by setting <b>repo_gpgcheck</b> and/or <b>pkg_gpgcheck</b> to <i>on</i>.</p> <p><b>DISABLING GPG CHECKS IS NOT RECOMMENDED.</b> Signing data enables the recipient to verify that no modifications occurred after the data were signed. Accepting data with no, wrong or unknown signature can lead to a corrupted system and in extreme cases even to a system compromise. <br/>
</p> <p><b>commit.downloadMode</b> (<i>&lt;UNSET&gt;</i>)</p>
<p>The default commit package download policy to use. If the value is not set, empty or unknown, we pick some sane default depending on the task to perform. There should be little need to set a fix default here.</p><p><i>DownloadInAdvance</i>: First download all packages to the local cache. Then start to install. This is the safe and preferred default when installing packages to the local system.</p>
<p><i>DownloadInHeaps</i>: Similar to <b>DownloadInAdvance</b>, but try to split the transaction into heaps, where at the end of each heap a consistent system state is reached.</p>
<p><i>DownloadAsNeeded</i>: Alternating download and install. Packages are cached just to avid CD/DVD hopping. This mode saves disk space but is error prone if packages can not be retrieved in the middle of the transaction. It is an option for chroot installs, but not for the local system.</p> <p><b>solver.focus</b> (<i>&lt;UNSET&gt;</i>)</p>
<p>The solver’s general attitude when resolving jobs. If the value is not set, empty or unknown, we use the resolvers default.</p><p><i>Job</i>: Focus on installing the best version of the requested packages. Add missing dependencies as needed. This is the solver’s default.</p>
<p><i>Installed</i>: Focus on applying as little changes to the installed packages as needed. Choosing an older version of a package is valid if it’s dependencies require less changes to the system.</p>
<p><i>Update</i>: Focus on updating requested packages and their dependencies as much as possible.</p> <p><b>solver.onlyRequires</b> (<i>false</i>)</p>
<p>Whether only required packages should be selected by the resolver. Otherwise also recommended packages are considered.</p>
<p><b>solver.allowVendorChange</b> (<i>false</i>)</p>
<p>[<i>Expert Only!</i>] Per default the solver will not replace packages of different vendors, unless you explicitly ask to do so. Setting this option to <i>true</i> will disable this vendor check. Packages will then be considered based on repository priority and version only. This may easily break dependent packages because different vendors may use different default settings or version schemata.</p>
<p><b>solver.dupAllowDowngrade</b> (<i>true</i>) <br/> <b>solver.dupAllowNameChange</b> (<i>true</i>) <br/> <b>solver.dupAllowArchChange</b> (<i>true</i>) <br/> <b>solver.dupAllowVendorChange</b> (<i>false</i>)</p>

<p>[<i>Expert Only!</i>] The resolvers <i>distribution upgrade</i>(<i>dup</i>) job uses differernt defaults regarding package version downgrades, renames, architecture changes and vendor protection than ordinary install and update jobs. It’s not recommended to amend these defaults without need. In case of doubt <b>zypper</b>(8) provides command line options to do this for a specific job only.</p>
<p><b>solver.cleandepsOnRemove</b> (<i>false</i>)</p>
<p>[<i>Expert Only!</i>] Cleanup when deleting packages. Whether the solver should per default try to remove packages exclusively required by the ones it’s asked to delete.</p><p>This option should be used on a case by case basis, enabled via command line options or switches the applications offer. Changing the global default on a system where unattended actions are performed, may easily damage your system.</p> <p><b>solver.noUpdateProvide</b> (<i>false</i>)</p>
<p>[<i>Expert Only!</i>] In general, packages that obsolete another package are treated as update candidates for the obsoleted package. However, SUSE-specific update rules prefer candidates that also explicitly <i>provide</i> the obsoleted package.</p><p>Sometimes it is necessary or helpful to disable this rule.</p> <p><b>solver.checkSystemFile</b> (<i>/etc/zypp/systemCheck</i>)</p>
<p>This file contains requirements and conflicts which fulfill the needs of a running system. For example the system would be broken if no <b>glibc</b> or <b>kernel</b> is installed. The resolver is always aware of these constraints and watches they are not violated.</p><p>Each line in the file represents one dependency: <i>requires:kernel</i> or <i>requires:glibc</i>.</p> <p><b>solver.checkSystemFileDir</b> (<b>{configdir}</b>/<i>systemCheck.d</i>)</p>
<p>Path where checkSystem file drop-ins can be placed. Files are read in lexicographic order of their filenames. See <b>solver.checkSystemFile</b>.</p>
<p><b>solver.upgradeTestcasesToKeep</b> (<i>2</i>)</p>
<p>When committing a dist upgrade (e.g. <b>zypper dup</b>) a solver testcase is written to <i>/var/log/updateTestcase-&lt;date&gt;</i>. This testcase is often requesetd in bugreports regarding migrations or distribution upgrades. This option defines the number of testcases to keep on the system. Old cases will be deleted, as new ones are created. Use <b>0</b> to write no testcase at all, or <b>-1</b> to keep all testcases.</p>
<p><b>solver.upgradeRemoveDroppedPackages</b> (<i>true</i>)</p>
<p>Whether a dist upgrade should remove a products dropped packages.</p><p>A new product may suggest a list of old and no longer supported packages (dropped packages). Performing a dist upgrade the solver may try to delete them, even if they do not cause any dependency problems.</p>
<p>See also <b>zypper dup --remove-orphaned</b>, which provides a similar kind of cleanup. It cleans no longer required packages which are also no longer provided by any enabled repository (aka. orphaned packages).</p> <p><b>multiversion</b> (<i>&lt;EMPTY&gt;</i>) [<i>provides:multiversion(kernel)</i> via vendor configuration]</p>
<p>Comma separated list of packages which are built to be, and should be, installed in different versions at the same time.</p><p>Packages are selected either by name, or by provides. In the later case the string must start with &quot;provides:&quot; immediately followed by the capability.</p>
<p>[<i>Beware!</i>] While it is save to remove the definition here, the kernel will be treated like any other package then, be very careful when adding definitions. If you add packages which are not built to support being installed in multiple versions, the packages will easily damage each other.</p> <p><b>multiversiondir</b> (<b>{configdir}</b>/<i>multiversion.d</i>)</p>
<p>Path where multiverion file drop-ins can be placed. Files are read in lexicographic order of their filenames. See <b>multiversion</b>.</p>
<p><b>multiversion.kernels</b> (<i>&lt;EMPTY&gt;</i>) [<i>latest,latest-1,running</i> via vendor configuration]</p>
<p>Comma separated list of kernel packages to keep in the system if <b>zypper purge-kernels</b> is called and <b>multiversion</b> is set for the kernel packages. Kernel packages can be specified as:
<br/>
<i>2.6.32.12-0.7</i> - An exact kernel version to keep
<br/>
<i>latest</i> - Keep kernel with the highest version number
<br/>
<i>latest</i>-<b>N</b> - Keep kernel with the <b>N</b>th highest version number
<br/>
<i>running</i> - Keep the running kernel
<br/>
<i>oldest</i> - Keep kernel with the lowest version number
<br/>
<i>oldest</i>+<b>N</b> - Keep kernel with the <b>N</b>th lowest version number</p><p>If no value is specified, no kernel will be purged.</p> <p><b>locksfile.path</b> (<b>{configdir}</b>/<i>locks</i>)</p>
<p>The file holding the applied package locks. See the <b>zypper</b>(8) <b>locks</b>, <b>addlock</b> and <b>removelock</b> commands for more details.</p>
<p><b>locksfile.apply</b> (<i>true</i>)</p>
<p>Whether to apply locks stored in the <b>locksfile</b> file at start.</p>
<p><b>update.messages.notify</b> (<i>&lt;EMPTY&gt;</i>)</p>
<p>Upon their installation packages may leave an update message file in <i>/var/adm/update-messages</i>. At the end of each commit, zypp may collect those messages and send a notification to the user.</p><p>zypp will prepare the update messages according to the selected content format and pipe the content to the specified command.</p>
<p>Format:</p> <p><i>single</i> - For each update message invoke the command and send the message. <br/> <i>none</i> - For each update message invoke the command but don’t use a pipe to send any data. You probably want to pass the message file on the commandline using <i>%P</i> (see <b>Substitutions</b> below). <br/> <i>digest</i> - Single invocation of the command, sending the path names of all update message. One per line. <br/> <i>bulk</i> - Single invocation of the command, sending the concatenated content of all update messages, separated by <i>Ctrl-L</i>. <br/>
</p> <p>Substitutions:</p> <p><i>%p</i> - Package identification (<b>N</b>ame-<b>V</b>ersion-<b>R</b>elease.<b>A</b>rch_) <br/> <i>%P</i> - Full path to the update message file <br/>
</p> <p>Valid values:</p>
<p>The value is specified as <i>format | command</i>. An empty value will turn off any notification.</p>
<p>Examples:</p> <p><i>single | mail -s &quot;Update message from %p&quot; root</i> <br/> <i>none | my-send-script -f %P</i> <br/>
</p> <p><b>rpm.install.excludedocs</b> (<i>false</i>)</p>
<p>Don’t install any files which are marked as documentation. See the <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8) <b>--excludedocs</b> option for details.</p><p>This is often used when building container images to save disk space.</p> <p><b>history.logfile</b> (<i>/var/log/zypp/history</i>)</p>
<p>Location of the history log file. The history log contains an abstract of the install actions performed by libzypp and also collects any screen output of packages during their installation, in case yue want to review it.</p>
<p><b>credentials.global.dir</b> (<b>{configdir}</b>/<i>credentials.d</i>)</p>
<p>Global credentials directory path.</p><p>If an URL contains a <i>?credentials=&lt;filename&gt;</i> parameter, the credentials will be stored and looked for in a file named <i>&lt;filename&gt;</i> in this directory.</p> <p><b>credentials.global.file</b> (<b>{configdir}</b>/<i>credentials.cat</i>)</p>
<p>Global credentials catalog file path.</p><p>This file may contain a catalog of user credentials which are not stored via the <i>?credentials=&lt;filename&gt;</i> URL parameter (see <b>credentials.global.dir</b>).</p>
<p>The file is read if it exists, but new credentials are usually stored in the users home directory (<i>~/.zypp/credentials.cat</i>).</p> <p><b>arch</b> (<i>&lt;UNSET&gt;</i>)</p>
<p>[<i>_Expert Only!</i>] Only set it if you actually know what you’re doing! Overrides the <i>autodetected</i> system architecture. Sometimes used for testing, but there’s actually no use case unless the autodetection would fail.</p> <h3><b>[env]</b></h3>
<p>The section allows <i>adding</i> environment variables after the host system’s configuration has been parsed. Each <i>key/value</i> pair is applied to the process environment if it does not already exist. It will neither amend nor unset already existing environment variables.</p>
<p><b>key = value</b> attempts to set the environment variable named <i>key</i> to <i>value</i>.</p>
<p>This feature is designed to enable environment-specific settings or debugging options over an extended period. However, note that any environment variables required before configuration files are parsed cannot be set here, as they will have no effect. (e.g. ZYPP_LOGFILE)</p> <h2>FILES</h2>
<p><i>/usr/etc/zypp/zypp.conf</i> <br/> /usr/etc/zypp/zypp.conf.d/*.conf <br/> /etc/zypp/zypp.conf <br/> /etc/zypp/zypp.conf.d/*.conf<i></i></p>
<p>The various configuration files considered for being parsed. System configuration files located below <i>/etc/zypp/</i> (even if empty or a symlink to <i>/dev/null</i>) <b>will override</b> vendor configuration files with the <b>same name</b> located below <i>/usr/etc/zypp/</i>.</p>
<p>The resulting files will be parsed in order <i>zypp.conf</i> then <i>zypp.conf.d/*.conf</i> (in lexicographic order of their filenames). Later settings override earlier settings.</p>
<p>So there are basically two methods of overriding the vendor provided configuration located below <i>/usr/etc/zypp/</i>:</p>

<p>•Do not use an <i>/etc/zypp/zypp.conf</i> but use drop-in files <i>/etc/zypp/zypp.conf.d/*.conf</i>. This way the vendor provided configuration is used as the base configuration. The drop-in files should then contain only the changes of the specific settings you are interested in. This is perhaps <i>the preferred way</i> for most use cases.</p>

<p>•Maintain your own copy in <i>/etc/zypp/zypp.conf</i>. The vendor supplied <i>/usr/etc/zypp/zypp.conf</i> is ignored then. Drop-in files will nevertheless be processed thereafter. The <i>disadvantage</i> is, that any changes in the vendor configuration file are ignored and you have to manually merge them.</p>
<p>See also the <i>UAPI.6 Configuration Files Specification</i> &lt;https://github.com/uapi-group/specifications/blob/main/specs/configuration_files_specification.md&gt;</p>
<p><i>LEGACY NOTE:</i> <br/> While newer distributions will no longer ship an <i>/etc/zypp/zypp.conf</i> at all, we may continue shipping a full <i>/etc/zypp/zypp.conf</i> on older distributions. But also in this case you benefit from maintaining your changes in drop-in files rather than amending the shipped <i>/etc/zypp/zypp.conf</i>. If the shipped <i>/etc/zypp/zypp.conf</i> remains unmodified, libzypp will update the config file while your changes are safely stored in the drop-in file. If the config file is modified however, libzypp will not update it but stores the new version as <i>zypp.conf.rpmnew</i> and you need to manually merge them.</p>
<p>All libzypp versions supporting the use of drop-in files <i>provide: libzypp(econf)</i> and also this man page.</p> <h2>ENVIRONMENT</h2>
<p><i>ZYPP_CONF</i></p>
<p>If the environment variable is set the default way of parsing system and vendor configuration files is disabled. If the variable denotes a file below the systems root, solely this file is parsed as configuration file. Otherwise the builtin defaults apply.</p> <h2>SEE ALSO</h2>
<p><b>zypper</b>(8)</p>
