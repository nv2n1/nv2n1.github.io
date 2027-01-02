---
title: "dnf5.conf-todo(5)"
name: "dnf5-conf-todo"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf5-conf-todo/"
description: "dnf5.conf-todo – Options that are documented/implemented in DNF but not in DNF5"
---

<p>dnf5.conf-todo – Options that are documented/implemented in DNF but not in DNF5</p>
<p><i>DNF5</i> has some options that are not yet implemented or documented. This section marks the config options that are missing. Some of the options might be duplicated in DNF5 Configuration Reference. In the event there are some duplicates, this section should be considered invalid and the option implemented and documented. If you find any issue, please, open a ticket at &lt;https://github.com/rpm-software-management/dnf5/issues&gt;.</p>
<p>This section does not track any deprecated option. For such options see Deprecated Config Options</p> <dl> 
<dt><b><b>autocheck_running_kernel</b></b></dt> 
<dd>boolean <p>Automatic check whether there is installed newer kernel module with security update than currently running kernel.</p> <p>Default: <b>True</b>.</p> <p><b>Note:</b></p> </dd>
</dl> <p>YUM compatibility option</p><p><b>logfilelevel</b></p>
<p><b>log_compress</b></p>
<p><b>transformdb</b></p>
<p><b>reset_nice</b></p> <dl> 
<dt><b><b>debuglevel</b></b></dt> 
<dd>integer <p>Debug messages output level, in the range <b>0</b> to <b>10</b>. The higher the number the more debug output is put to stdout.</p> <p>Default: <b>2</b>.</p> </dd>
</dl><dl> 
<dt><b><b>diskspacecheck</b></b></dt> 
<dd>boolean <p>If enabled, controls whether rpm should check available disk space during the transaction.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>exit_on_lock</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will exit immediately when something else has the lock.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>gpgkey_dns_verification</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will attempt to automatically verify OpenPGP verification keys using the DNS system.</p> <p>This option requires the unbound python module (python3-unbound) to be installed on the client system. This system has two main features. The first one is to check if any of the already installed keys have been revoked. Automatic removal of the key is not yet available, so it is up to the user, to remove revoked keys from the system. The second feature is automatic verification of new keys when a repository is added to the system. In interactive mode, the result is written to the output as a suggestion to the user. In non-interactive mode (i.e. when -y is used), this system will automatically accept keys that are available in the DNS and are correctly signed using DNSSEC. It will also accept keys that do not exist in the DNS system and their NON-existence is cryptographically proven using DNSSEC. This is mainly to preserve backward compatibility.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><p><b>bugtracker_url</b></p>
<p><b>history_record</b></p>
<p><b>history_record_packages</b></p>
<p><b>history_list_view</b></p>
<p><b>comment</b></p>
<p><b>releasever</b></p> <dl> 
<dt><b><b>module_obsoletes</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 tries to apply modular obsoletes when possible.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>rpmverbosity</b></b></dt> 
<dd>string <p>RPM debug scriptlet output level. One of: <b>critical</b>, <b>emergency</b>, <b>error</b>, <b>warn</b>, <b>info</b> or <b>debug</b>.</p> <p>Default: <b>info</b>.</p> </dd>
</dl><dl> 
<dt><b><b>upgrade_group_objects_upgrade</b></b></dt> 
<dd>boolean <p>If enabled, performs the automatic running of <b>group upgrade</b> when running the <b>upgrade</b> command.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color</b></b></dt> 
<dd>string <p>Controls if DNF5 uses colored output on the command line. Possible values: <b>auto</b>, <b>never</b>, <b>always</b>.</p> <p>Default: <b>auto</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_older</b></b></dt> 
<dd>color <p>Color of installed packages that are older than any version among available packages. The option is used during list operations.</p> <p>Default: <b>yellow</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_newer</b></b></dt> 
<dd>color <p>Color of installed packages that are newer than any version among available packages. The option is used during list operations.</p> <p>Default: <b>bold,yellow</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_reinstall</b></b></dt> 
<dd>color <p>Color of installed packages that are among available packages and can be reinstalled. The option is used during list operations.</p> <p>Default: <b>dim,cyan</b>.</p> </dd>
</dl><dl> 
<dt><b><b>color_list_installed_extra</b></b></dt> 
<dd>color <p>Color of installed packages that do not have any version among available packages. The option is used during list operations.</p> <p>Default: <b>bold,red</b>.</p> </dd>
</dl><p><b>module_hotfixes</b></p>
<p><b>sslverifystatus</b></p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
