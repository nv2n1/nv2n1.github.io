---
title: "dnf5-changes-from-dnf4(7)"
name: "dnf5-changes-from-dnf4"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-changes-from-dnf4/"
description: "dnf5-changes-from-dnf4 – Changes from the DNF4"
---

<p>dnf5-changes-from-dnf4 – Changes from the DNF4</p>
<p>This chapter describes the differences between DNF5 &lt;https://github.com/rpm-software-management/dnf5&gt; and DNF &lt;https://github.com/rpm-software-management/dnf&gt;.</p> <h2>CHANGES ON THE CLI</h2> <h3>Options</h3> <h3>Global options scoping</h3>
<p>Options that cannot be applied to all commands or may be applicable but have no effect are removed from general options and implemented only for related commands.</p>
<p>Examples: <b>--best</b>, <b>--no-best</b> are only relevant to several transaction commands.</p> <h3>Options renaming</h3>
<p>Renaming boolean options to the following formats:</p> <ul> <li><b>--&lt;option&gt;</b> and <b>--no-&lt;option&gt;</b></li> <li><b>--enable-&lt;option&gt;</b> and <b>--disable-&lt;option&gt;</b></li>
</ul>
<p>The options with original names are retained for now as compatibility aliases.</p>
<p>Examples: <b>--best</b> and <b>--no-best</b>.</p> <h3>Strict behavior</h3> <ul> <li>Options <b>--disable-repo=REPO_ID</b> and <b>--setopt=[REPO_ID.]OPTION=VALUE</b> now consistently result in an error when provided with an invalid <b>REPO_ID</b>.</li> <li>The behavior is now aligned with the <b>--repo=REPO_ID</b> and <b>--enable-repo=REPO_ID</b>.</li> <li>The <b>strict</b> configuration option is no longer considered, see the strict option deprecation for more information.</li>
</ul>
<h3>No value separator after short options</h3>
<p>Short options do not have a separator between the option name and the option value. E.g. <b>dnf -x package</b> is equivalent to <b>dnf --exclude package</b> and <b>dnf --exclude=package</b> long forms. But <b>dnf -x=package</b> means <b>dnf --exclude =package</b>.</p> <h3>Changes to individual options</h3> <dl> 
<dt><b><b>-4/-6</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped. Now only the <b>ip_resolve</b> configuration option is available.</dd>
</dl>
<dl> 
<dt><b><b>--disableexcludes</b> and <b>--disableexcludepkgs</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped. Now only the <b>disable_excludes</b> configuration option is available.</dd>
</dl>
<dl> 
<dt><b><b>--disable, --enable</b></b></dt> 

</dl> <ul> <li>Dropped along with the previously existing alternatives <b>--set-disabled</b> and <b>--set-enabled</b>.</li> <li>Currently, this can only be achieved through the config-manager plugin.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>For example, to disable the <b>fedora</b> repository: <b>dnf config-manager setopt fedora.enabled=0</b>.</dd>
</dl>
<dl> 
<dt><b><b>--downloaddir</b></b></dt> 

</dl> <ul> <li>Dropped. Now only the <b>--destdir</b> is used for the <b>download</b> command.</li> <li>When downloading packages using the <b>system-upgrade</b> or <b>offline</b> command, the target path construction now utilizes the configured <b>installroot</b> and <b>cachedir</b> options.</li>
</ul>
<dl> 
<dt><b><b>-e, --errorlevel</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Both the <b>--errorlevel</b> option and <b>errorlevel</b> configuration option are dropped.</dd>
</dl>
<dl> 
<dt><b><b>--help-cmd</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped. Now only the <b>-h</b> or <b>--help</b> options are available.</dd>
</dl>
<dl> 
<dt><b><b>--installroot</b></b></dt> 

</dl> <ul> <li>New behavior introduced to define from which place the configuration and variables are loaded.</li> <li>See the installroot documentation for more information.</li>
</ul>
<dl> 
<dt><b><b>--noautoremove</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Applicable only for the <b>remove</b> command now. As a workaround for other commands, you can use <b>--setopt=clean_requirements_on_remove=False</b>.</dd>
</dl>
<dl> 
<dt><b><b>--obsoletes</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped. Now only the <b>obsoletes</b> configuration option is available.</dd>
</dl>
<dl> 
<dt><b><b>-R, --randomwait</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped.</dd>
</dl>
<dl> 
<dt><b><b>--rpmverbosity</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped. Now only the <b>rpmverbosity</b> configuration option is available.</dd>
</dl>
<dl> 
<dt><b><b>--sec-severity</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Renamed to <b>--advisory-severities</b>.</dd>
</dl>
<dl> 
<dt><b><b>-v, --verbose</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Not implemented at present. May be added for specific commands in the future.</dd>
</dl>
<dl> 
<dt><b><b>--version</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Behavior is different now. See the main man page for more details.</dd>
</dl>
<h3>Newly introduced options</h3> <dl> 
<dt><b><b>--allow-downgrade</b></b></dt> 

