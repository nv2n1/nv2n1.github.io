---
title: "groupadd(8)"
name: "groupadd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-groupadd/"
description: "groupadd – create a new group"
---

<p>groupadd – create a new group</p> <h2>SYNOPSIS</h2>
<pre><code>groupadd [OPTIONS] NEWGROUP</code></pre><h2>DESCRIPTION</h2>
<p>The <b>groupadd</b> command creates a new group account using the values specified on the command line plus the default values from the system. The new group will be entered into the system files as needed.</p>
<p>Groupnames may contain only lower and upper case letters, digits, underscores, or dashes. They can end with a dollar sign. Dashes are not allowed at the beginning of the groupname. Fully numeric groupnames and groupnames . or .. are also disallowed.</p>
<p>On Ubuntu, the same constraints as Debian are in place, with the additional constraint that the groupname cannot be fully numeric, including octal and hexadecimal syntax.</p>
<p>Groupnames may only be up to 32 characters long.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>groupadd</b> command are:</p>
<p><b>-f</b>, <b>--force</b></p>
<p>This option causes the command to simply exit with success status if the specified group already exists. When used with <b>-g</b>, and the specified GID already exists, another (unique) GID is chosen (i.e. <b>-g</b> is turned off).</p>
<p><b>-g</b>, <b>--gid</b> <i>GID</i></p>
<p>The numerical value of the group's ID. <i>GID</i> must be unique, unless the <b>-o</b> option is used. The value must be non-negative. The default is to use the smallest ID value greater than or equal to <b>GID_MIN</b> and greater than every other group.</p><p>See also the <b>-r</b> option and the <b>GID_MAX</b> description.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-K</b>, <b>--key</b> <i>KEY</i>=<i>VALUE</i></p>
<p>Overrides /etc/login.defs defaults (GID_MIN, GID_MAX and others). Multiple <b>-K</b> options can be specified.</p><p>Example: <b>-K</b> <i>GID_MIN</i>=<i>100</i>  <b>-K</b> <i>GID_MAX</i>=<i>499</i></p>
<p>Note: <b>-K</b> <i>GID_MIN</i>=<i>10</i>,<i>GID_MAX</i>=<i>499</i> doesn't work yet.</p> <p><b>-o</b>, <b>--non-unique</b></p>
<p>permits the creation of a group with an already used numerical ID. As a result, for this <i>GID</i>, the mapping towards group <i>NEWGROUP</i> may not be unique.</p>
<p><b>-p</b>, <b>--password</b> <i>PASSWORD</i></p>
<p>defines an initial password for the group account. PASSWORD is expected to be encrypted, as returned by <b>crypt </b>(3).</p><p>Without this option, the group account will be locked and with no password defined, i.e. a single exclamation mark in the respective field of ths system account file /etc/group or /etc/gshadow.</p>
<p><b>Note:</b> This option is not recommended because the password (or encrypted password) will be visible by users listing the processes.</p>
<p>You should make sure the password respects the system's password policy.</p> <p><b>-r</b>, <b>--system</b></p>
<p>Create a system group.</p><p>The numeric identifiers of new system groups are chosen in the <b>SYS_GID_MIN</b>-<b>SYS_GID_MAX</b> range, defined in login.defs, instead of <b>GID_MIN</b>-<b>GID_MAX</b>.</p> <p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes to configuration files under the root filesystem found under the directory <i>PREFIX_DIR</i>. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p>
<p><b>-U</b>, <b>--users</b></p>
<p>A comma-separated list of usernames to add as members of the group.</p><p>The default behavior (if the <b>-g</b>, <b>-N</b>, and <b>-U</b> options are not specified) is defined by the <b>USERGROUPS_ENAB</b> variable in /etc/login.defs.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>GID_MAX</b> (number), <b>GID_MIN</b> (number)</p>
<p>Range of group IDs used for the creation of regular groups by <b>useradd</b>, <b>groupadd</b>, or <b>newusers</b>.</p><p>The default value for <b>GID_MIN</b> (resp. <b>GID_MAX</b>) is 1000 (resp. 60000).</p> <p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <p><b>SYS_GID_MAX</b> (number), <b>SYS_GID_MIN</b> (number)</p>
<p>Range of group IDs used for the creation of system groups by <b>useradd</b>, <b>groupadd</b>, or <b>newusers</b>.</p><p>The default value for <b>SYS_GID_MIN</b> (resp. <b>SYS_GID_MAX</b>) is 101 (resp. <b>GID_MIN</b>-1).</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p> <h2>CAVEATS</h2>
<p>You may not add a NIS or LDAP group. This must be performed on the corresponding server.</p>
<p>If the groupname already exists in an external group database such as NIS or LDAP, <b>groupadd</b> will deny the group creation request.</p> <h2>EXIT VALUES</h2>
<p>The <b>groupadd</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>2</i></p>
<p>invalid command syntax</p>
<p><i>3</i></p>
<p>invalid argument to option</p>
<p><i>4</i></p>
<p>GID is already used (when called without <b>-o</b>)</p>
<p><i>9</i></p>
<p>group name is already used</p>
<p><i>10</i></p>
<p>can't update group file</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b>gpasswd</b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b>login.defs</b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
