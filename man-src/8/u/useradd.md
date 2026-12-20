---
title: "useradd(8)"
name: "useradd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-useradd/"
description: "useradd – create a new user or update default new user information"
---

<p>useradd – create a new user or update default new user information</p> <h2>SYNOPSIS</h2>
<p>useradd [options] LOGIN</p><p>useradd -D</p><p>useradd -D [options]</p><h2>DESCRIPTION</h2>
<p><b>useradd</b> is a low level utility for adding users. On Debian, administrators should usually use <b><a href="/docs/linux/man/8-adduser/">adduser</a></b>(8) instead.</p>
<p>When invoked without the <b>-D</b> option, the <b>useradd</b> command creates a new user account using the values specified on the command line plus the default values from the system. Depending on command line options, the <b>useradd</b> command will update system files and may also create the new user's home directory and copy initial files.</p>
<p>By default, a group will also be created for the new user (see <b>-g</b>, <b>-N</b>, <b>-U</b>, and <b>USERGROUPS_ENAB</b>).</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>useradd</b> command are:</p>
<p><b>--badname</b> </p>
<p>Allow names that do not conform to standards.</p>
<p><b>-b</b>, <b>--base-dir</b> <i>BASE_DIR</i></p>
<p>The default base directory for the system if <b>-d</b> <i>HOME_DIR</i> is not specified. <i>BASE_DIR</i> is concatenated with the account name to define the home directory.</p><p>If this option is not specified, <b>useradd</b> will use the base directory specified by the <b>HOME</b> variable in /etc/default/useradd, or /home by default.</p> <p><b>-c</b>, <b>--comment</b> <i>COMMENT</i></p>
<p>Any text string. It is generally a short description of the account, and is currently used as the field for the user's full name.</p>
<p><b>-d</b>, <b>--home-dir</b> <i>HOME_DIR</i></p>
<p>The new user will be created using <i>HOME_DIR</i> as the value for the user's login directory. The default is to append the <i>LOGIN</i> name to <i>BASE_DIR</i> and use that as the login directory name. The directory <i>HOME_DIR</i> is not created by default. However it will be created for non-system users if either the <b>-m</b> flag is specifed or <i>CREATE_HOME</i> in login.defs is set to true. However, it will never be created if the <b>-M</b> flag is specified.</p>
<p><b>-D</b>, <b>--defaults</b></p>
<p>See below, the subsection &quot;Changing the default values&quot;.</p>
<p><b>-e</b>, <b>--expiredate</b> <i>EXPIRE_DATE</i></p>
<p>Sets the date on which the user account will be disabled. The value can be specified as a date in the YYYY-MM-DD format or as a number of days since 1970-01-01. The date is interpreted using the UTC timezone.</p><p>If not specified, <b>useradd</b> uses the default expiry date specified by the <b>EXPIRE</b> variable in /etc/default/useradd, or an empty string (no expiry) by default.</p> <p><b>-f</b>, <b>--inactive</b> <i>INACTIVE</i></p>
<p>Defines the number of days after a password exceeds its maximum age before the user account gets locked. If the user does not change their password within this period of time, their account becomes inactive. This value is stored in the shadow password file. For more information, see <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5).</p><p>A value of 0 disables the account when the password expires, with no delay.</p>
<p>A value of -1 empties the respective field in the shadow password file, which means that the inactivity period is not enforced.</p>
<p>If not specified, <b>useradd</b> uses the default inactivity period specified by the <b>INACTIVE</b> variable in /etc/default/useradd, or -1 by default if no value is specified.</p> <p><b>-F</b>, <b>--add-subids-for-system</b></p>
<p>Update /etc/subuid and /etc/subgid even when creating a system account with <b>-r</b> option.</p>
<p><b>-g</b>, <b>--gid</b> <i>GROUP</i></p>
<p>The name or the number of the user's primary group. The group name must exist. A group number must refer to an already existing group.</p><p>If not specified, the behavior of <b>useradd</b> will depend on the <b>USERGROUPS_ENAB</b> variable in /etc/login.defs. If this variable is set to <i>yes</i> (or <b>-U/--user-group</b> is specified on the command line), a group will be created for the user, with the same name as the loginname. If the variable is set to <i>no</i> (or <b>-N/--no-user-group</b> is specified on the command line), useradd will set the primary group of the new user to the value specified by the <b>GROUP</b> variable in /etc/default/useradd, or 100 by default.</p> <p><b>-G</b>, <b>--groups</b> <i>GROUP1</i>[<i>,GROUP2,...</i>[<i>,GROUPN</i>]]]</p>
<p>A list of supplementary groups which the user is also a member of. Each group is separated from the next by a comma, with no intervening whitespace. The groups are subject to the same restrictions as the group given with the <b>-g</b> option. The default is for the user to belong only to the initial group. In addition to passing in the -G flag, you can add the option <b>GROUPS</b> to the file /etc/default/useradd which in turn will add all users to those supplementary groups.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-k</b>, <b>--skel</b> <i>SKEL_DIR</i></p>
<p>The skeleton directory, which contains files and directories to be copied in the user's home directory, when the home directory is created by <b>useradd</b>.</p><p>This option is only valid if the <b>-m</b> (or <b>--create-home</b>) option is specified.</p>
<p>If this option is not set, the skeleton directory is defined by the <b>SKEL</b> variable in /etc/default/useradd or, by default, /etc/skel.</p>
<p>Absolute symlinks that link back to the skel directory will have the /etc/skel prefix replaced with the user's home directory.</p>
<p>If possible, the ACLs and extended attributes are copied.</p> <p><b>-K</b>, <b>--key</b> <i>KEY</i>=<i>VALUE</i></p>
<p>Overrides /etc/login.defs defaults (<b>UID_MIN</b>, <b>UID_MAX</b>, <b>UMASK</b>, <b>PASS_MAX_DAYS</b> and others).</p><p>Example: <b>-K</b> <i>PASS_MAX_DAYS </i>=<i>-1</i> can be used when creating an account to turn off password aging. Multiple <b>-K</b> options can be specified, e.g.: <b>-K</b> <i>UID_MIN</i> =<i>100</i> <b>-K</b>  <i>UID_MAX</i>=<i>499</i></p> <p><b>-l</b>, <b>--no-log-init</b></p>
<p>Do not add the user to the lastlog and faillog databases.</p><p>By default, the user's entries in the lastlog and faillog databases are reset to avoid reusing the entry from a previously deleted user.</p>
<p>If this option is not specified, <b>useradd</b> will also consult the variable <b>LOG_INIT</b> in the /etc/default/useradd if set to no the user will not be added to the lastlog and faillog databases.</p> <p><b>-m</b>, <b>--create-home</b></p>
<p>Create the user's home directory if it does not exist. The files and directories contained in the skeleton directory (which can be defined with the <b>-k</b> option) will be copied to the home directory.</p><p>By default, if this option is not specified and <b>CREATE_HOME</b> is not enabled, no home directories are created.</p>
<p>The directory where the user's home directory is created must exist and have proper SELinux context and permissions. Otherwise the user's home directory cannot be created or accessed.</p> <p><b>-M</b>, <b>--no-create-home</b></p>
<p>Do not create the user's home directory, even if the system wide setting from /etc/login.defs (<b>CREATE_HOME</b>) is set to <i>yes</i>.</p>
<p><b>-N</b>, <b>--no-user-group</b></p>
<p>Do not create a group with the same name as the user, but add the user to the group specified by the <b>-g</b> option or by the <b>GROUP</b> variable in /etc/default/useradd.</p><p>The default behavior (if the <b>-g</b>, <b>-N</b>, and <b>-U</b> options are not specified) is defined by the <b>USERGROUPS_ENAB</b> variable in /etc/login.defs.</p> <p><b>-o</b>, <b>--non-unique</b></p>
<p>allows the creation of an account with an already existing UID.</p><p>This option is only valid in combination with the <b>-u</b> option. As a user identity serves as key to map between users on one hand and permissions, file ownerships and other aspects that determine the system's behavior on the other hand, more than one login name will access the account of the given UID.</p> <p><b>-p</b>, <b>--password</b> <i>PASSWORD</i></p>
<p>defines an initial password for the account. PASSWORD is expected to be encrypted, as returned by <b>crypt </b>(3). Within a shell script, this option allows to create efficiently batches of users.</p><p>Without this option, the new account will be locked and with no password defined, i.e. a single exclamation mark in the respective field of /etc/shadow. This is a state where the user won't be able to access the account or to define a password himself.</p>
<p><b>Note:</b>Avoid this option on the command line because the password (or encrypted password) will be visible by users listing the processes.</p>
<p>You should make sure the password respects the system's password policy.</p> <p><b>-r</b>, <b>--system</b></p>
<p>Create a system account.</p><p>System users will be created with no aging information in /etc/shadow, and their numeric identifiers are chosen in the <b>SYS_UID_MIN</b>-<b>SYS_UID_MAX</b> range, defined in /etc/login.defs, instead of <b>UID_MIN</b>-<b>UID_MAX</b> (and their <b>GID</b> counterparts for the creation of groups).</p>
<p>Note that <b>useradd</b> will not create a home directory for such a user, regardless of the default setting in /etc/login.defs (<b>CREATE_HOME</b>). You have to specify the <b>-m</b> options if you want a home directory for a system account to be created.</p>
<p>Note that this option will not update /etc/subuid and /etc/subgid. You have to specify the <b>-F</b> options if you want to update the files for a system account to be created.</p> <p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes to configuration files under the root filesystem found under the directory <i>PREFIX_DIR</i>. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p>
<p><b>-s</b>, <b>--shell</b> <i>SHELL</i></p>
<p>sets the path to the user's login shell. Without this option, the system will use the <b>SHELL</b> variable specified in /etc/default/useradd, or, if that is as well not set, the field for the login shell in /etc/passwd remains empty.</p>
<p><b>-u</b>, <b>--uid</b> <i>UID</i></p>
<p>The numerical value of the user's ID. This value must be unique, unless the <b>-o</b> option is used. The value must be non-negative. The default is to use the smallest ID value greater than or equal to <b>UID_MIN</b> and greater than every other user.</p><p>See also the <b>-r</b> option and the <b>UID_MAX</b> description.</p> <p><b>-U</b>, <b>--user-group</b></p>
<p>Create a group with the same name as the user, and add the user to this group.</p><p>The default behavior (if the <b>-g</b>, <b>-N</b>, and <b>-U</b> options are not specified) is defined by the <b>USERGROUPS_ENAB</b> variable in /etc/login.defs.</p> <p><b>-Z</b>, <b>--selinux-user</b> <i>SEUSER</i></p>
<p>defines the SELinux user for the new account. Without this option, SELinux uses the default user. Note that the shadow system doesn't store the selinux-user, it uses <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8) for that.</p>
<p><b>--selinux-range</b> <i>SERANGE</i></p>
<p>defines the SELinux MLS range for the new account. Without this option, SELinux uses the default range. Note that the shadow system doesn't store the selinux-range, it uses <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8) for that.</p><p>This option is only valid if the <b>-Z</b> (or <b>--selinux-user</b>) option is specified.</p> <h3>Changing the default values</h3>
<p>When invoked with only the <b>-D</b> option, <b>useradd</b> will display the current default values. When invoked with <b>-D</b> plus other options, <b>useradd</b> will update the default values for the specified options. Valid default-changing options are:</p>
<p><b>-b</b>, <b>--base-dir</b> <i>BASE_DIR</i></p>
<p>sets the path prefix for a new user's home directory. The user's name will be affixed to the end of <i>BASE_DIR</i> to form the new user's home directory name, if the <b>-d</b> option is not used when creating a new account.</p><p>This option sets the <b>HOME</b> variable in /etc/default/useradd.</p> <p><b>-e</b>, <b>--expiredate</b> <i>EXPIRE_DATE</i></p>
<p>sets the date on which newly created user accounts are disabled.</p><p>This option sets the <b>EXPIRE</b> variable in /etc/default/useradd.</p> <p><b>-f</b>, <b>--inactive</b> <i>INACTIVE</i></p>
<p>specifies the number of days after a password expires during which the user can still log in. After this period, the account is locked.</p><p>This option sets the <b>INACTIVE</b> variable in /etc/default/useradd.</p> <p><b>-g</b>, <b>--gid</b> <i>GROUP</i></p>
<p>sets the default primary group for newly created users, accepting group names or a numerical group ID. The named group must exist, and the GID must have an existing entry.</p><p>This option sets the <b>GROUP</b> variable in /etc/default/useradd.</p> <p><b>-s</b>, <b>--shell</b> <i>SHELL</i></p>
<p>defines the default login shell for new users.</p><p>This option sets the <b>SHELL</b> variable in /etc/default/useradd.</p> <h2>NOTES</h2>
<p>The system administrator is responsible for placing the default user files in the /etc/skel/ directory (or any other skeleton directory specified in /etc/default/useradd or on the command line).</p> <h2>CAVEATS</h2>
<p>You may not add a user to a NIS or LDAP group. This must be performed on the corresponding server.</p>
<p>Similarly, if the username already exists in an external user database such as NIS or LDAP, <b>useradd</b> will deny the user account creation request.</p>
<p>Usernames may contain only lower and upper case letters, digits, underscores, or dashes. They can end with a dollar sign. Dashes are not allowed at the beginning of the username. Fully numeric usernames and usernames . or .. are also disallowed. It is not recommended to use usernames beginning with . character as their home directories will be hidden in the <b>ls</b> output.</p>
<p>On Ubuntu, the same constraints as Debian are in place, with the additional constraint that the username cannot be fully numeric, including octal and hexadecimal syntax.</p>
<p>Usernames may only be up to 256 characters long.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>CREATE_HOME</b> (boolean)</p>
<p>Indicate if a home directory should be created by default for new users.</p><p>This setting does not apply to system users, and can be overridden on the command line.</p> <p><b>GID_MAX</b> (number), <b>GID_MIN</b> (number)</p>
<p>Range of group IDs used for the creation of regular groups by <b>useradd</b>, <b>groupadd</b>, or <b>newusers</b>.</p><p>The default value for <b>GID_MIN</b> (resp. <b>GID_MAX</b>) is 1000 (resp. 60000).</p> <p><b>HOME_MODE</b> (number)</p>
<p>The mode for new home directories. If not specified, the <b>UMASK</b> is used to create the mode.</p><p><b>useradd</b> and <b>newusers</b> use this to set the mode of the home directory they create.</p> <p><b>LASTLOG_UID_MAX</b> (number)</p>
<p>Highest user ID number for which the lastlog entries should be updated. As higher user IDs are usually tracked by remote user identity and authentication services there is no need to create a huge sparse lastlog file for them.</p><p>No <b>LASTLOG_UID_MAX</b> option present in the configuration means that there is no user ID limit for writing lastlog entries.</p> <p><b>MAIL_DIR</b> (string)</p>
<p>The mail spool directory. This is needed to manipulate the mailbox when its corresponding user account is modified or deleted. If not specified, a compile-time default is used. The parameter CREATE_MAIL_SPOOL in /etc/default/useradd determines whether the mail spool should be created.</p>
<p><b>MAIL_FILE</b> (string)</p>
<p>Defines the location of the users mail spool files relatively to their home directory.</p>
<p>The <b>MAIL_DIR</b> and <b>MAIL_FILE</b> variables are used by <b>useradd</b>, <b>usermod</b>, and <b>userdel</b> to create, move, or delete the user's mail spool.</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <p><b>PASS_MAX_DAYS</b> (number)</p>
<p>The maximum number of days a password may be used. If the password is older than this, a password change will be forced. If not specified, -1 will be assumed (which disables the restriction).</p>
<p><b>PASS_MIN_DAYS</b> (number)</p>
<p>The minimum number of days allowed between password changes. Any password changes attempted sooner than this will be rejected. If not specified, 0 will be assumed (which disables the restriction).</p>
<p><b>PASS_WARN_AGE</b> (number)</p>
<p>The number of days warning given before a password expires. A zero means warning is given only upon the day of expiration, a value of -1 means no warning is given. If not specified, no warning will be provided.</p>
<p><b>SUB_GID_MIN</b> (number), <b>SUB_GID_MAX</b> (number), <b>SUB_GID_COUNT</b> (number)</p>
<p>If /etc/subuid exists, the commands <b>useradd</b> and <b>newusers</b> (unless the user already have subordinate group IDs) allocate <b>SUB_GID_COUNT</b> unused group IDs from the range <b>SUB_GID_MIN</b> to <b>SUB_GID_MAX</b> for each new user.</p><p>The default values for <b>SUB_GID_MIN</b>, <b>SUB_GID_MAX</b>, <b>SUB_GID_COUNT</b> are respectively 100000, 600100000 and 65536.</p> <p><b>SUB_UID_MIN</b> (number), <b>SUB_UID_MAX</b> (number), <b>SUB_UID_COUNT</b> (number)</p>
<p>If /etc/subuid exists, the commands <b>useradd</b> and <b>newusers</b> (unless the user already have subordinate user IDs) allocate <b>SUB_UID_COUNT</b> unused user IDs from the range <b>SUB_UID_MIN</b> to <b>SUB_UID_MAX</b> for each new user.</p><p>The default values for <b>SUB_UID_MIN</b>, <b>SUB_UID_MAX</b>, <b>SUB_UID_COUNT</b> are respectively 100000, 600100000 and 65536.</p> <p><b>SYS_GID_MAX</b> (number), <b>SYS_GID_MIN</b> (number)</p>
<p>Range of group IDs used for the creation of system groups by <b>useradd</b>, <b>groupadd</b>, or <b>newusers</b>.</p><p>The default value for <b>SYS_GID_MIN</b> (resp. <b>SYS_GID_MAX</b>) is 101 (resp. <b>GID_MIN</b>-1).</p> <p><b>SYS_UID_MAX</b> (number), <b>SYS_UID_MIN</b> (number)</p>
<p>Range of user IDs used for the creation of system users by <b>useradd</b> or <b>newusers</b>.</p><p>The default value for <b>SYS_UID_MIN</b> (resp. <b>SYS_UID_MAX</b>) is 101 (resp. <b>UID_MIN</b>-1).</p> <p><b>UID_MAX</b> (number), <b>UID_MIN</b> (number)</p>
<p>Range of user IDs used for the creation of regular users by <b>useradd</b> or <b>newusers</b>.</p><p>The default value for <b>UID_MIN</b> (resp. <b>UID_MAX</b>) is 1000 (resp. 60000).</p> <p><b>UMASK</b> (number)</p>
<p>The file mode creation mask is initialized to this value. If not specified, the mask will be initialized to 022.</p><p><b>useradd</b> and <b>newusers</b> use this mask to set the mode of the home directory they create if <b>HOME_MODE</b> is not set.</p>
<p>It is also used by <b>pam_umask</b> as the default umask value.</p> <p><b>USERGROUPS_ENAB</b> (boolean)</p>
<p>If set to <i>yes</i>, <b>userdel</b> will remove the user's group if it contains no more members, and <b>useradd</b> will create by default a group with the name of the user.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/default/useradd</p>
<p>Default values for account creation.</p>
<p>/etc/shadow-maint/useradd-pre.d/*, /etc/shadow-maint/useradd-post.d/*</p>
<p>Run-part files to execute during user addition. The environment variable <b>ACTION</b> will be populated with useradd and <b>SUBJECT</b> with the <b>username</b>. useradd-pre.d will be executed prior to any user addition. useradd-post.d will execute after user addition. If a script exits non-zero then execution will terminate.</p>
<p>/etc/skel/</p>
<p>Directory containing default files.</p>
<p>/etc/subgid</p>
<p>Per user subordinate group IDs.</p>
<p>/etc/subuid</p>
<p>Per user subordinate user IDs.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p> <h2>EXIT VALUES</h2>
<p>The <b>useradd</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>1</i></p>
<p>can't update password file</p>
<p><i>2</i></p>
<p>invalid command syntax</p>
<p><i>3</i></p>
<p>invalid argument to option</p>
<p><i>4</i></p>
<p>UID already in use (and no <b>-o</b>)</p>
<p><i>6</i></p>
<p>specified group doesn't exist</p>
<p><i>9</i></p>
<p>username or group name already in use</p>
<p><i>10</i></p>
<p>can't update group file</p>
<p><i>12</i></p>
<p>can't create home directory</p>
<p><i>14</i></p>
<p>can't update SELinux user mapping</p>
<p><i>19</i></p>
<p>invalid user or group name</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b>login.defs</b>(5), <b><a href="/docs/linux/man/8-newusers/">newusers</a></b>(8), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