</dl> <ul> <li>Along with <b>--no-allow-downgrade</b>, these options enable/disable the downgrade of dependencies when resolving transactions.</li> <li>New respective configuration options have also been created.</li> <li>Applicable to <b>install</b>, <b>upgrade</b>, and related commands.</li>
</ul>
<dl> 
<dt><b><b>--dump-main-config</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Along with related <b>--dump-repo-config=REPO_ID</b>, these are new options to print configuration values on the standard output.</dd>
</dl>
<dl> 
<dt><b><b>--from-repo</b></b></dt> 

</dl> <ul> <li>Packages (or their provides) explicitly specified on the command line will only be looked up in the specified repositories. These repositories are automatically enabled.</li> <li>Dependencies of the specified packages can be resolved from any enabled repository.</li> <li>Applicable to <b>install</b>, <b>upgrade</b>, <b>distro-sync</b>, <b>reinstall</b>, <b>downgrade</b>, <b>download</b>, <b>swap</b>, <b>do</b>, and related commands.</li>
</ul>
<dl> 
<dt><b><b>--installed-from-repo</b></b></dt> 

</dl> <ul> <li>Filters installed packages by the ID of the repository they were installed from.</li> <li>Applicable to <b>remove</b>, <b>upgrade</b>, <b>distro-sync</b>, <b>reinstall</b>, <b>downgrade</b>, <b>list</b>, <b>info</b>, <b>repoquery</b>, and related commands.</li>
</ul>
<dl> 
<dt><b><b>--offline</b></b></dt> 

</dl> <ul> <li>Store the transaction to be performed offline.</li> <li>Applicable to all relevant transactional commands.</li> <li>See the Offline command for more information.</li>
</ul>
<dl> 
<dt><b><b>--show-new-leaves</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Show newly installed leaf packages and packages that became leaves after a transaction.</dd>
</dl>
<dl> 
<dt><b><b>--skip-unavailable</b></b></dt> 

</dl> <ul> <li>Allow skipping packages that are not available in repositories.</li> <li>Not to be confused with the skip_if_unavailable configuration option.</li> <li>Applicable to <b>install</b>, <b>upgrade</b>, and related commands.</li> <li>See also the strict option deprecation for more information.</li>
</ul>
<dl> 
<dt><b><b>--use-host-config</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>See the main man page for more details.</dd>
</dl>
<h3>Commands</h3> <h3>Optional subcommands</h3>
<p>Commands cannot have optional subcommands. Optional subcommands were ambiguous, making it unclear whether the input was intended as a command argument or a subcommand. Subcommands are now mandatory if present.</p> <dl> 
<dt><b>Examples:</b></dt> 

</dl> <ul> <li>Before: <b>dnf history &lt;transaction ID&gt;</b> Now: <b>dnf history info &lt;transaction ID&gt;</b></li> <li>Before: <b>dnf updateinfo</b> Now: <b>dnf updateinfo summary</b></li>
</ul>
<h3>Changes to individual commands</h3> <dl> 
<dt><b><b>alias</b></b></dt> 

</dl> <ul> <li>Dropped. The command has been replaced by a different functionality.</li> <li>See the Aliases for command line arguments for more information.</li>
</ul>
<dl> 
<dt><b><b>automatic</b></b></dt> 

</dl> <ul> <li>Now a DNF5 plugin.</li> <li>The specific systemd units, <b>dnf-automatic-download</b>, <b>dnf-automatic-install</b>, and <b>dnf-automatic-notifyonly</b>, have been dropped. Only one <b>dnf5-automatic</b> timer is shipped.</li> <li>The <b>emitters.send_error_messages</b> config option has been dropped. DNF5 automatic always informs the user about failed operations using configured emitters.</li> <li>See the Automatic command for more information.</li>
</ul>
<dl> 
<dt><b><b>autoremove</b></b></dt> 

</dl> <ul> <li>Dropped the <b>&lt;spec&gt;</b> positional argument since the use case is sufficiently covered by the <b>remove</b> command.</li> <li>Specific variants of the command, <b>autoremove-n</b>, <b>autoremove-na</b>, and <b>autoremove-nevra</b>, are not supported anymore.</li>
</ul>
<dl> 
<dt><b><b>builddep</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The <b>--spec</b> and <b>--srpm</b> options only apply to arguments that follow them. This allows for use cases that combine spec files and source RPMs (e.g., <b>dnf5 builddep --spec pkg1.spec.in --srpm pkg2.src.rpm</b>). However, the previously supported syntax <b>dnf builddep pkg1.spec.in --spec</b> no longer has any effect.</dd>
</dl>
<dl> 
<dt><b><b>config-manager</b></b></dt> 

