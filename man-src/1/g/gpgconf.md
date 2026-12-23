---

title: "gpgconf(1)"
name: "gpgconf"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgconf/"
description: "gpgconf – Modify .gnupg home directories"
---

<p><b>gpgconf</b> - Modify .gnupg home directories</p> <h2>SYNOPSIS</h2>
<pre><code>gpgconf [options] --list-components
  
  gpgconf [options] --list-options component
  
  gpgconf [options] --change-options component</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpgconf</b> is a utility to automatically and reasonable safely query and modify configuration files in the ‘<i>.gnupg</i>’ home directory. It is designed not to be invoked manually by the user, but automatically by graphical user interfaces (GUI). ([Please note that currently no locking is done, so concurrent access should be avoided. There are some precautions to avoid corruption with concurrent usage, but results may be inconsistent and some changes may get lost. The stateless design makes it difficult to provide more guarantees.])</p>
<p><b>gpgconf</b> provides access to the configuration of one or more components of the GnuPG system. These components correspond more or less to the programs that exist in the GnuPG framework, like GPG, GPGSM, DirMngr, etc. But this is not a strict one-to-one relationship. Not all configuration options are available through <b>gpgconf</b>. <b>gpgconf</b> provides a generic and abstract method to access the most important configuration options that can feasibly be controlled via such a mechanism.</p>
<p><b>gpgconf</b> can be used to gather and change the options available in each component, and can also provide their default values. <b>gpgconf</b> will give detailed type information that can be used to restrict the user's input without making an attempt to commit the changes.</p>
<p><b>gpgconf</b> provides the backend of a configuration editor. The configuration editor would usually be a graphical user interface program that displays the current options, their default values, and allows the user to make changes to the options. These changes can then be made active with <b>gpgconf</b> again. Such a program that uses <b>gpgconf</b> in this way will be called GUI throughout this section.</p>

 <h2>COMMANDS</h2>
<p>One of the following commands must be given:</p>

<dl> 
<dt><b>--list-components</b></dt> 
<dd>List all components. This is the default command used if none is specified.  </dd> 
<dt><b>--check-programs</b></dt> 
<dd>List all available backend programs and test whether they are runnable.  </dd> 
<dt><b>--list-options <i>component</i></b></dt> 
<dd>List all options of the component <i>component</i>.  </dd> 
<dt><b>--change-options <i>component</i></b></dt> 
<dd>Change the options of the component <i>component</i>.  </dd> 
<dt><b>--check-options <i>component</i></b></dt> 
<dd>Check the options for the component <i>component</i>.  </dd> 
<dt><b>--apply-profile <i>file</i></b></dt> 
<dd>Apply the configuration settings listed in <i>file</i> to the configuration files. If <i>file</i> has no suffix and no slashes the command first tries to read a file with the suffix <b>.prf</b> from the data directory (<b>gpgconf --list-dirs datadir</b>) before it reads the file verbatim. A profile is divided into sections using the bracketed component name. Each section then lists the option which shall go into the respective configuration file.  </dd> 
<dt><b>--apply-defaults</b></dt> 
<dd>Update all configuration files with values taken from the global configuration file (usually ‘<i>/etc/gnupg/gpgconf.conf</i>’). Note: This is a legacy mechanism. Please use global configuration files instead.  </dd> 
<dt><b>--list-dirs [<i>names</i>]</b></dt> 
 
