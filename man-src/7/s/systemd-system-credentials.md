---
title: "systemd.system-credentials(7)"
name: "systemd-system-credentials"
section: "7"
letter: "s"
url: "/docs/linux/man/7-systemd-system-credentials/"
description: "systemd.system-credentials – System Credentials"
---

<p>systemd.system-credentials – System Credentials</p> <h2>DESCRIPTION</h2>
<p><b>System and Service Credentials</b>[1] are data objects that may be passed into booted systems or system services as they are invoked. They can be acquired from various external sources, and propagated into the system and from there into system services. Credentials may optionally be encrypted with a machine-specific key and/or locked to the local TPM2 device, and are only decrypted when the consuming service is invoked.</p>
<p>System credentials may be used to provision and configure various aspects of the system. Depending on the consuming component credentials are only used on initial invocations or are needed for all invocations.</p>
<p>Credentials may be used for any kind of data, binary or text, and may carry passwords, secrets, certificates, cryptographic key material, identity information, configuration, and more.</p> <h2>WELL KNOWN SYSTEM CREDENTIALS</h2>
<p><i>firstboot.keymap</i></p>
<p>The console key mapping to set (e.g. &quot;de&quot;). Read by <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1), and only honoured if no console keymap has been configured before.</p><p>Added in version 252.</p> <p><i>firstboot.hostname</i></p>
<p>This credential specifies the static system hostname to set during first boot. The user will not be prompted for the hostname. Note that this controls the static hostname, not the transient hostname, and only has an effect on first boot, unlike <i>system.hostname</i> (see below). Read by <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) and only honoured if no static hostname has been configured before.</p><p>Added in version 261.</p> <p><i>firstboot.locale</i>, <i>firstboot.locale-messages</i></p>
<p>The system locale to set (e.g. &quot;de_DE.UTF-8&quot;). Read by <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1), and only honoured if no locale has been configured before. <i>firstboot.locale</i> sets &quot;LANG&quot;, while <i>firstboot.locale-message</i> sets &quot;LC_MESSAGES&quot;.</p><p>Added in version 252.</p> <p><i>firstboot.timezone</i></p>
<p>The system timezone to set (e.g. &quot;Europe/Berlin&quot;). Read by <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1), and only honoured if no system timezone has been configured before.</p><p>Added in version 252.</p> <p><i>firstboot.machine-tags</i></p>
<p>The machine tags to set, as a colon-separated list (e.g. &quot;webserver:frontend:berlin&quot;). Read by <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1), and only honoured if /etc/machine-info has not been configured before. Written into the <i>TAGS=</i> field of that file, see <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5) for details.</p><p>Added in version 261.</p> <p><i>login.issue</i></p>
<p>The data of this credential is written to /etc/issue.d/50-provision.conf, if the file does not exist yet. <b><a href="/docs/linux/man/8-agetty/">agetty</a></b>(8) reads this file and shows its contents at the login prompt of terminal logins. See <b><a href="/docs/linux/man/5-issue/">issue</a></b>(5) for details.</p><p>Consumed by /usr/lib/tmpfiles.d/provision.conf, see <b>tmpfiles.d</b>(5).</p>
<p>Added in version 252.</p> <p><i>login.motd</i></p>
<p>The data of this credential is written to /etc/motd.d/50-provision.conf, if the file does not exist yet. <b><a href="/docs/linux/man/8-pam_motd/">pam_motd</a></b>(8) reads this file and shows its contents as &quot;message of the day&quot; during terminal logins. See <b><a href="/docs/linux/man/5-motd/">motd</a></b>(5) for details.</p><p>Consumed by /usr/lib/tmpfiles.d/provision.conf, see <b>tmpfiles.d</b>(5).</p>
<p>Added in version 252.</p> <p><i>network.hosts</i></p>
<p>The data of this credential is written to /etc/hosts, if the file does not exist yet. See <b><a href="/docs/linux/man/5-hosts/">hosts</a></b>(5) for details.</p><p>Consumed by /usr/lib/tmpfiles.d/provision.conf, see <b>tmpfiles.d</b>(5).</p>
<p>Added in version 252.</p> <p><i>network.dns</i>, <i>network.search_domains</i></p>
<p>DNS server information and search domains. Read by <b>systemd-resolved.service</b>(8).</p><p>Added in version 253.</p> <p><i>network.conf.*</i>, <i>network.link.*</i>, <i>network.netdev.*</i>, <i>network.network.*</i></p>
<p>Configures network devices. Read by <b>systemd-network-generator.service</b>(8). These credentials should contain valid <b>networkd.conf</b>(5), <b>systemd.link</b>(5), <b>systemd.netdev</b>(5), <b>systemd.network</b>(5) configuration data. From each matching credential a separate file is created. Example: the contents of a credential network.link.50-foobar will be copied into a file 50-foobar.link.</p><p>Note that the resulting files are created world-readable, it is hence recommended to not include secrets in these credentials, but supply them via separate credentials directly to systemd-networkd.service, e.g. <i>network.wireguard.*</i> as described below.</p>
<p>Added in version 256.</p> <p><i>network.wireguard.*</i></p>
<p>Configures secrets for WireGuard netdevs. Read by <b>systemd-networkd.service</b>(8). For more information, refer to the <b>[WireGuard]</b> section of <b>systemd.netdev</b>(5).</p><p>Added in version 256.</p> <p><i>passwd.hashed-password.root</i>, <i>passwd.plaintext-password.root</i></p>
<p>May contain the password (either in UNIX hashed format, or in plaintext) for the root users. Read by both <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) and <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8), and only honoured if no root password has been configured before.</p><p>Added in version 252.</p> <p><i>passwd.shell.root</i></p>
<p>The path to the shell program (e.g. &quot;/bin/bash&quot;) for the root user. Read by both <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) and <b><a href="/docs/linux/man/8-systemd-sysusers/">systemd-sysusers</a></b>(8), and only honoured if no root shell has been configured before.</p><p>Added in version 252.</p> <p><i>ssh.ephemeral-authorized_keys-all</i></p>
<p>Provides additional public keys, given in the customary authorized_keys format, for all users, for incoming connections via the generated <b>AF_VSOCK</b> and <b>AF_UNIX</b> socket units.</p><p>The intended use of this is for a host system (in either VM or container configurations) to generate a keypair and inject the public key into the guest, using the private key to connect to any user account on the guest via ssh, without further authentication.</p>
<p>Consumed by <b>systemd-ssh-generator</b>(8).</p>
<p>Added in version 256.</p> <p><i>ssh.authorized_keys.root</i></p>
<p>The data of this credential is written to /root/.ssh/authorized_keys, if the file does not exist yet. This allows provisioning SSH access for the system's root user.</p><p>Consumed by /usr/lib/tmpfiles.d/provision.conf, see <b>tmpfiles.d</b>(5).</p>
<p>Added in version 252.</p> <p><i>ssh.listen</i></p>
<p>May be used to configure SSH sockets the system shall be reachable on. See <b>systemd-ssh-generator</b>(8) for details.</p><p>Added in version 256.</p> <p><i>sysusers.extra</i></p>
<p>Additional <b>sysusers.d</b>(5) lines to process during boot.</p><p>Added in version 252.</p> <p><i>sysctl.extra</i></p>
<p>Additional <b>sysctl.d</b>(5) lines to process during boot.</p><p>Added in version 252.</p> <p><i>tmpfiles.extra</i></p>
<p>Additional <b>tmpfiles.d</b>(5) lines to process during boot.</p><p>Added in version 252.</p> <p><i>fstab.extra</i></p>
<p>Additional mounts to establish at boot. For details, see <b><a href="/docs/linux/man/8-systemd-fstab-generator/">systemd-fstab-generator</a></b>(8).</p><p>Added in version 254.</p> <p><i>vconsole.keymap</i>, <i>vconsole.keymap_toggle</i>, <i>vconsole.font</i>, <i>vconsole.font_map</i>, <i>vconsole.font_unimap</i></p>
<p>Console settings to apply, see <b>systemd-vconsole-setup.service</b>(8) for details.</p><p>Added in version 253.</p> <p><i>getty.auto</i></p>
<p>Used for controlling the execution mode of systemd-getty-generator. See <b><a href="/docs/linux/man/8-systemd-getty-generator/">systemd-getty-generator</a></b>(8) for details.</p><p>Added in version 258.</p> <p><i>getty.ttys.serial</i>, <i>getty.ttys.container</i></p>
<p>Used for spawning additional login prompts, see <b><a href="/docs/linux/man/8-systemd-getty-generator/">systemd-getty-generator</a></b>(8) for details.</p><p>Added in version 254.</p> <p><i>journal.forward_to_socket</i></p>
<p>Used by <b><a href="/docs/linux/man/8-systemd-journald/">systemd-journald</a></b>(8) to determine where to forward log messages for socket forwarding, see <b>journald.conf</b>(5) for details.</p><p>Added in version 256.</p> <p><i>journal.storage</i></p>
<p>Used by <b><a href="/docs/linux/man/8-systemd-journald/">systemd-journald</a></b>(8) to determine where to store journal files, see <b>journald.conf</b>(5) for details.</p><p>Added in version 256.</p> <p><i>vmm.notify_socket</i></p>
<p>Configures an <b><a href="/docs/linux/man/3-sd_notify/">sd_notify</a></b>(3) compatible <b>AF_VSOCK</b> socket the service manager will report status information, ready notification and exit status on. For details see <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</p><p>Added in version 253.</p> <p><i>shell.prompt.prefix</i>, <i>shell.prompt.suffix</i></p>
<p>Defines strings to prefix and suffix any interactive UNIX shell prompt with. For details see <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8).</p><p>Added in version 257.</p> <p><i>shell.welcome</i></p>
<p>Define a string to print when an interactive UNIX shell initializes. For details see <b><a href="/docs/linux/man/8-pam_systemd/">pam_systemd</a></b>(8).</p><p>Added in version 257.</p> <p><i>system.machine_id</i></p>
<p>Takes a 128bit ID to initialize the machine ID from (if it is not set yet). Interpreted by the service manager (PID 1). For details see <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1).</p><p>Added in version 254.</p> <p><i>system.hostname</i></p>
<p>Accepts a (transient) hostname to configure during early boot. The static hostname specified in /etc/hostname, if configured, takes precedence over this setting. Interpreted by the service manager (PID 1). For details see <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1). Also see <i>firstboot.hostname</i> above.</p><p>Added in version 254.</p> <p><i>home.add-signing-key.*</i></p>
<p>Adds a new signing key for user records to the system. The credential contents should contain a user signing key, for example as reported by <b>homectl get-signing-key</b>. Multiple keys may be specified, and they will be put in place under the name of the credential name suffix (which must itself carry the .public suffix). For details see <b>homectl</b>(1).</p><p>Added in version 258.</p> <p><i>home.create.*</i></p>
<p>Creates a new home area for the specified user with the user record data passed in. For details see <b>homectl</b>(1).</p><p>Added in version 256.</p> <p><i>home.register.*</i></p>
<p>Registers an existing home area for the specified user with the user record data passed in. For details see <b>homectl</b>(1).</p><p>Added in version 258.</p> <p><i>cryptsetup.passphrase</i>, <i>cryptsetup.tpm2-pin</i>, <i>cryptsetup.fido2-pin</i>, <i>cryptsetup.pkcs11-pin</i>, <i>cryptsetup.luks2-pin</i></p>
<p>Specifies the passphrase/PINs to use for unlock encrypted storage volumes. For details see <b><a href="/docs/linux/man/8-systemd-cryptsetup/">systemd-cryptsetup</a></b>(8).</p><p>Added in version 256.</p> <p><i>systemd.extra-unit.*</i>, <i>systemd.unit-dropin.*</i></p>
<p>These credentials specify extra units and drop-ins to add to the system. For details see <b><a href="/docs/linux/man/8-systemd-debug-generator/">systemd-debug-generator</a></b>(8).</p><p>Added in version 256.</p> <p><i>udev.conf.*</i>, <i>udev.rules.*</i></p>
<p>Configures udev configuration file and udev rules. Read by systemd-udev-load-credentials.service, which invokes <b>udevadm control --load-credentials</b>. These credentials directly translate to a matching <b>udev.conf</b>(5) or <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7) rules file. Example: the contents of a credential udev.conf.50-foobar will be copied into a file /run/udev/udev.conf.d/50-foobar.conf, and udev.rules.50-foobar will be copied into a file /run/udev/rules.d/50-foobar.rules. See <b><a href="/docs/linux/man/7-udev/">udev</a></b>(7), <b>udev.conf</b>(5), and <b><a href="/docs/linux/man/8-udevadm/">udevadm</a></b>(8) for details.</p><p>Added in version 256.</p> <p><i>import.pull</i></p>
<p>Specified disk images (tarballs and DDIs) to automatically download and install at boot. For details see <b>systemd-import-generator</b>(8).</p><p>Added in version 257.</p> <p><i>userdb.user.*</i>, <i>userdb.group.*</i>, <i>userdb.transient.user.*</i>, <i>userdb.transient.group.*</i></p>
<p>Configure JSON user and group records. Read by systemd-userdb-load-credentials.service, which invokes <b>userdbctl load-credentials</b>. These credentials directly translate to matching <b>JSON User</b>[2] and <b>JSON Group</b>[3] records. Example: the contents of a credential userdb.user.foobar will be copied into a file /etc/userdb/foobar.user, and userdb.group.foobar will be copied into a file /etc/userdb/foobar.group. Symlinks for the uid/gid will also be created in /etc/userdb/, as well as the corresponding.membership files. See <b>systemd-userdbd.service</b>(8), <b><a href="/docs/linux/man/8-nss-systemd/">nss-systemd</a></b>(8), and <b>userdbctl</b>(1) for details.</p><p>Any passed user records must contain uid and gid fields. Any passed group records must contain a gid field. For both user and group records, the credential suffix (for &quot;userdb.user.foobar&quot; the suffix is &quot;foobar&quot;) must match the user or group name field from the user or group record.</p>
<p>Note that the records created for <i>userdb.user.*</i> and <i>userdb.group.*</i> credentials are created in /etc/userdb/ and the records created for <i>userdb.transient.user.*</i> and <i>userdb.transient.group.*</i> are created in /run/userdb/ (/etc/passwd and /etc/group are not modified).</p>
<p>Added in version 258.</p> <p><i>fsck.*</i></p>
<p>Read by systemd-fsck@.service, systemd-fsck-root.service, and systemd-fsck-usr.service. See <b>systemd-fsck@.service</b>(8) for more details.</p><p>Added in version 258.</p> <p><i>quotacheck.*</i></p>
<p>Read by systemd-quotacheck@.service and systemd-quotacheck-root.service. See <b><a href="/docs/linux/man/8-systemd-quotacheck/">systemd-quotacheck</a></b>(8) for more details.</p><p>Added in version 258.</p> <p><i>imds.*</i></p>
<p>Read by <b>systemd-imdsd@.service</b>(8).</p><p>Added in version 261.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/7-kernel-command-line/">kernel-command-line</a></b>(7), <b>smbios-type-11</b>(7)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>System and Service Credentials</dd>
</dl>
<p>https://systemd.io/CREDENTIALS</p>
<dl> 
<dt> 2.</dt> 
<dd>JSON User</dd>
</dl>
<p>https://systemd.io/USER_RECORD</p>
<dl> 
<dt> 3.</dt> 
<dd>JSON Group</dd>
</dl>
<p>https://systemd.io/GROUP_RECORD</p>