</dl> <ul> <li>New behavior introduced.</li> <li>Parameters are replaced by subcommands.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Examples:</dd>
</dl> <ul> <li>Before: <b>--add-repo</b> Now: <b>addrepo</b></li> <li>Before: <b>--save --setopt</b> Now: <b>setopt</b></li>
</ul>
<ul> <li>Existing repository files are not modified; drop-in override files are created instead.</li> <li>Dropped the <b>--dump</b> option:</li>
</ul> <ul> <li>To dump main configuration options use <b>dnf5 --dump-main-config</b> command.</li> <li>To dump a repository configuration use <b>dnf5 --dump-repo-config=REPO_ID</b> command.</li>
</ul>
<ul> <li>Dropped the <b>--dump-variables</b> option, use <b>dnf5 --dump-variables</b> command instead.</li> <li>See the config-manager documentation for more information.</li>
</ul>
<dl> 
<dt><b><b>debuginfo-install</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Now does not support <i>autoupdate</i> functionality. The permanent enablement of debug repositories can be achieved using <i>config-manager</i> command.</dd>
</dl>
<dl> 
<dt><b><b>distro-sync</b></b></dt> 

</dl> <ul> <li>Now when any argument doesn't match an installed package, DNF5 fails. The behavior can be modified by the <b>--skip-unavailable</b> option.</li> <li>Dropped <b>distrosync</b> and <b>distribution-synchronization</b> aliases.</li>
</ul>
<dl> 
<dt><b><b>downgrade</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Now when any argument doesn't match an installed package, DNF5 fails. The behavior can be modified by the <b>--skip-unavailable</b> option.</dd>
</dl>
<dl> 
<dt><b><b>download</b></b></dt> 

</dl> <ul> <li>Option <b>--source</b> was renamed to <b>--srpm</b>.</li> <li>Dropped <b>--downloaddir</b> argument, only <b>--destdir</b> is supported now.</li>
</ul>
<dl> 
<dt><b><b>group</b></b></dt> 

</dl> <ul> <li>New option <b>--contains-pkgs</b> to filter only groups containing specific packages.</li> <li>Dropped <b>--ids</b> argument as group ids are always in the output now.</li> <li>Dropped <b>group mark install</b> and <b>group mark remove</b> subcommands in favor of the new <b>--no-packages</b> option for the <b>install</b> and <b>remove</b> commands.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>E.g. to mark a group as installed without touching any packages, <b>dnf5 group install --no-packages &lt;group_id&gt;</b> command can be used.</dd>
</dl>
<ul> <li>Dropped <b>groupinstall</b> alias. It is replaced by <b>dnf group install</b>.</li> <li>Dropped <b>groupinfo</b> alias. It is replaced by <b>dnf group info</b>.</li> <li>Dropped <b>grouplist</b> alias. It is replaced by <b>dnf group list</b>.</li> <li>Dropped <b>grouperase</b> alias. It is replaced by <b>dnf group remove</b>.</li> <li>Dropped <b>groupremove</b> alias. It is replaced by <b>dnf group remove</b>.</li> <li>Dropped <b>groupupdate</b> alias. It is replaced by <b>dnf group upgrade</b>.</li> <li>Dropped <b>groups</b> alias. It is replaced by <b>dnf group</b>.</li>
</ul>
<dl> 
<dt><b><b>help</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped. The functionality is replaced by the <b>--help</b> option.</dd>
</dl>
<dl> 
<dt><b><b>history</b></b></dt> 

</dl> <ul> <li>Subcommands are now mandatory: <b>dnf history</b> has to be now <b>dnf5 history list</b>.</li> <li>The <b>history</b> commands now only accept transaction ID arguments; to filter by packages, use the <b>--contains-pkgs=PACKAGE_NAME,...</b> option, available for <b>list</b> and <b>info</b>.</li> <li><b>undo</b> subcommand now accepts <b>--ignore-extras</b> and <b>--ignore-installed</b> like original <b>history replay</b> command.</li> <li><b>userinstalled</b> subcommand was dropped. It is replaced by <b>dnf repoquery --userinstalled</b>.</li> <li><b>store</b> subcommand now creates a directory with transaction JSON file instead of a single transaction JSON file directly.</li> <li><b>store</b> subcommand's <b>--output</b> option now accepts a directory path instead of a file. The default is <b>./transaction</b>.</li> <li><b>replay</b> subcommand was moved to a standalone <b>replay</b> command, that now accepts a path to a directory instead of a file path. The directory can be created with <b>--store</b> option and in addition to the JSON transaction, it can contain packages, group and environments used in the transaction.</li> <li><b>info</b> subcommand now prints a separate section for each selected transaction. It no longer merges all selected transactions into a single transaction section.</li>
</ul>
<dl> 
<dt><b><b>info</b></b></dt> 

</dl> <ul> <li>Dropped <b>--all</b> option since this behavior is the default one.</li> <li>Dropped <b>--updates</b> option, only <b>--upgrades</b> is available now.</li>
</ul>
<dl> 
<dt><b><b>install</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped <b>install-n</b>, <b>install-na</b> and <b>install-nevra</b> command variants.</dd>
</dl>
<dl> 
<dt><b><b>list</b></b></dt> 