<dt><b>-L</b></dt> 
<dd>Lists the directories used by <b>gpgconf</b>. One directory is listed per line, and each line consists of a colon-separated list where the first field names the directory type (for example <b>sysconfdir</b>) and the second field contains the percent-escaped directory. Although they are not directories, the socket file names used by <b>gpg-agent</b> and <b>dirmngr</b> are printed as well. Note that the socket file names and the <b>homedir</b> lines are the default names and they may be overridden by command line switches. If <i>names</i> are given only the directories or file names specified by the list names are printed without any escaping.  </dd> 
<dt><b>--list-config [<i>filename</i>]</b></dt> 
<dd>List the global configuration file in a colon separated format. If <i>filename</i> is given, check that file instead.  </dd> 
<dt><b>--check-config [<i>filename</i>]</b></dt> 
<dd>Run a syntax check on the global configuration file. If <i>filename</i> is given, check that file instead.   </dd> 
<dt><b>--query-swdb <i>package_name</i> [<i>version_string</i>]</b></dt> 
<dd>Returns the current version for <i>package_name</i> and if <i>version_string</i> is given also an indicator on whether an update is available. The actual file with the software version is automatically downloaded and checked by <b>dirmngr</b>. <b>dirmngr</b> uses a thresholds to avoid download the file too often and it does this by default only if it can be done via Tor. To force an update of that file this command can be used:  </dd>
</dl> <pre>       gpg-connect-agent --dirmngr 'loadswdb --force' /bye</pre> 
<dl> 
<dt><b>--reload [<i>component</i>]</b></dt> 
 
<dt><b>-R</b></dt> 
<dd>Reload all or the given component. This is basically the same as sending a SIGHUP to the component. Components which don't support reloading are ignored. Without <i>component</i> or by using &quot;all&quot; for <i>component</i> all components which are daemons are reloaded.  </dd> 
<dt><b>--launch [<i>component</i>]</b></dt> 
<dd>If the <i>component</i> is not already running, start it. <b>component</b> must be a daemon. This is in general not required because the system starts these daemons as needed. However, external software making direct use of <b>gpg-agent</b> or <b>dirmngr</b> may use this command to ensure that they are started. Using &quot;all&quot; for <i>component</i> launches all components which are daemons.  </dd> 
<dt><b>--kill [<i>component</i>]</b></dt> 
 
<dt><b>-K</b></dt> 
<dd>Kill the given component that runs as a daemon, including <b>gpg-agent</b>, <b>dirmngr</b>, and <b>scdaemon</b>. A <b>component</b> which does not run as a daemon will be ignored. Using &quot;all&quot; for <i>component</i> kills all components running as daemons. Note that as of now reload and kill have the same effect for <b>scdaemon</b>.  </dd> 
<dt><b>--create-socketdir</b></dt> 
<dd>Create a directory for sockets below /run/user or /var/run/user. This is command is only required if a non default home directory is used and the /run based sockets shall be used. For the default home directory GnuPG creates a directory on the fly.  </dd> 
<dt><b>--remove-socketdir</b></dt> 
<dd>Remove a directory created with command <b>--create-socketdir</b>.  </dd> 
<dt><b>--unlock <i>name</i></b></dt> 
 
<dt><b>--lock <i>name</i></b></dt> 
<dd>Remove a stale lock file hold for ‘<i>file</i>’. The file is expected in the current GnuPG home directory. This command is usually not required because GnuPG is able to detect and remove stale lock files. Before using the command make sure that the file protected by the lock file is actually not in use. The lock command may be used to lock an accidentally removed lock file. Note that the commands have no effect on Windows because the mere existence of a lock file does not mean that the lock is active.  </dd>
</dl>

 <h2>OPTIONS</h2>
<p>The following options may be used:</p>

<dl> 
<dt><b>-o <i>file</i></b></dt> 
 
<dt><b>--output <i>file</i></b></dt> 
<dd>Write output to <i>file</i>. Default is to write to stdout.  </dd> 
<dt><b>-v</b></dt> 
 
<dt><b>--verbose</b></dt> 
<dd>Outputs additional information while running. Specifically, this extends numerical field values by human-readable descriptions.  </dd> 
<dt><b>-q</b></dt> 
 
