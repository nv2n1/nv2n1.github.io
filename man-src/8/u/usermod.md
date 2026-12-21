---
title: "usermod(8)"
name: "usermod"
section: "8"
letter: "u"
url: "/docs/linux/man/8-usermod/"
description: "usermod – modify a user account"
---

<p>usermod – modify a user account</p> <h2>SYNOPSIS</h2>
<pre><code>usermod [options] LOGIN</code></pre><h2>DESCRIPTION</h2>
<p>The <b>usermod</b> command modifies the system account files.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>usermod</b> command are:</p>
<p><b>-a</b>, <b>--append</b></p>
<p>Add the user to the supplementary group(s). Use only with the <b>-G</b> option.</p>
<p><b>-b</b>, <b>--badname</b></p>
<p>Allow names that do not conform to standards.</p>
<p><b>-c</b>, <b>--comment</b> <i>COMMENT</i></p>
<p>update the comment field of the user in /etc/passwd, which is normally modified using the <b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1) utility.</p>
<p><b>-d</b>, <b>--home</b> <i>HOME_DIR</i></p>
<p>The user's new login directory.</p><p>If the <b>-m</b> option is given, the contents of the current home directory will be moved to the new home directory, which is created if it does not already exist. If the current home directory does not exist the new home directory will not be created.</p> <p><b>-e</b>, <b>--expiredate</b> <i>EXPIRE_DATE</i></p>
<p>Specifies the date on which the user account will be disabled. The value can be specified as a date in the YYYY-MM-DD format or as a number of days since 1970-01-01. The date is interpreted using the UTC timezone.</p><p>An input of -1 or an empty string blanks the account expiration field in the shadow password file. The account will remain available with no expiration date.</p>
<p>This option requires the /etc/shadow file. If no entry exists in the /etc/shadow file, the system will automatically create one.</p> <p><b>-f</b>, <b>--inactive</b> <i>INACTIVE</i></p>
<p>Defines the number of days after a password exceeds its maximum age during which the user can still log in by immediately changing their password. If the user does not change their password within this period of time, their account becomes inactive. This value is stored in the shadow password file.</p><p>A value of 0 disables the account when the password expires, with no delay.</p>
<p>A value of -1 empties the respective field in the shadow password file, which means that the inactivity period is not enforced.</p>
<p>This option requires the /etc/shadow file. If no entry exist in the /etc/shadow file, the system will automatically create one.</p> <p><b>-g</b>, <b>--gid</b> <i>GROUP</i></p>
<p>The name or numerical ID of the user's new primary group. The group must exist.</p><p>Any file from the user's home directory owned by the previous primary group of the user will be owned by this new group.</p>
<p>The group ownership of files outside of the user's home directory must be fixed manually.</p>
<p>The change of the group ownership of files inside of the user's home directory is also not done if the home dir owner uid is different from the current or new user id. This is a safety measure for special home directories such as /.</p> <p><b>-G</b>, <b>--groups</b> <i>GROUP1</i>[<i>,GROUP2,...</i>[<i>,GROUPN</i>]]]</p>
<p>A list of supplementary groups which the user is also a member of. Each group is separated from the next by a comma, with no intervening whitespace. The groups must exist.</p><p>If the user is currently a member of a group which is not listed, the user will be removed from the group. This behaviour can be changed via the <b>-a</b> option, which appends the user to the current supplementary group list.</p> <p><b>-l</b>, <b>--login</b> <i>NEW_LOGIN</i></p>
<p>The name of the user will be changed from <i>LOGIN</i> to <i>NEW_LOGIN</i>. Nothing else is changed. In particular, the user's home directory or mail spool should probably be renamed manually to reflect the new login name.</p>
<p><b>-L</b>, <b>--lock</b></p>
<p>Lock a user's password. This puts a '!' in front of the encrypted password, effectively disabling the password. You can't use this option with <b>-p</b> or <b>-U</b>.</p><p>Note: if you wish to lock the account (not only access with a password), you should also set the <i>EXPIRE_DATE</i> to <i>1</i>.</p> <p><b>-m</b>, <b>--move-home</b></p>
<p>moves the content of the user's home directory to the new location. If the current home directory does not exist the new home directory will not be created.</p><p>This option is only valid in combination with the <b>-d</b> (or <b>--home</b>) option.</p>
<p><b>usermod</b> will try to adapt the ownership of the files and to copy the modes, ACL and extended attributes, but manual changes might be needed afterwards.</p> <p><b>-o</b>, <b>--non-unique</b></p>
<p>allows to change the user ID to a non-unique value.</p><p>This option is only valid in combination with the <b>-u</b> option. As a user identity serves as key to map between users on one hand and permissions, file ownerships and other aspects that determine the system's behavior on the other hand, more than one login name will access the account of the given UID.</p> <p><b>-p</b>, <b>--password</b> <i>PASSWORD</i></p>
<p>defines a new password for the user. PASSWORD is expected to be encrypted, as returned by <b>crypt </b>(3).</p><p><b>Note:</b> Avoid this option on the command line because the password (or encrypted password) will be visible by users listing the processes.</p>
<p>The password will be written in the local /etc/passwd or /etc/shadow file. This might differ from the password database configured in your PAM configuration.</p>
<p>You should make sure the password respects the system's password policy.</p> <p><b>-r</b>, <b>--remove</b></p>
<p>Remove the user from named supplementary group(s). Use only with the <b>-G</b> option.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes within the directory tree starting with <i>PREFIX_DIR</i> and use as well the configuration files located there. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p>
<p><b>-s</b>, <b>--shell</b> <i>SHELL</i></p>
<p>changes the user's login shell. An empty string for SHELL empties the field in /etc/passwd and logs the user into the system's default shell.</p>
<p><b>-u</b>, <b>--uid</b> <i>UID</i></p>
<p>The new value of the user's ID.</p><p>This value must be unique, unless the <b>-o</b> option is used. The value must be non-negative.</p>
<p>The user's mailbox, and any files which the user owns and which are located in the user's home directory will have the file user ID changed automatically.</p>
<p>The ownership of files outside of the user's home directory must be fixed manually.</p>
<p>The change of the user ownership of files inside of the user's home directory is also not done if the home dir owner uid is different from the current or new user id. This is a safety measure for special home directories such as /.</p>
<p>No checks will be performed with regard to the <b>UID_MIN</b>, <b>UID_MAX</b>, <b>SYS_UID_MIN</b>, or <b>SYS_UID_MAX</b> from /etc/login.defs.</p> <p><b>-U</b>, <b>--unlock</b></p>
<p>Unlock a user's password. This removes the '!' in front of the encrypted password. You can't use this option with <b>-p</b> or <b>-L</b>.</p><p>Note: if you wish to unlock the account (not only access with a password), you should also set the <i>EXPIRE_DATE</i> (for example to <i>99999</i>, or to the <b>EXPIRE</b> value from /etc/default/useradd).</p> <p><b>-v</b>, <b>--add-subuids</b> <i>FIRST</i>-<i>LAST</i></p>
<p>Add a range of subordinate uids to the user's account.</p><p>This option may be specified multiple times to add multiple ranges to a user's account.</p>
<p>No checks will be performed with regard to <b>SUB_UID_MIN</b>, <b>SUB_UID_MAX</b>, or <b>SUB_UID_COUNT</b> from /etc/login.defs.</p> <p><b>-V</b>, <b>--del-subuids</b> <i>FIRST</i>-<i>LAST</i></p>
<p>Remove a range of subordinate uids from the user's account.</p><p>This option may be specified multiple times to remove multiple ranges to a user's account. When both <b>--del-subuids</b> and <b>--add-subuids</b> are specified, the removal of all subordinate uid ranges happens before any subordinate uid range is added.</p>
<p>No checks will be performed with regard to <b>SUB_UID_MIN</b>, <b>SUB_UID_MAX</b>, or <b>SUB_UID_COUNT</b> from /etc/login.defs.</p> <p><b>-w</b>, <b>--add-subgids</b> <i>FIRST</i>-<i>LAST</i></p>
<p>Add a range of subordinate gids to the user's account.</p><p>This option may be specified multiple times to add multiple ranges to a user's account.</p>
<p>No checks will be performed with regard to <b>SUB_GID_MIN</b>, <b>SUB_GID_MAX</b>, or <b>SUB_GID_COUNT</b> from /etc/login.defs.</p> <p><b>-W</b>, <b>--del-subgids</b> <i>FIRST</i>-<i>LAST</i></p>
<p>Remove a range of subordinate gids from the user's account.</p><p>This option may be specified multiple times to remove multiple ranges to a user's account. When both <b>--del-subgids</b> and <b>--add-subgids</b> are specified, the removal of all subordinate gid ranges happens before any subordinate gid range is added.</p>
<p>No checks will be performed with regard to <b>SUB_GID_MIN</b>, <b>SUB_GID_MAX</b>, or <b>SUB_GID_COUNT</b> from /etc/login.defs.</p> <p><b>-Z</b>, <b>--selinux-user</b> <i>SEUSER</i></p>
<p>defines the SELinux user to be mapped with <i>LOGIN</i>. An empty string (&quot;&quot;) will remove the respective entry (if any). Note that the shadow system doesn't store the selinux-user, it uses <a href="/docs/linux/man/8-semanage/">semanage</a>(8) for that.</p>
<p><b>--selinux-range</b> <i>SERANGE</i></p>
<p>defines the SELinux MLS range for the new account. Note that the shadow system doesn't store the selinux-range, it uses <b><a href="/docs/linux/man/8-semanage/">semanage</a></b>(8) for that.</p><p>This option is only valid if the <b>-Z</b> (or <b>--selinux-user</b>) option is specified.</p> <h2>CAVEATS</h2>
<p>You must make certain that the named user is not executing any processes when this command is being executed if the user's numerical user ID, the user's name, or the user's home directory is being changed. <b>usermod</b> checks this on Linux. On other operating systems it only uses utmp to check if the user is logged in.</p>
<p>You must change the owner of any <b>crontab</b> files or <b>at</b> jobs manually.</p>
<p>You must make any changes involving NIS on the NIS server.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>LASTLOG_UID_MAX</b> (number)</p>
<p>Highest user ID number for which the lastlog entries should be updated. As higher user IDs are usually tracked by remote user identity and authentication services there is no need to create a huge sparse lastlog file for them.</p><p>No <b>LASTLOG_UID_MAX</b> option present in the configuration means that there is no user ID limit for writing lastlog entries.</p> <p><b>MAIL_DIR</b> (string)</p>
<p>The mail spool directory. This is needed to manipulate the mailbox when its corresponding user account is modified or deleted. If not specified, a compile-time default is used. The parameter CREATE_MAIL_SPOOL in /etc/default/useradd determines whether the mail spool should be created.</p>
<p><b>MAIL_FILE</b> (string)</p>
<p>Defines the location of the users mail spool files relatively to their home directory.</p>
<p>The <b>MAIL_DIR</b> and <b>MAIL_FILE</b> variables are used by <b>useradd</b>, <b>usermod</b>, and <b>userdel</b> to create, move, or delete the user's mail spool.</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <p><b>SUB_GID_MIN</b> (number), <b>SUB_GID_MAX</b> (number), <b>SUB_GID_COUNT</b> (number)</p>
<p>If /etc/subuid exists, the commands <b>useradd</b> and <b>newusers</b> (unless the user already have subordinate group IDs) allocate <b>SUB_GID_COUNT</b> unused group IDs from the range <b>SUB_GID_MIN</b> to <b>SUB_GID_MAX</b> for each new user.</p><p>The default values for <b>SUB_GID_MIN</b>, <b>SUB_GID_MAX</b>, <b>SUB_GID_COUNT</b> are respectively 100000, 600100000 and 65536.</p> <p><b>SUB_UID_MIN</b> (number), <b>SUB_UID_MAX</b> (number), <b>SUB_UID_COUNT</b> (number)</p>
<p>If /etc/subuid exists, the commands <b>useradd</b> and <b>newusers</b> (unless the user already have subordinate user IDs) allocate <b>SUB_UID_COUNT</b> unused user IDs from the range <b>SUB_UID_MIN</b> to <b>SUB_UID_MAX</b> for each new user.</p><p>The default values for <b>SUB_UID_MIN</b>, <b>SUB_UID_MAX</b>, <b>SUB_UID_COUNT</b> are respectively 100000, 600100000 and 65536.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information</p>
<p>/etc/gshadow</p>
<p>Secure group account information</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration</p>
<p>/etc/passwd</p>
<p>User account information</p>
<p>/etc/shadow</p>
<p>Secure user account information</p>
<p>/etc/subgid</p>
<p>Per user subordinate group IDs</p>
<p>/etc/subuid</p>
<p>Per user subordinate user IDs</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3), <b>gpasswd</b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b>login.defs</b>(5), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8).</p>
