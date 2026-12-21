---

title: "systemd-firstboot(1)"
name: "systemd-firstboot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-systemd-firstboot/"
description: "systemd-firstboot, systemd-firstboot.service – Initialize basic system settings on or before the first boot-up of a system"
---

<p>systemd-firstboot, systemd-firstboot.service – Initialize basic system settings on or before the first boot-up of a system</p> <h2>SYNOPSIS</h2>
<p>systemd-firstboot [OPTIONS...]</p><p>systemd-firstboot.service</p><h2>DESCRIPTION</h2>
<p>The <b>systemd-firstboot.service</b> unit is one of the units which are used to initialize the machine configuration during &quot;First Boot&quot;, i.e. when the system is freshly installed or after a factory reset. The <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) manager itself will initialize <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) and preset all units, enabling or disabling them according to the <b>systemd.preset</b>(5) settings. systemd-firstboot.service is started later to interactively initialize basic system configuration. It is started only if <i>ConditionFirstBoot=yes</i> is met, which essentially means that /etc/ is unpopulated, see <b>systemd.unit</b>(5) for details. System credentials may be used to inject configuration; those settings are not queried interactively.</p>
<p>The <b>systemd-firstboot</b> command can also be used to non-interactively initialize an offline system image.</p>
<p>The following settings may be configured:</p>

<p>•The machine ID of the system</p>

<p>•The system locale, more specifically the two locale variables <i>LANG=</i> and <i>LC_MESSAGES</i></p>

<p>•The system keyboard map</p>

<p>•The system time zone</p>

<p>•The system hostname</p>

<p>•The machine tags</p>

<p>•The kernel command line used when installing kernel images</p>

