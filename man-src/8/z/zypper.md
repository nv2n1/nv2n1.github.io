---
title: "zypper(8)"
name: "zypper"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zypper/"
description: "zypper – Command-line interface to ZYpp system management library (libzypp)"
---

<p>zypper – Command-line interface to ZYpp system management library (libzypp)</p> <h2>SYNOPSIS</h2>
<p>zypper [--global-opts] command [--command-opts] [command-arguments]</p><p>zypper subcommand [--command-opts] [command-arguments]</p><p>zypper help command</p><h2>DESCRIPTION</h2>
<p>zypper is a command-line interface to ZYpp system management library (libzypp). It can be used to install, update, remove software, manage repositories, perform various queries, and more.</p> <h3>Transactional systems</h3>
<p>On a transactional system where the root filesystem is mounted read-only, <b>zypper</b> commands that modify the system cannot be executed directly.</p>
<p>If the system provides a <b>transactional-wrapper</b> utility, <b>zypper</b> will automatically attempt to invoke it. The wrapper transparently executes the <b>zypper</b> command within a new, writable snapshot and manages the lifecycle of that snapshot based on the command’s exit status.</p>
<p>On transactional systems lacking a <b>transactional-wrapper</b>, users must manually invoke specialized tools - such as <b>transactional-update</b> - to install, update, or remove software.</p> <h2>CONCEPTS</h2>
<p>Most of the following concepts are common for all applications based on the libzypp package management library, but there are some zypper specifics.</p> <h3>System Packages</h3>
<p>The set of installed packages on a system is sometimes denoted as repository <b>@System</b> or <b>System Packages</b>. In contrast to available repositories providing packages which can be installed, <b>@System</b> provides packages which can only be deleted. Installed packages which are not provided by at least one of the available repositories (neither in different version or as renamed package) are often denoted as being <i>unwanted</i>, <i>orphaned</i> or <i>dropped</i>.</p>
<p><i>Note:</i> If you install packages which are not shipped within a repository - manually built or downloaded ones -, collect them within a local directory and add this directory as a <i>plaindir repository</i> to your system. This way the packages will not be seen as being orphaned and are protected during a <b>dist-upgrade</b>.</p>
<p>Creating such a plaindir repo is quite easy: <br/> $ <b>mkdir /LocalRepo</b> <br/> $ <b>zypper addrepo --refresh /LocalRepo LocalRepo</b></p>
<p>If you need to make sure the package to install is taken from LocalRepo, simply use a <i>REPO:PACKAGE</i> style argument: <br/> $ <b>cp example.rpm /LocalRepo</b> <br/> $ <b>zypper install LocalRepo:example</b></p>
<p>Depending on the kind of packages you keep in a local repo you may want to adjust the way GPG signature checks are performed. See section <b>GPG checks</b> for details.</p> <h3>Repositories</h3>
<p>Libzypp works with repository metadata, this is information about packages and their relations extracted from RPM packages and other data like patch information, pattern definitions, etc. These data are stored together with the RPM files in folders called <i>repositories</i>. Repositories can be placed on various media like an HTTP or FTP server, DVD, or a folder on a local disc.</p>
<p>There is a special set of commands in zypper intended to manipulate repositories. Also many commands and options take a repository as an argument. See section <b>COMMANDS</b>, subsection <b>Repository Management</b> for more details.</p> <h3>GPG checks</h3>
<p><b>Disabling GPG checks is not recommended.</b> Signing data enables the recipient to verify that no modifications occurred after the data were signed. Accepting data with no, wrong or unknown signature can lead to a corrupted system and in extreme cases even to a system compromise.</p>
<p>Zypp verifies the authenticity of repository metadata by checking their GPG signature. If the repository metadata are signed with a trusted key and successfully verified, packages from this repository are accepted for installation if they match the checksum provided in the metadata. Using unsigned repositories needs to be confirmed.</p>
<p>If the repository metadata are not signed, the GPG signature of each downloaded rpm package is checked before accepting it for installation. Packages from unsigned repositories need a valid GPG signature. Using unsigned packages needs to be confirmed.</p>
<p>The above is the default behavior defined by settings in /etc/zypp/zypp.conf.</p>
<p>The <b>addrepo</b> and <b>modifyrepo</b> commands provide further options to tune the behavior per repository. It is for example possible to relax the need to confirm installing unsigned packages for a specific repository. But if you do so, you should be very certain that an attacker can hardly modify the package data within the repository or on the way to your machine. See section <b>COMMANDS</b> for details about the command options.</p> <h3>Resource Identifiers (URI)</h3>
<p>To specify locations of repositories or other resources (RPM files, .repo files) you can use any type of URI supported by libzypp. In addition Zypper accepts a special URI identifying openSUSE Build Service (OBS) repositories in the <b>addrepo</b> command. These URIs have the form of <b>obs://</b><i>project</i><b>/</b>[<i>platform</i>].</p>
<p>See section <b>COMMANDS</b>, subsection <b>Repository Management</b> for a complete list and examples of <b>supported URI formats</b>.</p> <h3>Refresh</h3>
<p>Refreshing a repository means downloading metadata of packages from the medium (if needed), storing it in local cache (typically under <b>/var/cache/zypp/raw/</b><i>alias</i> directory) and preparsing the metadata into <i>.solv</i> files (building the solv cache), typically under <b>/var/cache/zypp/solv/</b><i>alias</i>.</p>
<p>The metadata get refreshed either automatically or on user request. An <i>automatic refresh</i> takes place right before reading metadata from the database if the <b>auto-refresh is enabled</b> for the repository and the metadata is reported to be out of date. If the <i>auto-refresh is disabled</i>, the repository will only be refreshed on user request. You can request a refresh by calling <b>zypper refresh</b> (see the documentation of the <b>refresh</b> command for details).</p>
<p>The repository metadata are checked for changes before actually doing the refresh. A change is detected by downloading one or two metadata index files (small files) and comparing the checksums of the cached ones and the remote ones. If the files differ, the repository is out of date and will be refreshed.</p>
<p>To delay the up-to-date check (and thus the automatic refresh) for a certain number of minutes, edit the value of the <b>repo.refresh.delay</b> attribute of ZYpp config file (<b>/etc/zypp/zypp.conf</b>). This means, zypper will not even try to download and check the index files, and you will be able to use zypper for operations like search or info without internet access or root privileges.</p>
<p>HINT: <b>zypper -vv ref</b> will show the mirrors used to download the metadata.</p> <h3>Services</h3>
<p>Services are one level above repositories and serve to manage repositories or to do some special tasks. Libzypp currently supports <i>Repository Index Service</i> (RIS) and <i>Plugin Service</i>.</p>
<p>Repository Index Service (RIS) is a special type of repository which contains a list of other repositories. This list can be generated dynamically by the server according to some URI parameters or user name, or can be static. Once such service is added to your system, zypper takes care of adding, modifying, or removing these repositories on your system to reflect the current list. See section <b>Service Management</b> and <i></i> &lt;https://en.opensuse.org/openSUSE:Standards_Repository_Index_Service&gt; for more details.</p> <h3>Package Types</h3>
<p>Zypper works with several types of resource objects, called <i>resolvables</i>. A resolvable might be a <b>package</b>, <b>patch</b>, <b>pattern</b>, <b>product</b>; basically any <i>kind of object</i> with dependencies to other objects.</p>
<p><b>package</b></p>
<p>An ordinary RPM package.</p>
<p><b>patch</b></p>
<p>A released patch conflicts with the affected/vulnerable versions of a collection of packages. As long as any of these affected/vulnerable versions are installed, the conflict triggers and the patch is classified as <b>needed</b>, or as <b>unwanted</b> if the patch is locked.</p><p>Selecting the patch, the conflict is resolved by updating all installed and affected/vulnerable packages to a version providing the fix. When updating the packages zypper always aims for the latest available version. Resolved patches are classified as either <b>applied</b> or <b>not needed</b>, depending on whether they refer to actually installed packages.</p>
<p>So installation, update or removal of packages may change the classification of patches referring to these packages. Since libyzpp-17.23.0 the /var/log/zypp/history remembers if a committed transaction changes a patchs classification. If history data are available, patch tables show a column telling <i>since</i> when the patch is in it’s current state.</p>
<p>Depending on the kind of defect, patches are classified by <i>category</i> and <i>severity</i>. Commonly used values for <i>category</i> are <b>security</b>, (<b>recommended</b>, <b>bugfix</b>), (<b>optional</b>, <b>feature</b>, <b>enhancement</b>) <b>document</b> or <b>yast</b>. Commonly used values for <i>severity</i> are <b>critical</b>, <b>important</b>, <b>moderate</b>, <b>low</b> or <b>unspecified</b>. Names listed in parentheses are used synonymously.</p>
<p>Note that the <b>patch</b> command does <i>not apply optional patches</i> (category <b>optional</b> or <b>feature</b>) by default. If you actually want to consider all optional patches as being needed, say <b>patch --with-optional</b>. Specific patches can be applied using the <b>install</b> command (e.g. <b>zypper install patch:openSUSE-2014-7</b>).</p>
<p>If the issuer decides to retract a released patch, the patch status will be shown as <b>retracted</b>. The packages provided by the retracted patch are still visible but also tagged as having been retracted (<b>R</b>). The resolver will avoid selecting retracted packages automatically. If you are sure that a retracted package should be installed on your system, you must explicitly select it.</p> <p><b>pattern</b></p>
<p>A group of packages required or recommended to install some functionality.</p>
<p><b>product</b></p>
<p>A group of packages which are necessary to install a product.</p>
<p><b>srcpackage</b></p>
<p>Source code package (.src.rpm). This type works in <b>search</b> and <b>install</b> commands.</p>
<p><b>application</b></p>
<p>Legacy: Since libzypp-17.7.0 this type is no longer available.</p>
<p>Throughout this manual we will often refer to resolvables simply as <i>packages</i> and to resolvable types as <i>package type</i> or <i>kind</i>. These type names can be used as arguments of <b>--type</b> option in several commands like <b>install</b>, <b>info</b>, or <b>search</b>. Commands should also allow one to specify resolvables as <i>KIND</i><b>:</b><i>NAME</i> (e.g. <b>patch:openSUSE-2014-7</b>).</p> <h3>Package Dependencies</h3>
<p>Software packages depend on each other in various ways. Packages usually <i>require</i> or <i>recommend</i> other packages, but they can also <i>conflict</i> with them. Packages may support specific hardware or language settings. Zypper uses a <i>dependency solver</i> to find out which packages need to be installed to satisfy the user’s request.</p>
<p>If you do not request a specific version of a package the solver will pick a reasonable one. The solvers general attitude when resolving a job is to focus on installing the best version of the requested package and to add or update dependencies as they are needed. Aside from this <i>Focus on Job</i>, which is the default, two other focus modes are available:</p>
<p>In <i>Focus on Installed</i> mode the solver focuses on applying as little changes to the installed packages as needed. Choosing an older version of a requested package is valid if it’s dependencies require less changes to the system. The solver will try to avoid updating already installed packages.</p>
<p>In <i>Focus on Update</i> mode the solver focuses on updating the requested package and all its dependencies as much as possible. Beware, installing a single package in this mode may easily lead to a mini system update.</p>
<p>For a single command the focus mode can be set using the <b>--solver-focus MODE</b> switch. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. If you want to change the default mode for your system, set [/etc/zypp/zypp.conf:solver.focus] to the desired value.</p> <h3>Automatically installed packages</h3>
<p>Packages added by the dependency solver in order to resolve a user’s request are remembered as having been <i>automatically installed</i>. They may later be removed, if no more user installed packages depend on them (e.g. by <b>zypper remove --clean-deps</b>).</p>
<p>In the <b>S</b>tatus column the <b>search</b> command distinguishes between user installed packages (<b>i+</b>) and automatically installed packages (<b>i</b>).</p> <h3>Package File Conflicts</h3>
<p>File conflicts happen when two packages attempt to install files with the same name but different contents. This may happen if you are installing a newer version of a package without erasing the older version, of if two unrelated packages each install a file with the same name.</p>
<p>As checking for file conflicts requires access to the full filelist of each package being installed, zypper will be able to check for file conflicts only if all packages are downloaded in advance (see <b>--download-in-advance</b>). If you are doing a <b>--dry-run</b> no packages are downloaded, so the file conflict check will skip packages not available in the packages cache. To get a meaningful file conflict check use <b>--dry-run</b> together with <b>--download-only</b>.</p>
<p>As the reason for file conflicts usually is a poor package design or lack of coordination between the people building the packages, they are not easy to resolve. By using the <b>--replacefiles</b> option you can force zypper to replace the conflicting files. Nevertheless this may damage the package whose file gets replaced.</p> <h2>COMMANDS</h2>
<p>zypper provides a number of <i>commands</i>. Each command accepts the options listed in the <b>GLOBAL OPTIONS</b> section. These options must be specified <i>before</i> the command name. In addition, many commands have specific options, which are listed in this section. These command-specific options must be specified <i>after</i> the name of the command and <i>before</i> any of the command arguments.</p>
<p>Zypper also provides limited support for writing extensions/subcommands in any language. See section <b>SUBCOMMANDS</b> for details.</p> <h3>General Commands</h3>
<p><b>help</b> [<i>command</i>]</p>
<p>Shows help texts. If invoked without any argument (just <b>zypper</b> or <b>zypper help</b>), zypper displays global help text which lists all available global options and commands.</p><p>If invoked with a <i>command</i> name argument, zypper displays help for the specified command, if such command exists. Long as well as short variants of the command names can be used.</p>
<p>For your convenience, <b>zypper help</b> can also be invoked in any of the following ways:</p>

<p>$ <b>zypper -h</b>|<b>--help</b> [<i>command</i>]</p>