</dl> <ul> <li>Dropped <b>--all</b> option since this behavior is the default one.</li> <li>Changed the behavior of the <b>--available</b> option.</li>
</ul> <ul> <li>In DNF4, only packages not installed or with higher versions were listed. This behavior remains unchanged when the option is not used, reducing duplications in the &quot;Installed Packages&quot; section.</li> <li>When using the <b>--available</b> option, DNF5 considers all versions available in enabled repositories, irrespective of the installed version.</li>
</ul>
<dl> 
<dt>•</dt> 
<dd>For installed packages print from which repository was the package installed and if the information is not available print <b>&lt;unknown&gt;</b>. This differs to DNF4 which if the information wasn't available printed <b>@System</b>.</dd>
</dl>
<dl> 
<dt><b><b>makecache</b></b></dt> 

</dl> <ul> <li>Metadata is now stored in different directories, see the <b>cachedir</b> configuration option changes for more details.</li> <li>The <b>--timer</b> option has been dropped in favor of the systemd <b>OnUnitInactiveSec</b> setting in <b>dnf5-makecache.timer</b> and the <b>ConditionACPower</b> setting in <b>dnf5-makecache.service</b>.</li> <li>Now tries to avoid downloading whenever possible (e.g. when the local metadata hasn't expired yet or when the metadata timestamp hasn't changed). Pass <b>--refresh</b> to force refreshing of metadata. This was the intended behavior in DNF4 also, but <b>dnf4 makecache</b> always refreshed repositories due to a bug &lt;https://github.com/rpm-software-management/dnf/issues/2242&gt;.</li>
</ul>
<dl> 
<dt><b><b>mark</b></b></dt> 

</dl> <ul> <li>Renaming subcommands to be more intuitive: <b>install</b> -&gt; <b>user</b>, <b>remove</b> -&gt; <b>dependency</b>.</li> <li>New <b>weak</b> subcommand to mark a package as a weak dependency.</li> <li>Now when any argument doesn't match an installed package, DNF5 fails. The behavior can be modified by the <b>--skip-unavailable</b> option.</li>
</ul>
<dl> 
<dt><b><b>module</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped <b>--all</b> option since this behavior is the default one.</dd>
</dl>
<dl> 
<dt><b><b>needs-restarting</b></b></dt> 

</dl> <ul> <li>Command no longer scans for open files to determine outdated files still in use. The default behavior now aligns with DNF 4's <b>--reboothint</b>, suggesting a system reboot depending on updated packages since the last boot.</li> <li>Reboot recommendations are now triggered if any package with a <b>reboot_suggested</b> advisory has been installed or updated.</li> <li>The <b>-s, --services</b> option no longer scans for open files. Instead, restarting a service is recommended if any dependency of the service-providing package or the package itself has been updated since the service started.</li> <li>Dropped <b>-r, --reboothint</b> option since this behavior is now the default one.</li> <li>Dropped <b>-u, --useronly</b> option.</li>
</ul>
<dl> 
<dt><b><b>offline-distrosync</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Now it's an alias of <b>dnf5 distro-sync --offline</b>.</dd>
</dl>
<dl> 
<dt><b><b>offline-upgrade</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Now it's an alias of <b>dnf5 upgrade --offline</b>.</dd>
</dl>
<dl> 
<dt><b><b>remove</b></b></dt> 

</dl> <ul> <li>Command no longer removes packages according to provides, but only based on NEVRA or file provide match.</li> <li>Dropped commands <b>remove-n</b>, <b>remove-na</b>, <b>remove-nevra</b>.</li> <li>Specific variants of the command, <b>remove-n</b>, <b>remove-na</b>, and <b>remove-nevra</b>, are not supported anymore.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Dropped also the related aliases, <b>erase</b>, <b>erase-n</b>, <b>erase-na</b> and <b>erase-nevra</b>.</dd>
</dl>
<dl> 
<dt><b><b>repoclosure</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped <b>--pkg</b> option. Positional arguments can now be used to specify packages to check closure for.</dd>
</dl>
<dl> 
<dt><b><b>repository-packages</b></b></dt> 

