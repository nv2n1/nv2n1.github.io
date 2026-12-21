---
title: "chgpasswd(8)"
name: "chgpasswd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chgpasswd/"
description: "chgpasswd – update group passwords in batch mode"
---

<p>chgpasswd – update group passwords in batch mode</p> <h2>SYNOPSIS</h2>
<pre><code>chgpasswd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chgpasswd</b> command reads a list of group name and password pairs from standard input and uses this information to update a set of existing groups. Each line is of the format:</p>
<p><i>group_name</i>:<i>password</i></p>
<p>By default the supplied password must be in clear-text, and is encrypted by <b>chgpasswd</b>.</p>
<p>The default encryption algorithm can be defined for the system with the <b>ENCRYPT_METHOD</b> variable of /etc/login.defs, and can be overwritten with the <b>-e</b>, <b>-m</b>, or <b>-c</b> options.</p>
<p>This command is intended to be used in a large system environment where many accounts are created at a single time.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>chgpasswd</b> command are:</p>
<p><b>-c</b>, <b>--crypt-method</b></p>
<p>Use the specified method to encrypt the passwords.</p><p>The available methods are <i>DES</i>, <i>MD5</i>, <i>SHA256</i>, <i>SHA512</i>, <i>YESCRYPT</i> and <i>NONE</i> if your libc supports these methods.</p> <p><b>-e</b>, <b>--encrypted</b></p>
<p>Supplied passwords are in encrypted form.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-m</b>, <b>--md5</b></p>
<p>Use MD5 encryption instead of DES when the supplied passwords are not encrypted.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-s</b>, <b>--sha-rounds</b></p>
<p>Use the specified number of rounds to encrypt the passwords.</p><p>You can only use this option with crypt method: <i>SHA256</i> <i>SHA512</i> <i>YESCRYPT</i></p>
<p>By default, the number of rounds for SHA256 or SHA512 is defined by the SHA_CRYPT_MIN_ROUNDS and SHA_CRYPT_MAX_ROUNDS variables in /etc/login.defs.</p>
<p>A minimal value of 1000 and a maximal value of 999,999,999 will be enforced for SHA256 and SHA512. The default number of rounds is 5000.</p>
<p>By default, the number of rounds for YESCRYPT is defined by the YESCRYPT_COST_FACTOR in /etc/login.defs.</p>
<p>A minimal value of 1 and a maximal value of 11 will be enforced for YESCRYPT. The default number of rounds is 5.</p> <h2>CAVEATS</h2>
<p>Remember to set permissions or umask to prevent readability of unencrypted files by other users.</p>
<p>You should make sure the passwords and the encryption method respect the system's password policy.</p> <h2>CONFIGURATION</h2>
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
<p>Note: this only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <p><b>YESCRYPT_COST_FACTOR</b> (number)</p>
<p>When <b>ENCRYPT_METHOD</b> is set to <i>YESCRYPT</i>, this defines the cost factor used by the encryption algorithm by default (when the cost factor is not specified on the command line).</p><p>With a high cost factor, it is more difficult to brute force the password. But note also that more CPU resources will be needed to authenticate users.</p>
<p>The value must be inside the 1-11 range.</p>
<p>Note: this only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <h2>FILES</h2>
<p>/etc/group</p>
<p>Group account information.</p>
<p>/etc/gshadow</p>
<p>Secure group account information.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gpasswd/">gpasswd</a></b>(1), <b><a href="/docs/linux/man/8-groupadd/">groupadd</a></b>(8), <b>login.defs</b>(5).</p>
