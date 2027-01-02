---
title: "dnf5-config-manager(8)"
name: "dnf5-config-manager"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dnf5-config-manager/"
description: "dnf5-config-manager – Config-manager Command"
---

<p>dnf5-config-manager – Config-manager Command</p> <h2>SYNOPSIS</h2>
<pre><code>dnf5 config-manager &lt;subcommand&gt; [options] [arguments]</code></pre><h2>DESCRIPTION</h2>
<p>Manages main configuration, repositories configuration, and variables.</p> <h2>SUBCOMMANDS</h2> <dl> 
<dt><b><b>addrepo --from-repofile=REPO_CONFIGURATION_FILE_URL [--create-missing-dir] [--overwrite] [--save-filename=FILENAME]</b></b></dt> 
<dd>Adds a new repositories configuration file specified by URL or local path. <p>The file is copied without changes. The destination file name can be defined using the <b>--save-filename</b> option, otherwise it is taken from the source specification. If the <b>.repo</b> extension is missing from the destination filename, it will be added.</p> <p>The destination directory path is the first path stored in the <b>reposdir</b> option (by default <b>/etc/yum.repos.d</b>). Overwriting/replacing an existing file can be enabled using the <b>--overwrite</b> option. Before the new repositories configuration file is finally saved, it is analyzed and tested for validity. Repository IDs are also tested. Repositories with the same ID must not be defined in other configuration files.</p> </dd> 
<dt><b><b>addrepo [--id=REPO_ID] &lt;--set=REPO_OPTION=VALUE&gt;+ [--add-or-replace] [--create-missing-dir] [--overwrite] [--save-filename=FILENAME]</b></b></dt> 
<dd>Adds a new repository defined using user options. <p>At least one of <b>--set=baseurl=&lt;URL&gt;</b>, <b>--set=mirrorlist=&lt;URL&gt;</b>, <b>--set=metalink=&lt;URL&gt;</b> must be set to a non-empty URL. The repository ID can be defined using the <b>--id</b> option, otherwise it is generated from the URL. The destination file name can be defined using the <b>--save-filename</b> option, otherwise it is set to the repository ID. If the <b>.repo</b> extension is missing from the destination filename, it will be added.</p> <p>The destination directory path is the first path stored in the <b>reposdir</b> option (by default <b>/etc/yum.repos.d</b>). Overwriting/replacing an existing file can be enabled using the <b>--overwrite</b> option. Modifying an existing file can be enabled using the <b>--add-or-replace</b> option. Modification means that the new repository is added to the existing file or a repository with the same ID is replaced in the file. Before the new repository configuration is finally saved, the repository ID is tested. A repository with the same ID must not be defined in another configuration file.</p> </dd> 
<dt><b><b>setopt [--create-missing-dir] &lt;[repoid.]option_name=value&gt;+</b></b></dt> 
<dd>Sets options in the main configuration file and in the repositories configuration override file. <p>The main configuration is read first from the files in the drop-in directories and then from the main configuration file (by default <b>/etc/dnf/dnf.conf</b>). So, options from main configuration file are read last and override the values of the same options defined in the drop-in directories.</p> <p>The repositories configuration is read from the repository configuration files and then adjusted using repository configuration overrides. Repository configuration override files are read from the distribution repository override directory (<b>/usr/share/dnf5/repos.override.d</b>) and from the system repository override directory (<b>/etc/dnf/repos.override.d</b>). If a file with the same name is present in both override directories, only the file from the system override directory is used. Thus, the distribution override file can simply be masked by creating a file with the same name in the system override directory. All used override files are sorted alphabetically by their names and then applied in that order. The override from the next file overwrites the previous one---the last override wins.</p> <p>The <b>setopt</b> command writes the repositories configuration overrides to a file named <b>99-config_manager.repo</b> located in the system repository override directory. Repository settings are written only to this override file. The original repository configuration file is not changed. Repository ID may contain globs. Override files also support globs. But the <b>setopt</b> command resolves the <b>repoid</b> pattern, and overrides are set for each matching repository independently. This means repositories added later will not be affected by these overrides.</p> </dd> 
<dt><b><b>unsetopt &lt;[repoid.]option_name&gt;+</b></b></dt> 
<dd>Removes options from the main configuration file and from the repositories configuration override file. <p>The <b>unsetopt</b> command removes options from the main configuration file (by default <b>/etc/dnf/dnf.conf</b>). However, the options may be still defined in configuration files in drop-in directories (for example, the default distribution configuration).</p> <p>The <b>unsetopt</b> command removes repository configuration overrides from the file named <b>99-config_manager.repo</b> located in the system repository override directory. However, the overrides may be still defined in other repository override files (for example, the default distribution overrides). Empty sections are removed from the configuration override file. Repository ID may contain globs. In this case, the <b>repoid</b> pattern is resolved and the override is removed from all matching sections.</p> </dd> 
<dt><b><b>setvar [--create-missing-dir] &lt;variable_name=value&gt;+</b></b></dt> 
<dd>Sets one or more variables. <p>Variables are loaded from multiple directories. The list of directory paths is taken from the <b>varsdir</b> option. The <b>setvar</b> command stores variables to the last directory in the list (by default <b>/etc/dnf/vars</b>). Variables from this directory are read last and override the values of the same variables defined in previous directories. In other words, the last directory has the highest priority.</p> <p>Note: The variables <b>releasever_major</b> and <b>releasever_minor</b> are automatically derived from the <b>releasever</b> variable whenever it is set.</p> </dd> 
<dt><b><b>unsetvar &lt;variable&gt;+</b></b></dt> 
<dd>Removes variables. <p>Variables are loaded from multiple directories. The list of directory paths is taken from the <b>varsdir</b> option. The <b>unsetvar</b> command removes variables from the last directory in the list (by default <b>/etc/dnf/vars</b>). So, the variable may still exist in another directory in the list (for example, the default distribution value).</p> </dd> 
<dt><b><b>enable [--create-missing-dir] &lt;repoid&gt;+</b></b></dt> 
<dd>Enables one or more repositories. <p>The <b>enable</b> command enables the repositories via a file named <b>99-config_manager.repo</b> located in the system repository override directory. The original repository configuration file is not changed. Repository ID may contain globs. <b>enable</b> command resolves the <b>repoid</b> pattern, and each matching repository is enabled independently. This means repositories added later will not be affected by this command.</p> </dd> 
<dt><b><b>disable [--create-missing-dir] &lt;repoid&gt;+</b></b></dt> 
<dd>Disables one or more repositories. <p>The <b>disable</b> command disables the repositories via a file named <b>99-config_manager.repo</b> located in the system repository override directory. The original repository configuration file is not changed. Repository ID may contain globs. <b>disable</b> command resolves the <b>repoid</b> pattern, and each matching repository is disabled independently. This means repositories added later will not be affected by this command.</p> </dd>
</dl><p><b>Note:</b></p> <p>Override directories are also listed with examples in Drop-in repo directories.</p><h2>OPTIONS</h2> <dl> 
<dt><b><b>--add-or-replace</b></b></dt> 
<dd>Allow adding or replacing the repository with the same ID in the existing configuration file.</dd> 
<dt><b><b>--create-missing-dir</b></b></dt> 
<dd>Allow creation of missing directories.</dd> 
<dt><b><b>--from-repofile=REPO_CONFIGURATION_FILE_URL</b></b></dt> 
<dd>Specifies the source configuration file with the new repositories.</dd> 
<dt><b><b>--id=REPO_ID</b></b></dt> 
<dd>Set ID for newly created repository.</dd> 
<dt><b><b>--overwrite</b></b></dt> 
<dd>Allow replacing the existing repository configuration file by new one.</dd> 
<dt><b><b>--save-filename=FILENAME</b></b></dt> 
<dd>Set the name of the new repository configuration file. The <b>.repo</b> extension is added if it is missing.</dd> 
<dt><b><b>--set=REPO_OPTION=VALUE</b></b></dt> 
<dd>Set option in newly created repository.</dd>
</dl><h2>EXAMPLES</h2> <dl> 
<dt><b><b>dnf5 config-manager addrepo --from-repofile=http://example.com/some/additional.repo</b></b></dt> 
<dd>Download <b>additional.repo</b>, test it, and put it in repository configuration directory.</dd> 
<dt><b><b>dnf5 config-manager addrepo --set=baseurl=http://example.com/different/repo</b></b></dt> 
<dd>Create new repo file with <b>http://example.com/different/repo</b> as <b>baseurl</b> and enable it. The repository ID and target file name is generated from <b>baseurl</b>.</dd> 
<dt><b><b>dnf5 config-manager addrepo --set=baseurl=http://example.com/different/rep --id=example --set=enabled=0</b></b></dt> 
<dd>Create new repo file with <b>http://example.com/different/repo</b> as <b>baseurl</b>. Set repository ID to <b>example</b> and disable it.</dd> 
<dt><b><b>dnf5 config-manager setopt repoid1.enabled=1 repoid2.enabled=0</b></b></dt> 
<dd>Sets override to enable repository identified by <b>repoid1</b> and disable repository identified by <b>repoid2</b>.</dd> 
<dt><b><b>dnf5 config-manager setopt repo1.proxy=http://proxy.example.com:3128/ repo2.proxy=http://proxy.example.com:3128/</b></b></dt> 
<dd>Sets override for <b>proxy</b> option in repositories with repository IDs <b>repo1</b> and <b>repo2</b>.</dd> 
<dt><b><b>dnf5 config-manager setopt '*-debuginfo.pkg_gpgcheck=0'</b></b></dt> 
<dd>Sets override for the <b>pkg_gpgcheck</b> option in all repositories whose repository ID ends with <b>-debuginfo</b>.</dd> 
<dt><b><b>dnf5 config-manager unsetopt '*-debuginfo.pkg_gpgcheck'</b></b></dt> 
<dd>Remove override for the <b>pkg_gpgcheck</b> option in all repositories whose repository ID ends with <b>-debuginfo</b>.</dd> 
<dt><b><b>dnf5 config-manager setopt keepcache=1 log_size=10M</b></b></dt> 
<dd>Enables the <b>keepcache</b> main option and sets the maximum size of logger files to 10 mebibytes (10 * 1024 * 1024 bytes).</dd> 
<dt><b><b>dnf5 config-manager unsetopt keepcache log_size</b></b></dt> 
<dd>Removes <b>keepcache</b> and <b>log_size</b> from the main configuration file.</dd> 
<dt><b><b>dnf5 config-manager setvar --create-missing-dir myvar1=value1 myvar2=value2</b></b></dt> 
<dd>Sets the variables <b>myvar1</b> and <b>myvar2</b>. Directory for the variables is created if it does not exist.</dd> 
<dt><b><b>dnf5 config-manager unsetvar myvar1 myvar2</b></b></dt> 
<dd>Removes <b>myvar1</b> and <b>myvar2</b> variables.</dd>
</dl><h2>SEE ALSO</h2> <dl> 
<dt><b>Configuration:</b></dt> 
<dd> <pre><b>dnf5.conf(5)</b>, DNF5 Configuration Reference</pre>  </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