<p>$ <b>zypper</b> [<i>command</i>] <b>-h</b>|<b>--help</b></p> <p><b>shell</b> (<b>sh</b>)</p>
<p>Starts a shell for entering multiple commands in one session. Exit the shell using <b>exit</b>, <b>quit</b>, or <i>Ctrl-D</i>.</p><p>The shell support is not complete so expect bugs there. However, there’s no urgent need to use the shell since libzypp became so fast thanks to the SAT solver and its tools (openSUSE 11.0), but still, you’re welcome to experiment with it.</p> <h3>Package Management Commands</h3>
<p><b>info</b> (<b>if</b>) [<i>options</i>] <i>name</i>[-<i>version</i>[-<i>release</i>]]...</p>
<p>Show detailed information for specified packages. By default, only packages that exactly match the provided names are shown. To include packages that partially match, use the <b>--match-substrings</b> option or wildcards (* or ?) within the name.</p><p>If no version constraint is specified, information about the best available package is shown. Note that both the version and release numbers must always match exactly.</p>
<p>If a query returns no results, zypper returns <b>ZYPPER_EXIT_INF_CAP_NOT_FOUND</b> unless the global option <b>--ignore-unknown</b> is set.</p>
<p><b>-s</b>, <b>--match-substrings</b></p>
<p>Include packages that partially match the provided names.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number or URI. This option can be used multiple times.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Type of package (default: package). See section <b>Package Types</b> for list of available package types.</p>
<p><b>--provides</b></p>
<p>Show symbols the package provides.</p>
<p><b>--requires</b></p>
<p>Show symbols the package requires.</p>
<p><b>--conflicts</b></p>
<p>Show symbols the package conflicts with.</p>
<p><b>--obsoletes</b></p>
<p>Show symbols the package obsoletes.</p>
<p><b>--recommends</b></p>
<p>Show symbols the package recommends.</p>
<p><b>--suggests</b></p>
<p>Show symbols the package suggests.</p>
<p><b>--supplements</b></p>
<p>Show symbols the package supplements.</p>
<p><b>--enhances</b></p>
<p>Show symbols the package enhances.</p>
<p>Examples:</p> 
<p>$ <b>zypper info workrave</b></p>
<p>Show information about <i>package workrave</i></p>
<p>$ <b>zypper info -t patch libzypp</b></p>
<p>Show information about <i>patch libzypp</i></p>
<p>$ <b>zypper info -t pattern lamp_server</b></p>
<p>Show information about <i>pattern lamp_server</i></p> <p><b>install</b> (<b>in</b>) [<i>options</i>] <i>name</i>|<i>capability</i>|<i>rpm_file_uri</i>...</p>
<p>Install or update packages.</p><p>The packages can be selected by their <i>name</i> or by a <i>capability</i> they provide.</p>
<p>A <i>capability</i> is formed by &quot;<i>NAME</i>[<b>.</b><i>ARCH</i>][ <i>OP EDITION</i>]&quot;, where <i>ARCH</i> is an architecture code, <i>OP</i> is one of <b>&lt;</b>, <b>&lt;=</b>, <b>=</b>, <b>&gt;=</b>, or <b>&gt;</b> and <i>EDITION</i> is &quot;<i>VERSION</i>[<b>-</b><i>RELEASE</i>]&quot;. For example: <b>zypper=0.8.8-2</b>.</p> <p>The <i>NAME</i> component of a capability is not only a package name but any symbol provided by packages: <b>/bin/vi</b>, <b>libcurl.so.3</b>, <b>perl(Time::ParseDate)</b>. Just remember to quote to protect the special characters from the shell, for example: <b>zypper\&gt;0.8.10</b> or <b>'zypper&gt;0.8.10'</b>.</p>
<p>If <i>EDITION</i> is not specified, the newest installable version will be installed. This also means that if the package is already installed and newer versions are available, it will get upgraded to the newest installable version.</p>
<p>If <i>ARCH</i> is not specified, or the last dot of the capability name string is not followed by known architecture, the solver will treat the whole string as a capability name. If the ARCH is known, the solver will select a package matching that architecture and complain if such package cannot be found.</p>
<p>If you want to make sure a package from a specific <i>REPOSITORY</i> is picked, use <i>REPOSITORY:PACKAGENAME</i> as argument.</p> <p>Zypper is also able to install <i>plain RPM files</i> while trying to satisfy their dependencies using packages from defined repositories. You can install a plain RPM file by specifying its location in the install command arguments either as a local path or an URI. E.g.:</p> <p>$ <b>zypper install ~/rpms/foo.rpm http://some.site/bar.rpm</b></p>
<p>Zypper will report packages that it cannot find. Further, in interactive mode, zypper proceeds with installation of the rest of requested packages, and it will abort immediately in non-interactive mode. In both cases zypper returns <b>ZYPPER_EXIT_INF_CAP_NOT_FOUND</b> after finishing the operation.</p>
<p>Zypper will collect the files in a temporary <b>plaindir</b> repository and mark the respective packages for installation. If <b>--download-only</b> is used, the downloaded packages will be available in <b>/var/cache/zypper/RPMS</b> until you actually install them or call <b>zypper clean</b> to clear the package caches. They will <i>not</i> become part of the global package cache at <b>/var/cache/zypp/packages</b> (see also the global <b>--pkg-cache-dir</b> option).</p> <p>In the install command, you can also specify packages you wish to remove by prepending their names by a <i>-</i> or <i>!</i> character. For example:</p> <p>$ <b>zypper install \!Firefox</b> </p>
<p>In contrast to <b>zypper remove Firefox</b> which removes Firefox and its dependent packages, the install command will try to keep dependent packages installed by looking for Firefox alternatives.</p>
<p>Note that if you choose to use <b>-</b> with the first package you specify, you need to write <b>--</b> before it to prevent its interpretation as a command option:</p>
<p>$ <b>zypper install --  -boring-game great-game great-game-manual</b> </p> <p>-r, --repo alias|name|#|URI</p>
<p>Work only with the repository specified by the alias, name, number or URI. This option can be used multiple times.</p><p>Using --repo is <i>discouraged</i> as it currently hides unmentioned repositories from the resolver, leading to inexpertly decisions. In the future --repo will become an alias for <b>--from</b>.</p>
<p>If you want to install a package from a specific repository, use <i>REPOSITORY:PACKAGENAME</i> as argument.</p> <p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Type of package to install (default: package). See section <b>Package Types</b> for list of available package types. Use <b>zypper se -t</b> <i>type</i> [<i>name</i>] to look for available items of this type and <b>zypper info -t</b> <i>type name</i> to display more detailed information about the item.</p><p>If <i>patch</i> is specified, zypper will install and/or remove packages to satisfy specified patch. This is a way to ensure that specific bug fix is installed. Use <b>zypper list-patches</b> to look for applicable patches.</p>
<p>If <i>product</i> or <i>pattern</i> are specified, zypper ensures that all required (and optionally recommended) packages are installed.</p> <p><b>-n</b>, <b>--name</b></p>
<p>Select packages by their name, don’t try to select by capabilities.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Install even if the item is already installed (reinstall), downgraded or changes vendor or architecture.</p>
<p><b>--oldpackage</b></p>
<p>Allows one to replace a newer item with an older one. Handy if you are doing a rollback. Unlike --force it will not enforce a reinstall, if the item is already installed with the requested version.</p>
<p><b>--from</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Select packages from specified repository. If strings specified as arguments to the install command match packages in repositories specified in this option, they will be marked for installation. This option currently implies <b>--name</b>, but allows using wildcards for specifying packages.</p>
<p><b>-C</b>, <b>--capability</b></p>
<p>Select packages by capabilities.</p>
<p><b>-l</b>, <b>--auto-agree-with-licenses</b></p>
<p>Automatically say <i>yes</i> to third party license confirmation prompt. By using this option, you choose to agree with licenses of all third-party software this command will install. This option is particularly useful for administrators installing the same set of packages on multiple machines (by an automated process) and have the licenses confirmed before.</p>
<p><b>--auto-agree-with-product-licenses</b></p>
<p>Automatically accept product licenses only. This is used by tools like SUSEconnect, which ask for confirmation before the product gets registered. So there’s no need to confirm the product license again at install time.</p>
<p><b>--replacefiles</b></p>
<p>Install the packages even if they replace files from other, already installed, packages. Default is to treat file conflicts as an error. <b>--download-as-needed</b> disables the file conflict check because access to all packages file lists is needed in advance in order to perform the check.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the installation, do not actually install any package. If used together with <b>--download-only</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p>-y, --no-confirm</p>
<p>Don’t require user interaction. It’s recommended to use the <b>--non-interactive</b> global option instead. Global options are passed before the command (<b>zypper --non-interactive</b> <i>COMMAND ...</i>). Unlike the no-confirm command option, the global option can be used together with any zypper command.</p>
<p><b>--allow-unsigned-rpm</b></p>
<p>Silently install unsigned .rpm packages given as commandline parameters. The option does not affect unsigned packages provided by repositories. To allow a repository to provide unsigned packages without explicit confirmation, set the repositories <b>--gpgcheck-allow-unsigned-package</b> option. See the <b>addrepo</b> and <b>modifyrepo</b> commands for details.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>--recommends</b></p>
<p>Install also recommended packages in addition to the required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p><b>--no-recommends</b></p>
<p>Do not install recommended packages, but only required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p>Download-and-install mode options:</p>  <p><b>-d</b>, <b>--download-only</b></p>
<p>Only download the packages for later installation (see also the global <b>--pkg-cache-dir</b> option).</p><p>If used together with <b>--dry-run</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p> <p><b>--download-in-advance</b></p>
<p>First download all packages, then start installing. This is the default.</p>
<p><b>--download-in-heaps</b></p>
<p>Download a minimal set of packages that can be installed without leaving the system in broken state, and install them. Then download and install another heap until all are installed. This helps to keep the system in consistent state without the need to download <i>all</i> packages in advance, which combines the advantages of <b>--download-in-advance</b> and <b>--download-as-needed</b>.</p>
<p><br/>
<b>Note</b></p><p>While the resolver is not capable of building heaps, this behaves the same as <b>--download-in-advance</b>.</p>
 <p><b>--download-as-needed</b></p>
<p>Download one package, install it immediately, and continue with the rest until all are installed.</p>
<p><b>--download</b> <i>mode</i></p>
<p>Use the specified download-and-install mode. Available modes are: <b>only</b>, <b>in-advance</b>, <b>in-heaps</b>, <b>as-needed</b>. See corresponding <b>--download-</b><i>mode</i> options for their description.</p>
<p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p>
<p>Examples:</p> 
<p>$ <b>zypper install -t pattern lamp_server</b></p>
<p>Install lamp_server pattern.</p>
<p>$ <b>zypper install --no-recommends gv</b></p>
<p>Install GhostScript viewer, but ignore recommended packages.</p>
<p>$ <b>zypper install virtualbox-ose-2.0.6</b></p>  <p>$ <b>zypper install virtualbox-ose=2.0.6</b></p>  <p>$ <b>zypper install virtualbox-ose = 2.0.6</b></p>
<p>Install version 2.0.6 of virtualbox-ose package.</p> <p><b>source-install</b> (<b>si</b>) <i>name</i>...</p>
<p>Install specified source packages and their build dependencies. If the name of a binary package is given, the corresponding source package is looked up and installed instead.</p><p>This command will try to find the newest available versions of the source packages and uses <b>rpm -i</b> to install them, optionally together with all the packages that are required to build the source package. The default location where rpm installs source packages to is <i>/usr/src/packages/{SPECS,SOURCES}</i>, but the values can be changed in your local rpm configuration. In case of doubt try executing <b>rpm --eval &quot;%{_specdir} and %{_sourcedir}&quot;</b>.</p>
<p>Note that the source packages must be available in repositories you are using. You can check whether a repository contains any source packages using the following command:</p>

<p>$ <b>zypper search -t srcpackage -r</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>

<p>$ <b>zypper search -t srcpackage -r</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p><b>-d</b>, <b>--build-deps-only</b></p>
<p>Install only build dependencies of specified packages.</p>
<p><b>-D</b>, <b>--no-build-deps</b></p>
<p>Don’t install build dependencies.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>--download-only</b></p>
<p>Only download the packages, do not install.</p>
<p>Examples:</p> 
<p>$ <b>zypper si -d dbus-1</b></p>
<p>Install build dependencies of dbus-1 source package.</p> <p><b>verify</b> (<b>ve</b>) [<i>options</i>]</p>
<p>Check whether dependencies of installed packages are satisfied.</p><p>In case that any dependency problems are found, zypper suggests packages to install or remove to fix them.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the repair, do not actually do anything to the system. If used together with <b>--download-only</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p>-y, --no-confirm</p>
<p>Don’t require user interaction. It’s recommended to use the <b>--non-interactive</b> global option instead. Global options are passed before the command (<b>zypper --non-interactive</b> <i>COMMAND ...</i>). Unlike the no-confirm command option, the global option can be used together with any zypper command.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>--recommends</b></p>
<p>Install also recommended packages in addition to the required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p><b>--no-recommends</b></p>
<p>Do not install recommended packages, but only required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p>
<p>This command also accepts the <b>Download-and-install mode options</b> described in the <b>install</b> command.</p>  <p><b>install-new-recommends</b> (<b>inr</b>) [<i>options</i>]</p>
<p>Install newly added packages recommended by already installed ones. This command basically re-evaluates the recommendations of all installed packages and fills up the system accordingly. <i>You don’t want to call this unconditionally</i> on small or minimal systems, as it may easily add a large number of packages.</p><p>Called as <b>zypper inr --no-recommends</b>, it restricts the command to just look for packages supporting available hardware, languages or filesystems. Useful after having added e.g. new hardware or driver repos. This is also the default behavior if you have set [zypp.conf:solver.onlyRequires].</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the installation, do not actually install anything. If used together with <b>--download-only</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>--recommends</b></p>
<p>Install also recommended packages in addition to the required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p><b>--no-recommends</b></p>
<p>Do not install recommended packages, but only required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p>
<p>This command also accepts the <b>Download-and-install mode options</b> described in the <b>install</b> command.</p>  <p><b>remove</b> (<b>rm</b>) [<i>options</i>] <i>name</i>...</p>  <p><b>remove</b> (<b>rm</b>) [<i>options</i>] <b>--capability</b> <i>capability</i>...</p>
<p>Remove (uninstall) packages.</p><p>The remove command will uninstall the selected and their dependent packages. It will not try to install alternatives in order to keep dependent packages installed. If you want this, use <b>zypper install !</b><i>name</i>.</p>
<p>The packages can be selected by their name or by a capability they provide. For details on package selection see the <b>install</b> command description.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Type of package (default: package). See section <b>Package Types</b> for list of available package types.</p><p>Since <b>patches</b> are not installed in sense of copying files or recording a database entry, they cannot be uninstalled, even though zypper shows them as installed. The installed status is determined solely based on the installed status of its required dependencies. If these dependencies are satisfied, the patch is rendered installed.</p> <p><b>-n</b>, <b>--name</b></p>
<p>Select packages by their name (default).</p>
<p><b>-C</b>, <b>--capability</b></p>
<p>Select packages by capabilities.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the removal of packages, do not actually remove anything.</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p>-y, --no-confirm</p>
<p>Don’t require user interaction. It’s recommended to use the <b>--non-interactive</b> global option instead. Global options are passed before the command (<b>zypper --non-interactive</b> <i>COMMAND ...</i>). Unlike the no-confirm command option, the global option can be used together with any zypper command.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>-u</b>, <b>--clean-deps</b></p>
<p>Automatically remove dependencies which become unneeded after removal of requested packages.</p>
<p><b>-U</b>, <b>--no-clean-deps</b></p>
<p>No automatic removal of unneeded dependencies.</p> <p><b>removeptf</b> (<b>rmptf</b>) [<i>options</i>] &lt;PTF|CAPABILITY&gt; ...</p>
<p>Remove (not only) PTFs.</p><p>A remove command which prefers replacing dependant packages to removing them as well. In fact this is a full featured install command with the remove modifier (-) applied to its plain arguments. So <i>removeptf foo</i> is the same as <i>install — -foo</i>. This is why the command accepts the same options as the install command. It is the recommended way to remove a PTF (Program Temporary Fix).</p>
<p>A PTF is typically removed as soon as the fix it provides is applied to the latest official update of the dependant packages. But you don’t want the dependant packages to be removed together with the PTF, which is what the remove command would do. The removeptf command however will aim to replace the dependant packages by their official update versions.</p>
<p><b>supports every option the install command supports</b></p>
 <p><b>purge-kernels</b> [<i>options</i>]</p>
