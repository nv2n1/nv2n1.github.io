---
title: "chpasswd(8)"
name: "chpasswd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-chpasswd/"
description: "chpasswd – update passwords in batch mode"
---

<p>chpasswd – update passwords in batch mode</p> <h2>SYNOPSIS</h2>
<pre><code>chpasswd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>chpasswd</b> command reads a list of user name and password pairs from standard input and uses this information to update a group of existing users. Each line is of the format:</p>
<p><i>user_name</i>:<i>password</i></p>
<p>By default the passwords must be supplied in clear-text, and are encrypted by <b>chpasswd</b>. Also the password age will be updated, if present.</p>
<p>By default, passwords are encrypted by PAM, but (even if not recommended) you can select a different encryption method with the <b>-e</b>, <b>-m</b>, or <b>-c</b> options.</p>
<p>Except when PAM is used to encrypt the passwords, <b>chpasswd</b> first updates all the passwords in memory, and then commits all the changes to disk if no errors occurred for any user.</p>
<p>When PAM is used to encrypt the passwords (and update the passwords in the system database) then if a password cannot be updated <b>chpasswd</b> continues updating the passwords of the next users, and will return an error code on exit.</p>
<p>This command is intended to be used in a large system environment where many accounts are created at a single time.</p> <h2>OPTIONS</h2>
<p>The options which apply to the <b>chpasswd</b> command are:</p>
<p><b>-c</b>, <b>--crypt-method</b> <i>METHOD</i></p>
<p>Use the specified method to encrypt the passwords.</p><p>The available methods are <i>DES</i>, <i>MD5</i>, <i>SHA256</i>, <i>SHA512</i>, <i>YESCRYPT</i> and <i>NONE</i> if your libc supports these methods.</p>
<p>By default, PAM is used to encrypt the passwords.</p> <p><b>-e</b>, <b>--encrypted</b></p>
<p>Supplied passwords are in encrypted form.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help message and exit.</p>
<p><b>-m</b>, <b>--md5</b></p>
<p>Use MD5 encryption instead of DES when the supplied passwords are not encrypted.</p>
<p><b>-R</b>, <b>--root</b> <i>CHROOT_DIR</i></p>
<p>Apply changes in the <i>CHROOT_DIR</i> directory and use the configuration files from the <i>CHROOT_DIR</i> directory. Only absolute paths are supported. No SELINUX support.</p>
<p><b>-P</b>, <b>--prefix</b> <i>PREFIX_DIR</i></p>
<p>Apply changes to configuration files under the root filesystem found under the directory <i>PREFIX_DIR</i>. This option does not chroot and is intended for preparing a cross-compilation target. Some limitations: NIS and LDAP users/groups are not verified. PAM authentication is using the host files. No SELINUX support.</p>
<p><b>-s</b>, <b>--sha-rounds</b> <i>ROUNDS</i></p>
<p>Use the specified number of rounds to encrypt the passwords.</p><p>You can only use this option with crypt method: <i>SHA256</i> <i>SHA512</i> <i>YESCRYPT</i></p>
<p>By default, the number of rounds for SHA256 or SHA512 is defined by the SHA_CRYPT_MIN_ROUNDS and SHA_CRYPT_MAX_ROUNDS variables in /etc/login.defs.</p>
<p>A minimal value of 1000 and a maximal value of 999,999,999 will be enforced for SHA256 and SHA512. The default number of rounds is 5000.</p>
<p>By default, the number of rounds for YESCRYPT is defined by the YESCRYPT_COST_FACTOR in /etc/login.defs.</p>
<p>A minimal value of 1 and a maximal value of 11 will be enforced for YESCRYPT. The default number of rounds is 5.</p> <h2>CAVEATS</h2>
<p>Remember to set permissions or umask to prevent readability of unencrypted files by other users.</p> <h2>CONFIGURATION</h2>
<p>The following configuration variables in /etc/login.defs change the behavior of this tool:</p>
<p><b>SHA_CRYPT_MIN_ROUNDS</b> (number), <b>SHA_CRYPT_MAX_ROUNDS</b> (number)</p>
<p>When <b>ENCRYPT_METHOD</b> is set to <i>SHA256</i> or <i>SHA512</i>, this defines the number of SHA rounds used by the encryption algorithm by default (when the number of rounds is not specified on the command line).</p><p>With a lot of rounds, it is more difficult to brute force the password. But note also that more CPU resources will be needed to authenticate users.</p>
<p>If not specified, the libc will choose the default number of rounds (5000), which is orders of magnitude too low for modern hardware.</p>
<p>The values must be inside the 1000-999,999,999 range.</p>
<p>If only one of the <b>SHA_CRYPT_MIN_ROUNDS</b> or <b>SHA_CRYPT_MAX_ROUNDS</b> values is set, then this value will be used.</p>
<p>If <b>SHA_CRYPT_MIN_ROUNDS</b> &gt; <b>SHA_CRYPT_MAX_ROUNDS</b>, the highest value will be used.</p>
<p>Note: this only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <p><b>YESCRYPT_COST_FACTOR</b> (number)</p>
<p>When <b>ENCRYPT_METHOD</b> is set to <i>YESCRYPT</i>, this defines the cost factor used by the encryption algorithm by default (when the cost factor is not specified on the command line).</p><p>With a high cost factor, it is more difficult to brute force the password. But note also that more CPU resources will be needed to authenticate users.</p>
<p>The value must be inside the 1-11 range.</p>
<p>Note: this only affect the generation of group passwords. The generation of user passwords is done by PAM and subject to the PAM configuration. It is recommended to set this variable consistently with the PAM configuration.</p> <h2>FILES</h2>
<p>/etc/passwd</p>
<p>User account information.</p>
<p>/etc/shadow</p>
<p>Secure user account information.</p>
<p>/etc/login.defs</p>
<p>Shadow password suite configuration.</p>
<p>/etc/pam.d/chpasswd</p>
<p>PAM configuration for <b>chpasswd</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-passwd/">passwd</a></b>(1), <b><a href="/docs/linux/man/8-newusers/">newusers</a></b>(8), <b>login.defs</b>(5), <b><a href="/docs/linux/man/8-useradd/">useradd</a></b>(8).</p>
