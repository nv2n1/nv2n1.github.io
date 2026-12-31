---

title: "flatpak-run(1)"
name: "flatpak-run"
section: "1"
letter: "f"
url: "/docs/linux/man/1-flatpak-run/"
description: "flatpak-run – Run an application or open a shell in a runtime"
---

<p>flatpak-run – Run an application or open a shell in a runtime</p> <h2>SYNOPSIS</h2>
<pre><code>flatpak run [OPTION...] REF [ARG...]</code></pre><h2>DESCRIPTION</h2>
<p>If REF names an installed application, Flatpak runs the application in a sandboxed environment. Extra arguments are passed on to the application. The current branch and arch of the application is used unless otherwise specified with <b>--branch</b> or <b>--arch</b>. See <b><a href="/docs/linux/man/1-flatpak-make-current/">flatpak-make-current</a></b>(1).</p>
<p>If REF names a runtime, a shell is opened in the runtime. This is useful for development and testing. If there is ambiguity about which branch to use, you will be prompted to choose. Use <b>--branch</b> to avoid this. The primary arch is used unless otherwise specified with <b>--arch</b>.</p>
<p>By default, Flatpak will look for the application or runtime in the per-user installation first, then in all system installations. This can be overridden with the <b>--user</b>, <b>--system</b> and <b>--installation</b> options.</p>
<p>Flatpak creates a sandboxed environment for the application to run in by mounting the right runtime at /usr and a writable directory at /var, whose content is preserved between application runs. The application itself is mounted at /app.</p>
<p>The details of the sandboxed environment are controlled by the application metadata and various options like <b>--share</b> and <b>--socket</b> that are passed to the run command: Access is allowed if it was requested either in the application metadata file or with an option and the user hasn't overridden it.</p>
<p>The remaining arguments are passed to the command that gets run in the sandboxed environment. See the <b>--file-forwarding</b> option for handling of file arguments.</p>
<p>Environment variables are generally passed on to the sandboxed application, with certain exceptions, if <b>--clear-env</b> is not specified. The application metadata can override environment variables, as well as the <b>--env</b> option. Apart from that, Flatpak always unsets or overrides the following variables, since their session values are likely to interfere with the functioning of the sandbox:</p>
<p>PATH</p>
<p>LD_LIBRARY_PATH</p>
<p>LD_PRELOAD</p>
<p>LD_AUDIT</p>
<p>XDG_CONFIG_DIRS</p>
<p>XDG_DATA_DIRS</p>
<p>SHELL</p>
<p>TEMP</p>
<p>TEMPDIR</p>
<p>TMP</p>
<p>TMPDIR</p>
<p>XDG_RUNTIME_DIR</p>
<p>container</p>
<p>TZDIR</p>
<p>PYTHONPATH</p>
<p>PYTHONPYCACHEPREFIX</p>
<p>PERLLIB</p>
<p>PERL5LIB</p>
<p>XCURSOR_PATH</p>
<p>GST_PLUGIN_PATH_1_0</p>
<p>GST_REGISTRY</p>
<p>GST_REGISTRY_1_0</p>
<p>GST_PLUGIN_PATH</p>
<p>GST_PLUGIN_SYSTEM_PATH</p>
<p>GST_PLUGIN_SCANNER</p>
<p>GST_PLUGIN_SCANNER_1_0</p>
<p>GST_PLUGIN_SYSTEM_PATH_1_0</p>
<p>GST_PRESET_PATH</p>
<p>GST_PTP_HELPER</p>
<p>GST_PTP_HELPER_1_0</p>
<p>GST_INSTALL_PLUGINS_HELPER</p>
<p>KRB5CCNAME</p>
<p>XKB_CONFIG_ROOT</p>
<p>GIO_EXTRA_MODULES</p>
<p>GDK_BACKEND</p>
<p>VK_ADD_DRIVER_FILES</p>
<p>VK_ADD_LAYER_PATH</p>
<p>VK_DRIVER_FILES</p>
<p>VK_ICD_FILENAMES</p>
<p>VK_LAYER_PATH</p>
<p>__EGL_EXTERNAL_PLATFORM_CONFIG_DIRS</p>
<p>__EGL_EXTERNAL_PLATFORM_CONFIG_FILENAMES</p>
<p>__EGL_VENDOR_LIBRARY_DIRS</p>
<p>__EGL_VENDOR_LIBRARY_FILENAMES</p>
<p>Also several environment variables with the prefix &quot;GST_&quot; that are used by gstreamer are unset (since Flatpak 1.12.5).</p>
<p>Flatpak also overrides the XDG environment variables to point sandboxed applications at their writable filesystem locations below ~/.var/app/$APPID/:</p>
<p>XDG_DATA_HOME</p>
<p>XDG_CONFIG_HOME</p>
<p>XDG_CACHE_HOME</p>
<p>XDG_STATE_HOME (since Flatpak 1.13)</p>
<p>Apps can use the <b>--persist=.local/state</b> and <b>--unset-env=XDG_STATE_HOME</b> options to get a Flatpak 1.13-compatible ~/.local/state on older versions of Flatpak.</p>
<p>The host values of these variables are made available inside the sandbox via these HOST_-prefixed variables:</p>
<p>HOST_XDG_DATA_HOME</p>
<p>HOST_XDG_CONFIG_HOME</p>
<p>HOST_XDG_CACHE_HOME</p>
<p>HOST_XDG_STATE_HOME (since Flatpak 1.13)</p>
<p>Flatpak sets the environment variable <b>FLATPAK_ID</b> to the application ID of the running app.</p>
<p>Flatpak also bind-mounts as read-only the host's /etc/os-release (if available, or /usr/lib/os-release as a fallback) to /run/host/os-release in accordance with the <b>os-release specification</b>[1].</p>
<p>If parental controls support is enabled, flatpak will check the current user’s parental controls settings, and will refuse to run an app if it is blocklisted for the current user.</p> <h2>OPTIONS</h2>
<p>The following options are understood:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help options and exit.</p>
<p><b>-u</b>, <b>--user</b></p>
<p>Look for the application and runtime in per-user installations.</p>
<p><b>--system</b></p>
<p>Look for the application and runtime in the default system-wide installations.</p>
<p><b>--installation=NAME</b></p>
<p>Look for the application and runtime in the system-wide installation specified by NAME among those defined in /etc/flatpak/installations.d/. Using <b>--installation=default</b> is equivalent to using <b>--system</b>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print debug information during command processing.</p>
<p><b>--ostree-verbose</b></p>
<p>Print OSTree debug information during command processing.</p>
<p><b>--arch=ARCH</b></p>
<p>The architecture to run. See <b>flatpak --supported-arches</b> for architectures supported by the host.</p>
<p><b>--command=COMMAND</b></p>
<p>The command to run instead of the one listed in the application metadata.</p>
<p><b>--cwd=DIR</b></p>
<p>The directory to run the command in. Note that this must be a directory inside the sandbox.</p>
<p><b>--branch=BRANCH</b></p>
<p>The branch to use.</p>
<p><b>-d</b>, <b>--devel</b></p>
<p>Use the devel runtime that is specified in the application metadata instead of the regular runtime, and use a seccomp profile that is less likely to break development tools.</p>
<p><b>--runtime=RUNTIME</b></p>
<p>Use this runtime instead of the one that is specified in the application metadata. This is a full tuple, like for example org.freedesktop.Sdk/x86_64/1.2, but partial tuples are allowed. Any empty or missing parts are filled in with the corresponding values specified by the app.</p>
<p><b>--runtime-version=VERSION</b></p>
<p>Use this version of the runtime instead of the one that is specified in the application metadata. This overrides any version specified with the --runtime option.</p>
<p><b>--share=SUBSYSTEM</b></p>
<p>Share a subsystem with the host session. This overrides the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--unshare=SUBSYSTEM</b></p>
<p>Don't share a subsystem with the host session. This overrides the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. This option can be used multiple times.</p>
<p><b>--share-if=SUBSYSTEM:CONDITION</b></p>
<p>Share a subsystem with the host session conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. SUBSYSTEM must be one of: network, ipc. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--socket=SOCKET</b></p>
<p>Expose a well known socket to the application. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--nosocket=SOCKET</b></p>
<p>Don't expose a well known socket to the application. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. This option can be used multiple times.</p>
<p><b>--socket-if=SOCKET:CONDITION</b></p>
<p>Expose a well-known socket to the application conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. SOCKET must be one of: x11, wayland, fallback-x11, pulseaudio, system-bus, session-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-wayland</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--device=DEVICE</b></p>
<p>Expose a device to the application. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--nodevice=DEVICE</b></p>
<p>Don't expose a device to the application. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. This option can be used multiple times.</p>
<p><b>--device-if=DEVICE:CONDITION</b></p>
<p>Expose a device to the application conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. DEVICE must be one of: dri, input, usb, kvm, shm, all. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--allow=FEATURE</b></p>
<p>Allow access to a specific feature. This overrides to the Context section from the application metadata. FEATURE must be one of: devel, multiarch, bluetooth. This option can be used multiple times.</p><p>See <b><a href="/docs/linux/man/1-flatpak-build-finish/">flatpak-build-finish</a></b>(1) for the meaning of the various features.</p> <p><b>--disallow=FEATURE</b></p>
<p>Disallow access to a specific feature. This overrides to the Context section from the application metadata. FEATURE must be one of: devel, multiarch, bluetooth. This option can be used multiple times.</p>
<p><b>--allow-if=FEATURE:CONDITION</b></p>
<p>Allow access to a specific feature conditionally, only when the specified condition is met at runtime. This overrides to the Context section from the application metadata. FEATURE must be one of: devel, multiarch, bluetooth. CONDITION must be one of: <b>true</b>, <b>false</b>, <b>has-input-device</b>, <b>has-wayland</b>, <b>has-usb-device</b>, <b>has-usb-portal</b>. Conditions can be negated with !, for example <b>!has-input-device</b>. This option can be used multiple times. Available since 1.17.</p><p>See the Conditional Permissions section in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for more details.</p> <p><b>--filesystem=FILESYSTEM</b></p>
<p>Allow the application access to a subset of the filesystem. This overrides to the Context section from the application metadata. FILESYSTEM can be one of: home, host, host-os, host-etc, host-root, xdg-desktop, xdg-documents, xdg-download, xdg-music, xdg-pictures, xdg-public-share, xdg-templates, xdg-videos, xdg-run, xdg-config, xdg-cache, xdg-data, an absolute path, or a homedir-relative path like ~/dir or paths relative to the xdg dirs, like xdg-download/subdir. The optional :ro suffix indicates that the location will be read-only. The optional :create suffix indicates that the location will be read-write and created if it doesn't exist. This option can be used multiple times. See the &quot;[Context] filesystems&quot; list in <b><a href="/docs/linux/man/5-flatpak-metadata/">flatpak-metadata</a></b>(5) for details of the meanings of these filesystems.</p>
<p><b>--nofilesystem=FILESYSTEM</b></p>
<p>Undo the effect of a previous <b>--filesystem=</b>FILESYSTEM in the app's manifest and/or the overrides set up with <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1). This overrides the Context section of the application metadata. FILESYSTEM can take the same values as for <b>--filesystem</b>, but the :ro and :create suffixes are not used here. This option can be used multiple times.</p><p>This option does not prevent access to a more narrowly-scoped <b>--filesystem</b>. For example, if an application has the equivalent of <b>--filesystem=xdg-config/MyApp</b> in its manifest or as a system-wide override, and flatpak override --user --nofilesystem=home as a per-user override, then it will be prevented from accessing most of the home directory, but it will still be allowed to access $XDG_CONFIG_HOME/MyApp.</p>
<p>As a special case, <b>--nofilesystem=host:reset</b> will ignore all <b>--filesystem</b> permissions inherited from the app manifest or <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1), in addition to having the behaviour of <b>--nofilesystem=host</b>.</p> <p><b>--add-policy=SUBSYSTEM.KEY=VALUE</b></p>
<p>Add generic policy option. For example, &quot;--add-policy=subsystem.key=v1 --add-policy=subsystem.key=v2&quot; would map to this metadata:</p> <pre>[Policy subsystem]
key=v1;v2;</pre> <p>This option can be used multiple times.</p> <p><b>--remove-policy=SUBSYSTEM.KEY=VALUE</b></p>
<p>Remove generic policy option. This option can be used multiple times.</p>
<p><b>--usb=TYPE[:DATA]</b></p>
<p>Adds a USB device query to the application metadata. This allows device enumeration and usage by the USB portal. TYPE must be one of: all, cls, dev, vnd.</p><p><b>all</b></p>
<p>Match all devices.</p>
<p><b>cls</b></p>
<p>A device class and subclass query. DATA must be in the form of CLASS:SUBCLASS where both CLASS and SUBCLASS must be a valid 2-digit hexadecimal class id number. Alternatively, SUBCLASS may be * to match all subclasses.</p>
<p><b>dev</b></p>
<p>A device product id query. DATA must be a valid 4-digit hexadecimal product id number, for example <b>0a1b</b>. It requires a <b>vnd</b> filter in the query.</p>
<p><b>vnd</b></p>
<p>A device vendor id query. DATA must be a valid 4-digit hexadecimal vendor id number greater than zero, for example <b>0fab</b>.</p>
<p>It is possible to compose multiple device queries together with the + sign, for example <b>--usb=vnd:0123+dev:4567</b>. The dev filter requires a vnd. Available since 1.15.11.</p> <p><b>--nousb=VENDOR_ID:PRODUCT_ID</b></p>
<p>Adds a blocking USB device query to the application metadata. Blocked devices take precedence over allowed devices. The syntax is exactly equal to <b>--usb</b>. Available since 1.15.11.</p>
<p><b>--env=VAR=VALUE</b></p>
<p>Set an environment variable in the application. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--unset-env=VAR</b></p>
<p>Unset an environment variable in the application. This overrides the unset-environment entry in the [Context] group of the metadata, and the [Environment] group. This option can be used multiple times.</p>
<p><b>--env-fd=</b><b></b><i>FD</i></p>
<p>Read environment variables from the file descriptor <i>FD</i>, and set them as if via <b>--env</b>. This can be used to avoid environment variables and their values becoming visible to other users.</p><p>Each environment variable is in the form <i>VAR</i>=<i>VALUE</i> followed by a zero byte. This is the same format used by env -0 and /proc/*/environ.</p> <p><b>--clear-env</b></p>
<p>Do not pass environment variables from the outside to the sandboxed application. Explicitly set and unset environment variables still get applied.</p>
<p><b>--own-name=NAME</b></p>
<p>Allow the application to own the well known name NAME on the session bus. If NAME ends with .*, it allows the application to own all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--talk-name=NAME</b></p>
<p>Allow the application to talk to the well known name NAME on the session bus. If NAME ends with .*, it allows the application to talk to all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--no-talk-name=NAME</b></p>
<p>Don't allow the application to talk to the well known name NAME on the session bus. If NAME ends with .*, it allows the application to talk to all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-own-name=NAME</b></p>
<p>Allow the application to own the well known name NAME on the system bus. If NAME ends with .*, it allows the application to own all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-talk-name=NAME</b></p>
<p>Allow the application to talk to the well known name NAME on the system bus. If NAME ends with .*, it allows the application to talk to all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--system-no-talk-name=NAME</b></p>
<p>Don't allow the application to talk to the well known name NAME on the system bus. If NAME ends with .*, it allows the application to talk to all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--a11y-own-name=NAME</b></p>
<p>Allow the application to own the well known name NAME on the a11y bus. If NAME ends with .*, it allows the application to own all matching names. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--persist=FILENAME</b></p>
<p>If the application doesn't have access to the real homedir, make the (homedir-relative) path FILENAME a bind mount to the corresponding path in the per-application directory, allowing that location to be used for persistent data. This overrides to the Context section from the application metadata. This option can be used multiple times.</p>
<p><b>--no-session-bus</b></p>
<p>Run this instance without the filtered access to the session dbus connection. Note, this is the default when run with --sandbox.</p>
<p><b>--session-bus</b></p>
<p>Allow filtered access to the session dbus connection. This is the default, except when run with --sandbox.</p><p>In sandbox mode, even if you allow access to the session bus the sandbox cannot talk to or own the application ids (org.the.App.*) on the bus (unless explicitly added), only names in the .Sandboxed subset (org.the.App.Sandboxed.* and org.mpris.MediaPlayer2.org.the.App.Sandboxed.*).</p> <p><b>--no-a11y-bus</b></p>
<p>Run this instance without the access to the accessibility bus. Note, this is the default when run with --sandbox.</p>
<p><b>--a11y-bus</b></p>
<p>Allow access to the accessibility bus. This is the default, except when run with --sandbox.</p>
<p><b>--sandbox</b></p>
<p>Run the application in sandboxed mode, which means dropping all the extra permissions it would otherwise have, as well as access to the session/system/a11y buses and document portal.</p>
<p><b>--log-session-bus</b></p>
<p>Log session bus traffic. This can be useful to see what access you need to allow in your D-Bus policy.</p>
<p><b>--log-system-bus</b></p>
<p>Log system bus traffic. This can be useful to see what access you need to allow in your D-Bus policy.</p>
<p><b>-p</b>, <b>--die-with-parent</b></p>
<p>Kill the entire sandbox when the launching process dies.</p>
<p><b>--parent-pid=PID</b></p>
<p>Specifies the pid of the &quot;parent&quot; flatpak, used by --parent-expose-pids and --parent-share-pids.</p>
<p><b>--parent-expose-pids</b></p>
<p>Make the processes of the new sandbox visible in the sandbox of the parent flatpak, as defined by --parent-pid.</p>
<p><b>--parent-share-pids</b></p>
<p>Use the same process ID namespace for the processes of the new sandbox and the sandbox of the parent flatpak, as defined by --parent-pid. Implies --parent-expose-pids.</p>
<p><b>--instance-id-fd</b></p>
<p>Write the instance ID string to the given file descriptor.</p>
<p><b>--file-forwarding</b></p>
<p>If this option is specified, the remaining arguments are scanned, and all arguments that are enclosed between a pair of '@@' arguments are interpreted as file paths, exported in the document store, and passed to the command in the form of the resulting document path. Arguments between &quot;@@u&quot; and &quot;@@&quot; are considered URIs, and any &quot;file:&quot; URIs are exported. The exports are non-persistent and with read and write permissions for the application.</p>
<p><b>--app-path=</b><b></b><i>PATH</i></p>
<p>Instead of mounting the app's content on /app in the sandbox, mount <i>PATH</i> on /app, and the app's content on /run/parent/app. If the app has extensions, they will also be redirected into /run/parent/app, and will not be included in the <b>LD_LIBRARY_PATH</b> inside the sandbox.</p>
<p><b>--app-path=</b></p>
<p>As a special case, <b>--app-path=</b> (with an empty <i>PATH</i>) results in an empty directory being mounted on /app.</p>
<p><b>--usr-path=</b><b></b><i>PATH</i></p>
<p>Instead of mounting the runtime's files on /usr in the sandbox, mount <i>PATH</i> on /usr, and the runtime's normal files on /run/parent/usr. If the runtime has extensions, they will also be redirected into /run/parent/usr, and will not be included in the <b>LD_LIBRARY_PATH</b> inside the sandbox.</p><p>This option will usually only be useful if it is combined with <b>--app-path=</b> and <b>--env=LD_LIBRARY_PATH=</b><b></b><i>...</i>.</p> <h2>EXAMPLES</h2>
<p><b>$ flatpak run org.gnome.gedit</b></p>
<p><b>$ flatpak run --devel --command=bash org.gnome.Builder</b></p>
<p><b>$ flatpak run --command=bash org.gnome.Sdk</b></p>
<p><b>$ flatpak run org.gnome.Boxes --nousb=0fd9:*</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-enter/">flatpak-enter</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>os-release specification</dd>
</dl>
<p>https://www.freedesktop.org/software/systemd/man/os-release.html</p>
