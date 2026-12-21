---
title: "groupdel(8)"
name: "groupdel"
section: "8"
letter: "g"
url: "/docs/linux/man/8-groupdel/"
description: "groupdel – delete a group"
---

<p>groupdel – delete a group</p> <h2>SYNOPSIS</h2>
<pre><code>groupdel [options] GROUP</code></pre><h2>DESCRIPTION</h2>
<p>The <b>groupdel</b> command modifies the system account files, deleting all entries that refer to <i>GROUP</i>. The named group must exist.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>groupdel</b> command are:</p>
<p><b>-f</b>, <b>--force</b></p>
<p>This option forces the removal of the group, even if there's some user having the group as the primary one.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes in the <i>PREFIX_DIR</i> directory and use the configuration files from the <i>PREFIX_DIR</i> directory. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p> <h2>CAVEATS</h2>
<p>You may not remove the primary group of any existing user. You must remove the user before you remove the group.</p>
<p>You should manually check all file systems to ensure that no files remain owned by this group.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p> <h2>EXIT VALUES</h2>
<p>The <b>groupdel</b> command exits with the following values:</p>
<p><i>0</i></p>
<p>success</p>
<p><i>2</i></p>
<p>invalid command syntax</p>
<p><i>6</i></p>
<p>specified group doesn't exist</p>
<p><i>8</i></p>
<p>can't remove user's primary group</p>
<p><i>10</i></p>
<p>can't update group file</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chfn/">chfn</a></b>(1), <b><a href="/docs/linux/man/1-chsh/">chsh</a></b>(1), <b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b>gpasswd</b>(8), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8), <b><a href="/docs/linux/man/8-userdel/">userdel</a></b>(8), <b><a href="/docs/linux/man/8-usermod/">usermod</a></b>(8).</p>
