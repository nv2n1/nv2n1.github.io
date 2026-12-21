---
title: "newusers(8)"
name: "newusers"
section: "8"
letter: "n"
url: "/docs/linux/man/8-newusers/"
description: "newusers – update and create new users in batch"
---

<p>newusers – update and create new users in batch</p> <h2>SYNOPSIS</h2>
<pre><code>newusers [options] [file]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>newusers</b> command reads a <i>file</i> (or the standard input by default) and uses this information to update a set of existing users or to create new users. Each line is in the same format as the standard password file (see <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5)) with the exceptions explained below:</p>
<p>pw_name:pw_passwd:pw_uid:pw_gid:pw_gecos:pw_dir:pw_shell</p>
<p><i>pw_name</i></p>
<p>This is the name of the user.</p><p>It can be the name of a new user or the name of an existing user (or a user created before by <b>newusers</b>). In case of an existing user, the user's information will be changed, otherwise a new user will be created.</p> <p><i>pw_passwd</i></p>
<p>If this field is not empty, it will be encrypted and used as the new value of the encrypted password.</p>
<p><i>pw_uid</i></p>
<p>This field is used to define the UID of the user.</p><p>If the field is empty, a new (unused) UID will be defined automatically by <b>newusers</b>.</p>
<p>If this field contains a number, this number will be used as the UID.</p>
<p>If this field contains the name of an existing user (or the name of a user created before by <b>newusers</b>), the UID of the specified user will be used.</p>
<p>If the UID of an existing user is changed, the files ownership of the user's file should be fixed manually.</p> <p><i>pw_gid</i></p>
<p>This field is used to define the primary group ID for the user.</p><p>If this field contains the name of an existing group (or a group created before by <b>newusers</b>), the GID of this group will be used as the primary group ID for the user.</p>
<p>If this field is a number, this number will be used as the primary group ID of the user. If no groups exist with this GID, a new group will be created with this GID, and the name of the user.</p>
<p>If this field is empty, a new group will be created with the name of the user and a GID will be automatically defined by <b>newusers</b> to be used as the primary group ID for the user and as the GID for the new group.</p>
<p>If this field contains the name of a group which does not exist (and was not created before by <b>newusers</b>), a new group will be created with the specified name and a GID will be automatically defined by <b>newusers</b> to be used as the primary group ID for the user and GID for the new group.</p> <p><i>pw_gecos</i></p>
<p>This field is copied in the GECOS field of the user.</p>
<p><i>pw_dir</i></p>
<p>This field is used to define the home directory of the user.</p><p>If this field does not specify an existing directory, the specified directory is created, with ownership set to the user being created or updated and its primary group. Note that <i>newusers does not create parent directories </i> of the new user's home directory. The newusers command will fail to create the home directory if the parent directories do not exist, and will send a message to stderr informing the user of the failure. The newusers command will not halt or return a failure to the calling shell if it fails to create the home directory, it will continue to process the batch of new users specified.</p>
<p>If the home directory of an existing user is changed, <b>newusers</b> does not move or copy the content of the old directory to the new location. This should be done manually.</p> <p><i>pw_shell</i></p>
<p>This field defines the shell of the user. No checks are performed on this field.</p>
<p><b>newusers</b> first tries to create or change all the specified users, and then write these changes to the user or group databases. If an error occurs (except in the final writes to the databases), no changes are committed to the databases.</p>
<p>During this first pass, users are created with a locked password (and passwords are not changed for the users which are not created). A second pass is used to update the passwords using PAM. Failures to update a password are reported, but will not stop the other password updates.</p>
<p>This command is intended to be used in a large system environment where many accounts are updated at a single time.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>newusers</b> command are:</p>
<p><b>--badname</b> </p>
<p>Allow names that do not conform to standards.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-r</b>, <b>--system</b></p>
<p>Create a system account.</p><p>System users will be created with no aging information in /etc/shadow, and their numeric identifiers are chosen in the <b>SYS_UID_MIN</b>-<b>SYS_UID_MAX</b> range, defined in login.defs, instead of <b>UID_MIN</b>-<b>UID_MAX</b> (and their <b>GID</b> counterparts for the creation of groups).</p> <p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p> <h2>CAVEATS</h2>
<p>The input file must be protected since it contains unencrypted passwords.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>GID_MAX</b> (number), <b>GID_MIN</b> (number)</p>
<p>Range of group IDs used for the creation of regular groups by <b>useradd</b>, <b>groupadd</b>, or <b>newusers</b>.</p><p>The default value for <b>GID_MIN</b> (resp. <b>GID_MAX</b>) is 1000 (resp. 60000).</p> <p><b>HOME_MODE</b> (number)</p>
<p>The mode for new home directories. If not specified, the <b>UMASK</b> is used to create the mode.</p><p><b>useradd</b> and <b>newusers</b> use this to set the mode of the home directory they create.</p> <p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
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
<p>It is also used by <b>pam_umask</b> as the default umask value.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p>
<p>/etc/pam.d/newusers</p>
<p>PAM configuration for <b>newusers</b>.</p>
<p>/etc/subgid</p>
<p>Per user subordinate group IDs.</p>
<p>/etc/subuid</p>
<p>Per user subordinate user IDs.</p> <h2>SEE ALSO</h2>
<p><b>login.defs</b>(5), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8).</p>