<dt><b>--quiet</b></dt> 
<dd>Try to be as quiet as possible.  </dd> 
<dt><b>--homedir <i>dir</i></b></dt> 
<dd>Set the name of the home directory to <i>dir</i>. If this option is not used, the home directory defaults to ‘<i>~/.gnupg</i>’. It is only recognized when given on the command line. It also overrides any home directory stated through the environment variable ‘<i>GNUPGHOME</i>’ or (on Windows systems) by means of the Registry entry <i>HKCU\Software\GNU\GnuPG:HomeDir</i>. <p>On Windows systems it is possible to install GnuPG as a portable application. In this case only this command line option is considered, all other ways to set a home directory are ignored.</p>  </dd> 
<dt><b>--chuid <i>uid</i></b></dt> 
<dd>Change the current user to <i>uid</i> which may either be a number or a name. This can be used from the root account to get information on the GnuPG environment of the specified user or to start or kill daemons. If <i>uid</i> is not the current UID a standard PATH is set and the envvar GNUPGHOME is unset. To override the latter the option <b>--homedir</b> can be used. This option has currently no effect on Windows.  </dd> 
<dt><b>-n</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>Do not actually change anything. This is currently only implemented for <b>--change-options</b> and can be used for testing purposes.  </dd> 
<dt><b>-r</b></dt> 
 
<dt><b>--runtime</b></dt> 
<dd>Only used together with <b>--change-options</b>. If one of the modified options can be changed in a running daemon process, signal the running daemon to ask it to reparse its configuration file after changing. <p>This means that the changes will take effect at run-time, as far as this is possible. Otherwise, they will take effect at the next start of the respective backend programs.</p>  </dd> 
<dt><b>--status-fd <i>n</i></b></dt> 
<dd>Write special status strings to the file descriptor <i>n</i>. This program returns the status messages SUCCESS or FAILURE which are helpful when the caller uses a double fork approach and can't easily get the return code of the process.  </dd>
</dl> <h2>USAGE</h2>
<p>The command <b>--list-components</b> will list all components that can be configured with <b>gpgconf</b>. Usually, one component will correspond to one GnuPG-related program and contain the options of that program's configuration file that can be modified using <b>gpgconf</b>. However, this is not necessarily the case. A component might also be a group of selected options from several programs, or contain entirely virtual options that have a special effect rather than changing exactly one option in one configuration file.</p>
<p>A component is a set of configuration options that semantically belong together. Furthermore, several changes to a component can be made in an atomic way with a single operation. The GUI could for example provide a menu with one entry for each component, or a window with one tabulator sheet per component.</p>
<p>The command <b>--list-components</b> lists all available components, one per line. The format of each line is:</p>
<p><b></b><i>name</i><b>:</b><i>description</i><b>:</b><i>pgmname</i><b>:</b><i></i></p>

<dl> 
<dt><b>name</b></dt> 
<dd>This field contains a name tag of the component. The name tag is used to specify the component in all communication with <b>gpgconf</b>. The name tag is to be used <i>verbatim</i>. It is thus not in any escaped format.  </dd> 
<dt><b>description</b></dt> 
<dd>The <i>string</i> in this field contains a human-readable description of the component. It can be displayed to the user of the GUI for informational purposes. It is <i>percent-escaped</i> and <i>localized</i>.  </dd> 
<dt><b>pgmname</b></dt> 
<dd>The <i>string</i> in this field contains the absolute name of the program's file. It can be used to unambiguously invoke that program. It is <i>percent-escaped</i>.</dd>
</dl>
<p>Example:</p> <pre>$ gpgconf --list-components
gpg:GPG for OpenPGP:/usr/local/bin/gpg2:
gpg-agent:GPG Agent:/usr/local/bin/gpg-agent:
scdaemon:Smartcard Daemon:/usr/local/bin/scdaemon:
gpgsm:GPG for S/MIME:/usr/local/bin/gpgsm:
dirmngr:Directory Manager:/usr/local/bin/dirmngr:</pre> 

 <h3>Checking programs</h3>
<p> </p>
<p>The command <b>--check-programs</b> is similar to <b>--list-components</b> but works on backend programs and not on components. It runs each program to test whether it is installed and runnable. This also includes a syntax check of all config file options of the program.</p>
<p>The command <b>--check-programs</b> lists all available programs, one per line. The format of each line is:</p>
<p><b></b><i>name</i><b>:</b><i>description</i><b>:</b><i>pgmname</i><b>:</b><i>avail</i><b>:</b><i>okay</i><b>:</b><i>cfgfile</i><b>:</b><i>line</i><b>:</b><i>error</i><b>:</b><i></i></p>

