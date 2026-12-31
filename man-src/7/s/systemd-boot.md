---
title: "systemd-boot(7)"
name: "systemd-boot"
section: "7"
letter: "s"
url: "/docs/linux/man/7-systemd-boot/"
description: "systemd-boot, sd-boot – A simple UEFI boot manager"
---

<p>systemd-boot, sd-boot – A simple UEFI boot manager</p> <h2>DESCRIPTION</h2>
<p><b>systemd-boot</b> (short: <b>sd-boot</b>) is a simple UEFI boot manager. It provides a textual menu to select the entry to boot and an editor for the kernel command line. <b>systemd-boot</b> supports systems with UEFI firmware only.</p>
<p><b>systemd-boot</b> loads boot entry information from the EFI system partition (ESP), usually mounted at /efi/, /boot/, or /boot/efi/ during OS runtime, as well as from the Extended Boot Loader partition (XBOOTLDR) if it exists (usually mounted to /boot/). Configuration file fragments, kernels, initrds and other EFI images to boot generally need to reside on the ESP or the Extended Boot Loader partition. Linux kernels must be built with <b>CONFIG_EFI_STUB</b> to be able to be directly executed as an EFI image. During boot <b>systemd-boot</b> automatically assembles a list of boot entries from the following sources:</p>

<p>•Boot entries defined with <b>UAPI.1 Boot Loader Specification</b>[1] Type #1 description files located in /loader/entries/ on the ESP and the Extended Boot Loader Partition. These usually describe Linux kernel images with associated initrd images, but alternatively may also describe other arbitrary EFI executables.</p>

<p>•Unified kernel images, <b>UAPI.1 Boot Loader Specification</b>[1] Type #2, which are executable EFI binaries in /EFI/Linux/ on the ESP and the Extended Boot Loader Partition.</p>

<p>•The Microsoft Windows EFI boot manager, if installed.</p>

<p>•The Apple macOS boot manager, if installed.</p>

<p>•The EFI Shell binary, if installed.</p>

<p>•A &quot;Reboot Into Firmware Interface&quot; option, if supported by the UEFI firmware.</p>

<p>•Secure Boot variable enrollment if the UEFI firmware is in setup mode and files are provided on the ESP.</p>
<p><b>systemd-boot</b> supports the following features:</p>

<p>•Basic boot manager configuration changes (such as timeout configuration, default boot entry selection, ...) may be made directly from the boot loader UI at boot-time, as well as during system runtime with EFI variables.</p>

<p>•The boot manager integrates with the <b>systemctl</b> command to implement features such as <b>systemctl reboot --boot-loader-entry=...</b> (for rebooting into a specific boot menu entry, i.e. &quot;reboot into Windows&quot;) and <b>systemctl reboot --boot-loader-menu=...</b> (for rebooting into the boot loader menu), by implementing the <b>Boot Loader Interface</b>[2]. See <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1) for details.</p>

<p>•An EFI variable set by the boot loader informs the OS about the EFI System Partition used during boot. This is then used to automatically mount the correct EFI System Partition to /efi/ or /boot/ during OS runtime. See <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) for details.</p>

<p>•The boot manager provides information about the boot time spent in UEFI firmware using the <b>Boot Loader Interface</b>[2]. This information can be displayed using <b><a href="/docs/linux/man/1-systemd-analyze/">systemd-analyze</a></b>(1).</p>

<p>•The boot manager implements boot counting and automatic fallback to older, working boot entries on failure. See <b>Automatic Boot Assessment</b>[3].</p>

<p>•The boot manager optionally reads a random seed from the ESP partition, combines it with a 'system token' stored in a persistent EFI variable and derives a random seed to use by the OS as entropy pool initialization, providing a full entropy pool during early boot.</p>

