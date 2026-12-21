---
title: "userdel(8)"
name: "userdel"
section: "8"
letter: "u"
url: "/docs/linux/man/8-userdel/"
description: "userdel – delete a user account and related files"
---

<p>userdel – delete a user account and related files</p> <h2>SYNOPSIS</h2>
<pre><code>userdel [options] LOGIN</code></pre><h2>DESCRIPTION</h2>
<p><b>userdel</b> is a low level utility for removing users. On Debian, administrators should usually use <b><a href="/docs/linux/man/8-deluser/">deluser</a></b>(8) instead.</p>
<p>The <b>userdel</b> command modifies the system account files, deleting all entries that refer to the user name <i>LOGIN</i>. The named user must exist.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>userdel</b> command are:</p>
<p><b>-f</b>, <b>--force</b></p>
<p>This option forces the removal of the user account and any other requested actions, skipping any safety checks.</p><p><i>Note:</i> This option is dangerous and may leave your system in an inconsistent state.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-r</b>, <b>--remove</b></p>
<p>Files in the user's home directory will be removed along with the home directory itself and the user's mail spool. Files located in other file systems will have to be searched for and deleted manually.</p><p>The mail spool is defined by the <b>MAIL_DIR</b> variable in the login.defs file.</p> <p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes in the <i>PREFIX_DIR</i> directory and use the configuration files from the <i>PREFIX_DIR</i> directory. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p>
<p><b>-Z</b>, <b>--selinux-user</b></p>
<p>Remove any SELinux user mapping for the user's login.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>MAIL_DIR</b> (string)</p>
<p>The mail spool directory. This is needed to manipulate the mailbox when its corresponding user account is modified or deleted. If not specified, a compile-time default is used. The parameter CREATE_MAIL_SPOOL in /etc/default/useradd determines whether the mail spool should be created.</p>
<p><b>MAIL_FILE</b> (string)</p>
<p>Defines the location of the users mail spool files relatively to their home directory.</p>
<p>The <b>MAIL_DIR</b> and <b>MAIL_FILE</b> variables are used by <b>useradd</b>, <b>usermod</b>, and <b>userdel</b> to create, move, or delete the user's mail spool.</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <p><b>USERDEL_CMD</b> (string)</p>
<p>If defined, this command is run when removing a user. It should remove any at/cron/print jobs etc. owned by the user to be removed (passed as the first argument).</p><p>The return code of the script is not taken into account.</p>
<p>Here is an example script, which removes the user's cron, at and print jobs:</p>
 <pre>#! /bin/sh
# Check for the required argument.
if [ $# != 1 ]; then
	echo &quot;Usage: $0 username&quot;
	exit 1
fi
# Remove cron jobs.
crontab -r -u $1
# Remove at jobs.
# Note that it will remove any jobs owned by the same UID,
# even if it was shared by a different username.
AT_SPOOL_DIR=/var/spool/cron/atjobs
find $AT_SPOOL_DIR -name &quot;[^.]*&quot; -type f -user $1 -delete \;
# Remove print jobs.
lprm $1
# All done.
exit 0
      </pre>  <p><b>USERGROUPS_ENAB</b> (boolean)</p>
<p>If set to <i>yes</i>, <b>userdel</b> will remove the user's group if it contains no more members, and <b>useradd</b> will create by default a group with the name of the user.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p>
<p>/etc/shadow-maint/userdel-pre.d/*, /etc/shadow-maint/userdel-post.d/*</p>
<p>Run-part files to execute during user deletion. The environment variable <b>ACTION</b> will be populated with <b>userdel</b> and <b>SUBJECT</b> with the username. userdel-pre.d will be executed prior to any user deletion. userdel-post.d will execute after user deletion. If a script exits non-zero then execution will terminate.</p>
<p>/etc/subgid</p>
<p>Per user subordinate group IDs.</p>
<p>/etc/subuid</p>
<p>Per user subordinate user IDs.</p> <h2>EXIT VALUES</h2>
<p>The <b>userdel</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>1</i></p>
<p>can't update password file</p>
<p><i>2</i></p>
<p>invalid command syntax</p>
<p><i>6</i></p>
<p>specified user doesn't exist</p>
<p><i>8</i></p>
<p>user currently logged in</p>
<p><i>10</i></p>
<p>can't update group file</p>
<p><i>12</i></p>
<p>can't remove home directory</p> <h2>CAVEATS</h2>
<p><b>userdel</b> will not allow you to remove an account if there are running processes which belong to this account. In that case, you may have to kill those processes or lock the user's password or account and remove the account later. The <b>-f</b> option can force the deletion of this account.</p>
<p>You should manually check all file systems to ensure that no files remain owned by this user.</p>
<p>You may not remove any NIS attributes on a NIS client. This must be performed on the NIS server.</p>
<p>If <b>USERGROUPS_ENAB</b> is defined to <i>yes</i> in /etc/login.defs, <b>userdel</b> will delete the group with the same name as the user. To avoid inconsistencies in the passwd and group databases, <b>userdel</b> will check that this group is not used as a primary group for another user, and will just warn without deleting the group otherwise. The <b>-f</b> option can force the deletion of this group.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b>login.defs</b>(5), <b>gpasswd</b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b><a href="/docs/linux/man/5-subgid/">subgid</a></b>(5), <b><a href="/docs/linux/man/5-subuid/">subuid</a></b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