<p>•The root user's password and shell</p>
<p>Each of the fields may either be queried interactively by users, set non-interactively on the tool's command line, or be copied from a host system that is used to set up the system image.</p>
<p>If a setting is already initialized, it will not be overwritten and the user will not be prompted for the setting.</p>
<p>Note that this tool operates directly on the file system and does not involve any running system services, unlike <b><a href="/docs/linux/man/1-localectl/">localectl</a></b>(1), <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1) or <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1). This allows <b>systemd-firstboot</b> to operate on mounted but not booted disk images and in early boot. It is not recommended to use <b>systemd-firstboot</b> on the running system after it has been set up.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--root=</b><b></b><i>root</i></p>
<p>Takes a directory path as an argument. All paths will be prefixed with the given alternate <i>root</i> path, including config search paths. This is useful to operate on a system image mounted to the specified directory instead of the host system itself.</p><p>Added in version 216.</p> <p><b>--image=</b><b></b><i>path</i></p>
<p>Takes a path to a disk image file or block device node. If specified all operations are applied to file system in the indicated disk image. This is similar to <b>--root=</b> but operates on file systems stored in disk images or block devices. The disk image should either contain just a file system or a set of file systems within a GPT partition table, following the <b>UAPI.2 Discoverable Partitions Specification</b>[1]. For further information on supported disk images, see <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1)'s switch of the same name.</p><p>Added in version 246.</p> <p><b>--locale=</b><b></b><i>LOCALE</i>, <b>--locale-messages=</b><b></b><i>LOCALE</i></p>
<p>Sets the system locale, more specifically the <i>LANG=</i> and <i>LC_MESSAGES</i> settings. The argument should be a valid locale identifier, such as &quot;de_DE.UTF-8&quot;. This controls the <b>locale.conf</b>(5) configuration file.</p><p>Added in version 216.</p> <p><b>--keymap=</b><b></b><i>KEYMAP</i></p>
<p>Sets the system keyboard layout. The argument should be a valid keyboard map, such as &quot;de-latin1&quot;. This controls the &quot;KEYMAP&quot; entry in the <b>vconsole.conf</b>(5) configuration file.</p><p>Added in version 236.</p> <p><b>--timezone=</b><b></b><i>TIMEZONE</i></p>
<p>Sets the system time zone. The argument should be a valid time zone identifier, such as &quot;Europe/Berlin&quot;. This controls the <b><a href="/docs/linux/man/5-localtime/">localtime</a></b>(5) symlink.</p><p>Added in version 216.</p> <p><b>--hostname=</b><b></b><i>HOSTNAME</i></p>
<p>Sets the system hostname. The argument should be a hostname, compatible with DNS. This controls the <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5) configuration file.</p><p>Added in version 216.</p> <p><b>--setup-machine-id</b></p>
<p>Initialize the system's machine ID to a random ID. This controls the <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5) file.</p><p>This option only works in combination with <b>--root=</b> or <b>--image=</b>. On a running system, machine-id is written by the manager with help from <b>systemd-machine-id-commit.service</b>(8).</p>
<p>Added in version 216.</p> <p><b>--machine-id=</b><b></b><i>ID</i></p>
<p>Set the system's machine ID to the specified value. The same restrictions apply as to <b>--setup-machine-id</b>.</p><p>Added in version 216.</p> <p><b>--machine-tags=</b><b></b><i>TAG</i><b>[:</b><i>TAG</i>...]</p>
<p>Set the machine tags to the specified colon-separated list. Machine tags are short labels that may be used to classify and group machines for management purposes, for example to identify the role a machine plays in a deployment, the fleet or organizational unit it belongs to, or any other administrator-defined attribute. Each individual tag must be 1...255 characters long and consist only of ASCII alphanumeric characters, &quot;-&quot; and &quot;.&quot;. This controls the <i>TAGS=</i> field of <b><a href="/docs/linux/man/5-machine-info/">machine-info</a></b>(5). The tags may later be queried and changed with the <b>tags</b> command of <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1), and matched against with the <i>ConditionMachineTag=</i>/<i>AssertMachineTag=</i> unit settings, see <b>systemd.unit</b>(5).</p><p>Unlike most other settings, machine tags are not prompted for interactively.</p>
<p>Added in version 261.</p> <p><b>--root-password=</b><b></b><i>PASSWORD</i>, <b>--root-password-file=</b><b></b><i>PATH</i>, <b>--root-password-hashed=</b><b></b><i>HASHED_PASSWORD</i></p>
<p>Sets the password of the system's root user. This creates/modifies the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) and <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) files. This setting exists in three forms: <b>--root-password=</b> accepts the password to set directly on the command line, <b>--root-password-file=</b> reads it from a file and <b>--root-password-hashed=</b> accepts an already hashed password on the command line. See <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5) for more information on the format of the hashed password. Note that it is not recommended to specify plaintext passwords on the command line, as other users might be able to see them simply by invoking <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1).</p><p>Added in version 216.</p> <p><b>--root-shell=</b><b></b><i>SHELL</i></p>
<p>Sets the shell of the system's root user. This creates/modifies the <b><a href="/docs/linux/man/5-passwd/">passwd</a></b>(5) file.</p><p>Added in version 246.</p> <p><b>--kernel-command-line=</b><b></b><i>CMDLINE</i></p>
<p>Sets the system's kernel command line. This controls the /etc/kernel/cmdline file which is used by <b><a href="/docs/linux/man/8-kernel-install/">kernel-install</a></b>(8).</p><p>Added in version 246.</p> <p><b>--prompt-locale</b>, <b>--prompt-keymap</b>, <b>--prompt-timezone</b>, <b>--prompt-hostname</b>, <b>--prompt-root-password</b>, <b>--prompt-root-shell</b></p>
<p>Prompt the user interactively for a specific basic setting. Note that any explicit configuration settings specified on the command line take precedence, and the user is not prompted for it.</p><p>Added in version 216.</p> <p><b>--prompt</b></p>
<p>Query the user for locale, keymap, timezone, hostname, root's password, and root's shell. This is equivalent to specifying <b>--prompt-locale</b>, <b>--prompt-keymap</b>, <b>--prompt-timezone</b>, <b>--prompt-hostname</b>, <b>--prompt-root-password</b>, <b>--prompt-root-shell</b> in combination.</p><p>Added in version 216.</p> <p><b>--prompt-keymap-auto</b></p>
<p>If invoked from a virtual terminal TTY equivalent to <b>--prompt-keymap</b>, otherwise has no effect. Or in other words, only prompts interactively for a keymap if a local keyboard is used for interactivity that requires it.</p><p>Added in version 259.</p> <p><b>--copy-locale</b>, <b>--copy-keymap</b>, <b>--copy-timezone</b>, <b>--copy-root-password</b>, <b>--copy-root-shell</b></p>
<p>Copy a specific basic setting from the host. This only works in combination with <b>--root=</b> or <b>--image=</b>.</p><p>Added in version 216.</p> <p><b>--copy</b></p>
<p>Copy locale, keymap, time zone, root password and shell from the host. This is equivalent to specifying <b>--copy-locale</b>, <b>--copy-keymap</b>, <b>--copy-timezone</b>, <b>--copy-root-password</b>, <b>--copy-root-shell</b> in combination.</p><p>Added in version 216.</p> <p><b>--force</b></p>
<p>Write configuration even if the relevant files already exist. Without this option, <b>systemd-firstboot</b> does not modify or replace existing files. Note that when configuring the root account, even with this option, <b>systemd-firstboot</b> only modifies the entry of the &quot;root&quot; user, leaving other entries in /etc/passwd and /etc/shadow intact.</p><p>Added in version 246.</p> <p><b>--reset</b></p>
<p>If specified, all existing files that are configured by <b>systemd-firstboot</b> are removed. Note that the files are removed regardless of whether they'll be configured with a new value or not. This operation ensures that the next boot of the image will be considered a first boot, and <b>systemd-firstboot</b> will prompt again to configure each of the removed files.</p><p>Added in version 254.</p> <p><b>--delete-root-password</b></p>
<p>Removes the password of the system's root user, enabling login as root without a password unless the root account is locked. Note that this is extremely insecure and hence this option should not be used lightly.</p><p>Added in version 246.</p> <p><b>--welcome=</b></p>
<p>Takes a boolean argument. By default, when prompting the user for configuration options a brief welcome text is shown before the first question is asked. Pass false to this option to turn off the welcome text.</p><p>Added in version 246.</p> <p><b>--chrome=</b></p>
<p>Takes a boolean argument. By default the initial setup screen will show reverse color &quot;chrome&quot; bars at the top and the bottom of the terminal screen, which may be disabled by setting this option to false.</p><p>Added in version 259.</p> <p><b>--mute-console=</b></p>
<p>Takes a boolean argument. If true kernel log output and service manager status output to the system console is temporarily disabled while <b>systemd-firstboot</b> is running, so that its own output is not interrupted. Defaults to false.</p><p>Added in version 259.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>CREDENTIALS</h2>
<p><b>systemd-firstboot</b> supports the service credentials logic as implemented by <i>ImportCredential=</i>/<i>LoadCredential=</i>/<i>SetCredential=</i> (see <b>systemd.exec</b>(5) for details). The following credentials are used when passed in:</p>
<p><i>passwd.hashed-password.root</i>, <i>passwd.plaintext-password.root</i></p>
<p>A hashed or plaintext version of the root password to use, in place of prompting the user. These credentials are equivalent to the same ones defined for the <b>systemd-sysusers.service</b>(8) service.</p><p>Added in version 249.</p> <p><i>passwd.shell.root</i></p>
<p>Specifies the shell binary to use for the specified account. Equivalent to the credential of the same name defined for the <b>systemd-sysusers.service</b>(8) service.</p><p>Added in version 249.</p> <p><i>firstboot.locale</i>, <i>firstboot.locale-messages</i></p>
<p>These credentials specify the locale settings to set during first boot, in place of prompting the user.</p><p>Added in version 249.</p> <p><i>firstboot.keymap</i></p>
<p>This credential specifies the keyboard setting to set during first boot, in place of prompting the user.</p><p>Note the relationship to the <i>vconsole.keymap</i> credential understood by <b>systemd-vconsole-setup.service</b>(8): both ultimately affect the same setting, but <i>firstboot.keymap</i> is written into /etc/vconsole.conf on first boot (if not already configured), and then read from there by <b>systemd-vconsole-setup</b>, while <i>vconsole.keymap</i> is read on every boot, and is not persisted to disk (but any configuration in vconsole.conf will take precedence if present).</p>
<p>Added in version 249.</p> <p><i>firstboot.timezone</i></p>
<p>This credential specifies the system timezone setting to set during first boot, in place of prompting the user.</p><p>Added in version 249.</p> <p><i>firstboot.hostname</i></p>
<p>This credential specifies the static system hostname to set during first boot. The user will not be prompted for the hostname. Note that this controls the static hostname, not the transient hostname, and only has an effect on first boot, unlike <i>system.hostname</i>.</p><p>Added in version 261.</p> <p><i>firstboot.machine-tags</i></p>
<p>This credential specifies the machine tags to set during first boot, as a colon-separated list, equivalent to the <b>--machine-tags=</b> switch described above. The tags are written into the <i>TAGS=</i> field of /etc/machine-info (if that file is not already present), and only have an effect on first boot. If the list contains invalid tags it is ignored in its entirety.</p><p>Added in version 261.</p> <p>Note that by default the systemd-firstboot.service unit file is set up to inherit the listed credentials from the service manager. Thus, when invoking a container with an unpopulated /etc/ for the first time it is possible to configure the root user's password to be &quot;systemd&quot; like this:</p>
 <pre># systemd-nspawn --image=... --set-credential=firstboot.locale:de_DE.UTF-8 ...</pre> <p>Note that these credentials are only read and applied during the first boot. Once they are applied they remain applied for subsequent boots, and the credentials are not considered anymore.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>KERNEL COMMAND LINE</h2>
<p><i>systemd.firstboot=</i></p>
<p>Takes a boolean argument, defaults to on. If off, systemd-firstboot.service will not interactively query the user for basic settings at first boot, even if those settings are not initialized yet.</p><p>Added in version 233.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b>locale.conf</b>(5), <b>vconsole.conf</b>(5), <b><a href="/docs/linux/man/5-localtime/">localtime</a></b>(5), <b><a href="/docs/linux/man/5-hostname/">hostname</a></b>(5), <b><a href="/docs/linux/man/5-machine-id/">machine-id</a></b>(5), <b><a href="/docs/linux/man/5-shadow/">shadow</a></b>(5), <b><a href="/docs/linux/man/1-systemd-machine-id-setup/">systemd-machine-id-setup</a></b>(1), <b><a href="/docs/linux/man/1-localectl/">localectl</a></b>(1), <b><a href="/docs/linux/man/1-timedatectl/">timedatectl</a></b>(1), <b><a href="/docs/linux/man/1-hostnamectl/">hostnamectl</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.2 Discoverable Partitions Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/discoverable_partitions_specification</p>