<p>•The boot manager allows for Secure Boot variables to be enrolled if the UEFI firmware is in setup mode. Additionally, variables can be automatically enrolled if configured.</p>
<p><b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1) may be used from a running system to locate the ESP and the Extended Boot Loader Partition, list available entries, and install <b>systemd-boot</b> itself.</p>
<p><b><a href="/docs/linux/man/8-kernel-install/">kernel-install</a></b>(8) may be used to copy kernel images onto the ESP or the Extended Boot Loader Partition and to generate description files compliant with the Boot Loader Specification.</p>
<p><b>systemd-stub</b>(7) may be used as UEFI boot stub for executed kernels, which is useful to show graphical boot splashes before transitioning into the Linux world. It is also capable of automatically picking up auxiliary credential files (for boot parameterization) and system extension images, as companion files to the booted kernel images.</p> <h2>KEY BINDINGS</h2>
<p>The following keys may be used in the boot menu:</p>
<p>↑ (Up), ↓ (Down), j, k, PageUp, PageDown, Home, End</p>
<p>Navigate up/down in the entry list</p><p>Added in version 239.</p> <p>↵ (Enter), → (Right)</p>
<p>Boot selected entry</p><p>Added in version 239.</p> <p>d</p>
<p>Make selected entry the preferred boot entry</p><p>An EFI variable is set to allow this setting to persist.</p>
<p>Added in version 260.</p> <p>D</p>
<p>Make selected entry the default boot entry</p><p>An EFI variable is set to allow this setting to persist.</p>
<p>Added in version 260.</p> <p>e</p>
<p>Edit the kernel command line for selected entry</p><p>Added in version 239.</p> <p>+, t</p>
<p>Increase the timeout before default entry is booted</p><p>An EFI variable is set to allow this setting to persist.</p>
<p>Added in version 239.</p> <p>-, T</p>
<p>Decrease the timeout</p><p>An EFI variable is set to allow this setting to persist.</p>
<p>Added in version 239.</p> <p>r</p>
<p>Change screen resolution, skipping any unsupported modes.</p><p>An EFI variable is set to allow this setting to persist.</p>
<p>Added in version 250.</p> <p>R</p>
<p>Reset screen resolution to firmware or configuration file default.</p><p>An EFI variable is set to allow this setting to persist.</p>
<p>Added in version 250.</p> <p>p</p>
<p>Print status</p><p>Added in version 250.</p> <p>h, ?, F1</p>
<p>Show a help screen</p><p>Added in version 239.</p> <p>f</p>
<p>Reboot into firmware interface.</p><p>For compatibility with the keybindings of several firmware implementations this operation may also be reached with F2, F10, Del and Esc.</p>
<p>Added in version 250.</p> <p>Shift+o</p>
<p>Power off the system.</p><p>Added in version 255.</p> <p>Shift+b</p>
<p>Reboot the system.</p><p>Added in version 255.</p> <p>The following keys may be pressed during bootup or in the boot menu to directly boot a specific entry:</p>
<p>l</p>
<p>Linux</p><p>Added in version 239.</p> <p>w</p>
<p>Windows</p><p>Added in version 239.</p> <p>a</p>
<p>macOS</p><p>Added in version 239.</p> <p>s</p>
<p>EFI shell</p><p>Added in version 239.</p> <p>1, 2, 3, 4, 5, 6, 7, 8, 9</p>
<p>Boot entry number 1 ... 9</p><p>Added in version 239.</p> <p>The boot menu is shown when a non-zero menu timeout has been configured. If the menu timeout has been set to zero, hold down a key (space is recommended) before the boot loader initializes to bring up the boot menu. Note that depending on the firmware implementation the time window where key presses are accepted before the boot loader initializes might be short. If the window is missed, reboot and try again, possibly repeatedly pressing a suitable key; on most systems it should be possible to hit the time window after a few attempts. Keys other than the space bar may be used, except for the keys listed above. If showing the menu on demand doesn't work well, consider setting a non-zero timeout to show the boot menu unconditionally. Some desktop environments might offer an option to boot directly into the boot menu, which also avoids the problem altogether. Alternatively, use the command line <b>systemctl reboot --boot-loader-menu=</b> with a non-zero value from the shell.</p>
<p>In the editor, most keys simply insert themselves, but the following keys may be used to perform additional actions:</p>
<p>← (Left), → (Right), Home, End</p>
<p>Navigate left/right</p><p>Added in version 239.</p> <p>Esc, Ctrl+c</p>
<p>Abort the edit and quit the editor</p><p>Added in version 239.</p> <p>Ctrl+k</p>
<p>Clear the command line forwards</p><p>Added in version 239.</p> <p>Ctrl+w, Alt+Backspace</p>
<p>Delete word backwards</p><p>Added in version 239.</p> <p>Ctrl+Del, Alt+d</p>
<p>Delete word forwards</p><p>Added in version 239.</p> <p>↵ (Enter)</p>
<p>Boot entry with the edited command line</p><p>Added in version 239.</p> <p>Note that unless configured otherwise in the UEFI firmware, systemd-boot will use the US keyboard layout, so key labels might not match for keys like +/-.</p> <h2>FILES</h2>
<p>The files <b>systemd-boot</b> processes generally reside on the UEFI ESP which is usually mounted to /efi/, /boot/ or /boot/efi/ during OS runtime. It also processes files on the Extended Boot Loader partition which is typically mounted to /boot/, if it exists.</p>
<p><b>systemd-boot</b> reads runtime configuration such as the boot timeout and default entry from /loader/loader.conf on the ESP (in combination with data read from EFI variables). See <b><a href="/docs/linux/man/5-loader-conf/">loader.conf</a></b>(5).</p>
<p>Boot entry description files following the <b>UAPI.1 Boot Loader Specification</b>[1] are read from /loader/entries/ on the ESP and the Extended Boot Loader partition.</p>
<p>Unified kernel boot entries following the <b>UAPI.1 Boot Loader Specification</b>[1] are read from /EFI/Linux/ on the ESP and the Extended Boot Loader partition.</p>
<p>Optionally, a random seed for early boot entropy pool provisioning is stored in /loader/random-seed in the ESP. If the read-only file attribute is set on this file, it is neither updated nor used: a seed that cannot be updated would be identical on every boot, and hence must not be credited. The file attribute may thus be used to explicitly turn off random seed handling, for example in OS images that are replicated to multiple systems.</p>
<p>During initialization, <b>systemd-boot</b> automatically loads all driver files placed in the /EFI/systemd/drivers/ directory of the ESP. The files placed there must have an extension of the EFI architecture ID followed by .efi (e.g. for x86-64 this means a suffix of x64.efi). This may be used e.g. to add support for hardware not supported natively by the firmware.</p>
<p>Enrollment of Secure Boot variables can be performed manually or automatically if files are available under /loader/keys/<i>NAME</i>/{db,dbx,KEK,PK}.auth, <i>NAME</i> being the display name for the set of variables in the menu. If one of the sets is named auto then it might be enrolled automatically depending on the execution environment and the value of the &quot;secure-boot-enroll&quot; option. See <b><a href="/docs/linux/man/5-loader-conf/">loader.conf</a></b>(5).</p> <h2>COMPANION FILES</h2>
<p>For Type #1 boot loader entries (as defined in the <b>UAPI.1 Boot Loader Specification</b>[1]) <b>systemd-boot</b> will collect additional companion resources declared via the &quot;extra&quot; key in the entry, dynamically generate <b>cpio</b> initrd archives from them, and register those archives via the Linux initrd EFI protocol so that they are passed to the kernel together with the entry's own initrd. This is supported for entries referencing a Unified Kernel Image (UKI) via the &quot;uki&quot; or &quot;uki-url&quot; keys. Each &quot;extra&quot; key references a single regular file (relative to the root of the file system containing the entry snippet) and the key may be specified multiple times. Companion resources are recognized by file name suffix:</p>

