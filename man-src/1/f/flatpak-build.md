---

title: "flatpak-build(1)"
name: "flatpak-build"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build/"
description: "flatpak-build – Build in a directory"
---

<p>flatpak-build – Build in a directory</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build [OPTION...] DIRECTORY [COMMAND [ARG...]]</code></pre><h2>DESCRIPTION</h2>
<p>Runs a build command in a directory. DIRECTORY must have been initialized with <b>flatpak build-init</b>.</p>
<p>The sdk that is specified in the metadata file in the directory is mounted at /usr and the files and var subdirectories are mounted at /app and /var, respectively. They are writable, and their contents are preserved between build commands, to allow accumulating build artifacts there.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>-r</b>, <b>--runtime</b></p>
<p>Use the non-devel runtime that is specified in the application metadata instead of the devel runtime.</p>
<p><b>-p</b>, <b>--die-with-parent</b></p>
<p>Kill the build process and all children when the launching process dies.</p>
<p><b>--bind-mount=DEST=SOURCE</b></p>
<p>Add a custom bind mount in the build namespace. Can be specified multiple times.</p>
<p><b>--build-dir=PATH</b></p>
<p>Start the build in this directory (default is in the current directory).</p>
<p><b>--share=SUBSYSTEM</b></p>
<p>Share a subsystem with the host session. This overrides the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--unshare=SUBSYSTEM</b></p>
<p>Don't share a subsystem with the host session. This overrides the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--socket=SOCKET</b></p>
<p>Expose a well-known socket to the application. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--nosocket=SOCKET</b></p>
<p>Don't expose a well-known socket to the application. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--device=DEVICE</b></p>
<p>Expose a device to the application. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--nodevice=DEVICE</b></p>
<p>Don't expose a device to the application. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--allow=FEATURE</b></p>
<p>Allow access to a specific feature. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth, canbus, per-app-dev-shm. This option can be used multiple times.</p><p>See <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1) for the meaning of the various features.</p> <p><b>--disallow=FEATURE</b></p>
<p>Disallow access to a specific feature. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth, canbus, per-app-dev-shm. This option can be used multiple times.</p>
<p><b>--filesystem=FILESYSTEM[:ro|:create]</b></p>
<p>Allow the application access to a subset of the filesystem. This overrides to the Context section from the application metadata. FILESYSTEM can be one of: home, host, host-os, host-etc, host-root, xdg-desktop, xdg-documents, xdg-download, xdg-music, xdg-pictures, xdg-public-share, xdg-templates, xdg-videos, xdg-run, xdg-config, xdg-cache, xdg-data, an absolute path, or a homedir-relative path like ~/dir or paths relative to the xdg dirs, like xdg-download/subdir. The optional :ro suffix indicates that the location will be read-only. The optional :create suffix indicates that the location will be read-write and created if it doesn't exist. This option can be used multiple times. See the &quot;[Context] filesystems&quot; list in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for details of the meanings of these filesystems. Before flatpak 1.17.0, access to host was granted by default.</p>
<p><b>--nofilesystem=FILESYSTEM</b></p>
<p>Remove access to the specified subset of the filesystem from the application. This overrides to the Context section from the application metadata. FILESYSTEM can be one of: home, host, host-os, host-etc, host-root xdg-desktop, xdg-documents, xdg-download, xdg-music, xdg-pictures, xdg-public-share, xdg-templates, xdg-videos, an absolute path, or a homedir-relative path like ~/dir. This option can be used multiple times.</p>
<p><b>--with-appdir</b></p>
<p>Expose and configure access to the per-app storage directory in $HOME/.var/app. This is not normally useful when building, but helps when testing built apps.</p>
<p><b>--add-policy=SUBSYSTEM.KEY=VALUE</b></p>
<p>Add generic policy option. For example, &quot;--add-policy=subsystem.key=v1 --add-policy=subsystem.key=v2&quot; would map to this metadata:</p> <pre>[Policy subsystem]
key=v1;v2;</pre> <p>This option can be used multiple times.</p> <p><b>--remove-policy=SUBSYSTEM.KEY=VALUE</b></p>
<p>Remove generic policy option. This option can be used multiple times.</p>
<p><b>--env=VAR=VALUE</b></p>
<p>Set an environment variable in the application. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--unset-env=VAR</b></p>
<p>Unset an environment variable in the application. This overrides the unset-environment entry in the [Context] group of the metadata, and the [Environment] group. This option can be used multiple times.</p>
<p><b>--env-fd=</b><b></b><i>FD</i></p>
<p>Read environment variables from the file descriptor <i>FD</i>, and set them as if via <b>--env</b>. This can be used to avoid environment variables and their values becoming visible to other users.</p><p>Each environment variable is in the form <i>VAR</i>=<i>VALUE</i> followed by a zero byte. This is the same format used by env -0 and /proc/*/environ.</p> <p><b>--own-name=NAME</b></p>
<p>Allow the application to own the well-known name NAME on the session bus. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--talk-name=NAME</b></p>
<p>Allow the application to talk to the well-known name NAME on the session bus. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-own-name=NAME</b></p>
<p>Allow the application to own the well-known name NAME on the system bus. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-talk-name=NAME</b></p>
<p>Allow the application to talk to the well-known name NAME on the system bus. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--persist=FILENAME</b></p>
<p>If the application doesn't have access to the real homedir, make the (homedir-relative) path FILENAME a bind mount to the corresponding path in the per-application directory, allowing that location to be used for persistent data. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--sdk-dir=DIR</b></p>
<p>Normally if there is a usr directory in the build dir, this is used for the runtime files (this can be created by <b>--writable-sdk</b> or <b>--type=runtime</b> arguments to build-init). If you specify <b>--sdk-dir</b>, this directory will be used instead. Use this if you passed <b>--sdk-dir</b> to build-init.</p>
<p><b>--readonly</b></p>
<p>Mount the normally writable destination directories read-only. This can be useful if you want to run something in the sandbox but guarantee that it doesn't affect the build results. For example tests.</p>
<p><b>--metadata=FILE</b></p>
<p>Use the specified filename as metadata in the exported app instead of the default file (called metadata). This is useful if you build multiple things from a single build tree (such as both a platform and a sdk).</p>
<p><b>--log-session-bus</b></p>
<p>Log session bus traffic. This can be useful to see what access you need to allow in your D-Bus policy.</p>
<p><b>--log-system-bus</b></p>
<p>Log system bus traffic. This can be useful to see what access you need to allow in your D-Bus policy.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak build /build/my-app rpmbuild my-app.src.rpm</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-init/">flatpak-build-init</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></b>(1)</p>
