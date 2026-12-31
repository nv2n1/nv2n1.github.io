---

title: "flatpak-build-finish(1)"
name: "flatpak-build-finish"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-build-finish/"
description: "flatpak-build-finish – Finalize a build directory"
---

<p>flatpak-build-finish – Finalize a build directory</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak build-finish [OPTION...] DIRECTORY</code></pre><h2>DESCRIPTION</h2>
<p>Finalizes a build directory, to prepare it for exporting. DIRECTORY is the name of the directory.</p>
<p>The result of this command is that desktop files, icons, D-Bus service files, and AppStream metainfo files from the files subdirectory are copied to a new export subdirectory. In the metadata file, the command key is set in the [Application] group, and the supported keys in the [Environment] group are set according to the options.</p>
<p>As part of finalization you can also specify permissions that the app needs, using the various options specified below. Additionally during finalization the permissions from the runtime are inherited into the app unless you specify <b>--no-inherit-permissions</b></p>
<p>You should review the exported files and the application metadata before creating and distributing an application bundle.</p>
<p>It is an error to run build-finish on a directory that has not been initialized as a build directory, or has already been finalized.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>--command=COMMAND</b></p>
<p>The command to use. If this option is not specified, the first executable found in files/bin is used.</p><p>Note that the command is used when the application is run via <b>flatpak run</b>, and does not affect what gets executed when the application is run in other ways, e.g. via the desktop file or D-Bus activation.</p> <p><b>--require-version=MAJOR.MINOR.MICRO</b></p>
<p>Require this version or later of flatpak to install/update to this build.</p>
<p><b>--share=SUBSYSTEM</b></p>
<p>Share a subsystem with the host session. This updates the [Context] group in the metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--unshare=SUBSYSTEM</b></p>
<p>Don't share a subsystem with the host session. This updates the [Context] group in the metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--share-if=SUBSYSTEM:CONDITION</b></p>
<p>Share a subsystem with the host session conditionally, only when the specified condition is met at runtime. This updates the [Context] group in the metadata. SUBSYSTEM must be one of: network, ipc. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--socket=SOCKET</b></p>
<p>Expose a well-known socket to the application. This updates the [Context] group in the metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p><p>The fallback-x11 option makes the X11 socket available only if there is no Wayland socket. This option was introduced in 0.11.3. To support older Flatpak releases, specify both x11 and fallback-x11. The fallback-x11 option takes precedence when both are supported.</p> <p><b>--nosocket=SOCKET</b></p>
<p>Don't expose a well known socket to the application. This updates the [Context] group in the metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--socket-if=SOCKET:CONDITION</b></p>
<p>Expose a well-known socket to the application conditionally, only when the specified condition is met at runtime. This updates the [Context] group in the metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. CONDITION must be one of: true, false, has-input-device, has-wayland, has-usb-device, has-usb-portal. Conditions can be negated with !, for example <b>!has-wayland</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--device=DEVICE</b></p>
<p>Expose a device to the application. This updates the [Context] group in the metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--nodevice=DEVICE</b></p>
<p>Don't expose a device to the application. This updates the [Context] group in the metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--device-if=DEVICE:CONDITION</b></p>
<p>Expose a device to the application conditionally, only when the specified condition is met at runtime. This updates the [Context] group in the metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. CONDITION must be one of: true, false, has-input-device, has-wayland, has-usb-device, has-usb-portal. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--allow=FEATURE</b></p>
<p>Allow access to a specific feature. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth, canbus, per-app-dev-shm. This option can be used multiple times.</p><p>The devel feature allows the application to access certain syscalls such as ptrace(), and perf_event_open().</p>
<p>The multiarch feature allows the application to execute programs compiled for an ABI other than the one supported natively by the system. For example, for the x86_64 architecture, 32-bit x86 binaries will be allowed as well.</p>
<p>The bluetooth feature allows the application to use bluetooth (AF_BLUETOOTH) sockets. Note, for bluetooth to fully work you must also have network access.</p>
<p>The canbus feature allows the application to use canbus (AF_CAN) sockets. Note, for this work you must also have network access.</p>
<p>The per-app-dev-shm feature shares a single instance of /dev/shm between the application, any unrestricted subsandboxes that it creates, and any other instances of the application that are launched while it is running.</p> <p><b>--disallow=FEATURE</b></p>
<p>Disallow access to a specific feature. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth, canbus, per-app-dev-shm. This option can be used multiple times.</p>
<p><b>--allow-if=FEATURE:CONDITION</b></p>
<p>Allow access to a specific feature conditionally, only when the specified condition is met at runtime. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--filesystem=FS</b></p>
<p>Allow the application access to a subset of the filesystem. This updates the [Context] group in the metadata. FS can be one of: home, host, host-os, host-etc, host-root, xdg-desktop, xdg-documents, xdg-download, xdg-music, xdg-pictures, xdg-public-share, xdg-templates, xdg-videos, xdg-run, xdg-config, xdg-cache, xdg-data, an absolute path, or a homedir-relative path like ~/dir or paths relative to the xdg dirs, like xdg-download/subdir. The optional :ro suffix indicates that the location will be read-only. The optional :create suffix indicates that the location will be read-write and created if it doesn't exist. This option can be used multiple times. See the &quot;[Context] filesystems&quot; list in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for details of the meanings of these filesystems.</p>
<p><b>--nofilesystem=FILESYSTEM</b></p>
<p>Remove access to the specified subset of the filesystem from the application. This overrides to the Context section from the application metadata. FILESYSTEM can be one of: home, host, host-os, host-etc, host-root, xdg-desktop, xdg-documents, xdg-download, xdg-music, xdg-pictures, xdg-public-share, xdg-templates, xdg-videos, an absolute path, or a homedir-relative path like ~/dir. This option can be used multiple times.</p>
<p><b>--add-policy=SUBSYSTEM.KEY=VALUE</b></p>
<p>Add generic policy option. For example, &quot;--add-policy=subsystem.key=v1 --add-policy=subsystem.key=v2&quot; would map to this metadata:</p> <pre>[Policy subsystem]
key=v1;v2;</pre> <p>This option can be used multiple times.</p> <p><b>--remove-policy=SUBSYSTEM.KEY=VALUE</b></p>
<p>Remove generic policy option. This option can be used multiple times.</p>
<p><b>--usb=TYPE[:DATA]</b></p>
<p>Makes USB devices matching the query visible to the USB portal by adding the query to the application metadata. This does not have any effect on the devices exposed in /dev. TYPE must be one of: all, cls, dev, vnd.</p><p><b>all</b></p>
<p>Match all devices.</p>
<p><b>cls</b></p>
<p>A device class and subclass query. DATA must be in the form of CLASS:SUBCLASS where both CLASS and SUBCLASS must valid 2-digit hexadecimal class id numbers. Alternatively, SUBCLASS may be * to match all subclasses.</p>
<p><b>dev</b></p>
<p>A device product id query. DATA must be a valid 4-character hexadecimal product id number, for example <b>0a1b</b>. It requires a <b>vnd</b> filter in the query.</p>
<p><b>vnd</b></p>
<p>A device vendor id query. DATA must be a valid 4-character hexadecimal vendor id number greater than zero, for example <b>0fab</b>.</p>
<p>It is possible to compose multiple device queries together with the + sign, for example <b>--usb=vnd:0123+dev:4567</b>. The dev filter requires a vnd. Available since 1.15.11.</p> <p><b>--nousb=TYPE[:DATA]</b></p>
<p>Hides USB devices matching the query from the USB portal by adding the query to the application metadata. Queries hiding devices take precedence over queries making devices visible (see <b>--usb</b>). The syntax is exactly equal to <b>--usb</b>. This does not have any effect on the devices exposed in /dev. Available since 1.15.11.</p>
<p><b>--usb-list-file=FILENAME</b></p>
<p>Adds USB device queries to the application metadata from the file FILE_NAME. The line syntax is exactly equal to <b>--usb</b>. Additionally, if it starts with ! then the query is like for <b>--nousb</b>. Lines sthat starts with # are ignored, like a comment. Comments will not be persisted. Available since 1.15.11.</p>
<p><b>--usb-list=LIST</b></p>
<p>Adds USB device queries to the application metadata from LIST. The syntax is exactly equal to <b>--usb</b> with queries separated by ;. Additionally, if the query starts with ! then the query is like for <b>--nousb</b>. Available since 1.15.11.</p>
<p><b>--env=VAR=VALUE</b></p>
<p>Set an environment variable in the application. This updates the [Environment] group in the metadata. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--unset-env=VAR</b></p>
<p>Unset an environment variable in the application. This updates the unset-environment entry in the [Context] group of the metadata. This option can be used multiple times.</p>
<p><b>--env-fd=</b><b></b><i>FD</i></p>
<p>Read environment variables from the file descriptor <i>FD</i>, and set them as if via <b>--env</b>. This can be used to avoid environment variables and their values becoming visible to other users.</p><p>Each environment variable is in the form <i>VAR</i>=<i>VALUE</i> followed by a zero byte. This is the same format used by env -0 and /proc/*/environ.</p> <p><b>--own-name=NAME</b></p>
<p>Allow the application to own the well known name NAME on the session bus. If NAME ends with .*, it allows the application to own all matching names. This updates the [Session Bus Policy] group in the metadata. This option can be used multiple times.</p>
<p><b>--talk-name=NAME</b></p>
<p>Allow the application to talk to the well known name NAME on the session bus. If NAME ends with .*, it allows the application to talk to all matching names. This updates the [Session Bus Policy] group in the metadata. This option can be used multiple times.</p>
<p><b>--system-own-name=NAME</b></p>
<p>Allow the application to own the well known name NAME on the system bus. If NAME ends with .*, it allows the application to own all matching names. This updates the [System Bus Policy] group in the metadata. This option can be used multiple times.</p>
<p><b>--system-talk-name=NAME</b></p>
<p>Allow the application to talk to the well known name NAME on the system bus. If NAME ends with .*, it allows the application to talk to all matching names. This updates the [System Bus Policy] group in the metadata. This option can be used multiple times.</p>
<p><b>--persist=FILENAME</b></p>
<p>If the application doesn't have access to the real homedir, make the (homedir-relative) path FILENAME a bind mount to the corresponding path in the per-application directory, allowing that location to be used for persistent data. This updates the [Context] group in the metadata. This option can be used multiple times.</p>
<p><b>--runtime=RUNTIME</b>, <b>--sdk=SDK</b></p>
<p>Change the runtime or sdk used by the app to the specified partial ref. Unspecified parts of the ref are taken from the old values or defaults.</p>
<p><b>--metadata=GROUP=KEY[=VALUE]</b></p>
<p>Set a generic key in the metadata file. If value is left out it will be set to &quot;true&quot;.</p>
<p><b>--extension=NAME=VARIABLE[=VALUE]</b></p>
<p>Add extension point info. See the documentation for <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for the possible values of <i>VARIABLE</i> and <i>VALUE</i>.</p>
<p><b>--remove-extension=NAME</b></p>
<p>Remove extension point info.</p>
<p><b>--extension-priority=VALUE</b></p>
<p>Set the priority (library override order) of the extension point. Only useful for extensions. 0 is the default, and higher value means higher priority.</p>
<p><b>--extra-data=NAME:SHA256:DOWNLOAD-SIZE:INSTALL-SIZE:URL</b></p>
<p>Adds information about extra data uris to the app. These will be downloaded and verified by the client when the app is installed and placed in the /app/extra directory. You can also supply an /app/bin/apply_extra script that will be run after the files are downloaded.</p>
<p><b>--no-exports</b></p>
<p>Don't look for exports in the build.</p>
<p><b>--no-inherit-permissions</b></p>
<p>Don't inherit runtime permissions in the app.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak build-finish /build/my-app --socket=x11 --share=ipc --usb=vnd:0fd9</b></p>
 <pre>Exporting share/applications/gnome-calculator.desktop
Exporting share/dbus-1/services/org.gnome.Calculator.SearchProvider.service
More than one executable
Using gcalccmd as command
Please review the exported files and the metadata</pre> <p><b>$ flatpak build-finish /build/my-app --socket=wayland --socket-if=x11:!has-wayland --share=ipc</b></p>
<p>This grants Wayland access unconditionally and X11 access only when not running in a Wayland session, allowing the application to fall back to X11 when needed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-init/">flatpak-build-init</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build/">flatpak-build</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-build-export/">flatpak-build-export</a></b>(1)</p>
