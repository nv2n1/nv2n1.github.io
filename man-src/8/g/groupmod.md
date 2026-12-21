---
title: "groupmod(8)"
name: "groupmod"
section: "8"
letter: "g"
url: "/docs/linux/man/8-groupmod/"
description: "groupmod – modify a group definition on the system"
---

<p>groupmod – modify a group definition on the system</p> <h2>SYNOPSIS</h2>
<pre><code>groupmod [options] GROUP</code></pre><h2>DESCRIPTION</h2>
<p>The <b>groupmod</b> command modifies the definition of the specified <i>GROUP</i> by modifying the appropriate entry in the group database.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>groupmod</b> command are:</p>
<p><b>-a</b>, <b>--append</b></p>
<p>If group members are specified with -U, append them to the existing member list, rather than replacing it.</p>
<p><b>-g</b>, <b>--gid</b> <i>GID</i></p>
<p>The group ID of the given <i>GROUP</i> will be changed to <i>GID</i>.</p><p>The value of <i>GID</i> must be a non-negative decimal integer. This value must be unique, unless the <b>-o</b> option is used.</p>
<p>Users who use the group as primary group will be updated to keep the group as their primary group.</p>
<p>Any files that have the old group ID and must continue to belong to <i>GROUP</i>, must have their group ID changed manually.</p>
<p>No checks will be performed with regard to the <b>GID_MIN</b>, <b>GID_MAX</b>, <b>SYS_GID_MIN</b>, or <b>SYS_GID_MAX</b> from /etc/login.defs.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-n</b>, <b>--new-name</b> <i>NEW_GROUP</i></p>
<p>The name of the group will be changed from <i>GROUP</i> to <i>NEW_GROUP</i> name.</p>
<p><b>-o</b>, <b>--non-unique</b></p>
<p>When used with the <b>-g</b> option, allow to change the group <i>GID</i> to a non-unique value.</p>
<p><b>-p</b>, <b>--password</b> <i>PASSWORD</i></p>
<p>The encrypted password, as returned by <b><a href="/docs/linux/man/3-crypt/">crypt</a></b>(3).</p><p><b>Note:</b> This option is not recommended because the password (or encrypted password) will be visible by users listing the processes.</p>
<p>You should make sure the password respects the system's password policy.</p> <p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes in the <i>PREFIX_DIR</i> directory and use the configuration files from the <i>PREFIX_DIR</i> directory. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p>
<p><b>-U</b>, <b>--users</b></p>
<p>A comma-separated list of usernames to add as members of the group.</p><p>The default behavior (if the <b>-g</b> and <b>-U</b> options are not specified) is defined by the <b>USERGROUPS_ENAB</b> variable in /etc/login.defs.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p>
<p>/etc/passwd</p>
<p>User account information.</p> <h2>EXIT VALUES</h2>
<p>The <b>groupmod</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>E_SUCCESS: success</p>
<p><i>2</i></p>
<p>E_USAGE: invalid command syntax</p>
<p><i>3</i></p>
<p>E_BAD_ARG: invalid argument to option</p>
<p><i>4</i></p>
<p>E_GID_IN_USE: group id already in use</p>
<p><i>6</i></p>
<p>E_NOTFOUND: specified group doesn't exist</p>
<p><i>9</i></p>
<p>E_NAME_IN_USE: group name already in use</p>
<p><i>10</i></p>
<p>E_GRP_UPDATE: can't update group file</p>
<p><i>11</i></p>
<p>E_CLEANUP_SERVICE: can't setup cleanup service</p>
<p><i>12</i></p>
<p>E_PAM_USERNAME: can't determine your username for use with pam</p>
<p><i>13</i></p>
<p>E_PAM_ERROR: pam returned an error, see syslog facility id groupmod for the PAM error message</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b>gpasswd</b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b>login.defs</b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
