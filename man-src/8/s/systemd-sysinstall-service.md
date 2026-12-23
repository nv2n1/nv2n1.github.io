---
title: "systemd-sysinstall.service(8)"
name: "systemd-sysinstall-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-sysinstall-service/"
description: "systemd-sysinstall, systemd-sysinstall.service – Simple OS installer"
---

<p>systemd-sysinstall, systemd-sysinstall.service – Simple OS installer</p> <h2>SYNOPSIS</h2>
<p>systemd-sysinstall [OPTIONS...] [BLOCKDEVICE]</p><p>systemd-sysinstall.service</p><h2>DESCRIPTION</h2>
<p><b>systemd-sysinstall</b> is a simple terminal and command line based operating system installer tool. Its primary use-case is to act as an automatically started interactive interface when booting from an installer medium (e.g. a USB stick), in order to install an OS onto a target disk. However, it may also be invoked directly from a shell. It executes the following steps:</p>

<p>1.It prompts the user for the target disk to install the OS on. (Unless the block device is already specified on the command line.)</p>

<p>2.It validates whether the disk is suitable (i.e. large enough, and with enough free/unpartitioned space) for an OS installation. If it is generally suitable the user is prompted if they want to erase the disk before installation, or if the OS shall be added to the existing partitions on the disk (the latter only if enough free/unpartitioned disk space is available).</p>

<p>3.It prompts the user whether to register the newly installed OS with the firmware boot option menu.</p>

<p>4.It requests confirmation from the user, after showing a summary of the planned OS installation.</p>

<p>5.It invokes <b><a href="/docs/linux/man/1-systemd-creds/">systemd-creds</a></b>(1)'s <b>encrypt</b> command in order to generate encrypted (TPM locked, if available) system credential files for a few, very basic system settings of the currently booted system (locale, keymap, timezone), which it will install on the target disk, parameterizing the invoked kernel. (Or in other words, it prepares that some settings already in effect on the installer system are propagated securely onto the new installation.)</p>

<p>6.It invokes <b>systemd-repart</b>(8) with a definitions directory of /usr/lib/repart.sysinstall.d/ (only if populated – if not will use the default of /usr/lib/repart.d/). This is supposed to set up the basic OS partition structure on the target disk and copies in basic OS partitions (most importantly the /usr/ hierarchy).</p>

<p>7.It invokes <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1)'s <b>link</b> command to install an OS kernel image onto the target disk's ESP/XBOOTLDR, together with the credential files prepared earlier.</p>

<p>8.It invokes <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1)'s <b>install</b> command to install the <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7) boot loader onto the target disk's ESP.</p>

