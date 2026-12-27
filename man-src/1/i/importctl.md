---
title: "importctl(1)"
name: "importctl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-importctl/"
description: "importctl – Download, import or export disk images"
---

<p>importctl – Download, import or export disk images</p> <h2>SYNOPSIS</h2>
<pre><code>importctl [OPTIONS...] {COMMAND} [NAME...]</code></pre><h2>DESCRIPTION</h2>
<p><b>importctl</b> may be used to download, import, and export disk images via <b><a href="/docs/linux/man/8-systemd-importd-service/">systemd-importd.service</a></b>(8).</p>
<p><b>importctl</b> operates both on block-level disk images (such as DDIs), file-system-level images (tarballs), as well as OCI images. It supports disk images in one of the four following classes:</p>

<p>•VM images or full OS container images, that may be run via <b>systemd-vmspawn</b>(1) or <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), and managed via <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1).</p>

<p>•Portable service images, that may be attached and managed via <b>portablectl</b>(1).</p>

<p>•System extension (sysext) images, that may be activated via <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8).</p>

<p>•Configuration extension (confext) images, that may be activated via <b><a href="/docs/linux/man/8-systemd-confext/">systemd-confext</a></b>(8).</p>
<p>When images are downloaded or imported they are placed in the following directories, depending on the <b>--class=</b> parameter:</p>
<p><b>Table 1. Classes and Directories</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Class</b></td> <td><b>Directory</b></td> </tr> <tr> <td>&quot;machine&quot;</td> <td>/var/lib/machines/</td> </tr> <tr> <td>&quot;portable&quot;</td> <td>/var/lib/portables/</td> </tr> <tr> <td>&quot;sysext&quot;</td> <td>/var/lib/extensions/</td> </tr> <tr> <td>&quot;confext&quot;</td> <td>/var/lib/confexts/</td> </tr>
</table>
 <h2>COMMANDS</h2>