<dl> 
<dt><b>name</b></dt> 
<dd>This field contains a name tag of the program which is identical to the name of the component. The name tag is to be used <i>verbatim</i>. It is thus not in any escaped format. This field may be empty to indicate a continuation of error descriptions for the last name. The description and pgmname fields are then also empty.  </dd> 
<dt><b>description</b></dt> 
<dd>The <i>string</i> in this field contains a human-readable description of the component. It can be displayed to the user of the GUI for informational purposes. It is <i>percent-escaped</i> and <i>localized</i>.  </dd> 
<dt><b>pgmname</b></dt> 
<dd>The <i>string</i> in this field contains the absolute name of the program's file. It can be used to unambiguously invoke that program. It is <i>percent-escaped</i>.  </dd> 
<dt><b>avail</b></dt> 
<dd>The <i>boolean value</i> in this field indicates whether the program is installed and runnable.  </dd> 
<dt><b>okay</b></dt> 
<dd>The <i>boolean value</i> in this field indicates whether the program's config file is syntactically okay.  </dd> 
<dt><b>cfgfile</b></dt> 
<dd>If an error occurred in the configuration file (as indicated by a false value in the field <b>okay</b>), this field has the name of the failing configuration file. It is <i>percent-escaped</i>.  </dd> 
<dt><b>line</b></dt> 
<dd>If an error occurred in the configuration file, this field has the line number of the failing statement in the configuration file. It is an <i>unsigned number</i>.  </dd> 
<dt><b>error</b></dt> 
<dd>If an error occurred in the configuration file, this field has the error text of the failing statement in the configuration file. It is <i>percent-escaped</i> and <i>localized</i>.  </dd>
</dl>

<p>In the following example the <b>dirmngr</b> is not runnable and the configuration file of <b>scdaemon</b> is not okay.</p>
 <pre>$ gpgconf --check-programs
gpg:GPG for OpenPGP:/usr/local/bin/gpg2:1:1:
gpg-agent:GPG Agent:/usr/local/bin/gpg-agent:1:1:
scdaemon:Smartcard Daemon:/usr/local/bin/scdaemon:1:0:
gpgsm:GPG for S/MIME:/usr/local/bin/gpgsm:1:1:
dirmngr:Directory Manager:/usr/local/bin/dirmngr:0:0:</pre> 
<p>The command configuration file in the same manner as <b>--check-programs</b>, but only for the component <i>component</i>.</p>

 <h3>Listing options</h3>
<p> </p>
<p>Every component contains one or more options. Options may be gathered into option groups to allow the GUI to give visual hints to the user about which options are related.</p>
<p>The command <b></b> lists all options (and the groups they belong to) in the component <i>component</i>, one per line. <i>component</i> must be the string in the field <i>name</i> in the output of the <b>--list-components</b> command.</p>
<p>There is one line for each option and each group. First come all options that are not in any group. Then comes a line describing a group. Then come all options that belong into each group. Then comes the next group and so on. There does not need to be any group (and in this case the output will stop after the last non-grouped option).</p>
<p>The format of each line is:</p>
<p><b></b><i>name</i><b>:</b><i>flags</i><b>:</b><i>level</i><b>:</b><i>description</i><b>:</b><i>type</i><b>:</b><i>alt-type</i><b>:</b><i>argname</i><b>:</b><i>default</i><b>:</b><i>argdef</i><b>:</b><i>value</i><b></b><i></i></p>

<dl> 
<dt><b>name</b></dt> 
<dd>This field contains a name tag for the group or option. The name tag is used to specify the group or option in all communication with <b>gpgconf</b>. The name tag is to be used <i>verbatim</i>. It is thus not in any escaped format.  </dd> 
<dt><b>flags</b></dt> 
<dd>The flags field contains an <i>unsigned number</i>. Its value is the OR-wise combination of the following flag values:  </dd>
</dl> <dl> 
<dt><b>group (1)</b></dt> 
<dd>If this flag is set, this is a line describing a group and not an option.</dd>
</dl> <p>The following flag values are only defined for options (that is, if the <b>group</b> flag is not used).</p>
 <dl> 
