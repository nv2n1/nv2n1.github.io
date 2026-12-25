---
title: "addgroup(8)"
name: "addgroup"
section: "8"
letter: "a"
url: "/docs/linux/man/8-addgroup/"
description: "adduser, addgroup – add or manipulate users or groups"
---

<p>adduser, addgroup – add or manipulate users or groups</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>adduser</code></td> <td>[<b>--add-extra-groups</b>] [<b>--allow-all-names</b>] [<b>--allow-bad-names</b>] [<b>--comment</b> <i>comment</i>] [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--disabled-login</b>] [<b>--disabled-password</b>] [<b>--encrypt-home</b>] [<b>--firstgid</b> <i>id</i>] [<b>--firstuid</b> <i>id</i>] [<b>--force-home</b>] [<b>--gid</b> <i>id</i>] [<b>--home</b> <i>dir</i>] [<b>--ingroup</b> <i>group</i>] [<b>--lastgid</b> <i>id</i>] [<b>--lastuid</b> <i>id</i>] [<b>--no-create-home</b>] [<b>--no-copy-skel</b>] [<b>--shell</b> <i>shell</i>] [<b>--quiet</b>] [<b>--uid</b> <i>id</i>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>user</b></td> </tr>
</table><table> <tr> <td><code>adduser</code></td> <td><b>--system</b> [<b>--comment</b> <i>comment</i>] [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--gid</b> <i>id</i>] [<b>--group</b>] [<b>--home</b> <i>dir</i>] [<b>--ingroup</b> <i>group</i>] [<b>--no-create-home</b>] [<b>--no-copy-skel</b>] [<b>--shell</b> <i>shell</i>] [<b>--uid</b> <i>id</i>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>user</b></td> </tr>
</table><table> <tr> <td><code>adduser</code></td> <td><b>--unlock</b> [<b>--system</b>] <b>user</b></td> </tr>
</table><table> <tr> <td><code>adduser</code></td> <td><b>--group</b> [<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--firstgid</b> <i>id</i>] [<b>--gid</b> <i>ID</i>] [<b>--lastgid</b> <i>id</i>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>group</b></td> </tr>
</table><table> <tr> <td><code>addgroup</code></td> <td>[<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--firstgid</b> <i>id</i>] [<b>--gid</b> <i>ID</i>] [<b>--lastgid</b> <i>id</i>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>group</b></td> </tr>
</table><table> <tr> <td><code>addgroup</code></td> <td><b>--system</b> [<b>--gid</b> <i>id</i>] [<b>--conf</b> <i>file</i>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>group</b></td> </tr>
</table><table> <tr> <td><code>adduser</code></td> <td>[<b>--conf</b> <i>file</i>] [<b>--debug</b>] [<b>--quiet</b>] [<b>--verbose</b>] [<b>--stdoutmsglevel</b> <i>prio</i>] [<b>--stderrmsglevel</b> <i>prio</i>] [<b>--logmsglevel</b> <i>prio</i>] <b>user</b> <b>group</b></td> </tr>
</table><table> <tr> <td><code>adduser</code></td> <td><b>--help</b></td> </tr>
</table><table> <tr> <td><code>adduser</code></td> <td><b>--version</b></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>adduser</b> and <b>addgroup</b> add users and groups to the system according to command line options and configuration information in <i>/etc/adduser.conf</i>. They are more Debian specific front ends to the <b>useradd</b>, <b>groupadd</b> and <b>usermod</b> programs, which are more distribution agnostic. <b>adduser</b> and <b>addgroup</b> by default choose Debian policy conformant UID and GID values, create a home directory with skeletal configuration, run a custom script, and have other features.</p>
<p><b>adduser</b> and <b>addgroup</b> are intended as a policy layer, making it easier for package maintainers and local administrators to create local system accounts in the way Debian expects them to be created, taking the burden to adapt to the probably changing specifications of Debian policy. <b>adduser --system</b> takes special attention on just needing a single call in the package maintainer scripts without any conditional wrappers, error suppression or other scaffolding.</p>
<p><b>adduser</b> honors the distinction between <i>dynamically allocated system users and groups</i> and <i>dynamically allocated user accounts</i> that is documented in Debian Policy, Chapter 9.2.2.</p>
<p>For a full list and explanations of all options, see the OPTIONS section.</p>
<p><b>adduser</b> and <b>addgroup</b> can be run in one of five modes:</p> <h3>Add a regular (non-system) user</h3>
<p>If called with one non-option argument and without the <b>--system</b> or <b>--group</b> options, <b>adduser</b> will add a regular user, that means a <i>dynamically allocated user account</i> in the sense of Debian Policy. This is commonly referred to in <b>adduser</b> as a <i>non-system user.</i></p>
<p>If <b>adduser</b> is called with the <b>--unlock</b> option, it will search for an existing account, and ensure it is unlocked. If the user is not found, <b>adduser</b> will return an error. See <b>Unlock an account</b> below for more details.</p>
<p><b>adduser</b> will choose the first available UID from the range specified by <b>FIRST_UID</b> and <b>LAST_UID</b> in the configuration file. The range may be overridden with the <b>--firstuid</b> and <b>--lastuid</b> options. Finally, the UID can be set fully manually with the <b>--uid</b> option.</p>
<p>By default, each user is given a corresponding group with the same name. This is commonly called <i>Usergroups</i> and allows group writable directories to be easily maintained by placing the appropriate users in the new group, setting the set-group-ID bit in the directory, and ensuring that all users use a umask of 002.</p>
<p>For a usergroup, <b>adduser</b> will choose the first available GID from the range specified by <b>FIRST_GID</b> and <b>LAST_GID</b> in the configuration file. The range may be overridden with the <b>--firstgid</b> and <b>--lastgid</b> options. Finally, the GID can be set fully manually with the <b>--gid</b> option.</p>
<p>The interaction between <b>USERS_GID</b>, <b>USERS_GROUP</b>, and <b>USERGROUPS</b> is explained in detail in <b>adduser.conf</b>(5).</p>
<p>The new user's primary group can also be overridden from the command line with the <b>--gid</b> or <b>--ingroup</b> options to set the group by id or name, respectively. Also, users can be added to one or more supplemental groups defined as <b>EXTRA_GROUPS</b> either by setting <b>ADD_EXTRA_GROUPS</b> to 1 in the configuration file, or by passing <b>--add-extra-groups</b> on the command line.</p>
<p><b>adduser</b> will copy files from <i>/etc/skel</i> into the home directory and prompt for the comment field and a password if those functions have not been turned off / overridden from the command line.</p>
<p>UID, comment, home directory and shell might be pre-determined with the <b>UID_POOL</b> and <b>GID_POOL</b> option, documented in <b>adduser.conf</b>(5).</p>
<p>To set up an encrypted home directory for the new user, add the <b>--encrypt-home</b> option. For more information, refer to the -b option of <b>ecryptfs-setup-private(1).</b></p>
 <h3>Add a system user</h3>
<p>If called with one non-option argument and the <b>--system</b> option, <b>adduser</b> will add a <i>dynamically allocated system user,</i> often abbreviated as <i>system user</i> in the context of the <b>adduser</b> package.</p>
<p>If the user already exists and is a system account, then <b>adduser</b> will ensure the account is unlocked and return successfully. See <b>Unlock a user account</b> below.</p>
<p><b>adduser</b> will choose the first available UID from the range specified by <b>FIRST_SYSTEM_UID</b> and <b>LAST_SYSTEM_UID</b> in the configuration file. This can be overridden with the <b>--uid</b> option.</p>
<p>By default, system users are assigned <b>nogroup</b> as primary group. To assign an already existing group as primary group, use the <b>--gid</b> or <b>--ingroup</b> options. If the <b>--group</b> option is given and the identically named group does not already exist, it is created with the same ID.</p>
<p>If no home directory is specified, the default home directory for a new system user is <i>/nonexistent</i>. This directory should never exist on any Debian system, and <b>adduser</b> will never create it automatically.</p>
<p>If a home directory is specified with the <b>--home</b> option, and the directory does already exist (for example, if the package ships with files in that directory), <b>adduser</b> silently does not set the owner of the directory to the newly created user. Setting the owner might override a decision of the local admin, and reporting the fact would break <b>adduser</b>'s silence during package installation. If you use <b>adduser --home</b> in your package's maintainer scripts, you might want to issue an explicit recursive <b>chown</b> for the home directory after the call to <b>adduser</b>.</p>
<p>Unless a shell is explicitly set with the <b>--shell</b> option, the new system user will have the shell set to <i>/usr/sbin/nologin</i>. <b>adduser --system</b> does not set a password for the new account. It is an error if <b>adduser --system</b> is called for an account that has a password. Skeletal configuration files are not copied.</p>
<p>Other options will behave as for the creation of a regular user. The files referenced by <b>UID_POOL</b> and <b>GID_POOL</b> are also honored.</p>
 <h3>Unlock a user account</h3>
<p>If called with the <b>--unlock</b> option, <b>adduser</b> will unlock an existing, previously locked account. If found, the user's password will be re-enabled, and expiry restrictions will be removed. Any previous expiry settings will have to be added manually after unlocking the account.</p>
 <h3>Add a group</h3>
<p>If <b>adduser</b> is called with the <b>--group</b> option and without the <b>--system</b> option, or <b>addgroup</b> is called respectively, a user group will be added.</p>
<p>A <i>dynamically allocated system group,</i> often abbreviated as <i>system group</i> in the context of the <b>adduser</b> package, will be created if <b>adduser --group</b> or <b>addgroup</b> are called with the <b>--system</b> option.</p>
<p>A GID will be chosen from the respective range specified for GIDs in the configuration file (<b>FIRST_GID</b>, <b>LAST_GID</b>, <b>FIRST_SYSTEM_GID</b>, <b>LAST_SYSTEM_GID</b>). To override that mechanism, you can give the GID using the <b>--gid</b> option.</p>
<p>For non-system groups, the range specified in the configuration file may be overridden with the <b>--firstgid</b> and <b>--lastgid</b> options.</p>
<p>The group is created with no members.</p>
 <h3>Add an existing user to an existing group</h3>
<p>If called with two non-option arguments, <b>adduser</b> will add an existing user to an existing group.</p>
 <h2>OPTIONS</h2>
<p>Different modes of <b>adduser</b> allow different options. If no valid modes are listed for a option, it is accepted in all modes.</p>
<p>Short versions for certain options may exist for historical reasons. They are going to stay supported, but are removed from the documentation. Users are advised to migrate to the long version of options.</p>
<dl> 
<dt><b>--add-extra-groups</b></dt> 
<dd>Add new user to extra groups defined in the configuration files' <b>EXTRA_GROUPS</b> setting. The old spelling <b>--add_extra_groups</b> is deprecated and will be supported in Debian bookworm only. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--allow-all-names</b></dt> 
<dd>Allow any user- and groupname which is supported by the underlying <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8). See VALID NAMES below. Valid modes: <b>adduser</b>, <b>adduser --system</b>, <b>addgroup</b>, <b>addgroup --system</b>.</dd> 
<dt><b>--allow-bad-names</b></dt> 
<dd>Disable <b>NAME_REGEX</b> and <b>SYS_NAME_REGEX</b> check of names. Only a weaker check for validity of the name is applied. See VALID NAMES below. Valid modes: <b>adduser</b>, <b>adduser --system</b>, <b>addgroup</b>, <b>addgroup --system</b>.</dd> 
<dt><b>--comment</b><i> comment</i></dt> 
<dd>Set the comment field for the new entry generated. <b>adduser</b> will not ask for the information if this option is given. This field is also known under the name GECOS field and contains information that is used by the <b><a href="/docs/linux/man/1-finger/">finger</a></b>(1) command. This used to be the <b>--gecos</b> option, which is deprecated and will be removed after Debian bookworm. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--conf</b><i> file</i></dt> 
<dd>Use <i>file</i> instead of <i>/etc/adduser.conf</i>. Multiple <b>--conf</b> options can be given.</dd> 
<dt><b>--debug</b></dt> 
<dd>Synonymous to <b>--stdoutmsglevel=debug</b>. Deprecated.</dd> 
<dt><b>--disabled-login</b></dt> 
 
<dt><b>--disabled-password</b></dt> 
<dd>Do not run <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1) to set a password. In most situations, logins are still possible though (for example using SSH keys or through PAM) for reasons that are beyond <b>adduser</b>'s scope. <b>--disabled-login</b> will additionally set the shell to <i>/usr/sbin/nologin</i>. Valid mode: <b>adduser</b>.</dd> 
<dt><b>--firstuid</b><i> ID</i></dt> 
 
<dt><b>--lastuid</b><i> ID</i></dt> 
 
<dt><b>--firstgid</b><i> ID</i></dt> 
 
<dt><b>--lastgid</b><i> ID</i></dt> 
<dd>Override the first UID / last UID / first GID / last GID in the range that the uid is chosen from (<b>FIRST_UID</b>, <b>LAST_UID</b>, <b>FIRST_GID</b> and <b>LAST_GID</b>, <b>FIRST_SYSTEM_UID</b>, <b>LAST_SYSTEM_UID</b>, <b>FIRST_SYSTEM_GID</b> and <b>LAST_SYSTEM_GID</b> in the configuration file). If a group is created as a usergroup, <b>--firstgid</b> and <b>--lastgid</b> are ignored. The group gets the same ID as the user. Valid modes: <b>adduser</b>, <b>adduser --system</b>, for <b>--firstgid</b> and <b>--lastgid</b> also <b>addgroup</b>.</dd> 
<dt><b>--force-badname</b></dt> 
 
<dt><b>--allow-badname</b></dt> 
<dd>These are the deprecated forms of <b>--allow-bad-names</b>. They will be removed during the release cycle of Debian 13.</dd> 
<dt><b>--extrausers</b></dt> 
<dd>Uses extra users as the database.</dd> 
<dt><b>--gid</b><i> GID </i></dt> 
<dd>When creating a group, this option sets the group ID number of the new group to <i>GID</i>. When creating a user, this option sets the primary group ID number of the new user to <i>GID</i>. Valid modes: <b>adduser</b>, <b>adduser --system</b>, <b>addgroup</b>, <b>addgroup --system</b>.</dd> 
<dt><b>--group</b></dt> 
<dd>Using this option in <b>adduser --system</b> indicates that the new user should get an identically named group as its primary group. If that identically named group is not already present, it is created. If not combined with <b>--system</b>, a group with the given name is created. The latter is the default action if the program is invoked as <b>addgroup</b>. Valid modes: <b>adduser --system</b>, <b>addgroup</b>, <b>addgroup --system</b>.</dd> 
<dt><b>--help</b></dt> 
<dd>Display brief instructions.</dd> 
<dt><b>--home</b><i> dir</i></dt> 
<dd>Use <i>dir</i> as the user's home directory, rather than the default specified by the configuration file (or <i>/nonexistent</i> if <b>adduser --system</b> is used). If the directory does not exist, it is created. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--ingroup</b><i> GROUP</i></dt> 
<dd>When creating a user, this option sets the primary group ID number of the new user to the GID of the named group. Unlike with the <b>--gid</b> option, the group is specified here by name rather than by numeric ID number. The group must already exist. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--lastuid</b><i> ID</i></dt> 
 
<dt><b>--lastgid</b><i> ID</i></dt> 
<dd>Override the last UID / last GID. See <b>--firstuid</b>.</dd> 
<dt><b>--no-create-home</b></dt> 
<dd>Do not create a home directory for the new user. Note that the pathname for the new user's home directory will still be entered in the appropriate field in the <i>/etc/passwd</i> file. The use of this option does not imply that this field should be empty. Rather, it indicates to <b>adduser</b> that some other mechanism will be responsible for initializing the new user's home directory. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--force-home</b></dt> 
<dd>Assume the home directory does already exist and has been taken care of by the local administrator. <i>chown</i> the directory to the newly created user and populate it with the files from <i>/etc/skel</i> without double checking. This allows to put new home directories on an md, lvm, or dm-crypt device. Valid modes: <b>adduser</b>.</dd> 
<dt><b>--no-copy-skel</b></dt> 
<dd>Do not populate the home directory for the new user with files from <i>/etc/skel</i>. If the home directory is newly created, it will be empty. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Synonymous to <b>--stdoutmsglevel=warn</b>. Deprecated.</dd> 
<dt><b>--shell</b><i> shell</i></dt> 
<dd>Use <i>shell</i> as the user's login shell, rather than the default specified by the configuration file (or <i>/usr/sbin/nologin</i> if <b>adduser --system</b> is used). Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--system</b></dt> 
<dd>Normally, <b>adduser</b> creates <i>dynamically allocated user accounts and groups</i> as defined in Debian Policy, Chapter 9.2.2. With this option, <b>adduser</b> creates a <i>dynamically allocated system user and group</i> and changes its mode respectively. Valid modes: <b>adduser</b>, <b>addgroup</b>.</dd> 
<dt><b>--uid</b><i> ID</i></dt> 
<dd>Force the new userid to be the given number. <b>adduser</b> will fail if the userid is already taken. Valid modes: <b>adduser</b>, <b>adduser --system</b>.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Synonymous to <b>--stdoutmsglevel=info</b>. Deprecated.</dd> 
<dt><b>--stdoutmsglevel</b><i> prio</i></dt> 
 
<dt><b>--stderrmsglevel</b><i> prio</i></dt> 
 
<dt><b>--logmsglevel</b><i> prio</i></dt> 
<dd>Minimum priority for messages logged to syslog/journal and the console, respectively. Values are <i>trace</i>, <i>debug</i>, <i>info</i>, <i>warn</i>, <i>err</i>, and <i>fatal</i>. Messages with the priority set here or higher get printed to the respective medium. Messages printed to stderr are not repeated on stdout. That allows the local admin to control <b>adduser</b>'s chattiness on the console and in the log independently, keeping probably confusing information to itself while still leaving helpful information in the log. stdoutmsglevel, stderrmsglevel, and logmsglevel default to warn, warn, info, respectively.</dd> 
<dt><b>-v</b> , <b>--version</b></dt> 
<dd>Display version and copyright information.  </dd>
</dl> <h2>VALID NAMES</h2>
<p>Historically, <b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8) and <b><a href="/docs/linux/man/8-addgroup/">addgroup</a></b>(8) enforced conformity to IEEE Std 1003.1-2001, which allows only the following characters to appear in group- and usernames: letters, digits, underscores, periods, at signs (@) and dashes. The name may not start with a dash or @. The &quot;$&quot; sign is allowed at the end of usernames to allow typical Samba machine accounts.</p>
<p>The default settings for <b>NAME_REGEX</b> and <b>SYS_NAME_REGEX</b> allow usernames to contain letters and digits, plus dash (-) and underscore (_); the name must begin with a letter (or an underscore for system users).</p>
<p>The least restrictive policy, available by using the <b>--allow-all-names</b> option, simply makes the same checks as <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8). Please note that useradd's checks have become quite a bit more restrictive in Debian 13.</p>
<p>Changing the default behavior can be used to create confusing or misleading names; use with caution.</p>
 <h2>LOGGING</h2>
<p><b>Adduser</b> uses extensive and configurable logging to tailor its verbosity to the needs of the system administrator.</p>
<p>Every message that <b>adduser</b> prints has a priority value assigned by the authors. This priority can not be changed at run time. Available priority values are <b>fatal</b>, <b>error</b>, <b>warn</b>, <b>info</b>, <b>debug</b>, and <b>trace</b>.</p>
<p>If you find that a message has the wrong priority, please file a bug.</p>
<p>Every time a message is generated, the code decides whether to print the message to standard output, standard error, or syslog. This is mainly and independently controlled by the configuration settings <b>STDOUTMSGLEVEL</b>, <b>STDERRMSGLEVEL</b>, and <b>LOGMSGLEVEL</b>. For testing purposes, these settings can be overridden on the command line.</p>
<p>Only messages with a priority higher or equal to the respective message level are logged to the respective output medium. A message that was written to standard error is not written a second time to standard output.</p>
 <h2>EXIT VALUES</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success: The user or group exists as specified. This can have 2 causes: The user or group was created by this call to <b>adduser</b> or the user or group was already present on the system as specified before <b>adduser</b> was invoked. If <b>adduser --system</b> is invoked for a user already existing with the requested or compatible attributes, it will also return 0.</dd> 
<dt><b>11</b></dt> 
<dd>The object that <b>adduser</b> was asked to create does already exist.</dd> 
<dt><b>12</b></dt> 
<dd>The object that <b>adduser</b> or <b>deluser</b> was asked to operate on does not exist.</dd> 
<dt><b>13</b></dt> 
<dd>The object that <b>adduser</b> or <b>deluser</b> was asked to operate on does not have the properties that are required to complete the operation: A user (a group) that was requested to be created as a system user (group) does already exist and is not a system user (group), or a user (group) that was requested to be created with a certain UID (GID) does already exist and has a different UID (GID), or a system user (group) that was requested to be deleted does exist, but is not a system user (group).</dd> 
<dt><b>21</b></dt> 
<dd>The UID (GID) that was explicitly requested for a new user (group) is already in use.</dd> 
<dt><b>22</b></dt> 
<dd>There is no available UID (GID) in the requested range.</dd> 
<dt><b>23</b></dt> 
<dd>There is no group with the requested GID for the primary group for a new user.</dd> 
<dt><b>31</b></dt> 
<dd>The chosen name or comment for a new user or a new group does not conform to the selected naming rules.</dd> 
<dt><b>32</b></dt> 
<dd>The home directory of a new user must be an absolute path.</dd> 
<dt><b>33</b></dt> 
<dd>useradd returned exit code 19 &quot;invalid user or group name&quot;. That means the user or group name chosen does not fit useradd's restrictions and adduser cannot create the user.</dd> 
<dt><b>41</b></dt> 
<dd>The group that was requested to be deleted is not empty.</dd> 
<dt><b>42</b></dt> 
<dd>The user that was requested to be removed from a group is not a member in the first place.</dd> 
<dt><b>43</b></dt> 
<dd>It is not possible to remove a user from its primary group, or no primary group selected for a new user by any method.</dd> 
<dt><b>51</b></dt> 
<dd>Incorrect number or order of command line parameters detected.</dd> 
<dt><b>52</b></dt> 
<dd>Incompatible options set in configuration file.</dd> 
<dt><b>53</b></dt> 
<dd>Mutually incompatible command line options detected.</dd> 
<dt><b>54</b></dt> 
<dd><b>adduser</b> and <b>deluser</b> invoked as non-root and thus cannot work.</dd> 
<dt><b>55</b></dt> 
<dd><b>deluser</b> will refuse to delete the <i>root</i> account.</dd> 
<dt><b>56</b></dt> 
<dd>A function was requested that needs more packages to be installed. See Recommends: and Suggests: of the adduser package.</dd> 
<dt><b>61</b></dt> 
<dd><b>Adduser</b> was aborted for some reason and tried to roll back the changes that were done during execution.</dd> 
<dt><b>62</b></dt> 
<dd>Internal <b>adduser</b> error. This should not happen. Please try to reproduce the issue and file a bug report.</dd> 
<dt><b>71</b></dt> 
<dd>Error creating and handling the lock.</dd> 
<dt><b>72</b></dt> 
<dd>Error accessing the configuration file(s).</dd> 
<dt><b>73</b></dt> 
<dd>Error accessing a pool file.</dd> 
<dt><b>74</b></dt> 
<dd>Error reading a pool file, syntax error in file.</dd> 
<dt><b>75</b></dt> 
<dd>Error accessing auxiliary files.</dd> 
<dt><b>81</b></dt> 
<dd>An executable that is needed by <b>adduser</b> or <b>deluser</b> cannot be found. Check your installation and dependencies.</dd> 
<dt><b>82</b></dt> 
<dd>Executing an external command returned some unexpected error.</dd> 
<dt><b>83</b></dt> 
<dd>An external command was terminated with a signal.</dd> 
<dt><b>84</b></dt> 
<dd>A syscall terminated with unexpected error.</dd>
</dl>
<p>Or for many other yet undocumented reasons which are printed to console then. You may then consider to increase a log level to make <b>adduser</b> more verbose.</p>
 <h2>SECURITY</h2>
<p><b>adduser</b> needs root privileges and offers, via the <b>--conf</b> command line option to use different configuration files. Do not use <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools to give partial privileges to <b>adduser</b> with restricted command line parameters. This is easy to circumvent and might allow users to create arbitrary accounts. If you want this, consider writing your own wrapper script and giving privileges to execute that script.</p>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/adduser.conf</i></dt> 
<dd>Default configuration file for <b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8) and <b><a href="/docs/linux/man/8-addgroup/">addgroup</a></b>(8)</dd> 
<dt><i>/usr/local/sbin/adduser.local</i></dt> 
<dd>Optional custom add-ons, see <b>adduser.local</b>(8)  </dd>
</dl> <h2>NOTES</h2>
<p>Unfortunately, the term <i>system account</i> suffers from double use in Debian. It both means an account for the actual Debian system, distinguishing itself from an <i>application account</i> which might exist in the user database of some application running on Debian. A <i>system account</i> in this definition has the potential to log in to the actual system, has a UID, can be member in system groups, can own files and processes. Debian Policy, au contraire, in its Chapter 9.2.2, makes a distinguishment of <i>dynamically allocated system users and groups</i> and <i>dynamically allocated user accounts</i>, meaning in both cases special instances of <i>system accounts</i>. Care must be taken to not confuse this terminology. Since <b>adduser</b> and <b><a href="/docs/linux/man/8-deluser/">deluser</a></b>(8) never address <i>application accounts</i> and everything in this package concerns <i>system accounts</i> here, the usage of the terms <i>user account</i> and <i>system account</i> is actually not ambiguous in the context of this package. For clarity, this document uses the definition <i>local system account or group</i> if the distinction to <i>application accounts</i> or accounts managed in a directory service is needed.</p>
<p><b>adduser</b> used to have the vision to be the universal front end to the various directory services for creation and deletion of regular and system accounts in Debian since the 1990ies. This vision has been abandoned as of 2022. The rationale behind this includes: that in practice, a small server system is not going to have write access to an enterprise-wide directory service anyway, that locally installed packages are hard to manage with centrally controlled system accounts, that enterprise directory services have their own management processes anyway and that the personpower of the <b>adduser</b> team is unlikely to be ever strong enough to write and maintain support for the plethora of directory services that need support.</p>
<p><b>adduser</b> will constrict itself to being a policy layer for the management of local system accounts, using the tools from the <b>passwd</b> package for the actual work.</p>
<p>Group membership changes do not affect processes that are already running. When a user is added to a group, the new membership becomes effective only for sessions started after the change. This behavior is a common source of confusion for administrators who expect the results of <b>adduser user</b> <b>group</b> to apply immediately to existing sessions.</p>
<p>To make the new group membership available immediately, the user must start a new login session. Alternatively, the <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1) command can be used to start a new shell with the updated group membership.</p>
<p>This behavior is a fundamental property of Unix-like operating systems and cannot be altered by <b>adduser</b>.</p>
 <h2>BUGS</h2>
<p>Inconsistent use of terminology around the term <i>system account</i> in docs and code is a bug. Please report this and allow us to improve our docs.</p>
<p><b>adduser</b> takes special attention to be directly usable in Debian maintainer scripts without conditional wrappers, error suppression and other scaffolding. The only thing that the package maintainer should need to code is a check for the presence of the executable in the postrm script. The <b>adduser</b> maintainers consider the need for additional scaffolding a bug and encourage their fellow Debian package maintainers to file bugs against the <b>adduser</b> package in this case.</p>
 <h2>SEE ALSO</h2>
<p><b>adduser.conf</b>(5), <b><a href="/docs/linux/man/8-deluser/">deluser</a></b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8), <b>/usr/share/doc/base-passwd/users-and-groups.html</b> on any Debian system, Debian Policy 9.2.2, RFC8264 &quot;PRECIS Framework: Preparation, Enforcement, and Comparison of Internationalized Strings in Application Protocols&quot;, RFC8265 &quot;PRECIS Representing Usernames and Passwords&quot;, https://wiki.debian.org/UserAccounts.</p>