<p>•Files with the .cred suffix are packed into a <b>cpio</b> archive placed in the /.extra/credentials/ directory of the initrd file hierarchy. This is intended to convey auxiliary, encrypted, authenticated credentials for use with <i>LoadCredentialEncrypted=</i>. See <b><a href="/docs/linux/man/5-systemd-exec/">systemd.exec</a></b>(5) and <b><a href="/docs/linux/man/1-systemd-creds/">systemd-creds</a></b>(1) for details on encrypted credentials. The generated <b>cpio</b> archive is measured into TPM PCR 12 (if a TPM is present).</p>

<p>•Files with the .sysext.raw suffix are packed into a <b>cpio</b> archive placed in the /.extra/sysext/ directory of the initrd file hierarchy. This is intended to pass additional entry-specific system extension images to the initrd. See <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8) for details on system extension images. The generated <b>cpio</b> archive is measured into TPM PCR 13 (if a TPM is present).</p>

<p>•Files with the .confext.raw suffix are packed into a <b>cpio</b> archive placed in the /.extra/confext/ directory of the initrd file hierarchy. This is intended to pass additional entry-specific configuration extension images to the initrd. See <b><a href="/docs/linux/man/8-systemd-confext/">systemd-confext</a></b>(8) for details on configuration extension images. The generated <b>cpio</b> archive is measured into TPM PCR 12 (if a TPM is present).</p>
<p>When the booted kernel is a UKI, the <b>systemd-stub</b> UEFI stub embedded in it will combine the companion resources injected here with any companion files it itself collects from the UKI's .extra.d/ drop-in directory and from /loader/credentials/ and /loader/extensions/, so that all sources are merged uniformly into /.extra/ in the initrd. See <b>systemd-stub</b>(7) for details.</p>
<p>Example Type #1 entry making use of the &quot;extra&quot; key:</p>
 <pre>title       My OS