<p>The following commands are understood: <br/>
</p>
<p><b>pull-tar</b> <i>URL</i> [<i>NAME</i>]</p>
<p>Downloads a .tar image from the specified URL, and makes it available under the specified local name in the image directory for the selected <b>--class=</b>. The URL must be of type &quot;http://&quot; or &quot;https://&quot;, and must refer to a .tar, .tar.gz, .tar.xz or .tar.bz2 archive file. If the local image name is omitted, it is automatically derived from the last component of the URL, with its suffix removed.</p><p>The image is verified before it is made available, unless <b>--verify=no</b> is specified. Verification is done either via a file with the name of the image and the suffix .sha256 and a detached .sha256.asc or .sha256.gpg signature or via separate SHA256SUMS and SHA256SUMS.asc or SHA256SUMS.gpg files. The signature files need to be made available on the same web server, under the same URL as the .tar file. With <b>--verify=checksum</b>, only the SHA256 checksum for the file is verified, based on the .sha256 suffixed file or the SHA256SUMS file. With <b>--verify=signature</b>, the sha checksum file is first verified with the detached GPG signature of .sha256 or SHA256SUMS. The public key for this verification step needs to be available in /usr/lib/systemd/import-pubring.pgp or /etc/systemd/import-pubring.pgp.</p>
<p>If <b>-keep-download=yes</b> is specified the image will be downloaded and stored in a read-only subvolume/directory in the image directory that is named after the specified URL and its HTTP etag (see <b>HTTP ETag</b>[1] for more information). A writable snapshot is then taken from this subvolume, and named after the specified local name. This behavior ensures that creating multiple instances of the same URL is efficient, as multiple downloads are not necessary. In order to create only the read-only image, and avoid creating its writable snapshot, specify &quot;-&quot; as local name.</p>
<p>Note that pressing Control-c during execution of this command will not abort the download. Use <b>cancel-transfer</b>, described below.</p>
<p>Added in version 256.</p> <p><b>pull-raw</b> <i>URL</i> [<i>NAME</i>]</p>
<p>Downloads a .raw disk image from the specified URL, and makes it available under the specified local name in the image directory for the selected <b>--class=</b>. The URL must be of type &quot;http://&quot; or &quot;https://&quot;. The image must either be a qcow2 or raw disk image, optionally compressed as .gz, .xz, or .bz2. If the local name is omitted, it is automatically derived from the last component of the URL, with its suffix removed.</p><p>Image verification is identical for raw and tar images (see above).</p>
<p>If the downloaded image is in qcow2 format it is converted into a raw image file before it is made available.</p>
<p>If <b>-keep-download=yes</b> is specified the image will be downloaded and stored in a read-only file in the image directory that is named after the specified URL and its HTTP etag. A writable copy is then made from this file, and named after the specified local name. This behavior ensures that creating multiple instances of the same URL is efficient, as multiple downloads are not necessary. In order to create only the read-only image, and avoid creating its writable copy, specify &quot;-&quot; as local name.</p>
<p>Note that pressing Control-c during execution of this command will not abort the download. Use <b>cancel-transfer</b>, described below.</p>
<p>Added in version 256.</p> <p><b>pull-oci</b> <i>REF</i> [<i>NAME</i>]</p>
<p>Downloads the specified OCI container image, and makes it available under the specified local name in the image directory for the selected <b>--class=</b>. The first argument must be an OCI container reference, such as &quot;library/nginx&quot; If the local name is omitted, it is automatically derived from the last component of the URL, with its suffix removed.</p><p>When downloading images of this type no image verification is done beyond the usual authentication of the HTTPS certificates.</p>
<p>Note that pressing Control-c during execution of this command will not abort the download. Use <b>cancel-transfer</b>, described below.</p>
<p>Added in version 260.</p> <p><b>import-tar</b> <i>FILE</i> [<i>NAME</i>], <b>import-raw</b> <i>FILE</i> [<i>NAME</i>]</p>
<p>Imports a TAR or RAW image, and places it under the specified name in the image directory for the image class selected via <b>--class=</b>. When <b>import-tar</b> is used, the file specified as the first argument should be a <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1) archive, possibly compressed with <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), or <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1). It will then be unpacked into its own subvolume/directory. When <b>import-raw</b> is used, the file should be a qcow2 or raw disk image, possibly compressed with xz, gzip, zstd or bzip2. If the second argument (the resulting image name) is not specified, it is automatically derived from the file name. If the filename is passed as &quot;-&quot;, the image is read from standard input, in which case the second argument is mandatory.</p><p>No cryptographic validation is done when importing the images.</p>
<p>Much like image downloads, ongoing imports may be listed with <b>list</b> and aborted with <b>cancel-transfer</b>.</p>
<p>Added in version 256.</p> <p><b>import-fs</b> <i>DIRECTORY</i> [<i>NAME</i>]</p>
<p>Imports an image stored in a local directory into the image directory for the image class selected via <b>--class=</b> and operates similarly to <b>import-tar</b> or <b>import-raw</b>, but the first argument is the source directory. If supported, this command will create a <b><a href="/docs/linux/man/8-btrfs/">btrfs</a></b>(8) snapshot or subvolume for the new image.</p><p>Added in version 256.</p> <p><b>export-tar</b> <i>NAME</i> [<i>FILE</i>], <b>export-raw</b> <i>NAME</i> [<i>FILE</i>]</p>
<p>Exports a TAR or RAW image and stores it in the specified file. The first parameter should be an image name. The second parameter should be a file path the TAR or RAW image is written to. If the path ends in &quot;.gz&quot;, the file is compressed with <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), if it ends in &quot;.xz&quot;, with <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), if it ends in &quot;.zst&quot;, with <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), and if it ends in &quot;.bz2&quot;, with <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1). If the path ends in neither, the file is left uncompressed. If the second argument is missing, the image is written to standard output. The compression may also be explicitly selected with the <b>--format=</b> switch. This is in particular useful if the second parameter is left unspecified.</p><p>Much like image downloads and imports, ongoing exports may be listed with <b>list</b> and aborted with <b>cancel-transfer</b>.</p>
<p>Note that, currently, only directory and subvolume images may be exported as TAR images, and only raw disk images as RAW images.</p>
<p>Added in version 256.</p> <p><b>list-transfer</b></p>
<p>Shows a list of image downloads, imports and exports that are currently in progress.</p><p>Added in version 256.</p> <p><b>cancel-transfer</b> <i>ID</i>...</p>
<p>Aborts a download, import or export of the image with the specified ID. To list ongoing transfers and their IDs, use <b>list</b>.</p><p>Added in version 256.</p> <p><b>list-images</b></p>
<p>Shows a list of already downloaded/imported images.</p><p>Added in version 256.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>--read-only</b></p>
<p>When used with <b>pull-raw</b>, <b>pull-tar</b>, <b>import-raw</b>, <b>import-tar</b> or <b>import-fs</b> a read-only image is created.</p><p>Added in version 256.</p> <p><b>--verify=</b></p>
<p>When downloading an image, specify whether the image shall be verified before it is made available. Takes one of &quot;no&quot;, &quot;checksum&quot; and &quot;signature&quot;. If &quot;no&quot;, no verification is done. If &quot;checksum&quot; is specified, the download is checked for integrity after the transfer is complete, but no signatures are verified. If &quot;signature&quot; is specified, the checksum is verified and the image's signature is checked against a local keyring of trustable vendors. It is strongly recommended to set this option to &quot;signature&quot; if the server and protocol support this. Defaults to &quot;signature&quot;.</p><p>Added in version 256.</p> <p><b>--force</b></p>
<p>When downloading an image, and a local copy by the specified local name already exists, delete it first and replace it by the newly downloaded image.</p><p>Added in version 256.</p> <p><b>--format=</b></p>
<p>When used with the <b>export-tar</b> or <b>export-raw</b> commands, specifies the compression format to use for the resulting file. Takes one of &quot;uncompressed&quot;, &quot;xz&quot;, &quot;gzip&quot;, &quot;zst&quot;, &quot;bzip2&quot;. By default, the format is determined automatically from the output image file name passed.</p><p>Added in version 256.</p> <p><b>-q</b>, <b>--quiet</b></p>
<p>Suppresses additional informational output while running.</p><p>Added in version 256.</p> <p><b>-H</b>, <b>--host=</b></p>
<p>Execute the operation remotely. Specify a hostname, or a username and hostname separated by &quot;@&quot;, to connect to. The hostname may optionally be suffixed by a port ssh is listening on, separated by &quot;:&quot;, and then a container name, separated by &quot;/&quot;, which connects directly to a specific container on the specified host. This will use SSH to talk to the remote machine manager instance. Container names may be enumerated with <b>machinectl -H </b><b></b><i>HOST</i>. Put IPv6 addresses in brackets.</p>
<p><b>-M</b>, <b>--machine=</b></p>
<p>Connect to <b><a href="/docs/linux/man/8-systemd-importd-service/">systemd-importd.service</a></b>(8) running in a local container, to perform the specified operation within the container.</p><p>Added in version 256.</p> <p><b>--class=</b>, <b>-m</b>, <b>-P</b>, <b>-S</b>, <b>-C</b></p>
<p>Selects the image class for the downloaded images. This primarily selects the directory to download into. The <b>--class=</b> switch takes &quot;machine&quot;, &quot;portable&quot;, &quot;sysext&quot; or &quot;confext&quot; as argument. The short options <b>-m</b>, <b>-P</b>, <b>-S</b>, <b>-C</b> are shortcuts for <b>--class=machine</b>, <b>--class=portable</b>, <b>--class=sysext</b>, <b>--class=confext</b>.</p><p>Note that <b>--keep-download=</b> defaults to true for <b>--class=machine</b> and false otherwise, see below.</p>
<p>Added in version 256.</p> <p><b>--keep-download=</b>, <b>-N</b></p>
<p>Takes a boolean argument. When specified with <b>pull-raw</b> or <b>pull-tar</b>, selects whether to download directly into the specified local image name, or whether to download into a read-only copy first of which to make a writable copy after the download is completed. Defaults to true for <b>--class=machine</b>, false otherwise.</p><p>The <b>-N</b> switch is a shortcut for <b>--keep-download=no</b>.</p>
<p>Added in version 256.</p> <p><b>--json=</b><b></b><i>MODE</i></p>
<p>Shows output formatted as JSON. Expects one of &quot;short&quot; (for the shortest possible output without any redundant whitespace or line breaks), &quot;pretty&quot; (for a pretty version of the same, with indentation and line breaks) or &quot;off&quot; (to turn off JSON output, the default).</p>
<p><b>-j</b></p>
<p>Equivalent to <b>--json=pretty</b> if running on a terminal, and <b>--json=short</b> otherwise.</p>
<p><b>--no-pager</b></p>
<p>Do not pipe output into a pager.</p>
<p><b>--no-legend</b></p>
<p>Do not print the legend, i.e. column headers and the footer with hints.</p>
<p><b>--no-ask-password</b></p>
<p>Do not query the user for authentication for privileged operations.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>EXAMPLES</h2>
<p><b>Example 1. Download an Ubuntu TAR image and open a shell in it</b></p>
 <pre># importctl pull-tar -mN https://cloud-images.ubuntu.com/jammy/current/jammy-server-cloudimg-amd64-root.tar.xz
