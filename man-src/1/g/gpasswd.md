---

title: "gpasswd(1)"
name: "gpasswd"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpasswd/"
description: "gpasswd – administer /etc/group and /etc/gshadow"
---

<p>gpasswd – administer /etc/group and /etc/gshadow</p> <h2>SYNOPSIS</h2>
<pre><code>gpasswd [option] group</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gpasswd</b> command is used to administer /etc/group, and /etc/gshadow. Every group can have administrators, members and a password.</p>
<p>System administrators can use the <b>-A</b> option to define group administrator(s) and the <b>-M</b> option to define members. They have all rights of group administrators and members.</p>
<p><b>gpasswd</b> called by a group administrator with a group name only prompts for the new password of the <i>group</i>.</p>
<p>If a password is set the members can still use <b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1) without a password, and non-members must supply the password.</p> <h3>Notes about group passwords</h3>
<p>Group passwords are an inherent security problem since more than one person is permitted to know the password. However, groups are a useful tool for permitting co-operation between different users.</p> <h2>OPTIONS</h2>
<p>Except for the <b>-A</b> and <b>-M</b> options, the options cannot be combined.</p>
<p>The options which apply to the <b>gpasswd</b> command are:</p>
<p><b>-a</b>, <b>--add</b> <i>user</i></p>
<p>Add the <i>user</i> to the named <i>group</i>.</p>
<p><b>-d</b>, <b>--delete</b> <i>user</i></p>
<p>Remove the <i>user</i> from the named <i>group</i>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-Q</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-r</b>, <b>--remove-password</b></p>
<p>Remove the password from the named <i>group</i>. The group password will be empty. Only group members will be allowed to use <b>newgrp</b> to join the named <i>group</i>.</p>
<p><b>-R</b>, <b>--restrict</b></p>
<p>Restrict the access to the named <i>group</i>. The group password is set to &quot;!&quot;. Only group members with a password will be allowed to use <b>newgrp</b> to join the named <i>group</i>.</p>
<p><b>-A</b>, <b>--administrators</b> <i>user</i>,...</p>
<p>Set the list of administrative users.</p>
<p><b>-M</b>, <b>--members</b> <i>user</i>,...</p>
<p>Set the list of group members.</p> <h2>CAVEATS</h2>
<p>This tool only operates on the /etc/group and /etc/gshadow files. Thus you cannot change any NIS or LDAP group. This must be performed on the corresponding server.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>ENCRYPT_METHOD</b> (string)</p>
<p>This defines the system default encryption algorithm for encrypting passwords (if no algorithm is specified on the command line).</p><p>It can take one of these values: <i>DES</i> (default), <i>MD5</i>, <i>SHA256</i>, <i>SHA512</i>, <i>YESCRYPT</i>. MD5 and DES should not be used for new hashes, see <a href="/docs/linux/man/5-crypt/">crypt</a>(5) for recommendations.</p>
<p>Note: this parameter overrides the <b>MD5_CRYPT_ENAB</b> variable.</p>
<p>Note: this only affects the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <p><b>MAX_MEMBERS_PER_GROUP</b> (number)</p>
<p>Maximum members per group entry. When the maximum is reached, a new group entry (line) is started in /etc/group (with the same name, same password, and same GID).</p><p>The default value is 0, meaning that there are no limits in the number of members in a group.</p>
<p>This feature (split group) permits to limit the length of lines in the group file. This is useful to make sure that lines for NIS groups are not larger than 1024 characters.</p>
<p>If you need to enforce such limit, you can use 25.</p>
<p>Note: split groups may not be supported by all tools (even in the Shadow toolsuite). You should not use this variable unless you really need it.</p> <p><b>MD5_CRYPT_ENAB</b> (boolean)</p>
<p>Indicate if passwords must be encrypted using the MD5-based algorithm. If set to <i>yes</i>, new passwords will be encrypted using the MD5-based algorithm compatible with the one used by recent releases of FreeBSD. It supports passwords of unlimited length and longer salt strings. Set to <i>no</i> if you need to copy encrypted passwords to other systems which don't understand the new algorithm. Default is <i>no</i>.</p><p>This variable is superseded by the <b>ENCRYPT_METHOD</b> variable or by any command line option used to configure the encryption algorithm.</p>
<p>This variable is deprecated. You should use <b>ENCRYPT_METHOD</b>.</p>
<p>Note: this only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <p><b>SHA_CRYPT_MIN_ROUNDS</b> (number), <b>SHA_CRYPT_MAX_ROUNDS</b> (number)</p>
<p>When <b>ENCRYPT_METHOD</b> is set to <i>SHA256</i> or <i>SHA512</i>, this defines the number of SHA rounds used by the encryption algorithm by default (when the number of rounds is not specified on the command line).</p><p>With a lot of rounds, it is more difficult to brute force the password. But note also that more CPU resources will be needed to authenticate users.</p>
<p>If not specified, the libc will choose the default number of rounds (5000), which is orders of magnitude too low for modern hardware.</p>
<p>The values must be inside the 1000-999,999,999 range.</p>
<p>If only one of the <b>SHA_CRYPT_MIN_ROUNDS</b> or <b>SHA_CRYPT_MAX_ROUNDS</b> values is set, then this value will be used.</p>
<p>If <b>SHA_CRYPT_MIN_ROUNDS</b> &gt; <b>SHA_CRYPT_MAX_ROUNDS</b>, the highest value will be used.</p>
<p>Note: this only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-newgrp/">newgrp</a></b>(1), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b><a href="/docs/linux/man/8-groupdel/">groupdel</a></b>(8), <b><a href="/docs/linux/man/8-groupmod/">groupmod</a></b>(8), <b><a href="/docs/linux/man/8-grpck/">grpck</a></b>(8), <b><a href="/docs/linux/man/5-group/">group</a></b>(5), <b><a href="/docs/linux/man/5-gshadow/">gshadow</a></b>(5).</p>