<p>9.After confirmation, it reboots the system.</p>
<p>Note that the prompts/confirmation may be disabled via the command line, enabling fully automatic, non-interactive installation. See below.</p>
<p>Note this tool does not interactively query the user for a user to create or a root password to be set on the target system, under the assumption these questions are better prompted from within the newly installed system's first boot process, for example via the <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) or systemd-homed-firstboot.service components. Note that if required such settings may be propagated explicitly via the <b>--load-credential=</b> switch below.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--definitions=</b></p>
<p>Overrides the directory where <b>systemd-repart</b> shall read its partition definitions from, in place of the default of /usr/lib/repart.sysinstall.d/.</p><p>Added in version 261.</p> <p><b>--welcome=</b></p>
<p>Takes a boolean argument. Controls whether to show the brief welcome text normally displayed at the beginning of the installation. Defaults to true.</p><p>Added in version 261.</p> <p><b>--chrome=</b></p>
<p>Takes a boolean argument. Controls whether to show the colored bars at the top and bottom of the terminal interface. Defaults to true.</p><p>Added in version 261.</p> <p><b>--erase=</b></p>
<p>Takes a boolean argument. Controls whether to erase the current contents of the target disk. If this switch is not used the user is prompted.</p><p>Added in version 261.</p> <p><b>--confirm=</b></p>
<p>Takes a boolean argument. Controls whether to interactively query the user for confirmation before initiating the OS installation. Defaults to true.</p><p>Added in version 261.</p> <p><b>--reboot=</b></p>
<p>Takes a boolean argument. Controls whether to reboot the system after completing the installation. Defaults to false.</p><p>Added in version 261.</p> <p><b>--variables=</b></p>
<p>Takes a boolean argument. Controls whether to register the installed boot loader in the firmware's boot options database. If not specified the user will be prompted.</p><p>Added in version 261.</p> <p><b>--summary=</b></p>
<p>Takes a boolean argument. Controls whether to show a summary of the choices made before asking for confirmation to proceed with the OS installation. Defaults to true.</p><p>Added in version 261.</p> <p><b>--kernel=</b></p>
<p>Takes a path to a unified kernel image (UKI). Explicitly selects the kernel image to install on the target disk. If unspecified the currently booted kernel image is installed on the target disk.</p><p>Added in version 261.</p> <p><b>--set-credential=</b><b></b><i>id</i><b>:</b><b></b><i>value</i></p>
<p>Accepts an additional system credential to encrypt (with a key generated on the local TPM, if available, and the null key otherwise) and place next to the installed kernel image in the ESP. This may be used to parameterize the installed kernel with arbitrary system credentials. Do not use this switch for sensitive data (such as passwords), use <b>--load-credential=</b> instead, see below. May be used multiple times to configure multiple credentials.</p><p>Note that three system credentials are propagated in similar fashion to the target system: the locale, keymap and timezone. This may be controlled by the relevant <b>--copy-locale=</b>, <b>--copy-keymap=</b> and <b>--copy-timezone=</b> options below.</p>
<p>See <b>systemd.system-credentials</b>(7) for a list of well-known system credentials that may be propagated this way. (Note that you may pass arbitrary additional credentials this way, that can be consumed by any service of your choice, via the usual system credentials logic.)</p>
<p>Added in version 261.</p> <p><b>--load-credential=</b><b></b><i>id</i><b>:</b><b></b><i>path</i></p>
<p>Similar to <b>--set-credential=</b> but reads the credential value from a file on disk or an <b>AF_UNIX</b> socket in the file system. This is generally preferable for sensitive data, such as passwords.</p><p>Added in version 261.</p> <p><b>--copy-locale=</b>, <b>--copy-keymap=</b>, <b>--copy-timezone=</b></p>
<p>These options take boolean parameters. They control whether the indicated system settings shall be propagated from the currently running system into the new target OS installation. These options default to true.</p><p>Typically, these three settings are the minimal settings that need to be configured during early boot of an installer medium in order to make the installer tool accessible to the user. The <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1) tool may be used to query the user interactively when the OS install medium is booted for these properties. By propagating these settings to the target installation via system credentials they do not need to be queried again on first boot of the new installation.</p>
<p>Added in version 261.</p> <p><b>--mute-console=</b></p>
<p>Takes a boolean argument. Controls whether to disable kernel and service manager log output to the console the installer is invoked on temporarily while running, in order to avoid interleaved output. Defaults to false.</p><p>Added in version 261.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, and a non-zero failure code otherwise.</p> <h2>EXAMPLE</h2>
<p><b>Example 1. Invoke the tool for a fully automatic non-interactive OS installation</b></p>
 <pre>systemd-sysinstall \
        /dev/disk/by-id/nvme-Micron_MTFDKBA1T0TFH_214532D0CDA5 \
        --erase=yes \
        --confirm=no \
        --variables=yes \
        --load-credential=ssh.authorized_keys.root:my-ssh-key
      </pre> <p>This installs the OS on the selected disk, erasing any previous contents, without confirmation, registers it in the firmware, and drops in the SSH key for the root user, read from the my-ssh-key file in the current directory.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemd-creds/">systemd-creds</a></b>(1), <b>systemd-repart</b>(8), <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1), <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1), <b><a href="/docs/linux/man/7-systemd-boot/">systemd-boot</a></b>(7), <b>systemd.system-credentials</b>(7)</p>