# systemd-nspawn -M jammy-server-cloudimg-amd64-root</pre> <p>This downloads and verifies the specified .tar image, and then uses <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1) to open a shell in it.</p>
<p><b>Example 2. Download an Ubuntu RAW image, set a root password in it, start it as a service</b></p>
 <pre># importctl pull-raw -mN \
      https://cloud-images.ubuntu.com/jammy/current/jammy-server-cloudimg-amd64-disk-kvm.img \
      jammy
# systemd-firstboot --image=/var/lib/machines/jammy.raw --prompt-root-password --force
# machinectl start jammy
# machinectl login jammy</pre> <p>This downloads the specified .raw image and makes it available under the local name &quot;jammy&quot;. Then, a root password is set with <b><a href="/docs/linux/man/1-systemd-firstboot/">systemd-firstboot</a></b>(1). Afterwards the machine is started as system service. With the last command a login prompt into the container is requested.</p>
<p><b>Example 3. Exports a container image as tar file</b></p>
 <pre># importctl export-tar -m fedora myfedora.tar.xz</pre> <p>Exports the container &quot;fedora&quot; as an xz-compressed tar file myfedora.tar.xz into the current directory.</p> <h2>EXIT STATUS</h2>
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
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/8-systemd-importd-service/">systemd-importd.service</a></b>(8), <b><a href="/docs/linux/man/1-systemd-nspawn/">systemd-nspawn</a></b>(1), <b>systemd-vmspawn</b>(1), <b><a href="/docs/linux/man/1-machinectl/">machinectl</a></b>(1), <b>portablectl</b>(1), <b><a href="/docs/linux/man/8-systemd-sysext/">systemd-sysext</a></b>(8), <b><a href="/docs/linux/man/8-systemd-confext/">systemd-confext</a></b>(8), <b><a href="/docs/linux/man/1-tar/">tar</a></b>(1), <b><a href="/docs/linux/man/1-xz/">xz</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1), <b><a href="/docs/linux/man/1-bzip2/">bzip2</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>HTTP ETag</dd>
</dl>
<p>https://en.wikipedia.org/wiki/HTTP_ETag</p>
<dl> 
<dt> 2.</dt> 
<dd>It is recommended for other tools to set and check <i>$SUDO_UID</i> as appropriate, treating it is a common interface.  </dd>
</dl>