<dt><b>optional arg (2)</b></dt> 
<dd>If this flag is set, the argument is optional. This is never set for <i>type</i> <b>0</b> (none) options.  </dd> 
<dt><b>list (4)</b></dt> 
<dd>If this flag is set, the option can be given multiple times.  </dd> 
<dt><b>runtime (8)</b></dt> 
<dd>If this flag is set, the option can be changed at runtime.  </dd> 
<dt><b>default (16)</b></dt> 
<dd>If this flag is set, a default value is available.  </dd> 
<dt><b>default desc (32)</b></dt> 
<dd>If this flag is set, a (runtime) default is available. This and the <b>default</b> flag are mutually exclusive.  </dd> 
<dt><b>no arg desc (64)</b></dt> 
<dd>If this flag is set, and the <b>optional arg</b> flag is set, then the option has a special meaning if no argument is given.  </dd> 
<dt><b>no change (128)</b></dt> 
<dd>If this flag is set, <b>gpgconf</b> ignores requests to change the value. GUI frontends should grey out this option. Note, that manual changes of the configuration files are still possible.</dd>
</dl> 
<dl> 
<dt><b>level</b></dt> 
<dd>This field is defined for options and for groups. It contains an <i>unsigned number</i> that specifies the expert level under which this group or option should be displayed. The following expert levels are defined for options (they have analogous meaning for groups):  </dd>
</dl> <dl> 
<dt><b>basic (0)</b></dt> 
<dd>This option should always be offered to the user.  </dd> 
<dt><b>advanced (1)</b></dt> 
<dd>This option may be offered to advanced users.  </dd> 
<dt><b>expert (2)</b></dt> 
<dd>This option should only be offered to expert users.  </dd> 
<dt><b>invisible (3)</b></dt> 
<dd>This option should normally never be displayed, not even to expert users.  </dd> 
<dt><b>internal (4)</b></dt> 
<dd>This option is for internal use only. Ignore it.</dd>
</dl> <p>The level of a group will always be the lowest level of all options it contains.</p>

<dl> 
<dt><b>description</b></dt> 
<dd>This field is defined for options and groups. The <i>string</i> in this field contains a human-readable description of the option or group. It can be displayed to the user of the GUI for informational purposes. It is <i>percent-escaped</i> and <i>localized</i>.  </dd> 
<dt><b>type</b></dt> 
<dd>This field is only defined for options. It contains an <i>unsigned</i> <i>number</i> that specifies the type of the option's argument, if any. The following types are defined: <p>Basic types:</p>  </dd>
</dl> <dl> 
<dt><b>none (0)</b></dt> 
<dd>No argument allowed.  </dd> 
<dt><b>string (1)</b></dt> 
<dd>An <i>unformatted string</i>.  </dd> 
<dt><b>int32 (2)</b></dt> 
<dd>A <i>signed number</i>.  </dd> 
<dt><b>uint32 (3)</b></dt> 
<dd>An <i>unsigned number</i>.</dd>
</dl> <p>Complex types:</p>
 <dl> 
<dt><b>pathname (32)</b></dt> 
<dd>A <i>string</i> that describes the pathname of a file. The file does not necessarily need to exist.  </dd> 
<dt><b>ldap server (33)</b></dt> 
<dd>A <i>string</i> that describes an LDAP server in the format: <p><b></b><i>hostname</i><b>:</b><i>port</i><b>:</b><i>username</i><b>:</b><i>password</i><b>:</b><i>base_dn</i><b></b><i></i></p>  </dd> 
<dt><b>key fingerprint (34)</b></dt> 
<dd>A <i>string</i> with a 40 digit fingerprint specifying a certificate.  </dd> 
<dt><b>pub key (35)</b></dt> 
<dd>A <i>string</i> that describes a certificate by user ID, key ID or fingerprint.  </dd> 
<dt><b>sec key (36)</b></dt> 
<dd>A <i>string</i> that describes a certificate with a key by user ID, key ID or fingerprint.  </dd> 
<dt><b>alias list (37)</b></dt> 
<dd>A <i>string</i> that describes an alias list, like the one used with gpg's group option. The list consists of a key, an equal sign and space separated values.</dd>
</dl> <p>More types will be added in the future. Please see the <i>alt-type</i> field for information on how to cope with unknown types.</p>