<p>Autoremoves installed kernels.</p><p>Automatically cleans up installed kernels according to the rules defined in [zypp.conf:multiversion.kernels] which can be given as <i>&lt;version&gt;</i>, <b>latest</b>[<b>-</b><i>N</i>], <b>running</b>, <b>oldest</b>[<b>+</b><i>N</i>].</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the removal of packages, do not actually remove anything.</p> <h3>Update Management Commands</h3>
<p><b>list-updates</b> (<b>lu</b>) [<i>options</i>]</p>
<p>List available updates.</p><p>This command will list only installable updates, i.e. updates which have no dependency problems, or which do not change package vendor. This list is what the <b>update</b> command will propose to install. To list all packages for which newer version are available, use <b>--all</b> option.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Type of package (default: package). See section <b>Package Types</b> for list of available package types.</p><p>If <b>patch</b> is specified, zypper acts as if the <b>list-patches</b> command was executed.</p> <p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>List all packages for which newer versions are available, regardless whether they are installable or not.</p>
<p><b>--best-effort</b></p>
<p>See the <b>update</b> command for description.</p>
<p><b>--filter-version-change</b> <i>LEVEL</i></p>
<p>Filter updates by version change significance to reduce noise. <i>LEVEL</i> is one of:</p><p><b>none</b></p>
<p>Show all available updates. This is the default.</p>
<p><b>rebuild</b></p>
<p>Hide updates where only the rebuild counter changed (last dot-segment of the release string). The packaging checkin and upstream version are identical.</p>
<p><b>package</b></p>
<p>Hide updates where only the release changed (checkin and/or rebuild). The upstream version is identical. This is more aggressive than <b>rebuild</b>.</p><p>Epoch changes are never filtered. This option does not apply to patches (use <b>list-patches</b> filtering instead).</p> <p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p> <p><b>update</b> (<b>up</b>) [<i>options</i>] [<i>packagename</i>]...</p>
<p>Update installed packages with newer versions, where possible.</p><p>This command will not update packages which would require change of package vendor unless the vendor is specified in <b>/etc/zypp/vendors.d</b>, or which would require manual resolution of problems with dependencies. Such non-installable updates will then be listed in separate section of the summary as &quot;<i>The following package updates will NOT be installed:</i>&quot;.</p>
<p>To update individual packages, specify one or more package names. You can use the <b>*</b> and <b>?</b> wildcard characters in the package names to specify multiple packages matching the pattern.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Type of package (default: package). See section <b>Package Types</b> for list of available package types.</p><p>If <b>patch</b> is specified, zypper acts as if the <b>patches</b> command was executed.</p> <p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>--skip-interactive</b></p>
<p>This will skip interactive patches, that is, those that need reboot, contain a message, or update a package whose license needs to be confirmed.</p>
<p><b>--with-interactive</b></p>
<p>Avoid skipping of interactive patches when in non-interactive mode.</p>
<p><b>-l</b>, <b>--auto-agree-with-licenses</b></p>
<p>Automatically say <i>yes</i> to third party license confirmation prompt. By using this option, you choose to agree with licenses of all third-party software this command will install. This option is particularly useful for administrators installing the same set of packages on multiple machines (by an automated process) and have the licenses confirmed before.</p>
<p><b>--auto-agree-with-product-licenses</b></p>
<p>Automatically accept product licenses only. This is used by tools like SUSEconnect, which ask for confirmation before the product gets registered. So there’s no need to confirm the product license again at install time.</p>
<p><b>--replacefiles</b></p>
<p>Install the packages even if they replace files from other, already installed, packages. Default is to treat file conflicts as an error. <b>--download-as-needed</b> disables the fileconflict check because access to all packages filelists is needed in advance in order to perform the check.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the update, do not actually install or update any package. If used together with <b>--download-only</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p><b>--best-effort</b></p>
<p>Do a <i>best effort</i> approach to update. This method does not explicitly select packages with best version and architecture, but instead requests installation of a package with higher version than the installed one and leaves the rest on the dependency solver. This method is always used for packages, and is optional for products and patterns. It is not applicable to patches.</p>
<p>-y, --no-confirm</p>
<p>Don’t require user interaction. It’s recommended to use the <b>--non-interactive</b> global option instead. Global options are passed before the command (<b>zypper --non-interactive</b> <i>COMMAND ...</i>). Unlike the no-confirm command option, the global option can be used together with any zypper command.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>--recommends</b></p>
<p>Install also recommended packages in addition to the required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p><b>--no-recommends</b></p>
<p>Do not install recommended packages, but only required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p>
<p>This command also accepts the <b>Download-and-install mode options</b> described in the <b>install</b> command description.</p>  <p><b>list-patches</b> (<b>lp</b>) [<i>options</i>]</p>
<p>List all applicable patches.</p><p>This command is similar to <b>zypper list-updates -t patch</b>.</p>
<p>Note that <i>optional arguments</i> of some of the following options must be specified using <b>=</b> instead of a space.</p>
<p><b>-b</b>, <b>--bugzilla</b>[<b>=</b><i>#</i>[,<i>...</i>]]</p>
<p>List applicable patches for all Bugzilla issues, or issues whose number matches the given string.</p>
<p><b>--cve</b>[<b>=</b><i>#</i>[,<i>...</i>]]</p>
<p>List applicable patches for all CVE issues, or issues whose number matches the given string.</p>
<p><b>--date</b> <i>YYYY-MM-DD</i>[,<i>...</i>]</p>
<p>List only patches issued up to, but not including, the specified date.</p>
<p><b>-g</b>, <b>--category</b> <i>category</i>[,<i>...</i>]</p>
<p>List only patches with this category. See section <b>Package Types</b> for a list of commonly used <i>category</i> values.</p>
<p><b>--severity</b> <i>severity</i>[,<i>...</i>]</p>
<p>List only patches with this severity. See section <b>Package Types</b> for a list of commonly used <i>severity</i> values.</p>
<p><b>--issue</b>[<b>=</b><i>string</i>[,<i>...</i>]]</p>
<p>Look for issues whose number, summary, or description matches the specified <i>string</i>. Issues found by number are displayed separately from those found by descriptions. In the latter case, use <b>zypper patch-info</b> <i>patchname</i> to get information about issues the patch fixes.</p>
<p><b>-a</b>, *--all</p>
<p>By default, only patches that are applicable on your system are listed. This option causes all available released patches to be listed. This option can be combined with all the rest of the <b>list-updates</b> command options.</p>
<p><b>--with-optional</b>, <b>--without-optional</b></p>
<p>Whether applicable optional patches should be treated as needed or be excluded. The default is to exclude optional patches.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p> <p><b>patch-check</b> (<b>pchk</b>)</p>
<p>Check for patches. Displays a count of applicable patches and how many of them have the security category.</p><p>See also the <b>EXIT CODES</b> section for details on exit status of <b>0</b>, <b>100</b>, and <b>101</b> returned by this command.</p>
<p><b>--updatestack-only</b></p>
<p>Check only for patches which affect the package management itself.</p>
<p><b>--with-optional</b>, <b>--without-optional</b></p>
<p>Whether applicable optional patches should be treated as needed or be excluded. The default is to exclude optional patches.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Check for patches only in the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p> <p><b>patch</b> [<i>options</i>]</p>
<p>Install all available needed patches.</p><p>When updating the affected/vulnerable packages described by a patch, zypper always aims for the latest available version. See section <b>Package Types</b> for more details about how patches operate.</p>
<p>If there are patches that affect the package management itself, those will be installed first and you will be asked to run the <b>patch</b> command again.</p>
<p>This command is similar to <b>zypper update -t patch</b>.</p>
<p><b>--updatestack-only</b></p>
<p>Install only patches which affect the package management itself and exit.</p>
<p><b>--skip-not-applicable-patches</b></p>
<p>Skip needed patches which do not apply without conflict. In normal operation mode those conflicts have to be resolved interactively, otherwise the <b>patch</b> command fails.</p><p>In scripted and unattended environments it may be desired to try to apply at least as many patches as possible so the system is not left completely without updates. It is highly recommended to run <b>zypper patch-check</b> afterwards in order to see whether needed patches are still waiting to be resolved interactively.</p> <p><b>--with-update</b></p>
<p>Additionally try to update all packages not covered by patches. This is basically the same as running <b>zypper update</b> afterwards.</p><p>The option is ignored, if the patch command must update the update stack first, thus it can not be combined with the <b>--updatestack-only</b> option.</p> <p><b>--with-optional</b>, <b>--without-optional</b></p>
<p>Whether applicable optional patches should be treated as needed or be excluded. The default is to exclude optional patches.</p>
<p><b>-b</b>, <b>--bugzilla</b> <i>#</i>[,<i>...</i>]</p>
<p>Select applicable patches for a Bugzilla issue specified by number. Use <b>list-patches --bugzilla</b> command to get a list of applicable patches for specific issues.</p>
<p><b>--cve</b> <i>#</i>[,<i>...</i>]</p>
<p>Select applicable patches for a MITRE’s CVE issue specified by number. Use <b>list-patches --cve</b> command to get a list of applicable patches for specific issues.</p>
<p><b>--date</b> <i>YYYY-MM-DD</i>[,<i>...</i>]</p>
<p>Select only patches patches issued up to, but not including, the specified date.</p>
<p><b>-g</b>, <b>--category</b> <i>category</i>[,<i>...</i>]</p>
<p>Select only patches with this category. Use <b>list-patches --category</b> command to get a list of available patches with a specific category. See section <b>Package Types</b> for a list of commonly used <i>category</i> values.</p>
<p><b>--severity</b> <i>severity</i>[,<i>...</i>]</p>
<p>Select only patches with this severity. Use <b>list-patches --severity</b> command to get a list of available patches with a specific severity. See section <b>Package Types</b> for a list of commonly used <i>severity</i> values.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>--skip-interactive</b></p>
<p>This will skip interactive patches, that is, those that need reboot, contain a message, or update a package whose license needs to be confirmed.</p>
<p><b>--with-interactive</b></p>
<p>Avoid skipping of interactive patches when in non-interactive mode.</p>
<p><b>-l</b>, <b>--auto-agree-with-licenses</b></p>
<p>Automatically say <i>yes</i> to third party license confirmation prompt. By using this option, you choose to agree with licenses of all third-party software this command will install. This option is particularly useful for administrators installing the same set of packages on multiple machines (by an automated process) and have the licenses confirmed before.</p>
<p><b>--auto-agree-with-product-licenses</b></p>
<p>Automatically accept product licenses only. This is used by tools like SUSEconnect, which ask for confirmation before the product gets registered. So there’s no need to confirm the product license again at install time.</p>
<p><b>--replacefiles</b></p>
<p>Install the packages even if they replace files from other, already installed, packages. Default is to treat file conflicts as an error. <b>--download-as-needed</b> disables the fileconflict check because access to all packages filelists is needed in advance in order to perform the check.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the update, do not actually update. If used together with <b>--download-only</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p>-y, --no-confirm</p>
<p>Don’t require user interaction. It’s recommended to use the <b>--non-interactive</b> global option instead. Global options are passed before the command (<b>zypper --non-interactive</b> <i>COMMAND ...</i>). Unlike the no-confirm command option, the global option can be used together with any zypper command.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>--recommends</b></p>
<p>Install also recommended packages in addition to the required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p><b>--no-recommends</b></p>
<p>Do not install recommended packages, but only required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p>
<p>This command also accepts the <b>Download-and-install mode options</b> described in the <b>install</b> command description.</p>  <p><b>dist-upgrade</b> (<b>dup</b>) [<i>options</i>]</p>
<p>Perform a distribution upgrade. This command applies the state of (specified) repositories onto the system; upgrades (or even downgrades) installed packages to versions found in repositories, removes packages that are no longer in the repositories and pose a dependency problem for the upgrade, handles package splits and renames, etc.</p><p>If no repositories are specified via the <b>--from</b> option, zypper will do a global upgrade with all defined repositories. This global form of dup will also consider unchanged installed packages and re-evaluate their dependencies. This can be a problem if the system contains conflicting repositories, like repositories for two different distribution releases. This often happens if one forgets to remove an older release repository after adding a new one, say openSUSE 13.1 and openSUSE 13.2.</p>
<p>For all repositories which have the distribution version within their URL (like https://download.opensuse.org/distribution/<i>13.1</i>/repo/oss) using the <b>$releasever</b> variable instead may be helpful (https://download.opensuse.org/distribution/<b>$releasever</b>/repo/oss). The variable is per default substituted by the current distributions version (<i>13.1</i>).</p>
<p>This value can be temporarily overwritten in the current zypper command by using the <b>--releasever</b> global option. Calling <b>zypper --releasever 13.2</b><i>...</i> will cause these repos to use the new location (https://download.opensuse.org/distribution/<i>13.2</i>/repo/oss) without the need to add/remove anything. But you’ll need to use <b>--releasever 13.2</b> with every zypper command until the distribution upgrade was actually performed. Once the <b>dup</b> is done, <b>$releasever</b> will default to the new distribution version <i>13.2</i> and <b>--releasever</b> is no longer needed.</p>
<p>It might be less tedious to persistently set <b>$releasever</b> to the target distribution value, so --releasever is not needed at all. See section <b>Repository Management</b> for more info about variable substitution and the definition of custom variables.</p>
<p><i>Note:</i> Performing a distribution upgrade will automatically create a solver test case at /var/log/updateTestcase-YYYY-MM-DD-hh-mm-ss (the date and time the command was executed).</p>
<p><i>Note:</i> distribution upgrades in openSUSE are currently only supported between consecutive releases. To upgrade multiple releases, upgrade each consecutive release one at a time. For more details see <b></b><b></b><i></i><b> &lt;http://en.opensuse.org/SDB:System_upgrade&gt;</b><i></i> <i>and the </i><i>openSUSE release notes</i><i> at </i><b></b> <b></b><i></i><b> &lt;http://doc.opensuse.org/release-notes/&gt;</b><i>.</i></p>
<p><i>Note:</i> Due to the treatment of orphaned packages dist-upgrade depends on a proper repository setup more than any other command. It must not continue if enabled repositories fail to refresh. This may severely damage the system. If a failing repository is actually not needed, it must be disabled.</p> <p><b>--from</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>The option can be used multiple times and restricts the upgrade to the specified repositories only. Nevertheless all enabled repositories are visible to the resolver and will be considered to satisfy dependency problems.</p>
<p><b>--remove-orphaned</b></p>
<p>Remove orphaned packages. Installed packages which are not provided by at least one of the available repositories are considered to be orphaned or dropped. <b>dist-upgrade</b> removes orphaned packages if they prevent the upgrade of wanted packages. With this option all unneeded orphaned packages are removed.</p> <pre>'Note:' Packages which are not shipped within a repository - manually built or downloaded ones -, can be collected in a plaindir repository to prevent them from being treated as orphaned. See section *System Packages* for details.</pre> <p>-r, --repo alias|name|#|URI</p>
<p>Work only with the repository specified by the alias, name, number, or URI.</p><p>Using --repo is <i>discouraged</i> as it currently hides unmentioned repositories from the resolver, leading to inexpertly decisions. This is because packages originally installed from the hidden repos will now be treated as <i>orphaned</i> or <i>dropped</i>. They can be silently removed if involved in a dependency conflict. In the future --repo will become an alias for <b>--from</b>.</p> <p><b>-l</b>, <b>--auto-agree-with-licenses</b></p>
<p>Automatically say <i>yes</i> to third party license confirmation prompt. By using this option, you choose to agree with licenses of all third-party software this command will install. This option is particularly useful for administrators installing the same set of packages on multiple machines (by an automated process) and have the licenses confirmed before.</p>
<p><b>--auto-agree-with-product-licenses</b></p>
<p>Automatically accept product licenses only. This is used by tools like SUSEconnect, which ask for confirmation before the product gets registered. So there’s no need to confirm the product license again at install time.</p>
<p><b>--replacefiles</b></p>
<p>Install the packages even if they replace files from other, already installed, packages. Default is to treat file conflicts as an error. <b>--download-as-needed</b> disables the fileconflict check because access to all packages filelists is needed in advance in order to perform the check.</p>
<p><b>-D</b>, <b>--dry-run</b></p>
<p>Test the upgrade, do not actually install or update any package. If used together with <b>--download-only</b> a meaningful file conflict check can be performed (see section <b>Package File Conflicts</b>).</p>
<p>-y, --no-confirm</p>
<p>Don’t require user interaction. It’s recommended to use the <b>--non-interactive</b> global option instead. Global options are passed before the command (<b>zypper --non-interactive</b> <i>COMMAND ...</i>). Unlike the no-confirm command option, the global option can be used together with any zypper command.</p>
<p><b>--details</b></p>
<p>Show the detailed installation summary.</p>
<p>Solver related options:</p>  <p><b>--debug-solver</b></p>
<p>Create solver test case for debugging. Use this option if you think the dependencies were not solved correctly. When using this option no packages will be installed or removed. Instead a solver test case is written to /var/log/zypper.solverTestCase. You can pack the directory and attach it to your bug report.</p>
<p><b>--force-resolution</b></p>
<p>Force the solver to find a solution (<i>even an aggressive one</i>) rather than asking.</p><p>In order to perform the requested job the solver is allowed to violate any otherwise active policy. This includes the allowance to remove packages but also not to respect even explicitly set policies (by <b>--no-allow</b>-<i>policy</i> or in config files). <b>It is not recommended to use this option in unattended environments</b>.</p>
<p>The allowance to remove dependent packages is the default when removing packages (zypper remove).</p> <p><b>-R</b>, <b>--no-force-resolution</b></p>
<p>Do not force the solver to find a solution. Instead, report dependency problems and prompt the user to resolve them manually. This is the default except when removing packages (<b>zypper remove</b>).</p>
<p><b>--solver-focus</b> <i>MODE</i></p>
<p>Set the solvers general attitude when resolving a job. Valid modes are <b>Job</b>, <b>Installed</b> or <b>Update</b>. See section <b>Package Dependencies</b> for details.</p>
<p><b>--recommends</b></p>
<p>Install also recommended packages in addition to the required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p><b>--no-recommends</b></p>
<p>Do not install recommended packages, but only required ones. The default behavior is determined by [zypp.conf:solver.onlyRequires].</p>
<p>Expert Options:</p>
<p>Don’t use them unless you know you need them.</p>
<p><b>--allow-downgrade</b>, <b>--no-allow-downgrade</b></p>
<p>Whether to allow downgrading installed resolvables.</p>
<p><b>--allow-name-change</b>, <b>--no-allow-name-change</b></p>
<p>Whether to allow changing the names of installed resolvables. Setting this to <b>no</b> will not replace packages which have been renamed.</p>
<p><b>--allow-arch-change</b>, <b>--no-allow-arch-change</b></p>
<p>Whether to allow changing the architecture of installed resolvables.</p>
<p><b>--allow-vendor-change</b>, <b>--no-allow-vendor-change</b></p>
<p>Whether to allow changing the vendor of installed resolvables. Setting this to <b>no</b> might be useful if you do not want packages from foreign repos being changed to the distributions version (or vice versa).</p>
<p>This command also accepts the <b>Download-and-install mode options</b> described in the <b>install</b> command description.</p>  <p>Examples:</p> 
<p>$ <b>zypper dup --from factory --from packman</b></p>
<p>Upgrade the system to the latest versions provided by the <i>factory</i> and <i>packman</i> repositories.</p> <h3>Query Commands</h3>
<p><b>search</b> (<b>se</b>) [<i>options</i>] [<i>querystring</i>|<i>capability</i>]...</p>
<p>Search for packages matching any of the given search strings. <b>*</b> and <b>?</b> <i>wildcard</i> characters can be used within search strings. If the search string is enclosed in <b>/</b> (e.g. <b>/^k.*e$/</b>) it’s interpreted as a <i>regular expression</i>. See the <b>install</b> command for details about how to specify a <i>capability</i>.</p><p>If the search string starts with a <b>/</b>, a filename is assumed and the search will automatically look into the file list of packages. Otherwise use <b>-f</b> to search in the packages file lists as well.</p>
<p>Results of the search are printed in a table with columns <b>S</b>tatus, <b>Name</b>, <b>Summary</b> and <b>Type</b> of package. In case the query result is empty zypper returns <b>ZYPPER_EXIT_INF_CAP_NOT_FOUND</b>, unless the <b>--ignore-unknown</b> global option is set.</p>
<p>In the detailed view (<b>se -s</b>) all available instances of matching packages are shown; each version in each repository on a separate line, with columns <b>S</b>tatus, <b>Name</b>, <b>Type</b>, <b>Version</b>, <b>Arch</b>itecture and <b>Repository</b>. For installed packages <b>Repository</b> shows either a repository that provides exactly the installed version of the package, or, if the exact version is not provided by any known repo, <b>(System Packages)</b> (or <b>@System</b>). Those installed packages not provided by any repo are often denoted as being <i>unwanted</i>, <i>orphaned</i> or <i>dropped</i>.</p>
<p>The <b>S</b>tatus column can contain the following values:</p> <p><b>i+</b></p>
<p>installed by user request</p>
<p><b>i</b></p>
<p>installed automatically (by the resolver, see section <b>Automatically installed packages</b>)</p>
<p><b>v</b></p>
<p>a different version is installed</p>
<p><i>empty</i></p>
<p>neither of the above cases</p>
<p><b>!</b></p>
<p>a patch in <b>needed</b> state</p>

  <p>.<b>l</b></p>
<p>is shown in the 2nd column if the item is locked (see section <b>Package Locks Management</b>)</p>
<p>.<b>P</b></p>
<p>is shown in the 2nd column if the item is part of a PTF (A program temporary fix which must be explicitly selected and will otherwise not be considered in dependency resolution).</p>
<p>.<b>R</b></p>
<p>is shown in the 2nd column if the item has been retracted (see <b>patch</b> in section <b>Package Types</b>)</p> 

<p>The <b>v</b> status is only shown if the version or the repository matters (see <b>--details</b> or <b>--repo</b>), and the installed instance differs from the one listed in version or repository.</p><p>The verbose view (<b>se -v</b>; implies <b>-s</b>) will also show the matches themselves within the packages metadata.</p>
<p>This command accepts the following options:</p>
<p><b>--match-substrings</b></p>
<p>Matches for search strings may be partial words (default).</p>
<p><b>--match-words</b></p>
<p>Matches for search strings may only be whole words.</p>
<p><b>-x</b>, <b>--match-exact</b></p>
<p>Searches for an exact name of the package.</p>
<p><b>--provides</b></p>
<p>Search for packages which provide the search strings.</p>
<p><b>--requires</b></p>
<p>Search for packages which require the search strings.</p>
<p><b>--recommends</b></p>
<p>Search for packages which recommend the search strings.</p>
<p><b>--suggests</b></p>
<p>Search for packages which suggest the search strings.</p>
<p><b>--conflicts</b></p>
<p>Search for packages conflicting with the search strings.</p>
<p><b>--obsoletes</b></p>
<p>Search for packages which obsolete the search strings.</p>
<p><b>--supplements</b></p>
<p>Search for packages which supplement the search strings.</p>
<p><b>--enhances</b></p>
<p>Search for packages which enhances the search strings.</p>
<p><b>--provides-pkg</b></p>
<p>Search for all packages that provide any of the provides of the package(s) matched by the input parameters.</p>
<p><b>--requires-pkg</b></p>
<p>Search for all packages that require any of the provides of the package(s) matched by the input parameters.</p>
<p><b>--recommends-pkg</b></p>
<p>Search for all packages that recommend any of the provides of the package(s) matched by the input parameters.</p>
<p><b>--supplements-pkg</b></p>
<p>Search for all packages that supplement any of the provides of the package(s) matched by the input parameters.</p>
<p><b>--conflicts-pkg</b></p>
<p>Search for all packages that conflict with any of the package(s) matched by the input parameters.</p>
<p><b>--obsoletes-pkg</b></p>
<p>Search for all packages that obsolete any of the package(s) matched by the input parameters.</p>
<p><b>--suggests-pkg</b></p>
<p>Search for all packages that suggest any of the provides of the package(s) matched by the input parameters.</p>
<p><b>--enhances-pkg</b></p>
<p>Search for all packages that enhance any of the provides of the package(s) matched by the input parameters.</p>
<p><b>-n</b>, <b>--name</b></p>
<p>Useful together with dependency options, otherwise searching in package name is default.</p>
<p><b>-f</b>, <b>--file-list</b></p>
<p>Search in the file list of packages. Note that the full file list is available for installed packages only. For remote packages only an abstract of their file list is available within the metadata (files containing /etc/, /bin/, or /sbin/).</p>
<p><b>-d</b>, <b>--search-descriptions</b></p>
<p>Search also in summaries and descriptions.</p>
<p><b>-C</b>, <b>--case-sensitive</b></p>
<p>Perform case-sensitive search.</p>
<p><b>-i</b>, <b>--installed-only</b></p>
<p>Show only installed packages.</p>
<p><b>-u</b>, <b>--not-installed-only</b></p>
<p>Show only packages which are not installed.</p><p>The old option name --uninstalled-only is still acceptable, but should be considered deprecated.</p> <p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Search only for packages of specified type. See section <b>Package Types</b> for a list of available package types. Multiple <b>--type</b> options are allowed.</p><p>See also the type-specific query commands like <b>packages</b>, <b>patterns</b>, etc.</p> <p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number, or URI. This option can be used multiple times.</p>
<p><b>--sort-by-name</b></p>
<p>Sort packages by name (default).</p>
<p><b>--sort-by-repo</b></p>
<p>Sort packages by repository, not by name.</p>
<p><b>-s</b>, <b>--details</b></p>
<p>Show all available versions of matching packages, each version in each repository on a separate line.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Like <b>--details</b> with additional information where the search has matched (useful when searching for dependencies, e.g. <b>--provides</b>).</p>
<p>Examples:</p> 
<p>$ <b>zypper se 'yast*'</b></p>
<p>Search for YaST packages (quote the string to prevent the shell from expanding the wildcard).</p>
<p>$ <b>zypper se -s --match-exact kernel-default</b></p>
<p>Show all available versions of package kernel-default</p>
<p>$ <b>zypper se -dC --match-words RSI</b></p>
<p>Look for RSI acronym (case-sensitively), also in summaries and descriptions.</p> <p><b>packages</b> (<b>pa</b>) [<i>options</i>] [<i>repository</i>]...</p>
<p>List all available packages or all packages from specified repositories. Similar to <b>zypper search -s -t package</b>.</p><p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Just another means to specify repositories.</p>
<p><b>-i</b>, <b>--installed-only</b></p>
<p>Show only installed packages.</p>
<p><b>-u</b>, <b>--not-installed-only</b></p>
<p>Show only packages which are not installed.</p><p>The old option name --uninstalled-only is still acceptable, but should be considered deprecated.</p> <p>*--autoinstalled</p>
<p>Show installed packages which were automatically selected by the resolver.</p>
<p><b>--userinstalled</b></p>
<p>Show installed packages which were explicitly selected by the user.</p>
<p><b>--system</b></p>
<p>Show installed packages which are not provided by any repository.</p>
<p><b>--orphaned</b></p>
<p>Show system packages which are orphaned (without repository and without update candidate). If combined with <b>--system</b>, the status of orphaned packages is tagged with <b>(o)</b>.</p>
<p><b>--suggested</b></p>
<p>Show packages which are suggested.</p>
<p><b>--recommended</b></p>
<p>Show packages which are recommended.</p>
<p><b>--unneeded</b></p>
<p>Show packages which are unneeded.</p> <p><b>patches</b> (<b>pch</b>) [<i>options</i>] [<i>repository</i>]...</p>
<p>List all available patches from specified repositories, including those not needed. Short for <b>zypper lp -a</b>.</p><p><b>-r</b>, <b>--repo</b> <i>alias</i>|name_|<i>#</i>|<i>URI</i></p>
<p>Just another means to specify repositories.</p> <p><b>patterns</b> (<b>pt</b>) [<i>options</i>] [<i>repository</i>]...</p>
<p>List all available patterns or all patterns from specified repositories. Similar to <b>zypper search -s -t pattern</b>.</p><p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Just another means to specify repositories.</p>
<p><b>-i</b>, <b>--installed-only</b></p>
<p>Show only installed patterns.</p>
<p><b>-u</b>, <b>--not-installed-only</b></p>
<p>Show only patterns which are not installed.</p><p>The old option name --uninstalled-only is still acceptable, but should be considered deprecated.</p> <p><b>products</b> (<b>pd</b>) [<i>options</i>] [<i>repository</i>]...</p>
<p>List all available products or all products from specified repositories. Similar to <b>zypper search -s -t product</b>, but shows also the type of the product (<b>base</b>, <b>add-on</b>).</p><p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Just another means to specify repositories.</p>
<p><b>-i</b>, <b>--installed-only</b></p>
<p>Show only installed products.</p>
<p><b>-u</b>, <b>--not-installed-only</b></p>
<p>Show only products which are not installed.</p><p>The old option name --uninstalled-only is still acceptable, but should be considered deprecated.</p> <p><b>--xmlfwd</b> <i>tag</i></p>
<p>XML output only: Literally forward the XML <i>tag</i>, if it is found in an installed products .prod-file (in <b>/etc/products.d</b>).</p><p>Using this option, for each installed product an <b>&lt;xmlfwd&gt;</b> node will be created inside the <b>&lt;product&gt;</b> output node of the product.</p>
<p>Tag defines the name (or <i>/</i>-separated path) of a xml-tag inside an installed products .prod-file. If the tag is present inside the products .prod-file, the tag and it’s content is literally forwarded into the products <b>&lt;xmlfwd&gt;</b> output node.</p>
<p>The option may be specified multiple times.</p> <p>Examples:</p> 
<p>$ <b>zypper -x pd --xmlfwd name --xmlfwd register/target</b></p>  <p><b>what-provides</b> (<b>wp</b>) <i>capability</i></p>
<p>List all packages providing the specified capability (case-insensitive search). See also the <b>install</b> command for info about specifying <i>capabilities</i>.</p><p>The command line is automatically transformed into the corresponding <b>search</b> command:</p> 
<p>$ <b>zypper what-provides 'zypper&gt;1.6'</b></p>
<p>$ <b>zypper search --provides --match-exact 'zypper&gt;1.6'</b></p>
<p>For a case-sensitive search call</p>
<p>$ <b>zypper search --provides --match-exact --case-sensitive 'zypper&gt;1.6'</b></p> <h3>Repository Management</h3>
<p>Zypper is able to work with YaST, RPM-MD (yum) software repositories, and plain directories containing .rpm files (no symlinks).</p>
<p>Repositories are primarily identified using their <i>URI</i> or <i>alias</i>. Alias serves as a shorthand for the long URI or name of the repository. The <i>name</i> of the repository should briefly describe the repository and is shown to the user in tables and messages. The name is not required, and if not known, the alias is shown instead. The alias is required and uniquely identifies the repository on the system.</p>
<p>The <i>alias</i>, <i>name</i>, <i>URI</i>, or the <i>number</i> from <b>zypper repos</b> list can be used to specify a repository as an argument of various zypper commands and options like <b>refresh</b>, <b>--repo</b>, or <b>--from</b>.</p>
<p>Apart from the above, repositories have several other properties which can be set using the commands described in this section below, or by manually editing the repository definition files (<b>.repo</b> files, see section <b>FILES</b>).</p> <h3>Variable substitution:</h3>
<p>You can use the following variables within a <b>.repo</b> or <b>.service</b> files <i>name</i> and <i>URI</i> values:</p>
<p><b>$arch</b></p>
<p>Use this variable to refer to the system’s CPU architecture.</p>
<p><b>$basearch</b></p>
<p>Use this variable to refer to the base architecture of the system. For example, iX86 machines have a base architecture of <b>i386</b>, while AMD64 and Intel64 have <b>x86_64</b>.</p>
<p><b>$releasever</b>, <b>$releasever_major</b>, <b>$releasever_minor</b></p>
<p>Use this variable to refer to the version of your openSUSE or SUSE Linux. The value is obtained from the <i>/product/version</i> XML-node in <b>/etc/products.d/baseproduct</b>.</p><p>This is useful for related repositories like packman (<b>http://ftp.gwdg.de/pub/linux/packman/suse/$releasever</b>), which shall always fit the installed distribution, even after a distribution upgrade.</p>
<p>To help performing a distribution upgrade, the value of <b>$releasever</b> can be persistently set to a user defined value by creating a custom variable with that name (see below). This way you can easily switch all repositories using <b>$releasever</b> to the new version (provided the server layouts did not change and new repos are already available).</p>
<p>For a single zypper command the value of <b>$releasever</b> can be temporarily overwritten by using the <b>--releasever</b> global option.</p>
<p>In addition <b>$releasever_major</b> will be set to the leading portion up to (but not including) the 1st dot; <b>$releasever_minor</b> to the trailing portion after the 1st dot. If there’s no dot in <b>$releasever</b>, <b>$releasever_major</b> is the same as <b>$releasever</b> and <b>$releasever_minor</b> is empty.</p> <p><b>Custom Variables</b></p>
<p>A custom repository variable is defined by creating a file in <b>/etc/zypp/vars.d</b>. The variable name equals the file name. The files first line (up to but not including the newline character) defines the variables value. Valid variable(file) names consist of alphanumeric chars and underscore only.</p>
<p>This is how you can set a custom variable, e.g. <b>$releasever</b> to a value of <b>99.0</b>:</p>
<p><b>echo &quot;99.0&quot; &gt;/etc/zypp/vars.d/releasever</b></p>
<p>To remove the custom variable, simply delete its file in <b>/etc/zypp/vars.d</b>:</p>
<p><b>rm /etc/zypp/vars.d/releasever</b></p>
<p>To check where you already use <b>$releasever</b> call:</p>
<p><b>zypper --releasever @--HERE--@ lr -u</b></p>
<p>Remember to protect the <b>$</b> when using these variables on a shell command line:</p>
<p>zypper ar -f http://ftp.gwdg.de/pub/linux/packman/suse/<b>\$</b>releasever packman</p>
<p>If a variable is followed by an alphanumeric character or underscore it needs to be enclosed in <b>{}</b>:</p>
<p>zypper ar -f http://ftp.gwdg.de/pub/linux/packman/suse/<b>\${</b><i>releasever</i><b>}</b>_packman</p>
<p>Bash style definition of default <b>${</b><i>variable</i><b>:-</b><i>word</i><b>}</b> and alternate <b>${</b><i>variable</i><b>:+</b><i>word</i><b>}</b> values:</p>
<p>SLE-<b>${</b><i>releasever_major</i><b>}${</b><i>releasever_minor</i><b>:+</b>-SP-<i>$releasever_minor</i><b>}</b></p>
<p>NOTE:</p>
<p>Variable substitution within an URIs authority is limited to <b>host</b> and <b>port</b>. Bash style definition of default and alternate values is not supported. No variables can be used in an URIs <b>scheme</b>, <b>user</b> and <b>password</b>.</p> <h3>Supported URI formats:</h3>
<p><i>scheme</i><b>:</b><b>@</b>]<i>host</i>[<b>:</b><i>port</i>]]<b>/</b><i>path</i>[<b>?</b><i>query</i>][<b>#</b><i>fragment</i>]</p>
<p>Special characters occurring in URI components (like a '<b>@</b>' in a password) must be %-encoded ('<b>%40</b>').</p>
<p>CD or DVD drive</p>
<p>Optionally with <i>devices</i> list for probing.</p>
<p>•<b>cd:///</b>
<br/>
<b>dvd:/subdir</b><i>?devices=/dev/sr0,/dev/sr1</i></p> <p>FTP/HTTP/HTTPS directory tree</p>
<p>The ftp URL scheme supports absolute and relative paths to the default ftp server directory (RFC1738, Section 3.2.2). To use an absolute path, you have to prepend the path with an additional slash, what results in a <b>/%2f</b> combination (second <b>/</b> encoded to <b>%2f</b>) at the begin of the URL path. This is important, especially in user authenticated ftp, where the users home is usually the default directory of the server (except when the server chroots into the users home directory).</p><p>Explicit proxy settings may be passed via optional parameters <i>proxy</i>, <i>proxyport</i>, <i>proxyuser</i> and <i>proxypass</i>.</p>
<p>HTTP authentication methods to use can be defined as comma separated list via optional parameter <i>auth</i>. Valid methods are e.g. <i>basic</i>, <i>digest</i>, <i>ntlm</i>, <i>negotiate</i>. Note, that this list depends on the list of methods supported by the curl library.</p>
<p>SSL verification behavior can be changed using the <i>ssl_verify</i> option (this should be used with care). Valid values are <b>yes</b> (the secure default), <b>host</b>, <b>peer</b> or <b>no</b>. <i>Host</i> just checks that the &quot;Common Name&quot; field or a &quot;Subject Alternate Name&quot; field in the servers certificate matches the host name in the URL. <i>Peer</i> just verifies whether the certificate provided by the server is authentic against the chain of digital signatures found in ssl_capath. <i>No</i> performs no checks at all. <i>Yes</i> is the secure default, performing host and peer check.</p>
<p>For SSL client certificate authentication use the options <i>ssl_clientcert</i> to define the path to the ssl client certificate and <i>ssl_clientkey</i> to define the path to the SSL client key. Use <i>ssl_capath</i> to change the directory holding the CA certificates (default is <b>/etc/ssl/certs</b>).</p>

<p>•<b>ftp://user:pass@server/path/to/media/dir</b>
<br/>
<b>ftp://user:pass@server/%2fhome/user/path/to/media/dir</b>
<br/>
<b>http://user:pass@server/path</b>
<br/>
<b>https://user:pass@server/path</b><i>?proxy=foo&amp;proxyuser=me&amp;proxypass=pw</i>
<br/>
<b>https://server/path</b><i>?ssl_clientcert=/entitlement/1234.pem&amp;ssl_clientkey=/entitlement/1234-key.pem</i></p> <p>Disk volume (partition)</p>
<p>Mandatory <b>device</b> parameter specifying the name of the block device to mount. The name of the optional <i>filesystem</i> defaults to &quot;auto&quot;.</p>
<p>•<b>hd:/subdir?device=/dev/sda1</b><i>&amp;filesystem=reiserfs</i></p> <p>Local directory tree</p> 
<p>•<b>dir:/directory/name</b></p> <p>Media in an ISO image (loopback mounted)</p>
<p>Mandatory <b>iso</b> parameter specifying the name of the iso file. Optional <i>url</i> parameter specifying the URL to the directory containing the iso file. Optional <i>mnt</i> parameter specifying the preferred attach point for the source media url. Optional <i>filesystem</i> name of the filesystem used in the iso file. Defaults to &quot;auto&quot;.</p>
<p>•<b>iso:/?iso=CD1.iso</b><i>&amp;url=nfs://server/path/to/media</i>
<br/>
<b>iso:/?iso=CD1.iso</b><i>&amp;url=hd:/?device=/dev/hda</i>
<br/>
<b>iso:/subdir?iso=DVD1.iso</b><i>&amp;url=nfs://nfs-server/directory&amp;mnt=/nfs/attach/point&amp;filesystem=udf</i></p> <p>NFS exported directory tree</p>
<p>To use NFSv4 either use schema <i>tnfsv4://</i> or pass an optional parameter <i>type=nfs4</i>. Additional <i>mountoptions</i> can be passed as comma separated list. Defaults to &quot;ro&quot;.</p>
<p>•<b>nfs://nfs-server/exported/path</b>
<br/>
<b>nfs://nfs-server/exported/path</b><i>?mountoptions=ro&amp;type=nfs4</i>
<br/>
<b>nfs4://nfs-server/exported/path</b><i>?mountoptions=ro</i></p> <p>CIFS/SMB directory tree</p>
<p>There is no difference between cifs and smb scheme (any more). In both cases the <i>cifs</i> filesystem is used. Additional <i>mountoptions</i> can be passed as comma separated list. Defaults to &quot;ro,guest&quot;. Specify &quot;noguest&quot; to turn off &quot;guest&quot;. This is necessary if Samba is configured to reject guest connections.</p><p>Optional <i>workgroup</i> or <i>domain</i> parameter set the name of the workgroup. As alternative to passing <i>username:password</i> in the URI authority the parameters <i>user</i> and <i>pass</i> can be used.</p>

<p>•<b>smb://servername/share/path/on/the/share</b>
<br/>
<b>cifs://usern:passw@servername/share/path/on/the/share</b><i>?mountoptions=ro,noguest</i>
<br/>
<b>cifs://usern:passw@servername/share/path/on/the/share</b><i>?workgroup=mygroup</i>
<br/>
<b>cifs://servername/share/path/on/the/share</b><i>?user=usern&amp;pass=passw</i></p> <p>OpenSUSE Build Build Service (OBS) repositories</p>
<p>Zypper also accepts special URIs identifying openSUSE Build Service (OBS) repositories in the <b>addrepo</b> command. These URIs have the form of <b>obs://</b><i>project</i><b>/</b>[<i>platform</i>], where <i>project</i> is the name of the OBS project and <i>platform</i> is the target platform (OS) for which the repository is intended.</p><p>If <i>platform</i> is omitted, <b>openSUSE_$releasever</b> is used unless a value for <b>obs.platform</b> is defined in zypper.conf. If you are following <b>openSUSE_Factory</b> or <b>openSUSE_Tumbleweed</b> you may need to set these as your default platform. But we can only guess, how the directory containing the repository that fits your distribution is named on the server. In case of doubt you need to look up the right URL in a browser.</p>

<p>•<b>obs://zypp:Head/</b>
<br/>
<b>obs://zypp:Head/openSUSE_Factory</b>
<br/>
<b>obs://zypp:Head/openSUSE_Factory_Staging_Gcc49_standard</b></p> <h3>Commands:</h3>
<p><b>addrepo</b> (<b>ar</b>) [<i>options</i>] <i>URI</i> <i>alias</i></p>  <p><b>addrepo</b> (<b>ar</b>) [<i>options</i>] <i>FILE</i>*.repo*</p>
<p>Add a new repository specified by URI and assign specified alias to it or specify URI to a .repo file.</p><p>Newly added repositories have auto-refresh disabled by default (except for repositories imported from a .repo, having the auto-refresh enabled). To enable auto-refresh use <b>addrepo -f</b>, or the <b>--refresh</b> option of the <b>modifyrepo</b> command.</p>
<p>Also, this command does not automatically refresh the newly added repositories. The repositories will get refreshed when used for the first time, or you can use the <b>refresh</b> command after finishing your modifications with <b>*repo</b> commands.</p>
<p><b>-r</b>, <b>--repo</b> <i>file</i><b>.repo</b></p>
<p>Read URI and alias from specified .repo file</p>
<p><b>-c</b>, <b>--check</b></p>
<p>Probe given URI.</p>
<p><b>-C</b>, <b>--no-check</b></p>
<p>Don’t probe URI, probe later during refresh.</p>
<p><b>-n</b>, <b>--name</b> <i>name</i></p>
<p>Specify descriptive name for the repository.</p>
<p><b>-e</b>, <b>--enable</b></p>
<p>Enable the repository (the default).</p>
<p><b>-d</b>, <b>--disable</b></p>
<p>Add the repository as disabled. Repositories are added as enabled by default.</p>
<p><b>-f</b>, <b>--refresh</b></p>
<p>Enable autorefresh of the repository. The autorefresh is disabled by default when adding new repositories.</p>
<p><b>-F</b>, <b>--no-refresh</b></p>
<p>Disable auto-refresh for the repository.</p>
<p><b>-p</b>, <b>--priority</b> <i>[1-2147483647]</i>|<i>0</i></p>
<p>Set the priority of the repository. Priority of <b>1</b> is the highest, and <b>2147483647</b> is the lowest. <b>-p 0</b> will set the priority back to the default (<b>99</b>). Packages from repositories with higher priority will be used even if there are better versions available in a repository with a lower priority.</p>
<p><b>-k</b>, <b>--keep-packages</b></p>
<p>Enable RPM files caching for the repository.</p>
<p><b>-K</b>, <b>--no-keep-packages</b></p>
<p>Disable RPM files caching.</p>
<p><b>-g</b>, <b>--gpgcheck</b></p>
<p>Enable GPG check for this repository. The behavior as described in section <b>GPG checks</b>.</p>
<p><b>--gpgcheck-strict</b></p>
<p>Enable strict GPG check for this repository. Even packages from signed repositories need a valid GPG signature and using unsigned packages must be confirmed.</p>
<p><b>--gpgcheck-allow-unsigned</b></p>
<p>Short hand for <b>--gpgcheck-allow-unsigned-repo --gpgcheck-allow-unsigned-package</b></p>
<p><b>--gpgcheck-allow-unsigned-repo</b></p>
<p>Enable GPG check but allow the repository metadata to be unsigned.</p>
<p><b>--gpgcheck-allow-unsigned-package</b></p>
<p>Enable GPG check but allow installing unsigned packages from this repository.</p>
<p><b>-G</b>, <b>--no-gpgcheck</b></p>
<p>Disable GPG check for this repository.</p><p><b>Disabling GPG checks is not recommended.</b> Signing data enables the recipient to verify that no modifications occurred after the data were signed. Accepting data with no, wrong or unknown signature can lead to a corrupted system and in extreme cases even to a system compromise.</p> <p><b>--default-gpgcheck</b></p>
<p>Use the global GPG check settings defined in <b>/etc/zypp/zypp.conf</b>. This is the default.</p><p>Unless you have modified your zypp.conf settings, this is the same as <b>--gpgcheck</b>, the behavior as described in section <b>GPG checks</b>.</p> <p>Examples:</p> 
<p>$ <b>zypper ar -c -n 'Packman 11.1 repo' http://packman.iu-bremen.de/suse/11.1 packman</b></p>
<p>Add a HTTP repository, probe it, name it <i>Packman 11.1 repo</i>, and use <i>packman</i> as alias.</p>
<p>$ <b>zypper ar https://download.opensuse.org/repositories/zypp:/svn/openSUSE_Factory/zypp:svn.repo</b></p>  <p>$ <b>zypper ar myreposbackup.repo</b></p>
<p>Add repositories from a .repo file.</p> <p><b>removerepo</b> (<b>rr</b>) [<i>options</i>] <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i>...</p>
<p>Delete repositories specified by aliases, names, numbers, URIs or one of the aggregate options.</p><p><b>--loose-auth</b></p>
<p>Ignore user authentication data in the URI</p>
<p><b>--loose-query</b></p>
<p>Ignore query string in the URI</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Apply changes to all repositories.</p>
<p><b>-l</b>, <b>--local</b></p>
<p>Apply changes to all local repositories.</p>
<p><b>-t</b>, <b>--remote</b></p>
<p>Apply changes to all remote repositories (http/https/ftp).</p>
<p><b>-m</b>, <b>--medium-type</b> <i>type</i></p>
<p>Apply changes to repositories of specified type. The type corresponds to the repository URI scheme identifier like http, dvd, etc. You can find complete list of valid types at <i></i> &lt;http://en.opensuse.org/openSUSE:Libzypp_URIs&gt;.</p> <p><b>repos</b> (<b>lr</b>) [<i>options</i>] [<i>repo</i>]...</p>
<p>List all defined repositories or show detailed information about those specified as arguments</p><p>The following data can be printed for each repository found on the system: <i>#</i> (repository number), <i>Alias</i> (unique identifier), <i>Name</i>, <i>Enabled</i> (whether the repository is enabled), <i>GPG Check</i> (whether GPG check for repository metadata (<b>r</b>) and/or downloaded rpm packages (<b>p</b>) is enabled), <i>Refresh</i> (whether auto-refresh is enabled for the repository), <i>Priority</i>, <i>Type</i> (repository meta-data type: rpm-md, yast2, plaindir). Which of the data is shown is determined by command line options listed below and the main.repoListColumns setting from zypper.conf. By default, #, Alias, Name, Enabled, GPG Check and Refresh is shown.</p>
<p>Repository number is a unique identifier of the repository in current set of repositories. If you add, remove or change a repository, the numbers may change. Keep that in mind when using the numbers with the repository handling commands. On the other hand, using the alias instead of the number is always safe.</p>
<p>To show detailed information about specific repositories, specify them as arguments, either by alias, name, number from simple <b>zypper lr</b>, or by URI; e.g. fB <b>zypper lr factory</b>, or <b>zypper lr 2</b>.</p>
<p><b>-e</b>, <b>--export</b> <i>FILE</i><b>.repo</b>|<i>-</i></p>
<p>This option causes zypper to write repository definition of all defined repositories into a single file in repo file format. If <b>-</b> is specified instead of a file name, the repositories will be written to the standard output.</p>
<p><b>-a</b>, <b>--alias</b></p>
<p>Add alias column to the output.</p>
<p><b>-n</b>, <b>--name</b></p>
<p>Add name column to the output.</p>
<p><b>-u</b>, <b>--uri</b></p>
<p>Add base URI column to the output.</p>
<p><b>-p</b>, <b>--priority</b></p>
<p>Add repository priority column to the output.</p>
<p><b>-r</b>, <b>--refresh</b></p>
<p>Add the autorefresh column to the output.</p>
<p><b>-k</b>, <b>--keep-packages</b></p>
<p>Add the keep-packages column to the output. The column will show a <b>Yes</b> if keep-packages is explicitly enabled for this repository. Otherwise a <b>-</b> or a <b>+</b> if a <b>.keep_packages</b> file in the pkg-cache directory exists. (see section <b>FILES</b>)</p>
<p><b>-d</b>, <b>--details</b></p>
<p>Show more information like URI, priority, type, etc.</p>
<p><b>-E</b>, <b>--show-enabled-only</b></p>
<p>Show enabled repositories only.</p>
<p><b>-U</b>, <b>--sort-by-uri</b></p>
<p>Add base URI column and sort the list it.</p>
<p><b>-P</b>, <b>--sort-by-priority</b></p>
<p>Add repository priority column and sort the list by it.</p>
<p><b>-A</b>, <b>--sort-by-alias</b></p>
<p>Sort the list by alias.</p>
<p><b>-N</b>, <b>--sort-by-name</b></p>
<p>Sort the list by name.</p>
<p>Examples:</p> 
<p>$ <b>zypper repos -e myreposbackup.repo</b></p>
<p>Backup your repository setup:</p>
<p>$ <b>zypper lr -pu</b></p>
<p>List repositories with their URIs and priorities:</p> <p><b>renamerepo</b> (<b>nr</b>) <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i> <i>new-alias</i></p>
<p>Assign new alias to the repository specified by alias, name, number, or URI.</p><p>Examples:</p> 
<p>$ <b>zypper nr 8 myrepo</b></p>
<p>Rename repository <i>number 8</i> to <b>myrepo</b> (useful if the repo has some dreadful alias which is not usable on the command line).</p> <p><b>modifyrepo</b> (<b>mr</b>) <i>options</i> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i>...</p>  <p><b>modifyrepo</b> (<b>mr</b>) <i>options</i> <b>--all</b>|<b>--remote</b>|<b>--local</b>|<b>--medium-type</b></p>
<p>Modify properties of repositories specified by alias, name, number, or URI or one of the aggregate options.</p><p><b>-n</b>, <b>--name</b> <i>name</i></p>
<p>Set a descriptive name for the repository.</p>
<p><b>-e</b>, <b>--enable</b></p>
<p>Enable the repository.</p>
<p><b>-d</b>, <b>--disable</b></p>
<p>Disable the repository.</p>
<p><b>-f</b>, <b>--refresh</b> (legacy: -r)</p>
<p>Enable auto-refresh for the repository.</p>
<p><b>-F</b>, <b>--no-refresh</b> (legacy: -R)</p>
<p>Disable auto-refresh for the repository.</p>
<p><b>-p</b>, <b>--priority</b> <i>[1-2147483647]</i>|<i>0</i></p>
<p>Set the priority of the repository. Priority of <b>1</b> is the highest, and <b>2147483647</b> is the lowest. <b>-p 0</b> will set the priority back to the default (<b>99</b>). Packages from repositories with higher priority will be used even if there are better versions available in a repository with a lower priority.</p>
<p><b>-k</b>, <b>--keep-packages</b></p>
<p>Enable RPM files caching.</p>
<p><b>-K</b>, <b>--no-keep-packages</b></p>
<p>Disable RPM files caching.</p>
<p><b>-g</b>, <b>--gpgcheck</b></p>
<p>Enable GPG check for this repository. The behavior as described in section <b>GPG checks</b>.</p>
<p><b>--gpgcheck-strict</b></p>
<p>Enable strict GPG check for this repository. Even packages from signed repositories need a valid GPG signature and using unsigned packages must be confirmed.</p>
<p><b>--gpgcheck-allow-unsigned</b></p>
<p>Short hand for <b>--gpgcheck-allow-unsigned-repo --gpgcheck-allow-unsigned-package</b></p>
<p><b>--gpgcheck-allow-unsigned-repo</b></p>
<p>Enable GPG check but allow the repository metadata to be unsigned.</p>
<p><b>--gpgcheck-allow-unsigned-package</b></p>
<p>Enable GPG check but allow installing unsigned packages from this repository.</p>
<p><b>-G</b>, <b>--no-gpgcheck</b></p>
<p>Disable GPG check for this repository.</p><p><b>Disabling GPG checks is not recommended.</b> Signing data enables the recipient to verify that no modifications occurred after the data were signed. Accepting data with no, wrong or unknown signature can lead to a corrupted system and in extreme cases even to a system compromise.</p> <p><b>--default-gpgcheck</b></p>
<p>Use the global GPG check settings defined in <b>/etc/zypp/zypp.conf</b>. This is the default.</p><p>Unless you have modified your zypp.conf settings, this is the same as <b>--gpgcheck</b>, the behavior as described in section <b>GPG checks</b>.</p> <p><b>-a</b>, <b>--all</b></p>
<p>Apply changes to all repositories.</p>
<p><b>-l</b>, <b>--local</b></p>
<p>Apply changes to all local repositories.</p>
<p><b>-t</b>, <b>--remote</b></p>
<p>Apply changes to all remote repositories (http/https/ftp).</p>
<p><b>-m</b>, <b>--medium-type</b> <i>type</i></p>
<p>Apply changes to repositories of specified type. The type corresponds to the repository URI scheme identifier like http, dvd, etc. You can find complete list of valid types at <i></i> &lt;http://en.opensuse.org/openSUSE:Libzypp_URIs&gt;.</p>
<p>Examples:</p> 
<p>$ <b>zypper mr -kt</b></p>
<p>Enable keeping of packages for all remote repositories.</p>
<p>$ <b>zypper mr -er updates</b></p>
<p>Enable repository <i>updates</i> and switch on autorefresh for the repo.</p>
<p>$ <b>zypper mr -da</b></p>
<p>Disable all repositories.</p> <p><b>refresh</b> (<b>ref</b>) [<i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i>]...</p>
<p>Refresh repositories specified by their alias, name, number, or URI. If no repositories are specified, all enabled repositories will be refreshed.</p><p><b>-f</b>, <b>--force</b></p>
<p>Force a complete refresh of specified repositories. This option will cause both the download of raw metadata and parsing of the metadata to be forced even if everything indicates a refresh is not needed.</p>
<p><b>-b</b>, <b>--force-build</b></p>
<p>Force only reparsing of cached metadata and rebuilding of the database. Raw metadata download will not be forced.</p>
<p><b>-d</b>, <b>--force-download</b></p>
<p>Force only download of current copy of repository metadata. Parsing and rebuild of the database will not be forced.</p>
<p><b>-B</b>, <b>--build-only</b></p>
<p>Only parse the metadata and build the database, don’t download raw metadata into the cache. This will enable you to repair damaged database from cached data without accessing network at all.</p>
<p><b>-D</b>, <b>--download-only</b></p>
<p>Only download the raw metadata, don’t parse it or build the database.</p>
<p><b>--include-all-archs</b></p>
<p>Multi-Arch repos: Download raw metadata for all offered architectures even if the repo supports filtering. Otherwise we’d download only the metadata for architectures compatible with the local system. You do not need this unless you want zypper to provide the full metadata for the purpose of mirroring the repository.</p>
<p><b>-s</b>, <b>--services</b></p>
<p>Refresh also services before refreshing repositories.</p> <p><b>clean</b> (<b>cc</b>) [<i>options</i>] [<i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i>]...</p>
<p>Clean the local caches for all known or specified repositories. By default, only caches of downloaded packages are cleaned.</p><p><b>-m</b>, <b>--metadata</b></p>
<p>Clean repository metadata cache instead of package cache.</p>
<p><b>-M</b>, <b>--raw-metadata</b></p>
<p>Clean repository raw metadata cache instead of package cache.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Clean both repository metadata and package caches.</p> <h3>Service Management</h3>
<p>The <b>services</b>, <b>addservice</b>, <b>removeservice</b>, <b>modifyservice</b>, and <b>refresh-services</b> commands serve for manipulating services. A service is specified by its URI and needs to have a unique alias defined (among both services and repositories).</p>
<p>Standalone repositories (not belonging to any service) are treated like services, too. The <b>ls</b> command will list them, <b>ms</b> command will modify them, etc. Repository specific options, like <b>--keep-packages</b> are not available here, though. You can use repository handling commands to manipulate them.</p>
<p><b>addservice</b> (<b>as</b>) [<i>options</i>] <i>URI</i> <i>alias</i></p>
<p>Adds a service specified by <b>URI</b> to the system. The <i>alias</i> must be unique and serves to identify the service. If a service with the <i>same alias and URI</i> already exists, the command behaves like <b>modifyservice</b> and updates the settings accordingly.</p><p>Newly added services are not refreshed automatically. Use the <b>refresh-services</b> command to refresh them. Zypper does not access the service URI when adding the service, so the type of the services is unknown until it is refreshed.</p>
<p><b>-n</b>, <b>--name</b> <i>name</i></p>
<p>Specify descriptive name for the service.</p>
<p><b>-e</b>, <b>--enable</b></p>
<p>Enable the service (this is the default).</p>
<p><b>-d</b>, <b>--disable</b></p>
<p>Add the service as disabled.</p>
<p><b>-f</b>, <b>--refresh</b></p>
<p>Enable auto-refresh of the service.</p>
<p><b>-F</b>, <b>--no-refresh</b></p>
<p>Disable auto-refresh of the service.</p> <p><b>removeservice</b> (<b>rs</b>) [<i>options</i>] <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i>...</p>
<p>Remove specified service from the system. Removing a service will also remove of all of its repositories.</p><p><b>--loose-auth</b></p>
<p>Ignore user authentication data in the URI.</p>
<p><b>--loose-query</b></p>
<p>Ignore query string in the URI.</p> <p><b>modifyservice</b> (<b>ms</b>) <i>options</i> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>  <p><b>modifyservice</b> (<b>ms</b>) <i>options</i> <b>--all</b>|<b>--remote</b>|<b>--local</b>|<b>--medium-type</b></p>
<p>Modify properties of specified services.</p><p>Common Options</p>
<p>These options are common to all types of services and repositories.</p>
<p><b>-n</b>, <b>--name</b> <i>name</i></p>
<p>Set a descriptive name for the service.</p>
<p><b>-e</b>, <b>--enable</b></p>
<p>Enable a disabled service.</p>
<p><b>-d</b>, <b>--disable</b></p>
<p>Disable the service (but don’t remove it).</p>
<p><b>-f</b>, <b>--refresh</b> (legacy: -r)</p>
<p>Enable auto-refresh of the service.</p>
<p><b>-F</b>, <b>--no-refresh</b> (legacy: -R)</p>
<p>Disable auto-refresh of the service.</p>
<p><b>-a</b>, <b>--all</b></p>
<p>Apply changes to all services.</p>
<p><b>-l</b>, <b>--local</b></p>
<p>Apply changes to all local services.</p>
<p><b>-t</b>, <b>--remote</b></p>
<p>Apply changes to all remote services.</p>
<p><b>-m</b>, <b>--medium-type</b> <i>type</i></p>
<p>Apply changes to services of specified type.</p>
<p>RIS Service Specific Options</p>
<p>These options are ignored by services other than Repository Index Services.</p>
<p><b>-i</b>, <b>--ar-to-enable</b> <i>alias</i></p>
<p>Schedule an RIS service repository to be enabled at next service refresh.</p>
<p><b>-I</b>, <b>--ar-to-disable</b> <i>alias</i></p>
<p>Schedule an RIS service repository to be disabled at next service refresh.</p>
<p><b>-j</b>, <b>--rr-to-enable</b> <i>alias</i></p>
<p>Remove a RIS service repository to enable.</p>
<p><b>-J</b>, <b>--rr-to-disable</b> <i>alias</i></p>
<p>Remove a RIS service repository to disable.</p>
<p><b>-k</b>, <b>--cl-to-enable</b></p>
<p>Clear the list of RIS repositories to enable.</p>
<p><b>-K</b>, <b>--cl-to-disable</b></p>
<p>Clear the list of RIS repositories to disable.</p> <p><b>services</b> (<b>ls</b>) [<i>options</i>]</p>
<p>List services defined on the system.</p><p><b>-u</b>, <b>--uri</b></p>
<p>Show also base URI of repositories.</p>
<p><b>-p</b>, <b>--priority</b></p>
<p>Show also repository priority.</p>
<p><b>-d</b>, <b>--details</b></p>
<p>Show more information like URI, priority, type.</p>
<p><b>-r</b>, <b>--with-repos</b></p>
<p>Show also repositories belonging to the services.</p>
<p><b>-P</b>, <b>--sort-by-priority</b></p>
<p>Sort the list by repository priority.</p>
<p><b>-E</b>, <b>--show-enabled-only</b></p>
<p>Show enabled services only. If used together with <b>--with-repos</b> a disabled services owning (manually) enabled repositories are shown as well.</p>
<p><b>-U</b>, <b>--sort-by-uri</b></p>
<p>Sort the list by URI.</p>
<p><b>-N</b>, <b>--sort-by-name</b></p>
<p>Sort the list by name.</p> <p><b>refresh-services</b> (<b>refs</b>) [<i>options</i>] <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i>...</p>
<p>Refreshing a service means executing the service’s special task.</p><p>RIS services add, remove, or modify repositories on your system based on current content of the repository index. A differing enabled/disabled state caused by manually calling <b>modify-repo</b> on a service repository however will not be reverted unless the <b>--restore-status</b> option is used, or the repository index explicitly requests the change.</p>
<p>Services only manage defined repositories, they do not refresh them. To refresh also repositories, use <b>--with-repos</b> option or the <b>refresh</b> command.</p>
<p><b>-f</b>, <b>--force</b></p>
<p>Force a complete refresh of specified services. This option will cause both the download of raw metadata and parsing of the metadata to be forced even if everything indicates a refresh is not needed.</p>
<p><b>-r</b>, <b>--with-repos</b></p>
<p>Refresh also the service repositories.</p>
<p><b>-R</b>, <b>--restore-status</b></p>
<p>Also restore service repositories enabled/disabled state to the repository index default. Useful after you manually changed some service repositories enabled state.</p> <h3>Package Locks Management</h3>
<p>Package locks serve the purpose of preventing changes to the set of installed packages on the system. Locks are stored as <i>queries</i> in /etc/zypp/locks file (see also locks(5)). Packages matching a query are then forbidden to change their installed status; an installed package can’t be removed or upgraded, not installed package can’t be installed. When requesting to install, upgrade or remove such locked package, you will get a dependency problem dialog.</p>
<p>A <i>lock-spec</i> is formed by &quot;<i>NAME</i> [<i>OP EDITION</i>]&quot;, where <i>NAME</i> may also be a glob pattern using <b>*</b> and <b>?</b> wildcard characters. Non-package types may to have their kind-string prepended (e.g. <i>patch:foo</i> or <i>product:baa</i>) or use the commands <b>--type</b> option.</p>
<p>The basic form will lock all editions of the matching items. You can optionally restrict the lock to match a specific edition or edition range using <b>=</b>, <b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b>, <b>&gt;=</b> or <b>!=</b> followed by the edition.</p>

<p><br/>
<b>Note</b></p><p>If you use blanks around the operator you need to quote the string or escape the blanks according to the rules of the shell you are using.</p>
 <p><b>locks</b> (<b>ll</b>)</p>
<p>List currently active package locks.</p><p><b>-m</b>, <b>--matches</b></p>
<p>Show the number of resolvables matched by each lock. This option requires loading the repositories.</p>
<p><b>-s</b>, <b>--solvables</b></p>
<p>List the resolvables matched by each lock. This option requires loading the repositories.</p> <p><b>addlock</b> (<b>al</b>) [<i>options</i>] <i>lock-spec</i>...</p>
<p>Add a package lock. Specify packages to lock as explained above.</p><p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Restrict the lock to the specified repository.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Lock only packages of specified type (default: package). See section <b>Package Types</b> for list of available package types.</p>
<p><b>-m</b>, <b>--comment</b> <i>comment</i></p>
<p>Add a comment for package lock.</p> <p><b>removelock</b> (<b>rl</b>) [<i>options</i>] <i>lock-number</i>|<i>lock-spec</i>...</p>
<p>Remove a package lock. Specify the lock to remove by its number obtained with <b>zypper locks</b> or by the <i>lock-spec</i>.</p><p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Restrict the lock to the specified repository.</p>
<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Restrict the lock to packages of specified type (default: package). See section <b>Package Types</b> for list of available package types.</p> <p><b>cleanlocks</b> (<b>cl</b>)</p>
<p>Remove unused locks.</p><p>This command looks for locks that do not currently (with regard to repositories used) lock any package and for each such lock it asks user whether to remove it.</p> <h3>Locale Management</h3>
<p>These commands give information about requested locales and the possibility to manage those. A locale is defined by a language code. For many packages there are locale dependent packages available which provide translations or dictionaries. To get these installed, the locale for the desired language must be marked as requested by the package manager library.</p>
<p><b>locales</b> (<b>lloc</b>) [OPTIONS] [LOCALE] ...</p>
<p>List requested locales. Called without argument, lists the locales which are already marked as requested. Specifying certain locale(s) prints information only for this(these).</p><p><b>-a</b>, <b>--all</b></p>
<p>List all available locales.</p>
<p><b>-p</b>, <b>--packages</b></p>
<p>Show corresponding packages.</p> <p><b>addlocale</b> (<b>aloc</b>) [OPTIONS] &lt;LOCALE&gt; ...</p>
<p>Add specified locale(s) to the list of requested locales..</p><p><b>-n</b>, <b>--no-packages</b></p>
<p>Do not install corresponding packages.</p> <p><b>removelocale</b> (<b>rloc</b>) [OPTIONS] &lt;LOCALE&gt; ...</p>
<p>Remove specified locale(s) from the list of requested locales..</p><p><b>-n</b>, <b>--no-packages</b></p>
<p>Do not remove corresponding packages.</p> <p>Examples:</p> 
<p>$ <b>zypper locales</b></p>
<p>List requested locales.</p>
<p>$ <b>zypper locales --packages de en</b></p>
<p>Get the lists of packages which are available for <i>de</i> and <i>en</i> (exact match).</p>
<p>$ <b>zypper locales en_</b></p>
<p>Get all locales with lang code <i>en</i> that have their own country code, excluding the fallback <i>en</i>.</p>
<p>$ <b>zypper locales en</b>*</p>
<p>Get all locales with lang code <i>en</i> with or without country code.</p>
<p>$ <b>zypper aloc --packages de_CH</b></p>
<p>Request <b>de_CH</b> and install language dependent packages.</p> <h3>Other Commands</h3>
<p><b>system-architecture</b></p>
<p>Print the detected system architecture.</p>
<p><b>versioncmp</b> (<b>vcmp</b>) <i>VERSION1</i> <i>VERSION2</i></p>
<p>Compare the versions supplied as arguments and tell whether VERSION1 is older or newer than VERSION2 or the two version strings match. The exit code is 0 if the versions are equal, 11 if VERSION1 is newer, and 12 if VERSION2 is newer.</p><p>The default output is in human-friendly form. If <b>--terse</b> global option is used, the result is an integer number, negative/positive if VERSION1 is older/newer than VERSION2, zero if they match.</p>
<p><b>-m</b>, <b>--match</b></p>
<p>Takes missing release number as any release.</p><p>For example:</p>
<p>$ <b>zypper vcmp -m 0.15.3 0.15.3-2</b></p>
<p>0.15.3 <i>matches</i> 0.15.3-2</p>
<p>$ <b>zypper vcmp 0.15.3 0.15.3-2</b></p>
<p>0.15.3 <i>is older than</i> 0.15.3-2</p> <p><b>targetos</b> (<b>tos</b>)</p>
<p>Shows the ID string of the target operating system. The string is defined by the XPath:/product/register/target entry in (<i>current-rootdir</i>)<b>/etc/products.d/baseproduct</b>.</p><p>If the baseproduct does not provide this entry, or if no baseproduct is installed at all, the value is empty if the <b>--terse</b> global option is used.</p>
<p>In not-terse mode the distribution label is shown instead of an empty value, if a baseproduct is installed.</p>
<p><b>-l</b>, <b>--label</b></p>
<p>Show the baseproducts distribution and short label instead.</p> <p><b>licenses</b></p>
<p>Prints a report about <i>licenses</i> and <i>EULA</i>'s of installed packages to standard output.</p><p>First, a list of all packages and their licenses and/or EULAs is shown. This is followed by a summary, including the total number of installed packages, the number of installed packages with EULAs that required a confirmation from the user. Since the EULAs are not stored on the system and can only be read from repository metadata, the summary includes also the number of installed packages that have their counterpart in repositories. The report ends with a list of all licenses uses by the installed packages.</p>
<p>This command can be useful for companies redistributing a custom distribution (like appliances) to figure out what licenses they are bound by.</p> <p><b>download</b> [OPTIONS]</p>
<p>Download rpms specified on the commandline to a local directory.</p><p>Per default packages are downloaded to the libzypp package cache (<b>/var/cache/zypp/packages</b>; for non-root users <b>$XDG_CACHE_HOME/zypp/packages</b>), but this can be changed by using the global <b>--pkg-cache-dir</b> option.</p>
<p>Parsable XML-output produced by <b>zypper --xmlout</b> will include a <b>&lt;download-result&gt;</b> node for each package zypper tried to download. Upon success the location of the downloaded package is found in the <b>path</b> attribute of the <b>&lt;localfile&gt;</b> subnode (xpath: <b>download-result/localpath@path</b>):</p>
 <pre>        &lt;download-result&gt;
          &lt;solvable&gt;
            &lt;kind&gt;package&lt;/kind&gt;
            &lt;name&gt;zypper&lt;/name&gt;
            &lt;edition epoch=&quot;0&quot; version=&quot;1.9.17&quot; release=&quot;26.1&quot;/&gt;
            &lt;arch&gt;x86_64&lt;/arch&gt;
            &lt;repository name=&quot;repo-oss-update (13.1)&quot; alias=&quot;openSUSE:repo-oss-update&quot;/&gt;
          &lt;/solvable&gt;
          &lt;localfile path=&quot;/var/cache/zypp/pac.../zypper-1.9.17-26.1.x86_64.rpm&quot;/&gt;
        &lt;/download-result&gt;</pre> <p><b>--all-matches</b></p>
<p>Download all versions matching the commandline arguments. Otherwise only the best version of each matching package is downloaded.</p>
<p><b>--dry-run</b></p>
<p>Don’t download any package, just report what would be done.</p>
<p><b>-r</b>, <b>--repo</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Work only with the repository specified by the alias, name, number or URI. This option can be used multiple times.</p>
<p><b>--from</b> <i>alias</i>|<i>name</i>|<i>#</i>|<i>URI</i></p>
<p>Select packages from the specified repository only. This option can be used multiple times.</p> <p><b>source-download</b> [OPTIONS]</p>
<p>Download source rpms for all installed packages to a local directory.</p><p><b>-d</b>, <b>--directory</b> <i>dir</i></p>
<p>Download all source rpms to this directory. Default is <b>/var/cache/zypper/source-download</b>.</p>
<p><b>--delete</b></p>
<p>Delete extraneous source rpms in the local directory. This is the default.</p>
<p><b>--no-delete</b></p>
<p>Do not delete extraneous source rpms.</p>
<p><b>--status</b></p>
<p>Don’t download any source rpms, but show which source rpms are missing or extraneous.</p> <p><b>ps</b> [OPTIONS]</p>
<p>After each upgrade or removal of packages, there may be running processes on the system which continue to use meanwhile deleted files. <b>zypper ps</b> lists all processes using deleted files, together with the corresponding files, and a service name hint, in case it’s a known service. This gives a hint which services may need to be restarted after an update. Usually programs which continue to use deleted shared libraries. The list contains the following information:</p><p><b>PID</b></p>
<p>ID of the process</p>
<p><b>PPID</b></p>
<p>ID of the parent process</p>
<p><b>UID</b></p>
<p>ID of the user running the process</p>
<p><b>Login</b></p>
<p>Login name of the user running the process</p>
<p><b>Command</b></p>
<p>Command used to execute the process</p>
<p><b>Service</b></p>
<p>Service name, if command is associated with a system service</p>
<p><b>Files</b></p>
<p>The list of the deleted files</p>
<p><b>-s</b>, <b>--short</b></p>
<p>Create a short table not showing the deleted files. Given twice, show only processes which are associated with a system service. Given three times, list the associated system service names only.</p>
<p><b>--print</b> <i>format</i></p>
<p>For each associated system service print <i>format</i> on the standard output, followed by a newline. Any <b>%s</b> directive in <i>format</i> is replaced by the system service name.</p>
<p><b>-d</b>, <b>--debugFile</b> <i>filename</i></p>
<p>Output a file with all proc entries that make it into the final set of used open files. This can be submitted as additional information in a bug report.</p>
<p>Examples:</p> 
<p>$ <b>zypper ps -ss</b></p>
<p>Show only processes associated with a system service.</p>
<p>$ <b>zypper ps -sss</b></p>
<p>Short for <b>zypper ps --print &quot;%s&quot;</b>; list services which might need a restart.</p>
<p>$ <b>zypper ps --print &quot;systemctl status %s&quot;</b></p>
<p>Let zypper print the commands to retrieve status information for services which might need a restart.</p> <p><b>needs-rebooting</b></p>
<p>Checks if the reboot-needed flag was set by a previous update or install of a core library or service.</p><p>The reboot-needed flag is set if a package that provides <b>installhint(reboot-needed)</b> is updated or installed. Additionally there is a predefined list (/etc/zypp/needreboot) of well-known packages which cause the reboot-needed flag being set unconditionally. The exit code <b>ZYPPER_EXIT_INF_REBOOT_NEEDED</b> indicates that a reboot is suggested, otherwise the exit code is set to <b>ZYPPER_EXIT_OK</b>.</p>
<p>It is recommended for scripts to use this command to test whether a system reboot is suggested. Use <b>--quiet</b> to suppress the normal output.</p> <h3>Subcommands</h3>
<p><b>subcommand</b></p>
<p>Lists available subcommands in <b>/usr/lib/zypper/commands</b> and from elsewhere on your <b>$PATH</b>. See section <b>SUBCOMMANDS</b> for details.</p> <h2>GLOBAL OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Help. If a <i>command</i> is specified together with <b>--help</b> option, command specific help is displayed.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Print zypper version number and exit.</p>
<p><b>-c</b>, <b>--config</b> <i>file</i></p>
<p>Use the specified zypper config file instead of the default <b>zypper.conf</b>. Other command line options specified together with <b>--config</b> and having their counterpart in the zypper config file are still preferred.</p><p>The order of preference with <b>--config</b> is as follows:</p>

<p>1.Command line options</p>

<p>2.<b>--config</b> <i>file</i></p>

<p>3.[<b>/etc/zypp/zypp.conf</b>] (system-wide defaults for all libzypp based applications)</p>

<p><br/>
<b>Note</b></p><p>Use and location of the system-wide <b>/etc/zypp/zypp.conf</b> can not be changed this way. It’s mentioned here just because some zypper command line options allow one to overwrite system-wide defaults defined in <b>zypp.conf</b>.</p>
 <p>See also <b>FILES</b> section for more information.</p> <p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity. For debugging output specify this option twice. <b>zypper -vv ref</b> for example will show the mirrors used to download the metadata.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress normal output. Brief (esp. result notification) messages and error messages will still be printed, though. If used together with conflicting <b>--verbose</b> option, the <b>--verbose</b> option takes preference.</p>
<p><b>--color</b>, <b>--no-color</b></p>
<p>Whether to use colors in output if tty supports it. For details see the <b>[color]</b> section in <b>zypper.conf</b>.</p>
<p><b>-A</b>, <b>--no-abbrev</b></p>
<p>Do not abbreviate text in tables. By default zypper will try to abbreviate texts in some columns so that the table fits the width of the screen. If you need to see the whole text, use this option.</p>
<p><b>-t</b>, <b>--terse</b></p>
<p>Terse output for machine consumption. Implies <b>--no-abbrev</b> and <b>--no-color</b>.</p>
<p><b>-s</b>, <b>--table-style</b> <i>integer</i></p>
<p>Choose among different predefined line drawing character sets to use when drawing a table. The table style is identified by an integer number. Style <b>0</b> is the default, styles <b>1</b>-<b>9</b> use combinations of different box drawing characters whose shape may depend on the font the terminal is using. Style <b>10</b> separates columns by a colon and style <b>11</b> draws no lines at all.</p>
<p><b>-n</b>, <b>--non-interactive</b></p>
<p>Switches to non-interactive mode. In this mode zypper doesn’t ask user to type answers to various prompts, but uses default answers automatically. Those default answers also depend on other options like <b>--no-gpg-checks</b> or <b>--ignore-unknown</b>.</p>
<p><b>--non-interactive-include-reboot-patches</b></p>
<p>In non-interactive mode do not skip patches which have the rebootSuggested-flag set. Otherwise these patches are considered to be interactive, like patches including a licenses or some message to confirm. NOTE: This option does not turn on non-interactive mode.</p>
<p><b>-x</b>, <b>--xmlout</b></p>
<p>Switches to XML output. This option is useful for scripts or graphical frontends using zypper.</p>
<p><b>-i</b>, <b>--ignore-unknown</b></p>
<p>Ignore unknown packages. This option is useful for scripts, because when installing in <b>--non-interactive</b> mode zypper expects each command line argument to match at least one known package. Unknown names or globbing expressions with no match are treated as an error unless this option is used.</p><p>For <b>search</b> and <b>info</b> commands the option makes zypper return <b>ZYPPER_EXIT_OK</b> rather than <b>ZYPPER_EXIT_INF_CAP_NOT_FOUND</b> if the query did not produce at least one match.</p> <p><b>-D</b>, <b>--reposd-dir</b> <i>dir</i></p>
<p>Use the specified directory to look for the repository definition (<b>.repo</b>) files. The default value is <b>/etc/zypp/repos.d</b>.</p>
<p><b>-C</b>, <b>--cache-dir</b> <i>dir</i></p>
<p>Use an alternative root directory for all caches. The default value is <b>/var/cache/zypp</b>.</p>
<p><b>--raw-cache-dir</b> <i>dir</i></p>
<p>Use the specified directory for storing raw copies of repository metadata files. The default value is <b>/var/cache/zypp/raw</b>.</p>
<p><b>--solv-cache-dir</b> <i>dir</i></p>
<p>Use the specified directory to store the repository metadata cache database files (solv files). The default value is <b>/var/cache/zypp/solv</b>.</p>
<p><b>--pkg-cache-dir</b> <i>dir</i></p>
<p>Use the specified directory for storing rpm packages downloaded from repositories (see <b>addrepo --keep-packages</b>). The default value is <b>/var/cache/zypp/packages</b>. + Packages are stored in subdirectories named after the repositories alias and using the same path as on the repositories medium.</p>
<p><b>--userdata</b> <i>string</i></p>
<p>User data is expected to be a simple string without special chars or embedded newlines and may serve as transaction id. It will be written to all install history log entries created throughout this specific zypper call. It will also be passed on to zypp plugins executed during commit. This will enable e.g. a btrfs plugin to tag created snapshots with this string. For zypper itself this string has no special meaning.</p>
<p>Repository Options:</p>  <p><b>--no-gpg-checks</b></p>
<p>Ignore GPG check failures and continue. If a GPG issue occurs when using this option zypper prints and logs a warning and automatically continues without interrupting the operation. Use this option with caution, as you can easily overlook security problems by using it. (see section <b>GPG checks</b>)</p>
<p><b>--gpg-auto-import-keys</b></p>
<p>If new repository signing key is found, do not ask what to do; trust and import it automatically. This option causes that the new key is imported also in non-interactive mode, where it would otherwise got rejected.</p>
<p><b>-p</b>, <b>--plus-repo</b> <i>URI</i></p>
<p>Use an additional repository for this operation. The repository aliased tmp# and named by the specified URI will be added for this operation and removed at the end. You can specify this option multiple times.</p>
<p><b>--plus-content</b> <i>tag</i></p>
<p>Additionally use disabled repositories denoted by <i>tag</i> for this operation. If <i>tag</i> matches a repositories <i>alias</i>, <i>name</i> or <i>URL</i>, or is a <i>keyword</i> defined in the repositories metadata, the repository will be temporarily enabled for this operation. The repository will then be refreshed and used according to the commands rules. You can specify this option multiple times.</p><p>If a disabled repositories metadata are not available in the local cache, they will be downloaded to scan for matching keywords. Otherwise the keyword scan will use the metadata available in the local cache. Only if used together with the <b>refresh</b> command, a keyword scan will refresh <i>all</i> disabled repositories.</p>
<p>To refresh all disabled repositories metadata:</p>
<p><b>zypper --plus-content '' ref</b></p>
<p>To include a disabled repository <i>repo-debug</i> in a search:</p>
<p><b>zypper --plus-content repo-debug search</b> <i>...</i></p>
<p>To search only in a disabled repository <i>repo-debug</i>:</p>
<p><b>zypper --plus-content repo-debug search -r repo-debug</b> <i>...</i></p>
<p>To enable all repos providing the <i>debug</i> keyword:</p>
<p><b>zypper in --plus-content debug</b> <i>some -debuginfo or -debugsource package</i></p> <p><b>--disable-repositories</b></p>
<p>Do not read metadata from repositories. This option will prevent loading of packages from repositories, thus making zypper work only with the installed packages (if <b>--disable-system-resolvables</b> was not specified).</p>
<p><b>--no-refresh</b></p>
<p>Do not auto-refresh repositories (ignore the auto-refresh setting). Useful to save time when doing operations like search, if there is not a need to have a completely up to date metadata.</p>
<p><b>--no-cd</b></p>
<p>Ignore CD/DVD repositories. When this option is specified, zypper acts as if the CD/DVD repositories were not defined at all.</p>
<p><b>--no-remote</b></p>
<p>Ignore remote repositories like http, ftp, smb and similar. This makes using zypper easier when being offline. When this option is specified, zypper acts as if the remote repositories were not defined at all.</p>
<p><b>--releasever</b> <i>version</i></p>
<p>For the current command set the value of the <b>$releasever</b> repository variable to <i>version</i>. This can be used to switch to new distribution repositories when performing a distribution upgrade. See the <b>dist-upgrade</b> (<b>dup</b>) command and section <b>Repository Management</b> for more details about using the <b>$releasever</b> repository variable.</p><p>To check where you already use <b>$releasever</b> call:</p>
<p><b>zypper --releasever @--HERE--@ lr -u</b></p> <p>Target Options:</p>  <p><b>-R</b>, <b>--root</b> <i>dir</i></p>
<p>Operates on a different root directory. This option influences the location of the repos.d directory and the metadata cache directory and also causes rpm to be run with the <b>--root</b> option to do the actual installation or removal of packages. See also the <b>FILES</b> section.</p>
<p><b>--installroot</b> <i>dir</i></p>
<p>Behaves like <b>--root</b> but shares the repositories with the host system.</p>
<p><b>--disable-system-resolvables</b></p>
<p>This option serves mainly for testing purposes. It will cause zypper to act as if there were no packages installed in the system. Use with caution as you can damage your system using this option.</p> <h2>SUBCOMMANDS</h2>
<p>Zypper subcommands are inspired by <b><a href="/docs/linux/man/1-git/">git</a></b>(1). Subcommands are standalone executables that live in the zypper_execdir (<b>/usr/lib/zypper/commands</b>). For subcommands zypper provides a wrapper that knows where the subcommands live, and runs them by passing command options and arguments to them. If a subcommand is not found in the zypper_execdir, the wrapper will look in the rest of your <b>$PATH</b> for it. Thus, it’s possible to write local zypper extensions that don’t live in system space. This can be disabled by setting &quot;subcommand.seachSubcommandInPath&quot; to &quot;no&quot; in the zypper.conf.</p>
<p>This is how to add your own subcommand <b>zypper</b> <i>mytask</i>:</p>

<p>•The executable must be named <b>zypper-</b><i>mytask</i>.</p>

<p>•The executable must be located your <b>$PATH</b>.</p>

<p>•A manpage for <b>zypper-</b><i>mytask</i> should be provided and explaining the commands options and return values. It will be shown when calling <b>zypper help</b> <i>mytask</i>.</p>

<p>•Zypper built-in commands take precedence over subcommands with the same name.</p>

<p>•It’s fine to call zypper or use libzypp from within your subcommand.</p>
<p>You can use the built-in <b>zypper subcommand</b> command to get a list of all subcommands in zypper_execdir and from elsewhere on your $PATH.</p>
<p>Using zypper <i>global-options</i> together with subcommands, as well as executing subcommands in <b>zypper shell</b> is currently not supported.</p> <h2>FILES</h2>
<p><b>/etc/zypp/zypper.conf</b>, <b>$HOME/.zypper.conf</b></p>
<p>Global (system-wide) and user’s configuration file for <i>zypper</i>. These files are read when zypper starts up and <b>--config</b> option is not used.</p><p>User’s settings are preferred over global settings. Similarly, command line options override the settings in either of these files. To sum it up, the order of preference is as follows (from highest to lowest):</p>

<p>1.<i>Command line options</i></p>

<p>2.<b>$HOME/.zypper.conf</b></p>

<p>3.<b>/etc/zypp/zypper.conf</b></p>

<p>4.[<b>/etc/zypp/zypp.conf</b>] (system-wide defaults for all libzypp based applications)</p>
<p>See the comments in <b>/etc/zypp/zypper.conf</b> for a list and description of available options.</p>

<p><br/>
<b>Note</b></p><p>The system-wide <b>/etc/zypp/zypp.conf</b> is mentioned here just because some zypper command line options allow one to overwrite system-wide defaults defined there. <b>zypp.conf</b> and <b>zypper.conf</b> have different content and serve different purpose.</p>
 <p><b>/etc/zypp/zypp.conf</b></p>
<p>ZYpp configuration file affecting all libzypp based applications. See the comments in the file for description of configurable properties. Many locations of files and directories listed in this section are configurable via zypp.conf. The location for this file itself can be redefined only by setting <b>$ZYPP_CONF</b> in the environment.</p>
<p><b>/etc/zypp/locks</b></p>
<p>File with package lock definitions. The package lock commands (<b>locks</b>, <b>addlock</b>, <b>removelock</b>, etc.) should be used to manipulate this file.</p><p>This file is used by all ZYpp-based applications.</p> <p><b>/etc/zypp/repos.d</b></p>
<p>Directory containing repository definition (<i>*.repo</i>) files. You can use the Repository Management commands to manipulate these files, or you can edit them yourself. In either case, after doing the modifications, executing *zypper refresh* is strongly recommended.</p><p>You can use the <b>--reposd-dir</b> global option to use an alternative directory for this purpose or the <b>--root</b> option to make this directory relative to the specified root directory.</p>
<p>This directory is used by all ZYpp-based applications.</p> <p><b>/etc/zypp/services.d</b></p>
<p>Directory containing service definition (<i>*.service</i>) files. You can use the Service Management Commands to manipulate these files, or you can edit them yourself. Running *zypper refs* is recommended after modifications have been done.</p><p>This directory is used by all ZYpp-based applications.</p> <p><b>/usr/lib/zypper/commands</b></p>
<p>System directory containing zypper extensions (see section <b>SUBCOMMANDS</b>)</p>
<p><b>/var/cache/zypp/raw</b></p>
<p>Directory for storing raw metadata contained in repositories. Use the <b>--raw-cache-dir</b> global option to use an alternative directory for this purpose or the <b>--root</b> option to make this directory relative to the specified root directory.</p><p>This directory is used by all ZYpp-based applications.</p> <p><b>/var/cache/zypp/solv</b></p>
<p>Directory containing preparsed metadata in form of <i>solv</i> files.</p><p>This directory is used by all ZYpp-based applications.</p> <p><b>/var/cache/zypp/packages</b></p>
<p>If the <b>keep-packages</b> property is set for a repository (see the <b>modifyrepo</b> command), all the RPM file downloaded during installation will be kept here. Packages are stored in subdirectories named after their repositories alias.</p><p>Subdirectories of removed or otherwise unknown repositories are cleaned automatically. This auto-cleanup can be prevented by creating a file named <b>.no_auto_prune</b> in the pkg-cache directory.</p>
<p>Creating a <b>.keep_packages</b> file in the pkg-cache directory will keep downloaded packages for all repos cached here, overwriting the repositories <b>keep-packages</b> property.</p>
<p>See also the <b>clean</b> command for cleaning these cache directories.</p>
<p>This directory is used by all ZYpp-based applications.</p> <p><b>/var/log/zypper.log</b></p>
<p>Zypper log file. It should be attached to all bugreports. (see also zypper-log(8)).</p>
<p><b>/var/log/zypper.solverTestCase</b></p>
<p>Solver testcase created by using the <b>--debug-solver</b> option.</p>
<p><b>/var/log/updateTestcase-YYYY-MM-DD-hh-mm-ss</b></p>
<p>Solver testcase auto created when performing a <b>zypper dup</b>.</p>
<p><b>/var/log/zypp/history</b></p>
<p>Installation history log.</p>
<p><b>~/.zypper_history</b></p>
<p>Command history for the zypper shell (see the <b>shell</b> command).</p>
<p><b>/etc/zypp/needreboot</b></p>
<p>File with a list of packages that will set the reboot-needed flag when installed or upgraded.</p>
<p><b>/etc/zypp/needreboot.d</b></p>
<p>Directory that can be used to define packages that trigger the reboot-needed flag by adding additional files containing the required package names.</p> <h2>EXIT CODES</h2>
<p>There are several exit codes defined for zypper built-in commands for use e.g. within scripts. These codes are defined in header file src/zypper-main.h found in zypper source package. Codes below 100 denote an error, codes above 100 provide a specific information, 0 represents a normal successful run. Following is a list of these codes with descriptions:</p>
<p><b>0</b> - <b>ZYPPER_EXIT_OK</b></p>
<p>Successful run of zypper with no special info.</p>
<p><b>1</b> - <b>ZYPPER_EXIT_ERR_BUG</b></p>
<p>Unexpected situation occurred, probably caused by a bug.</p>
<p><b>2</b> - <b>ZYPPER_EXIT_ERR_SYNTAX</b></p>
<p>zypper was invoked with an invalid command or option, or a bad syntax.</p>
<p><b>3</b> - <b>ZYPPER_EXIT_ERR_INVALID_ARGS</b></p>
<p>Some of provided arguments were invalid. E.g. an invalid URI was provided to the <b>addrepo</b> command.</p>
<p><b>4</b> - <b>ZYPPER_EXIT_ERR_ZYPP</b></p>
<p>A problem is reported by ZYPP library.</p>
<p><b>5</b> - <b>ZYPPER_EXIT_ERR_PRIVILEGES</b></p>
<p>User invoking zypper has insufficient privileges for specified operation.</p>
<p><b>6</b> - <b>ZYPPER_EXIT_NO_REPOS</b></p>
<p>No repositories are defined.</p>
<p><b>7</b> - <b>ZYPPER_EXIT_ZYPP_LOCKED</b></p>
<p>The ZYPP library is locked, e.g. packagekit is running.</p>
<p><b>8</b> - <b>ZYPPER_EXIT_ERR_COMMIT</b></p>
<p>An error occurred during installation or removal of packages. You may run <b>zypper verify</b> to repair any dependency problems.</p>
<p><b>100</b> - <b>ZYPPER_EXIT_INF_UPDATE_NEEDED</b></p>
<p>Returned by the patch-check command if there are patches available for installation.</p>
<p><b>101</b> - <b>ZYPPER_EXIT_INF_SEC_UPDATE_NEEDED</b></p>
<p>Returned by the patch-check command if there are security patches available for installation.</p>
<p><b>102</b> - <b>ZYPPER_EXIT_INF_REBOOT_NEEDED</b></p>
<p>Returned by the <b>needs-rebooting</b> command, if a system reboot is suggested.</p><p><i>Legacy:</i> Returned after the successful installation of a patch which requires reboot of computer. This legacy behavior is kept, but it’s drawback is that it covers patches only, no packages. The new <b>needs-rebooting</b> command is the recommended way to test whether a system reboot is suggested.</p> <p><b>103</b> - <b>ZYPPER_EXIT_INF_RESTART_NEEDED</b></p>
<p>Returned after a successful installation of a patch which requires restart of the package manager itself. This means that one of patches to be installed affects the package manager itself and the command used (e.g. <b>zypper update</b>) needs to be executed once again to install any remaining patches.</p>
<p><b>104</b> - <b>ZYPPER_EXIT_INF_CAP_NOT_FOUND</b></p>
<p>Returned by the <b>install</b> and the <b>remove</b> command in case any of the arguments does not match any of the available (or installed) package names or other capabilities. In <b>search</b> and <b>info</b> commands it indicates that no match was found. See also the <b>--ignore-unknown</b> global option.</p>
<p><b>105</b> - <b>ZYPPER_EXIT_ON_SIGNAL</b></p>
<p>Returned upon exiting after receiving a SIGINT or SIGTERM.</p>
<p><b>106</b> - <b>ZYPPER_EXIT_INF_REPOS_SKIPPED</b></p>
<p>Some repository had to be disabled temporarily because it failed to refresh. You should check your repository configuration (e.g. <b>zypper ref -f</b>).</p>
<p><b>107</b> - <b>ZYPPER_EXIT_INF_RPM_SCRIPT_FAILED</b></p>
<p>Installation basically succeeded, but some of the packages %post install scripts returned an error. These packages were successfully unpacked to disk and are registered in the rpm database, but due to the failed install script they may not work as expected. The failed scripts output might reveal what actually went wrong. Any scripts output is also logged to <b>/var/log/zypp/history</b>.</p>
<p>Zypper subcommands (see section <b>SUBCOMMANDS</b>) may return <b>different codes</b> which should be described in the commands man page. Call <b>zypper help</b> <i>subcommand</i> to see the subcommands man page if one is provided.</p> <h2>HOMEPAGE</h2>
<p><i></i> &lt;https://github.com/openSUSE/zypper&gt;</p> <h2>AUTHORS</h2>
<p>The zypper project was started by Martin Vidner, Jan Kupec, Michael Andres, Duncan Mac-Vicar Prett, Josef Reidinger and Stanislav Visnovsky. Many people have later contributed to it.</p> <h2>SEE ALSO</h2>
<p>locks(5), zypper-log(8), YaST2(8)</p>