version     1.2.3
machine-id  6a9857a393724b7a981ebb5b8495b9ea
uki         /6a9857a393724b7a981ebb5b8495b9ea/1.2.3/img.efi
extra       /6a9857a393724b7a981ebb5b8495b9ea/1.2.3/foo.cred
extra       /6a9857a393724b7a981ebb5b8495b9ea/1.2.3/bar.sysext.raw
extra       /6a9857a393724b7a981ebb5b8495b9ea/1.2.3/baz.confext.raw</pre> <h2>EFI VARIABLES</h2>
<p>The following EFI variables are defined, and may be set or read by <b>systemd-boot</b> for communication between the boot loader and the OS. The vendor UUID &quot;4a67b082-0a4c-41cf-b6c7-440b29bb8c4f&quot; is used in all cases.</p>
<p><i>LoaderBootCountPath</i></p>
<p>If boot counting is enabled, contains the path to the file in whose name the boot counters are encoded. Set by the boot loader. <b><a href="/docs/linux/man/8-systemd-bless-boot-service/">systemd-bless-boot.service</a></b>(8) uses this information to mark a boot as successful as determined by the successful activation of the boot-complete.target target unit.</p><p>Added in version 240.</p> <p><i>LoaderConfigTimeout</i>, <i>LoaderConfigTimeoutOneShot</i></p>
<p>The menu timeout in seconds. Read by the boot loader. <i>LoaderConfigTimeout</i> is maintained persistently, while <i>LoaderConfigTimeoutOneShot</i> is a one-time override which is read once (in which case it takes precedence over <i>LoaderConfigTimeout</i>) and then removed. <i>LoaderConfigTimeout</i> may be manipulated with the t/T keys, see above.</p><p>Added in version 240.</p> <p><i>LoaderConfigConsoleMode</i></p>
<p>The numerical menu console mode. Read by the boot loader. <i>LoaderConfigConsoleMode</i> is maintained persistently. <i>LoaderConfigConsoleMode</i> may be manipulated with the r/R keys, see above.</p><p>Added in version 250.</p> <p><i>LoaderDevicePartUUID</i></p>
<p>Contains the partition UUID of the partition the boot loader has been started from on the current boot (usually an EFI System Partition). Set by the boot loader. (Note that <b>systemd-stub</b>(7) will set this too, if not set yet, to support systems that boot directly into a unified kernel image, bypassing any boot loader.) <b><a href="/docs/linux/man/8-systemd-gpt-auto-generator/">systemd-gpt-auto-generator</a></b>(8) uses this information to automatically find the disk booted from, in order to discover various other partitions on the same disk automatically.</p><p>Added in version 220.</p> <p><i>LoaderDeviceURL</i></p>
<p>If the boot loader has been invoked via network booting this variable contains the originating URL. This may be used to automatically acquire additional resources from the same source.</p><p>Added in version 258.</p> <p><i>LoaderEntries</i></p>
<p>A list of the identifiers of all discovered boot loader entries. Set by the boot loader.</p><p>Added in version 240.</p> <p><i>LoaderEntryPreferred</i>, <i>LoaderEntryDefault</i>, <i>LoaderEntrySysFail</i>, <i>LoaderEntryOneShot</i></p>
<p>The identifier of the default boot loader entry. Can be set in the OS and the boot loader. <i>LoaderEntryOneShot</i> sets the default entry for the next boot only, while <i>LoaderEntryDefault</i> sets it persistently for all future boots. <i>LoaderEntryPreferred</i> is like <i>LoaderEntryDefault</i> but additionally takes into account boot assessment and skips boot entries with a tries-left counter equal to zero. <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1)'s <b>set-default</b> and <b>set-oneshot</b> commands make use of these variables. The boot loader modifies <i>LoaderEntryDefault</i> on request, when the d key is used, see above.</p><p>Added in version 240.</p> <p><i>LoaderEntryLastBooted</i></p>
<p>The identifier of the boot loader entry last attempted. Set and read by the boot loader, only when /loader/loader.conf has default set to &quot;@saved&quot;. See <b><a href="/docs/linux/man/5-loader-conf/">loader.conf</a></b>(5).</p><p>The boot loader will ensure <i>LoaderEntryLastBooted</i> is up-to date for every boot, updating it as needed and will omit changing it all together when <i>LoaderEntryOneShot</i> is set.</p>
<p>The boot loader reads the variable, which takes higher priority than <i>LoaderEntryDefault</i>. The variable is ignored when <i>LoaderEntryOneShot</i> is set.</p>
<p><i>LoaderEntryLastBooted</i> cannot be used as indication that the last boot was successful or not.</p>
<p>Added in version 250.</p> <p><i>LoaderEntrySelected</i></p>
<p>The identifier of the boot loader entry currently being booted. Set by the boot loader.</p><p>Added in version 240.</p> <p><i>LoaderFeatures</i></p>
<p>A set of flags indicating the features the boot loader supports. Set by the boot loader. Use <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1) to view this data.</p><p>Added in version 240.</p> <p><i>LoaderFirmwareInfo</i>, <i>LoaderFirmwareType</i></p>
<p>Brief firmware information. Set by the boot loader. Use <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1) to view this data.</p><p>Added in version 240.</p> <p><i>LoaderTpm2ActivePcrBanks</i></p>
<p>Hexadecimal string representation of a bitmask with values defined by the TCG EFI Protocol Specification for TPM 2.0 as EFI_TCG2_BOOT_HASH_ALG_*. If no TPM2 support or no active banks were detected, will be set to <b>0</b>. Set by the boot loader. Use <b><a href="/docs/linux/man/1-systemd-analyze/">systemd-analyze</a></b>(1) to view this data.</p><p>Added in version 258.</p> <p><i>LoaderPcrSMBIOS</i></p>
<p>The PCR register index select SMBIOS structures are measured into — type 1 (system information, with the volatile &quot;Wake-up Type&quot; field zeroed out), type 2 (baseboard information) and type 11 (OEM strings). Formatted as decimal ASCII string (e.g. &quot;1&quot;). Set by the boot loader if a measurement was successfully completed, and remains unset otherwise. (Note that <b>systemd-stub</b> performs the same measurement when booted directly, bypassing the boot loader.)</p><p>Added in version 261.</p> <p><i>LoaderImageIdentifier</i></p>
<p>The file system path to the EFI executable of the boot loader for the current boot, relative to the partition's root directory (i.e. relative to the partition indicated by <i>LoaderDevicePartUUID</i>, see above). Set by the boot loader. (Note that <b>systemd-stub</b> will set this too, if not set yet, to support systems that directly boot into a unified kernel image, bypassing any boot loader.) Use <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1) to view this data.</p><p>Added in version 220.</p> <p><i>LoaderInfo</i></p>
<p>Brief information about the boot loader. Set by the boot loader. Use <b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1) to view this data.</p><p>Added in version 240.</p> <p><i>LoaderTimeExecUSec</i>, <i>LoaderTimeInitUSec</i>, <i>LoaderTimeMenuUsec</i></p>
<p>Information about the time spent in various parts of the boot loader. Set by the boot loader. Use <b><a href="/docs/linux/man/1-systemd-analyze/">systemd-analyze</a></b>(1) to view this data.</p><p>Added in version 240.</p> <p><i>LoaderSystemToken</i></p>
<p>A binary random data field, that is used for generating the random seed to pass to the OS (see above). Note that this random data is generally only generated once, during OS installation, and is then never updated again.</p><p>Added in version 243.</p> <p>Many of these variables are defined by the <b>Boot Loader Interface</b>[2].</p> <h2>SMBIOS TYPE 11 STRINGS</h2>
<p><b>systemd-boot</b> can be configured using SMBIOS Type 11 strings. Applicable strings consist of a name, followed by &quot;=&quot;, followed by the value. Unless <b>systemd-boot</b> detects it is running inside a confidential computing environment, <b>systemd-boot</b> will search the table for a string with a specific name, and if found, use its value. The following strings are read:</p>
<p><i>io.systemd.boot.kernel-cmdline-extra</i></p>
<p>If set, the value of this string is added to the list of kernel command line arguments for Boot Loader Specification Type 1 entries that are measured in PCR12 and passed to the kernel.</p><p>Added in version 256.</p> <p><i>io.systemd.boot-entries.extra:</i><i>ID=DEFINITION</i></p>
<p>This allows inserting additional entries into the <b>systemd-boot</b> menu. Take a pair of menu entry identifier and menu entry definition string. The former should be suitable for use as a filename of a Boot Loader Specification Type #1 entry filename (note that it is used for identification purposes only, no file of this name is actually accessed), the latter shall follow the syntax of the contents of a Type #1 entry. Any menu entry defined this way is processed and shown in pretty much the same way as a Type #1 entry read from the ESP or XBOOTLDR partition. Example:</p> <pre>io.systemd.boot-entries.extra:fooos-current.conf=title FooOS (Current)
uki-url http://example.com/somedir/fooos.efi</pre> <p>Note that this example contains a newline character. When generating this string from a shell care must be taken to encode it correctly.</p>
<p>Pass multiple strings formatted this way to generate multiple menu entries.</p>
<p>Added in version 258.</p> <p><i>io.systemd.boot.loglevel</i></p>
<p>If set, the value of this string is used as log level. Valid values (from most to least critical) are &quot;emerg&quot;, &quot;alert&quot;, &quot;crit&quot;, &quot;err&quot;, &quot;warning&quot;, &quot;notice&quot;, &quot;info&quot;, and &quot;debug&quot;.</p><p>Added in version 259.</p> <h2>BOOT COUNTING</h2>
<p><b>systemd-boot</b> implements a simple boot counting mechanism on top of the <b>UAPI.1 Boot Loader Specification</b>[1], for automatic and unattended fallback to older kernel versions/boot loader entries when a specific entry continuously fails. Any boot loader entry file and unified kernel image file that contains a &quot;+&quot; followed by one or two numbers (if two they need to be separated by a &quot;-&quot;), before the .conf or .efi suffix is subject to boot counting: the first of the two numbers ('tries left') is decreased by one on every boot attempt, the second of the two numbers ('tries done') is increased by one (if 'tries done' is absent it is considered equivalent to 0). Depending on the current value of these two counters the boot entry is considered to be in one of three states:</p>