<dl> 
<dt><b>alt-type</b></dt> 
<dd>This field is identical to <i>type</i>, except that only the types <b>0</b> to <b>31</b> are allowed. The GUI is expected to present the user the option in the format specified by <i>type</i>. But if the argument type <i>type</i> is not supported by the GUI, it can still display the option in the more generic basic type <i>alt-type</i>. The GUI must support all the defined basic types to be able to display all options. More basic types may be added in future versions. If the GUI encounters a basic type it doesn't support, it should report an error and abort the operation.  </dd> 
<dt><b>argname</b></dt> 
<dd>This field is only defined for options with an argument type <i>type</i> that is not <b>0</b>. In this case it may contain a <i>percent-escaped</i> and <i>localized string</i> that gives a short name for the argument. The field may also be empty, though, in which case a short name is not known.  </dd> 
<dt><b>default</b></dt> 
<dd>This field is defined only for options for which the <b>default</b> or <b>default desc</b> flag is set. If the <b>default</b> flag is set, its format is that of an <i>option argument</i> (see: [Format conventions], for details). If the default value is empty, then no default is known. Otherwise, the value specifies the default value for this option. If the <b>default desc</b> flag is set, the field is either empty or contains a description of the effect if the option is not given.  </dd> 
<dt><b>argdef</b></dt> 
<dd>This field is defined only for options for which the <b>optional</b> <b>arg</b> flag is set. If the <b>no arg desc</b> flag is not set, its format is that of an <i>option argument</i> (see: [Format conventions], for details). If the default value is empty, then no default is known. Otherwise, the value specifies the default argument for this option. If the <b>no arg desc</b> flag is set, the field is either empty or contains a description of the effect of this option if no argument is given.  </dd> 
<dt><b>value</b></dt> 
<dd>This field is defined only for options. Its format is that of an <i>option argument</i>. If it is empty, then the option is not explicitly set in the current configuration, and the default applies (if any). Otherwise, it contains the current value of the option. Note that this field is also meaningful if the option itself does not take a real argument (in this case, it contains the number of times the option appears).</dd>
</dl>

 <h3>Changing options</h3>
<p> </p>
<p>The command to change the options of the component <i>component</i> to the specified values. <i>component</i> must be the string in the field <i>name</i> in the output of the <b>--list-components</b> command. You have to provide the options that shall be changed in the following format on standard input:</p>
<p><b></b><i>name</i><b>:</b><i>flags</i><b>:</b><i>new-value</i><b></b><i></i></p>

<dl> 
<dt><b>name</b></dt> 
<dd>This is the name of the option to change. <i>name</i> must be the string in the field <i>name</i> in the output of the <b>--list-options</b> command.  </dd> 
<dt><b>flags</b></dt> 
<dd>The flags field contains an <i>unsigned number</i>. Its value is the OR-wise combination of the following flag values:  </dd>
</dl> <dl> 
<dt><b>default (16)</b></dt> 
<dd>If this flag is set, the option is deleted and the default value is used instead (if applicable).</dd>
</dl> 
<dl> 
<dt><b>new-value</b></dt> 
<dd>The new value for the option. This field is only defined if the <b>default</b> flag is not set. The format is that of an <i>option</i> <i>argument</i>. If it is empty (or the field is omitted), the default argument is used (only allowed if the argument is optional for this option). Otherwise, the option will be set to the specified value.</dd>
</dl>

