---

title: "flatpak-override(1)"
name: "flatpak-override"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-override/"
description: "flatpak-override – Override application requirements"
---

<p>flatpak-override – Override application requirements</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak override [OPTION...] [APP]</code></pre><h2>DESCRIPTION</h2>
<p>Overrides the application specified runtime requirements. This can be used to grant a sandboxed application more or less resources than it requested.</p>
<p>By default the application gets access to the resources it requested when it is started. But the user can override it on a particular instance by specifying extra arguments to <b>flatpak run</b>, or every time by using <b>flatpak override</b>.</p>
<p>The application overrides are saved in text files residing in $XDG_DATA_HOME/flatpak/overrides in user mode.</p>
<p>If the application ID APP is not specified then the overrides affect all applications, but the per-application overrides can override the global overrides.</p>
<p>Unless overridden with the <b>--user</b> or <b>--installation</b> options, this command changes the default system-wide installation.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Update a per-user installation.</p>
<p><b>--system</b></p>
<p>Update the default system-wide installation.</p>
<p><b>--installation=NAME</b></p>
<p>Updates a system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>--share=SUBSYSTEM</b></p>
<p>Share a subsystem with the host session. This overrides the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--unshare=SUBSYSTEM</b></p>
<p>Don't share a subsystem with the host session. This overrides the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--share-if=SUBSYSTEM:CONDITION</b></p>
<p>Share a subsystem with the host session conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--socket=SOCKET</b></p>
<p>Expose a well-known socket to the application. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--nosocket=SOCKET</b></p>
<p>Don't expose a well-known socket to the application. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--socket-if=SOCKET:CONDITION</b></p>
<p>Expose a well-known socket to the application conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. CONDITION must be one of: true, false, has-input-device, has-wayland, has-usb-device, has-usb-portal. Conditions can be negated with !, for example <b>!has-wayland</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--device=DEVICE</b></p>
<p>Expose a device to the application. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--nodevice=DEVICE</b></p>
<p>Don't expose a device to the application. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--device-if=DEVICE:CONDITION</b></p>
<p>Expose a device to the application conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. CONDITION must be one of: true, false, has-input-device, has-wayland, has-usb-device, has-usb-portal. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--allow=FEATURE</b></p>
<p>Allow access to a specific feature. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth, canbus, per-app-dev-shm. This option can be used multiple times.</p><p>See <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1) for the meaning of the various features.</p> <p><b>--disallow=FEATURE</b></p>
<p>Disallow access to a specific feature. This updates the [Context] group in the metadata. FEATURE must be one of: devel, multiarch, bluetooth, canbus, per-app-dev-shm. This option can be used multiple times.</p>
<p><b>--allow-if=FEATURE:CONDITION</b></p>
<p>Allow access to a specific feature conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. FEATURE must be one of: devel, multiarch, bluetooth. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--filesystem=FILESYSTEM</b></p>
<p>Allow the application access to a subset of the filesystem. This overrides to the Context section from the application metadata. FILESYSTEM can be one of: home, host, host-os, host-etc, host-root, xdg-desktop, xdg-documents, xdg-download, xdg-music, xdg-pictures, xdg-public-share, xdg-templates, xdg-videos, xdg-run, xdg-config, xdg-cache, xdg-data, an absolute path, or a homedir-relative path like ~/dir or paths relative to the xdg dirs, like xdg-download/subdir. The optional :ro suffix indicates that the location will be read-only. The optional :create suffix indicates that the location will be read-write and created if it doesn't exist. This option can be used multiple times. See the &quot;[Context] filesystems&quot; list in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for details of the meanings of these filesystems.</p>
<p><b>--nofilesystem=FILESYSTEM</b></p>
<p>Undo the effect of a previous <b>--filesystem=</b>FILESYSTEM in the app's manifest or a lower-precedence layer of overrides, and/or remove a previous <b>--filesystem=</b>FILESYSTEM from this layer of overrides. This overrides the Context section of the application metadata. FILESYSTEM can take the same values as for <b>--filesystem</b>, but the :ro and :create suffixes are not used here. This option can be used multiple times.</p><p>This option does not prevent access to a more narrowly-scoped <b>--filesystem</b>. For example, if an application has the equivalent of <b>--filesystem=xdg-config/MyApp</b> in its manifest or as a system-wide override, and flatpak override --user --nofilesystem=home as a per-user override, then it will be prevented from accessing most of the home directory, but it will still be allowed to access $XDG_CONFIG_HOME/MyApp.</p>
<p>As a special case, <b>--nofilesystem=host:reset</b> will ignore all <b>--filesystem</b> permissions inherited from the app manifest or a lower-precedence layer of overrides, in addition to having the behaviour of <b>--nofilesystem=host</b>.</p> <p><b>--add-policy=SUBSYSTEM.KEY=VALUE</b></p>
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
<p><b>--no-talk-name=NAME</b></p>
<p>Don't allow the application to talk to the well-known name NAME on the session bus. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-own-name=NAME</b></p>
<p>Allow the application to own the well known name NAME on the system bus. If NAME ends with .*, it allows the application to own all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-talk-name=NAME</b></p>
<p>Allow the application to talk to the well known name NAME on the system bus. If NAME ends with .*, it allows the application to talk to all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-no-talk-name=NAME</b></p>
<p>Don't allow the application to talk to the well known name NAME on the system bus. If NAME ends with .*, it allows the application to talk to all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--persist=FILENAME</b></p>
<p>If the application doesn't have access to the real homedir, make the (homedir-relative) path FILENAME a bind mount to the corresponding path in the per-application directory, allowing that location to be used for persistent data. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--reset</b></p>
<p>Remove overrides. If an APP is given, remove the overrides for that application, otherwise remove the global overrides.</p>
<p><b>--show</b></p>
<p>Shows overrides. If an APP is given, shows the overrides for that application, otherwise shows the global overrides.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak override --nosocket=wayland org.gnome.gedit</b></p>
<p><b>$ flatpak override --filesystem=home org.mozilla.Firefox</b></p>
<p><b>$ flatpak override --socket-if=x11:!has-wayland org.example.App</b></p>
<p>Grant X11 socket access only when not running in a Wayland session.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1)</p>