<p>1.If the 'tries left' counter of an entry is greater than zero the entry is considered to be in 'indeterminate' state. This means the entry has not completed booting successfully yet, but also has not been determined not to work.</p>

<p>2.If the 'tries left' counter of an entry is zero it is considered to be in 'bad' state. This means no further attempts to boot this item will be made (that is, unless all other boot entries are also in 'bad' state), as all attempts to boot this entry have not completed successfully.</p>

<p>3.If the 'tries left' and 'tries done' counters of an entry are absent it is considered to be in 'good' state. This means further boot counting for the entry is turned off, as it successfully booted at least once. The <b><a href="/docs/linux/man/8-systemd-bless-boot-service/">systemd-bless-boot.service</a></b>(8) service moves the currently booted entry from 'indeterminate' into 'good' state when a boot attempt completed successfully.</p>
<p>Generally, when new entries are added to the boot loader, they first start out in 'indeterminate' state, i.e. with a 'tries left' counter greater than zero. The boot entry remains in this state until either it managed to complete a full boot successfully at least once (in which case it will be in 'good' state) — or the 'tries left' counter reaches zero (in which case it will be in 'bad' state).</p>
<p>Example: let's say a boot loader entry file foo.conf is set up for 3 boot tries. The installer will hence create it under the name foo+3.conf. On first boot, the boot loader will rename it to foo+2-1.conf. If that boot does not complete successfully, the boot loader will rename it to foo+1-2.conf on the following boot. If that fails too, it will finally be renamed foo+0-3.conf by the boot loader on next boot, after which it will be considered 'bad'. If the boot succeeds however the entry file will be renamed to foo.conf by the OS, so that it is considered 'good' from then on.</p>
<p>The boot menu takes the 'tries left' counter into account when sorting the menu entries: entries in 'bad' state are ordered at the beginning of the list, and entries in 'good' or 'indeterminate' at the end. The user can freely choose to boot any entry of the menu, including those already marked 'bad'. If the menu entry to boot is automatically determined, this means that 'good' or 'indeterminate' entries are generally preferred (as the bottom item of the menu is the one booted by default), and 'bad' entries will only be considered if there are no 'good' or 'indeterminate' entries left.</p>
<p>The <b><a href="/docs/linux/man/8-kernel-install/">kernel-install</a></b>(8) kernel install framework optionally sets the initial 'tries left' counter to the value specified in /etc/kernel/tries when a boot loader entry is first created.</p> <h2>USING SYSTEMD-BOOT IN VIRTUAL MACHINES</h2>
<p>When using <b>qemu</b>[4] with <b>OVMF</b>[5] (UEFI Firmware for virtual machines) the <b>-kernel</b> switch works not only for linux kernels, but for any EFI binary, including systemd-boot and unified linux kernels (UKIs). Example command line for loading <b>systemd-boot</b> on x64:</p>
<p><b>qemu-system-x86_64 -drive if=pflash,format=qcow2,readonly=on,file=/usr/share/edk2/ovmf/OVMF_CODE_4M.qcow2 -kernel /usr/lib/systemd/boot/efi/systemd-bootx64.efi -drive file=</b><b></b><i>...</i><b> </b><b></b><i>[ ... ]</i><b> </b></p>
<p>(The path to the firmware file might need to be adjusted depending on the distribution.) systemd-boot will detect that it was started directly instead of being loaded from ESP and will search for the ESP in that case, taking into account boot order information from the hypervisor (if available). Note that for this to yield a useful result, another <b>-drive</b> argument needs to be used to attach an actual disk image with an ESP.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-bootctl/">bootctl</a></b>(1), <b><a href="/docs/linux/man/5-loader-conf/">loader.conf</a></b>(5), <b><a href="/docs/linux/man/8-systemd-bless-boot-service/">systemd-bless-boot.service</a></b>(8), <b>systemd-boot-random-seed.service</b>(8), <b><a href="/docs/linux/man/8-kernel-install/">kernel-install</a></b>(8), <b>systemd-stub</b>(7), <b>UAPI.1 Boot Loader Specification</b>[1], <b>Boot Loader Interface</b>[2], <b>TPM2 PCR Measurements Made by systemd</b>[6]</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>UAPI.1 Boot Loader Specification</dd>
</dl>
<p>https://uapi-group.org/specifications/specs/boot_loader_specification</p>
<dl> 
<dt> 2.</dt> 
<dd>Boot Loader Interface</dd>
</dl>
<p>https://systemd.io/BOOT_LOADER_INTERFACE</p>
<dl> 
<dt> 3.</dt> 
<dd>Automatic Boot Assessment</dd>
</dl>
<p>https://systemd.io/AUTOMATIC_BOOT_ASSESSMENT</p>
<dl> 
<dt> 4.</dt> 
<dd>qemu</dd>
</dl>
<p>https://www.qemu.org/docs/master/</p>
<dl> 
<dt> 5.</dt> 
<dd>OVMF</dd>
</dl>
<p>https://www.linux-kvm.org/downloads/lersek/ovmf-whitepaper-c770f8c.txt</p>
<dl> 
<dt> 6.</dt> 
<dd>TPM2 PCR Measurements Made by systemd</dd>
</dl>
<p>https://systemd.io/TPM2_PCR_MEASUREMENTS</p>