<p>The output of the command is the same as that of <b>--check-options</b> for the modified configuration file.</p>
<p>Examples:</p>
<p>To set the force option, which is of basic type <b>none (0)</b>:</p>
 <pre>$ echo 'force:0:1' | gpgconf --change-options dirmngr</pre> <p>To delete the force option:</p>
 <pre>$ echo 'force:16:' | gpgconf --change-options dirmngr</pre> <p>The <b>--runtime</b> option can influence when the changes take effect.</p>

 <h3>Listing global options</h3>
<p> </p>
<p>Some legacy applications look at the global configuration file for the gpgconf tool itself; this is the file ‘<i>gpgconf.conf</i>’. Modern applications should not use it but use per component global configuration files which are more flexible than the ‘<i>gpgconf.conf</i>’. Using both files is not suggested.</p>
<p>The colon separated listing format is record oriented and uses the first field to identify the record type:</p>

<dl> 
<dt><b>k</b></dt> 
<dd>This describes a key record to start the definition of a new ruleset for a user/group. The format of a key record is: <p> <br/> <b>k:</b><i>user</i><b>:</b><i>group</i><b>:</b><i></i></p>  </dd>
</dl> <dl> 
<dt><b>user</b></dt> 
<dd>This is the user field of the key. It is percent escaped. See the definition of the gpgconf.conf format for details.  </dd> 
<dt><b>group</b></dt> 
<dd>This is the group field of the key. It is percent escaped.</dd>
</dl> 
<dl> 
<dt><b>r</b></dt> 
<dd>This describes a rule record. All rule records up to the next key record make up a rule set for that key. The format of a rule record is: <p> <br/> <b>r:::</b><i>component</i><b>:</b><i>option</i><b>:</b><i>flag</i><b>:</b><i>value</i><b>:</b><i></i></p>  </dd>
</dl> <dl> 
<dt><b>component</b></dt> 
<dd>This is the component part of a rule. It is a plain string.  </dd> 
<dt><b>option</b></dt> 
<dd>This is the option part of a rule. It is a plain string.  </dd> 
<dt><b>flag</b></dt> 
<dd>This is the flags part of a rule. There may be only one flag per rule but by using the same component and option, several flags may be assigned to an option. It is a plain string.  </dd> 
<dt><b>value</b></dt> 
<dd>This is the optional value for the option. It is a percent escaped string with a single quotation mark to indicate a string. The quotation mark is only required to distinguish between no value specified and an empty string.</dd>
</dl> 

<p>Unknown record types should be ignored. Note that there is intentionally no feature to change the global option file through <b>gpgconf</b>.</p>

 <h3>Get and compare software versions.</h3>
<p> </p>
<p>The GnuPG Project operates a server to query the current versions of software packages related to GnuPG. <b>gpgconf</b> can be used to access this online database. To allow for offline operations, this feature works by having <b>dirmngr</b> download a file from <b>https://versions.gnupg.org</b>, checking the signature of that file and storing the file in the GnuPG home directory. If <b>gpgconf</b> is used and <b>dirmngr</b> is running, it may ask <b>dirmngr</b> to refresh that file before itself uses the file.</p>
<p>The command <b>--query-swdb</b> returns information for the given package in a colon delimited format:</p>

