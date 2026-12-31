---

title: "storagectl(1)"
name: "storagectl"
section: "1"
letter: "s"
url: "/docs/linux/man/1-storagectl/"
description: "storagectl, mount.storage – Enumerate and mount storage volumes provided by storage providers"
---

<p>storagectl, mount.storage – Enumerate and mount storage volumes provided by storage providers</p> <h2>SYNOPSIS</h2>
<p>storagectl [OPTIONS...] {COMMAND} [NAME...]</p><p>mount -t storage PROVIDER:VOLUME DIRECTORY</p><p>mount -t storage.FSTYPE PROVIDER:VOLUME DIRECTORY</p><h2>DESCRIPTION</h2>
<p><b>storagectl</b> may be used to inspect storage providers and the storage volumes they expose. A storage provider is a service implementing the <b>io.systemd.StorageProvider</b> <b>Varlink</b>[1] interface, registered as an AF_UNIX socket below the well-known socket directory /run/systemd/io.systemd.StorageProvider/ (in system mode) or <i>$XDG_RUNTIME_DIR</i>/systemd/io.systemd.StorageProvider/ (in user mode). The two storage providers shipped with systemd are <b><a href="/docs/linux/man/8-systemd-storage-block-service/">systemd-storage-block@.service</a></b>(8), which exposes the system's block devices, and <b><a href="/docs/linux/man/8-systemd-storage-fs-service/">systemd-storage-fs@.service</a></b>(8), which exposes regular files and directories from a backing file system.</p>
<p>The tool also provides a <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) helper for the file system type &quot;storage&quot;, which permits mounting storage volumes to arbitrary places. See &quot;Use as a mount helper&quot; below for details.</p> <h2>COMMANDS</h2>
<p>The following commands are understood:</p>
<p><b>volumes</b> [<i>GLOB</i>]</p>
<p>List storage volumes provided by all storage providers running on the system (or, with <b>--user</b>, in the user runtime). The optional <i>GLOB</i> argument is a shell-style pattern (see <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3)) that filters the result by volume name. The output is a table containing the providing service, the volume name, its type (&quot;blk&quot;, &quot;reg&quot; or &quot;dir&quot;), whether it is read-only, and — if known — its size and the number of bytes used.</p><p>This is the default command if none is specified.</p>
<p>Added in version 261.</p> <p><b>templates</b> [<i>GLOB</i>]</p>
<p>List volume templates supported by the running storage providers. Templates encapsulate a configuration to use when creating volumes on-the-fly, when they are acquired. Template support is an optional feature for providers, and only applies to providers that allow creation of volumes on-the-fly. See the respective provider documentation for details, for example <b><a href="/docs/linux/man/8-systemd-storage-fs-service/">systemd-storage-fs@.service</a></b>(8). The optional <i>GLOB</i> argument filters by template name. Storage providers that do not implement template-based volume creation (such as the block-device provider) do not contribute to this output.</p><p>Added in version 261.</p> <p><b>providers</b></p>
<p>List the storage providers known to the system. This is determined by scanning the well-known socket directory for <b>AF_UNIX</b> sockets that look like <b>io.systemd.StorageProvider</b> endpoints. For each provider it is also reported whether the socket can currently be connected to.</p><p>Added in version 261.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--system</b></p>
<p>Operate on system-wide storage providers. Sockets are looked for in /run/systemd/io.systemd.StorageProvider/. This is the default.</p><p>Added in version 261.</p> <p><b>--user</b></p>
<p>Operate on per-user storage providers. Sockets are looked for in $XDG_RUNTIME_DIR/systemd/io.systemd.StorageProvider/.</p><p>Added in version 261.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>USE AS A MOUNT HELPER</h2>
<p>The tool provides the <b>/sbin/mount.storage</b> alias, implementing the <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) &quot;external helper&quot; interface, allowing storage volumes to be mounted with the regular <b>mount</b> command. The volume to mount is encoded as the source of the mount, in the form &quot;<i>PROVIDER</i>:<i>VOLUME</i>&quot;, where <i>PROVIDER</i> is the name of a storage provider (as listed by <b>storagectl providers</b>) and <i>VOLUME</i> is the volume name. Two file system type spellings are recognized:</p>
<p>&quot;storage&quot;</p>
<p>Acquires a directory volume and bind-mounts its directory tree onto the target.</p><p>Added in version 261.</p> <p>&quot;storage.<i>FSTYPE</i>&quot;</p>
<p>Acquires a regular file or block device volume and mounts it as a file system of type <i>FSTYPE</i> (for example &quot;storage.ext4&quot;, &quot;storage.btrfs&quot;, ...).</p><p>Added in version 261.</p> <p>The standard <b>-o</b> mount options are forwarded to <b>mount</b>. In addition, the following &quot;storage.&quot;-prefixed options are interpreted by <b>mount.storage</b> itself and stripped from the forwarded list:</p>
<p><b>storage.create=</b><i>MODE</i></p>
<p>Takes one of &quot;any&quot; (open if it exists, otherwise create — the default), &quot;open&quot; (fail if the volume does not yet exist) or &quot;new&quot; (fail if the volume already exists).</p><p>Added in version 261.</p> <p><b>storage.template=</b><i>NAME</i></p>
<p>The template to use when creating a new volume, if it is missing and the provider supports on-the-fly creation of volumes.</p><p>Added in version 261.</p> <p><b>storage.create-size=</b><i>BYTES</i></p>
<p>When creating a new volume on-the-fly, the size in bytes to allocate. Accepts the usual &quot;K&quot;/&quot;M&quot;/&quot;G&quot;/&quot;T&quot; suffixes (base 1024). Required when creating a regular file volume.</p><p>Added in version 261.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Enumerate available storage providers, volumes and templates</b></p>
 <pre>$ storagectl providers