</dl> <ul> <li>Dropped. The functionality is covered by existing commands combined with the <b>--repo</b>, <b>--disable-repo</b> global options and the new <b>--from-repo</b> and <b>--installed-from-repo</b> options.</li> <li>Subcommand equivalents (replace <b>&lt;REPO_ID&gt;</b> with the actual repository ID):</li>
</ul> <ul> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; check-update [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; check-upgrade [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info [--all] [&lt;package-spec&gt;...]</b> <p>The behavior is not fully replicated in DNF5. Two commands produce a similar result: <b>dnf5 info --installed-from-repo=&lt;REPO_ID&gt; [&lt;package-spec&gt;...]</b> lists installed packages from <b>&lt;REPO_ID&gt;</b>. Then <b>dnf5 --repo=&lt;REPO_ID&gt; info --available [&lt;package-spec&gt;...]</b> lists packages available in <b>&lt;REPO_ID&gt;</b>.</p> <p>Note: In DNF4, <b>--available</b> excluded already installed packages. In DNF5, installed packages are included but color-coded to indicate they are available for reinstall.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info --available [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; info --available [&lt;package-spec&gt;...]</b></p> <p>Note: In DNF4, <b>--available</b> excluded already installed packages. In DNF5, installed packages are included but color-coded to indicate they are available for reinstall.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info --extras [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 repoquery --info --installed-from-repo=&lt;REPO_ID&gt; --extras [&lt;package-spec&gt;...]</b></p> <p>Note: DNF5 <b>info</b> does not support combining <b>--installed-from-repo</b> with <b>--extras</b>; <b>repoquery --info</b> is used instead.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info --installed [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 info --installed-from-repo=&lt;REPO_ID&gt; [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info --obsoletes [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; info --obsoletes [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info --recent [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; info --recent [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; info --upgrades [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; info --upgrades [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; install</b> <p>Now: <b>dnf5 install --from-repo=&lt;REPO_ID&gt; '*'</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; install &lt;package-spec&gt;...</b> <p>Now: <b>dnf5 install --from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list [--all] [&lt;package-spec&gt;...]</b> <p>The behavior is not fully replicated in DNF5. Two commands produce a similar result: <b>dnf5 list --installed-from-repo=&lt;REPO_ID&gt; [&lt;package-spec&gt;...]</b> lists installed packages from <b>&lt;REPO_ID&gt;</b>. Then <b>dnf5 --repo=&lt;REPO_ID&gt; list --available [&lt;package-spec&gt;...]</b> lists packages available in <b>&lt;REPO_ID&gt;</b>.</p> <p>Note: In DNF4, <b>--available</b> excluded already installed packages. In DNF5, installed packages are included but color-coded to indicate they are available for reinstall.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list --available [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; list --available [&lt;package-spec&gt;...]</b></p> <p>Note: In DNF4, <b>--available</b> excluded already installed packages. In DNF5, installed packages are included but color-coded to indicate they are available for reinstall.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list --extras [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 repoquery --installed-from-repo=&lt;REPO_ID&gt; --extras [&lt;package-spec&gt;...]</b></p> <p>Note: DNF5 <b>list</b> does not support combining <b>--installed-from-repo</b> with <b>--extras</b>; <b>repoquery</b> is used instead.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list --installed [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 list --installed-from-repo=&lt;REPO_ID&gt; [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list --obsoletes [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; list --obsoletes [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list --recent [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; list --recent [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; list --upgrades [&lt;package-spec&gt;...]</b> <p>Now: <b>dnf5 --repo=&lt;REPO_ID&gt; list --upgrades [&lt;package-spec&gt;...]</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; move-to</b> <p>Now: <b>dnf5 reinstall --from-repo=&lt;REPO_ID&gt; '*'</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; move-to &lt;package-spec&gt;...</b> <p>Now: <b>dnf5 reinstall --from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; reinstall</b> <p>There is no direct DNF5 equivalent. Try <b>dnf5 reinstall --installed-from-repo=&lt;REPO_ID&gt; --from-repo=&lt;REPO_ID&gt; '*'</b> first. If that fails, fall back to <b>dnf5 reinstall --from-repo=&lt;REPO_ID&gt; '*'</b>.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; reinstall &lt;package-spec&gt;...</b> <p>There is no direct DNF5 equivalent. Try <b>dnf5 reinstall --installed-from-repo=&lt;REPO_ID&gt; --from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b> first. If that fails, fall back to <b>dnf5 reinstall --from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b>.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; reinstall-old</b> <p>Now: <b>dnf5 reinstall --installed-from-repo=&lt;REPO_ID&gt; --from-repo=&lt;REPO_ID&gt; '*'</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; reinstall-old &lt;package-spec&gt;...</b> <p>Now: <b>dnf5 reinstall --installed-from-repo=&lt;REPO_ID&gt; --from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; remove</b> <p>Now: <b>dnf5 remove --installed-from-repo=&lt;REPO_ID&gt; '*'</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; remove &lt;package-spec&gt;...</b> <p>Now: <b>dnf5 remove --installed-from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; remove-or-distro-sync</b> <p>There is no direct DNF5 equivalent. Two commands can be used to achieve the same result: <b>dnf5 --disable-repo=&lt;REPO_ID&gt; distro-sync --installed-from-repo=&lt;REPO_ID&gt;</b> synchronizes packages installed from <b>&lt;REPO_ID&gt;</b> using another enabled repository. Then <b>dnf5 remove --installed-from-repo=&lt;REPO_ID&gt; '*'</b> removes the packages that were not found in another enabled repository and thus are still installed from <b>&lt;REPO_ID&gt;</b>.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; remove-or-distro-sync &lt;package-spec&gt;...</b> <p>There is no direct DNF5 equivalent. Two commands can be used to achieve the same result: <b>dnf5 --disable-repo=&lt;REPO_ID&gt; distro-sync --installed-from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b> synchronizes packages installed from <b>&lt;REPO_ID&gt;</b> using another enabled repository. Then <b>dnf5 remove --installed-from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b> removes the packages that were not found in another enabled repository and thus are still installed from <b>&lt;REPO_ID&gt;</b>.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; remove-or-reinstall</b> <p>There is no direct DNF5 equivalent. Two commands can be used to achieve the same result: <b>dnf5 --disable-repo=&lt;REPO_ID&gt; reinstall --installed-from-repo=&lt;REPO_ID&gt; --skip-unavailable '*'</b> reinstalls packages installed from <b>&lt;REPO_ID&gt;</b> using another enabled repository. Then <b>dnf5 remove --installed-from-repo=&lt;REPO_ID&gt; '*'</b> removes the packages that were not found in another enabled repository and thus are still installed from <b>&lt;REPO_ID&gt;</b>.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; remove-or-reinstall &lt;package-spec&gt;...</b> <p>There is no direct DNF5 equivalent. Two commands can be used to achieve the same result: <b>dnf5 --disable-repo=&lt;REPO_ID&gt; reinstall --installed-from-repo=&lt;REPO_ID&gt; --skip-unavailable &lt;package-spec&gt;...</b> reinstalls packages installed from <b>&lt;REPO_ID&gt;</b> using another enabled repository. Then <b>dnf5 remove --installed-from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b> removes the packages that were not found in another enabled repository and thus are still installed from <b>&lt;REPO_ID&gt;</b>.</p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; upgrade</b> (<b>upgrade-to</b> is an alias) <p>Now: <b>dnf5 upgrade --from-repo=&lt;REPO_ID&gt; '*'</b></p> </li> <li>Before: <b>dnf repository-packages &lt;REPO_ID&gt; upgrade &lt;package-spec&gt;...</b> <p>Now: <b>dnf5 upgrade --from-repo=&lt;REPO_ID&gt; &lt;package-spec&gt;...</b></p> </li>
</ul>
<dl> 
<dt><b><b>reposync</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Dropped <b>--downloadcomps</b> option. Consider using <b>--download-metadata</b> option which downloads all available repository metadata, not only comps groups.</dd>
</dl>
<dl> 
<dt><b><b>repolist</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The <b>repolist</b> and <b>repoinfo</b> commands are now subcommands of the <b>repo</b> command: <b>repo list</b> and <b>repo info</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Original commands still exist as compatibility aliases.</dd>
</dl>
<ul> <li>Options <b>-v</b> and <b>--verbose</b> have been removed. The functionality is replaced by the <b>repo info</b> command (already in DNF4 as <b>repoinfo</b>).</li> <li>When no repositories are configured, empty output is now provided instead of displaying &quot;No repositories available&quot;.</li>
</ul>
<dl> 
<dt><b><b>repoquery</b></b></dt> 

</dl> <ul> <li>Dropped: <b>-a/--all</b>, <b>--alldeps</b>, <b>--nevra</b> options. Their behavior is and has been the default for both DNF4 and DNF5, so the options are no longer needed.</li> <li>Dropped: <b>--envra</b>, <b>--nvr</b>, <b>--unsatisfied</b> options. They are no longer supported.</li> <li>Dropped: <b>repoquery-n</b>, <b>repoquery-na</b> and <b>repoquery-nevra</b> command variants.</li> <li>Dropped: <b>--archlist</b> alias for <b>--arch</b>.</li> <li>Dropped: <b>-f</b> alias for <b>--file</b>. Also, the arguments to <b>--file</b> are separated by commas instead of spaces.</li> <li>Moved <b>--groupmember</b> option to the <b>info</b> and <b>list</b> subcommands of the <b>group</b> and <b>advisory</b> commands, renaming it to <b>--contains-pkgs</b>.</li> <li><b>--queryformat, --qf</b> no longer prints an additional newline at the end of each formatted string, bringing it closer to the behavior of <b>rpm --query</b>. To get the newline, use an explicit <b>\n</b> sequence in the formatting string.</li> <li><b>--queryformat</b> no longer supports <b>size</b> tag because it was printing install size for installed packages and download size for not-installed packages, which could be confusing.</li> <li>Option <b>--source</b> was renamed to <b>--sourcerpm</b>, and it now matches queryformat's <b>sourcerpm</b> tag.</li> <li>Option <b>--resolve</b> was changed to <b>--providers-of=PACKAGE_ATTRIBUTE</b>. It no longer interacts with the formatting options such as <b>--requires</b>, <b>--provides</b>, <b>--suggests</b>, etc. Instead, it takes the PACKAGE_ATTRIBUTE value directly.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>For example, <b>dnf rq --resolve --requires glibc</b> is now <b>dnf rq --providers-of=requires glibc</b>.</dd>
</dl>
<dl> 
<dt>•</dt> 
<dd>See the Repoquery command for more information.</dd>
</dl>
<dl> 
<dt><b><b>shell</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The <b>shell</b> command has been superseded by the new <b>do</b> command.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>The main advantage of the old command was its ability to perform multiple actions within a single transaction. The new <b>do</b> command retains this core functionality, but with a different usage model.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>Usage: The <b>shell</b> command allowed actions to be entered via an interactive shell or a redirected file. The new <b>do</b> command, however, requires actions to be provided as command-line arguments. Direct support for reading a command file is not available at this time. However, the file's contents can be passed as arguments on the command line (e.g., <b>dnf do $(cat file)</b>).</dd>
</dl>
<dl> 
<dt><b><b>system-upgrade</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Moved from a plugin to a built-in command.</dd>
</dl>
<dl> 
<dt><b><b>upgrade</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>New option <b>--minimal</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>upgrade-minimal</b> still exists as a compatibility alias for <b>upgrade --minimal</b>.</dd>
</dl>
<ul> <li>Now when any argument doesn't match an installed package, DNF5 fails. The behavior can be modified by the <b>--skip-unavailable</b> option.</li> <li>Dropped <b>upgrade-to</b> and <b>localupdate</b> aliases.</li> <li>Dropped <b>--skip-broken</b> option, as it was already available in DNF4 only for compatibility reasons with YUM, but has no effect.</li>
</ul> <dl> 
<dt>•</dt> 
<dd>Instead, decisions about package selection and handling dependency issues are based on the best or no-best options.</dd>
</dl>
<dl> 
<dt><b><b>updateinfo</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>Renamed the command to <b>advisory</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>updateinfo</b> still exists as a compatibility alias.</dd>
</dl>
<ul> <li>Subcommands are now mandatory: <b>dnf updateinfo</b> is now <b>dnf5 advisory summary</b>.</li> <li>Options <b>--summary</b>, <b>--list</b> and <b>--info</b> have been changed to subcommands. See <b>dnf5 advisory --help</b>.</li> <li>Option <b>--sec-severity</b> has been renamed to <b>--advisory-severities=ADVISORY_SEVERITY,...</b>.</li> <li>The <b>advisory</b> commands now only accept advisory IDs; to filter by packages, use the <b>--contains-pkgs=PACKAGE_NAME,...</b> option.</li> <li>Dropped deprecated aliases: <b>list-updateinfo</b>, <b>list-security</b>, <b>list-sec</b>, <b>info-updateinfo</b>, <b>info-security</b>, <b>info-sec</b>, <b>summary-updateinfo</b>.</li> <li>Dropped <b>upif</b> alias.</li>
</ul>
<dl> 
<dt><b><b>versionlock</b></b></dt> 

</dl> <ul> <li>New format of the configuration file.</li> <li>See the Versionlock command for more information.</li>
</ul>
<h2>CHANGES ON THE API</h2>
<p>The differences between DNF4 and DNF5 API are not only in minor tweaks, but there are major architectural changes, therefore, it is not feasible to cover all the changes. The Tutorial: API changes between DNF and DNF5 section describes the most common use cases and points out the main differences.</p> <h3>Other notable changes on the API</h3> <dl> 
<dt><b><b>PackageSet::operator[]</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>It was removed due to insufficient O(n^2) performance. Use PackageSet iterator to access the data instead.</dd>
</dl>
<dl> 
<dt><b><b>Package::get_epoch()</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The return type was changed from <b>unsigned long</b> to <b>std::string</b>.</dd>
</dl>
<dl> 
<dt><b>DNF: <b>Package.size</b>, libdnf: <b>dnf_package_get_size()</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The return value was ambiguous, returning either package or install size. Use Package::get_download_size() and Package::get_install_size() instead.</dd>
</dl>
<dl> 
<dt><b><b>dnf_sack_set_installonly</b>, <b>dnf_sack_get_installonly</b>, <b>dnf_sack_set_installonly_limit</b>, <b>dnf_sack_get_installonly_limit</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The functions were dropped as unneeded. The installonly packages are taken directly from main Conf in Base.</dd>
</dl>
<dl> 
<dt><b><b>Query::filter()</b> - <b>HY_PKG_UPGRADES_BY_PRIORITY</b>, <b>HY_PKG_OBSOLETES_BY_PRIORITY</b>, <b>HY_PKG_LATEST_PER_ARCH_BY_PRIORITY</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The priority filter was separated into a standalone method. Combine <b>query.filter_priority()</b> with <b>query.filter_latest_evr()</b> or another filter to achieve the original functionality.</dd>
</dl>
<dl> 
<dt><b><b>Query::filter()</b> - <b>HY_PKG_LATEST</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The filter was replaced with <b>filter_latest_evr()</b> which has the same behavior as <b>HY_PKG_LATEST_PER_ARCH</b></dd>
</dl>
<dl> 
<dt><b><b>ConfigMain::proxy_auth_method()</b> and <b>ConfigRepo::proxy_auth_method()</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The return types were changed. <b>OptionEnum&lt;std::string&gt;</b> was replaced by <b>OptionStringSet</b>. A combination of several authentication methods (for example &quot;basic&quot; and &quot;digest&quot;) can now be used. This allows using a list of authentication methods in configuration files and the DNF5 command line &quot;--setopt=proxy_auth_method=&quot;.</dd>
</dl>
<h2>CHANGES TO CONFIGURATION</h2> <h3>Deprecation of the <b>strict</b> option</h3>
<p><b>strict</b> configuration option is now deprecated due to its dual functionality:</p> <dl> 
<dt>1.</dt> 
<dd>It allows the solver to skip uninstallable packages to resolve dependency problems.</dd> 
<dt>2.</dt> 
<dd>It permits DNF to skip unavailable packages (mostly for the <b>install</b> command).</dd>
</dl>
<p>To address this, the functionality has been split into two configuration options:</p> <ul> <li><b>skip_broken</b> for uninstallable packages.</li> <li><b>skip_unavailable</b> for packages not present in repositories.</li>
</ul>
<p>Additionally, corresponding command-line options <b>--skip-broken</b> and <b>--skip-unavailable</b> have been introduced for commands where applicable.</p> <h3>Deprecation of the <b>metadata_timer_sync</b> option</h3>
<p>The <b>metadata_timer_sync</b> configuration option is now obsoleted by the <b>dnf5-makecache.timer</b> systemd timer settings.</p> <h3>Deprecation of the <b>retries</b> option</h3>
<p>The <b>retries</b> configuration option is now deprecated. In dnf4, despite being documented as the number of retries for downloading packages, it was only used to limit the number of package re-downloads due to deltarpm errors. Deltarpm support is currently not planned for DNF5.</p> <h3>Deprecation of the <b>deltarpm</b> and <b>deltarpm_percentage</b> options</h3>
<p>Support for delta RPMs is not planned for DNF5.</p> <h3>Changes to individual options</h3> <dl> 
<dt><b><b>best</b></b></dt> 

</dl> <ul> <li>Default value is changed to <b>true</b>.</li> <li>The new default value ensures that important updates will not be skipped and issues in distribution will be reported earlier.</li>
</ul>
<dl> 
<dt><b><b>cachedir</b></b></dt> 

</dl> <ul> <li>The default user cached dir is now at <b>~/.cache/libdnf5</b>.</li> <li>The default root cache directory, configured by the <b>system_cachedir</b> option, is now <b>/var/cache/libdnf5</b>.</li> <li>Users no longer access the root's cache directly; instead, metadata is copied to the user's location if it's empty or invalid.</li> <li>For additional information, refer to the Caching man page.</li>
</ul>
<dl> 
<dt><b><b>cacheonly</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The option was changed from <b>bool</b> to <b>enum</b> with options <b>all</b>, <b>metadata</b> and <b>none</b>.</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>This enables users to specify whether to use the cache exclusively for metadata or for both metadata and packages.</dd>
</dl>
<dl> 
<dt><b><b>disable_excludes</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>To disable all configuration file excludes, the <b>*</b> glob character is used now instead of the <b>all</b> to unify the behavior with query objects on the API.</dd>
</dl>
<dl> 
<dt><b><b>keepcache</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The behavior has been slightly modified, see the Caching man page for more information.</dd>
</dl>
<dl> 
<dt><b><b>optional_metadata_types</b></b></dt> 

</dl> <ul> <li>Default value is now: <b>comps,updateinfo</b>.</li> <li>Supported values are now extended to the following list: <b>comps</b>, <b>filelists</b>, <b>other</b>, <b>presto</b>, <b>updateinfo</b>.</li>
</ul>
<h3>Newly introduced configuration options</h3> <dl> 
<dt><b><b>allow_downgrade</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>New option used to enable or disable downgrade of dependencies when resolving transaction.</dd>
</dl>
<dl> 
<dt><b><b>skip_broken</b>, <b>skip_unavailable</b>, <b>strict</b></b></dt> 

</dl> <ul> <li>New options <b>skip_broken</b>, <b>skip_unavailable</b> were added due to deprecation of <b>strict</b> option.</li> <li>See the strict deprecation above.</li>
</ul>
<h3>Dropped configuration options</h3> <dl> 
<dt><b><b>arch</b> and <b>basearch</b></b></dt> 

</dl> <ul> <li>It is no longer possible to change the detected architecute in configuration files.</li> <li>See the <b>dnf5-forcearch(7)</b>, Forcearch parameter for overriding architecture.</li>
</ul>
<dl> 
<dt><b><b>errorlevel</b></b></dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The option was deprecated in dnf &lt; 5 and is dropped now.</dd>
</dl>
<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