<dl> 
<dt><b>name</b></dt> 
<dd>This is the name of the package as requested. Note that &quot;gnupg&quot; is a special name which is replaced by the actual package implementing this version of GnuPG. For this name it is also not required to specify a version because <b>gpgconf</b> takes its own version in this case.  </dd> 
<dt><b>iversion</b></dt> 
<dd>The currently installed version or an empty string. The value is taken from the command line argument but may be provided by gpg if not given.  </dd> 
<dt><b>status</b></dt> 
<dd>The status of the software package according to this table:</dd>
</dl> <dl> 
<dt><b>-</b></dt> 
<dd>No information available. This is either because no current version has been specified or due to an error.</dd> 
<dt><b>?</b></dt> 
<dd>The given name is not known in the online database.</dd> 
<dt><b>u</b></dt> 
<dd>An update of the software is available.</dd> 
<dt><b>c</b></dt> 
<dd>The installed version of the software is current.</dd> 
<dt><b>n</b></dt> 
<dd>The installed version is already newer than the released version.</dd>
</dl> 
<dl> 
<dt><b>urgency</b></dt> 
<dd>If the value (the empty string should be considered as zero) is greater than zero an important update is available.  </dd> 
<dt><b>error</b></dt> 
<dd>This returns an <b>gpg-error</b> error code to distinguish between various failure modes.  </dd> 
<dt><b>filedate</b></dt> 
<dd>This gives the date of the file with the version numbers in standard ISO format (<b>yyyymmddThhmmss</b>). The date has been extracted by <b>dirmngr</b> from the signature of the file.  </dd> 
<dt><b>verified</b></dt> 
<dd>This gives the date in ISO format the file was downloaded. This value can be used to evaluate the freshness of the information.  </dd> 
<dt><b>version</b></dt> 
<dd>This returns the version string for the requested software from the file.  </dd> 
<dt><b>reldate</b></dt> 
<dd>This returns the release date in ISO format.  </dd> 
<dt><b>size</b></dt> 
<dd>This returns the size of the package as decimal number of bytes.  </dd> 
<dt><b>hash</b></dt> 
<dd>This returns a hexified SHA-2 hash of the package.  </dd>
</dl>

<p>More fields may be added in future to the output.</p>

 <h2>FILES</h2>
<dl> 
<dt><b>gpgconf.ctl</b></dt> 
<dd>Under Unix ‘<i>gpgconf.ctl</i>’ may be used to change some of the <br/> compiled in directories where the GnuPG components are expected. This <br/> file is expected in the same directory as ‘<i>gpgconf</i>’. The <br/> physical installation directories are evaluated and no symlinks. <br/> Blank lines and lines starting with pound sign are ignored in the <br/> file. The keywords must be followed by optional white space, an equal <br/> sign, optional white space, and the value. Environment variables are <br/> substituted in standard shell manner, the final value must start with <br/> a slash, trailing slashes are stripped. Valid keywords are <br/> <b>rootdir</b>, <b>sysconfdir</b>, <b>socketdir</b>, and <br/> <b>.enable</b>. No errors are printed for unknown keywords. The <br/> <b>.enable</b> keyword is special: if the keyword is used and its <br/> value evaluates to true the entire file is ignored. <p> <br/> Under Windows this file is used to install GnuPG as a portable <br/> application. An empty file named ‘<i>gpgconf.ctl</i>’ is expected in <br/> the same directory as the tool ‘<i>gpgconf.exe</i>’. The root of the <br/> installation is then that directory; or, if ‘<i>gpgconf.exe</i>’ has <br/> been installed directly below a directory named ‘<i>bin</i>’, its parent <br/> directory. You also need to make sure that the following directories <br/> exist and are writable: ‘<i>ROOT/home</i>’ for the GnuPG home and <br/> ‘<i>ROOT/var/cache/gnupg</i>’ for internal cache files.</p>   </dd> 
<dt><b>/etc/gnupg/gpgconf.conf</b></dt> 
<dd>If this file exists, it is processed as a global configuration file. <br/> This is a legacy mechanism which should not be used together with <br/> the modern global per component configuration files. A commented <br/> example can be found in the ‘<i>examples</i>’ directory of the <br/> distribution.  </dd> 
<dt><b><i>GNUPGHOME</i>/swdb.lst</b></dt> 
<dd>A file with current software versions. <b>dirmngr</b> creates <br/> this file on demand from an online resource.  </dd>
</dl>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpg/">gpg</a></b>(1), <b><a href="/docs/linux/man/1-gpgsm/">gpgsm</a></b>(1), <b><a href="/docs/linux/man/1-gpg-agent/">gpg-agent</a></b>(1), <b><a href="/docs/linux/man/1-scdaemon/">scdaemon</a></b>(1), <b><a href="/docs/linux/man/1-dirmngr/">dirmngr</a></b>(1)</p>
<p>The full documentation for this tool is maintained as a Texinfo manual. If GnuPG and the info program are properly installed at your site, the command</p>
 <pre>info gnupg</pre> <p>should give you access to the complete manual including a menu structure and an index.</p>