$ storagectl volumes
$ storagectl volumes '*foo*'
$ storagectl templates</pre> <p><b>Example 2. Mount a directory volume from the file system provider</b></p>
 <pre># mount -t storage fs:myvol /mnt/myvol</pre> <p>If the volume &quot;myvol&quot; does not yet exist, it will be created using the default &quot;subvolume&quot; template.</p>
<p><b>Example 3. Create and mount an ext4 file system from a regular file.</b></p>
 <pre># mount -t storage.ext4 fs:scratch /mnt/scratch -o loop</pre> <p><b>Example 4. Mount a block device volume read-only</b></p>
 <pre># mount -t storage.ext4 -o ro block:/dev/disk/by-id/usb-foo /mnt/foo</pre> <h2>EXIT STATUS</h2>
<p>On success, 0 is returned, a non-zero failure code otherwise.</p> <h2>ENVIRONMENT</h2>
<p><i>$SYSTEMD_LOG_LEVEL</i></p>
<p>The maximum log level of emitted messages (messages with a higher log level, i.e. less important ones, will be suppressed). Takes a comma-separated list of values. A value may be either one of (in order of decreasing importance) <b>emerg</b>, <b>alert</b>, <b>crit</b>, <b>err</b>, <b>warning</b>, <b>notice</b>, <b>info</b>, <b>debug</b>, or an integer in the range 0...7. See <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3) for more information. Each value may optionally be prefixed with one of <b>console</b>, <b>syslog</b>, <b>kmsg</b> or <b>journal</b> followed by a colon to set the maximum log level for that specific log target (e.g. <b>SYSTEMD_LOG_LEVEL=debug,console:info</b> specifies to log at debug level except when logging to the console which should be at info level). Note that the global maximum log level takes priority over any per target maximum log levels.</p>
<p><i>$SYSTEMD_LOG_COLOR</i></p>
<p>A boolean. If true, messages written to the tty will be colored according to priority.</p><p>This setting is only useful when messages are written directly to the terminal, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will color messages based on the log level on their own.</p> <p><i>$SYSTEMD_LOG_TIME</i></p>
<p>A boolean. If true, console log messages will be prefixed with a timestamp.</p><p>This setting is only useful when messages are written directly to the terminal or a file, because <b><a href="/docs/linux/man/1-journalctl/">journalctl</a></b>(1) and other tools that display logs will attach timestamps based on the entry metadata on their own.</p> <p><i>$SYSTEMD_LOG_LOCATION</i></p>
<p>A boolean. If true, messages will be prefixed with a filename and line number in the source code where the message originates.</p><p>Note that the log location is often attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TID</i></p>
<p>A boolean. If true, messages will be prefixed with the current numerical thread ID (TID).</p><p>Note that the this information is attached as metadata to journal entries anyway. Including it directly in the message text can nevertheless be convenient when debugging programs.</p> <p><i>$SYSTEMD_LOG_TARGET</i></p>
<p>The destination for log messages. One of <b>console</b> (log to the attached tty), <b>console-prefixed</b> (log to the attached tty but with prefixes encoding the log level and &quot;facility&quot;, see <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3), <b>kmsg</b> (log to the kernel circular log buffer), <b>journal</b> (log to the journal), <b>journal-or-kmsg</b> (log to the journal if available, and to kmsg otherwise), <b>auto</b> (determine the appropriate log target automatically, the default), <b>null</b> (disable log output).</p>
<p><i>$SYSTEMD_LOG_RATELIMIT_KMSG</i></p>
<p>Whether to ratelimit kmsg or not. Takes a boolean. Defaults to &quot;true&quot;. If disabled, systemd will not ratelimit messages written to kmsg.</p>
<p><i>$SYSTEMD_PAGER</i>, <i>$PAGER</i></p>
<p>Pager to use when <b>--no-pager</b> is not given. <i>$SYSTEMD_PAGER</i> is used if set; otherwise <i>$PAGER</i> is used. If neither <i>$SYSTEMD_PAGER</i> nor <i>$PAGER</i> are set, a set of well-known pager implementations is tried in turn, including <b><a href="/docs/linux/man/1-less/">less</a></b>(1) and <b><a href="/docs/linux/man/1-more/">more</a></b>(1), until one is found. If no pager implementation is discovered, no pager is invoked. Setting those environment variables to an empty string or the value &quot;cat&quot; is equivalent to passing <b>--no-pager</b>.</p><p>Note: if <i>$SYSTEMD_PAGERSECURE</i> is not set, <i>$SYSTEMD_PAGER</i> and <i>$PAGER</i> can only be used to disable the pager (with &quot;cat&quot; or &quot;&quot;), and are otherwise ignored.</p> <p><i>$SYSTEMD_LESS</i></p>
<p>Override the options passed to <b>less</b> (by default &quot;FRSXMK&quot;).</p><p>Users might want to change two options in particular:</p>
<p><b>K</b></p>
<p>This option instructs the pager to exit immediately when Ctrl+C is pressed. To allow <b>less</b> to handle Ctrl+C itself to switch back to the pager command prompt, unset this option.</p><p>If the value of <i>$SYSTEMD_LESS</i> does not include &quot;K&quot;, and the pager that is invoked is <b>less</b>, Ctrl+C will be ignored by the executable, and needs to be handled by the pager.</p> <p><b>X</b></p>
<p>This option instructs the pager to not send termcap initialization and deinitialization strings to the terminal. It is set by default to allow command output to remain visible in the terminal even after the pager exits. Nevertheless, this prevents some pager functionality from working, in particular paged output cannot be scrolled with the mouse.</p>
<p>Note that setting the regular <i>$LESS</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p>
<p>See <b><a href="/docs/linux/man/1-less/">less</a></b>(1) for more discussion.</p> <p><i>$SYSTEMD_LESSCHARSET</i></p>
<p>Override the charset passed to <b>less</b> (by default &quot;utf-8&quot;, if the invoking terminal is determined to be UTF-8 compatible).</p><p>Note that setting the regular <i>$LESSCHARSET</i> environment variable has no effect for <b>less</b> invocations by systemd tools.</p> <p><i>$SYSTEMD_PAGERSECURE</i></p>
<p>Common pager commands like <b><a href="/docs/linux/man/1-less/">less</a></b>(1), in addition to &quot;paging&quot;, i.e. scrolling through the output, support opening of or writing to other files and running arbitrary shell commands. When commands are invoked with elevated privileges, for example under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or <b><a href="/docs/linux/man/1-pkexec/">pkexec</a></b>(1), the pager becomes a security boundary. Care must be taken that only programs with strictly limited functionality are used as pagers, and unintended interactive features like opening or creation of new files or starting of subprocesses are not allowed. &quot;Secure mode&quot; for the pager may be enabled as described below, <i>if the pager supports that</i> (most pagers are not written in a way that takes this into consideration). It is recommended to either explicitly enable &quot;secure mode&quot; or to completely disable the pager using <b>--no-pager</b> or <i>PAGER=cat</i> when allowing untrusted users to execute commands with elevated privileges.</p><p>This option takes a boolean argument. When set to true, the &quot;secure mode&quot; of the pager is enabled. In &quot;secure mode&quot;, <b>LESSSECURE=1</b> will be set when invoking the pager, which instructs the pager to disable commands that open or create new files or start new subprocesses. Currently only <b><a href="/docs/linux/man/1-less/">less</a></b>(1) is known to understand this variable and implement &quot;secure mode&quot;.</p>
<p>When set to false, no limitation is placed on the pager. Setting <i>SYSTEMD_PAGERSECURE=0</i> or not removing it from the inherited environment may allow the user to invoke arbitrary commands.</p>
<p>When <i>$SYSTEMD_PAGERSECURE</i> is not set, systemd tools attempt to automatically figure out if &quot;secure mode&quot; should be enabled and whether the pager supports it. &quot;Secure mode&quot; is enabled if the effective UID is not the same as the owner of the login session, see <b><a href="/docs/linux/man/2-geteuid/">geteuid</a></b>(2) and <b><a href="/docs/linux/man/3-sd_pid_get_owner_uid/">sd_pid_get_owner_uid</a></b>(3), or when running under <b><a href="/docs/linux/man/8-sudo/">sudo</a></b>(8) or similar tools (<i>$SUDO_UID</i> is set [2]). In those cases, <i>SYSTEMD_PAGERSECURE=1</i> will be set and pagers which are not known to implement &quot;secure mode&quot; will not be used at all. Note that this autodetection only covers the most common mechanisms to elevate privileges and is intended as convenience. It is recommended to explicitly set <i>$SYSTEMD_PAGERSECURE</i> or disable the pager.</p>
<p>Note that if the <i>$SYSTEMD_PAGER</i> or <i>$PAGER</i> variables are to be honoured, other than to disable the pager, <i>$SYSTEMD_PAGERSECURE</i> must be set too.</p> <p><i>$SYSTEMD_COLORS</i></p>
<p>Takes a boolean argument, or a special value. By default (unset), <b>systemd</b> and related utilities will use colors in their output if possible. If <i>$COLORTERM</i> is set to &quot;truecolor&quot; or &quot;24bit&quot;, 24-bit colors will be enabled, 256 colors otherwise, unless <i>$NO_COLOR</i> or <i>$TERM</i> indicates colors are disabled.</p><p><b>true</b></p>
<p>Same as unset, except that <i>$NO_COLOR</i> is ignored.</p>
<p><b>false</b></p>
<p>The output will be monochrome.</p>
<p>&quot;16&quot;, &quot;256&quot;, &quot;24bit&quot;</p>
<p>Always use the base 16 ANSI colors, 256 colors, or 24 bit color, respectively.</p>
<p>&quot;auto-16&quot;, &quot;auto-256&quot;, &quot;auto-24bit&quot;</p>
<p>Use the given quantity of colours, subject to <i>$TERM</i>, and what the console is connected to.</p> <p><i>$SYSTEMD_URLIFY</i></p>
<p>The value must be a boolean. Controls whether clickable links should be generated in the output for terminal emulators supporting this. This can be specified to override the decision that <b>systemd</b> makes based on <i>$TERM</i> and other conditions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-storage-block-service/">systemd-storage-block@.service</a></b>(8), <b><a href="/docs/linux/man/8-systemd-storage-fs-service/">systemd-storage-fs@.service</a></b>(8), <b><a href="/docs/linux/man/1-varlinkctl/">varlinkctl</a></b>(1), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Varlink</dd>
</dl>
<p>https://varlink.org/</p>
<dl> 
<dt> 2.</dt> 
<dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.  </dd>
</dl>
