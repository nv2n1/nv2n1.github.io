---
title: "flatpak-metadata(5)"
name: "flatpak-metadata"
section: "5"
letter: "f"
url: "/docs/linux/man/5-flatpak-metadata/"
description: "flatpak-metadata – Information about an application or runtime"
---

<p>flatpak-metadata – Information about an application or runtime</p> <h2>DESCRIPTION</h2>
<p>Flatpak uses metadata files to describe applications and runtimes. The metadata file for a deployed application or runtime is placed in the toplevel deploy directory. For example, the metadata for the locally installed application org.gnome.Calculator is in ~/.local/share/flatpak/app/org.gnome.Calculator/current/active/metadata.</p>
<p>Most aspects of the metadata configuration can be overridden when launching applications, either temporarily via options of the flatpak run command, or permanently with the flatpak override command.</p>
<p>A metadata file describing the effective configuration is available inside the running sandbox at /.flatpak-info. For compatibility with older Flatpak versions, /run/user/$UID/flatpak-info is a symbolic link to the same file.</p> <h2>FILE FORMAT</h2>
<p>The metadata file is using the same .ini file format that is used for systemd unit files or application .desktop files.</p> <h3>[Application] or [Runtime]</h3>
<p>Metadata for applications starts with an [Application] group, metadata for runtimes with a [Runtime] group.</p>
<p>The following keys can be present in these groups:</p>
<p><b>name</b> (string)</p>
<p>The name of the application or runtime. This key is mandatory.</p>
<p><b>runtime</b> (string)</p>
<p>The fully qualified name of the runtime that is used by the application. This key is mandatory for applications.</p>
<p><b>sdk</b> (string)</p>
<p>The fully qualified name of the sdk that matches the runtime. Available since 0.1.</p>
<p><b>command</b> (string)</p>
<p>The command to run. Only relevant for applications. Available since 0.1.</p>
<p><b>required-flatpak</b> (string list)</p>
<p>The required version of Flatpak to run this application or runtime. For applications, this was available since 0.8.0. For runtimes, this was available since 0.9.1, and backported to 0.8.3 for the 0.8.x branch.</p><p>Flatpak after version 1.4.3 and 1.2.5 support multiple versions here. This can be useful if you need to support features that are backported to a previous stable series. For example if you want to use a feature added in 1.6.0 that was also backported to 1.4.4 you would use 1.6.0;1.4.4;. Note that older versions of flatpak will just use the first element in the list, so make that the largest version.</p> <p><b>tags</b> (string list)</p>
<p>Tags to include in AppStream XML. Typical values in use on Flathub include <b>beta</b>, <b>stable</b>, <b>proprietary</b> and <b>upstream-maintained</b>. Available since 0.4.12.</p> <h3>[Context]</h3>
<p>This group determines various system resources that may be shared with the application when it is run in a flatpak sandbox.</p>
<p><b>Conditional Permissions</b> <br/>
</p> <p>Some permissions (such as <b>sockets</b> and <b>devices</b>) support conditional grants, where access is only provided when specific runtime conditions are met. This allows applications to adapt to different system capabilities and session types. Available since 1.17.</p>
<p>Conditional permissions use the syntax if:PERMISSION:CONDITION in the metadata file. For example, if:wayland:has-wayland grants Wayland socket access only when running in a Wayland session.</p>
<p>The following conditions are supported:</p>
<p><b>true</b></p>
<p>Always evaluates to true.</p>
<p><b>false</b></p>
<p>Always evaluates to false.</p>
<p><b>has-input-device</b></p>
<p>True if this version of Flatpak supports the <b>input</b> device permission. This is always true in Flatpak 1.15.6 and later, and can be used to provide fallback behavior for older Flatpak versions.</p>
<p><b>has-wayland</b></p>
<p>True if the current desktop session supports Wayland.</p>
<p><b>has-usb-device</b></p>
<p>True if this version of Flatpak supports the <b>usb</b> device permission. This is always true in Flatpak 1.16.0 and later, and can be used to provide fallback behavior for older Flatpak versions.</p>
<p><b>has-usb-portal</b></p>
<p>True if the current desktop session supports the USB Portal.</p>
<p>Conditions can be negated by prefixing with !. For example, if:x11:!has-wayland grants X11 socket access only when NOT running in a Wayland session.</p>
<p>Multiple conditional permissions can be specified for the same resource. If any condition matches, the permission is granted (OR logic). For example:</p>
 <pre>sockets=wayland;if:x11:!has-wayland;if:x11:false</pre> <p>For backward compatibility with older Flatpak versions, conditional permissions can be combined with unconditional grants:</p>
 <pre>sockets=x11;if:x11:!has-wayland;</pre> <p>Older Flatpak versions will grant X11 access unconditionally (seeing only x11), while newer versions recognize the conditional syntax and grant X11 access only when not in Wayland sessions.</p>
<p>To explicitly deny a permission that might be granted at a lower layer (such as from the runtime or a global override), prefix the permission name with !:</p>
 <pre>sockets=!x11;</pre> <p>This denial can be combined with conditional grants to remove unconditional access while allowing conditional access:</p>
 <pre>sockets=!x11;x11;if:x11:!has-wayland;</pre> <p>This denies unconditional X11 access, but allows X11 access conditionally when not running in a Wayland session. The seemingly contradictory !x11 and x11 ensures backward compatibility: older Flatpak versions see the final x11 grant, while newer versions understand the conditional logic.</p> <p>All keys in this group (and the group itself) are optional.</p>
<p>The keys supported in this group are:</p>
<p><b>shared</b> (list)</p>
<p>List of subsystems to share with the host system. Possible subsystems: network, ipc. Available since 0.3.</p><p>This option supports conditional permissions. See Conditional Permissions for details on how to share subsystem access conditionally based on runtime conditions.</p> <p><b>sockets</b> (list)</p>
<p>List of well-known sockets to make available in the sandbox. Possible sockets: x11, wayland, fallback-x11, pulseaudio, session-bus, system-bus, ssh-auth, pcsc, cups, gpg-agent, inherit-wayland-socket. When making a socket available, flatpak also sets well-known environment variables like DISPLAY or DBUS_SYSTEM_BUS_ADDRESS to let the application find sockets that are not in a fixed location. Available since 0.3.</p><p>This option supports conditional permissions. See Conditional Permissions for details on how to grant socket access conditionally based on runtime conditions.</p> <p><b>devices</b> (list)</p>
<p>List of devices to make available in the sandbox. This just expose the devices nodes, it doesn't grant any permission that the user doesn't already have. Possible values:</p><p><b>dri</b></p>
<p>GPU graphics and compute (/dev/dri), including vendor specific render and compute devices. Available since 0.3.</p>
<p><b>input</b></p>
<p>Input devices (/dev/input). Available since 1.15.6.</p>
<p><b>usb</b></p>
<p>USB device bus (all device nodes below /dev/bus/usb). Available since 1.15.11.</p>
<p><b>kvm</b></p>
<p>Virtualization (/dev/kvm). Available since 0.6.12.</p>
<p><b>all</b></p>
<p>All device nodes in /dev, but not /dev/shm (which is separately specified). Available since 0.6.6.</p>
<p><b>shm</b></p>
<p>Access to the host /dev/shm (/dev/shm). Available since 1.6.1.</p>
<p>This option supports conditional permissions. See Conditional Permissions for details on how to grant device access conditionally based on runtime conditions.</p> <p><b>filesystems</b> (list)</p>
<p>List of filesystem subsets to make available to the application. Possible values:</p><p><b>home</b></p>
<p>The entire home directory. Available since 0.3.</p>
<p><b>home/</b><b></b><i>path</i></p>
<p>Alias for ~/path Available since 1.10. For better compatibility with older Flatpak versions, prefer to write this as ~/path.</p>
<p><b>host</b></p>
<p>The entire host file system, except for directories that are handled specially by Flatpak. In particular, this shares /home, /media, /opt, /run/media and /srv if they exist.</p><p>/dev is not shared: use <b>devices=all;</b> instead.</p>
<p>Parts of /sys are always shared. This option does not make additional files in /sys available.</p>
<p>Additionally, this keyword provides all of the same directories in /run/host as the <b>host-os</b> and <b>host-etc</b> keywords. If this keyword is used in conjunction with one of the <b>host-</b> keywords, whichever access level is higher (more permissive) will be used for the directories in /run/host: for example, host:rw;host-os:ro; is equivalent to host:rw;.</p>
<p>These other reserved directories are currently excluded: /app, /bin, /boot, /efi, /etc, /lib, /lib32, /lib64, /proc, /root, /run, /sbin, /tmp, /usr, /var.</p>
<p>Available since 0.3.</p> <p><b>host-os</b></p>
<p>The host operating system's libraries, executables and static data from /usr and the related directories /bin, /lib, /lib32, /lib64, /sbin. Additionally, this keyword provides access to a subset of /etc that is associated with packaged libraries and executables, even if the <b>host-etc</b> keyword was not used: /etc/ld.so.cache, (used by the dynamic linker) and /etc/alternatives (on operating systems that use it, such as Debian).</p><p>To avoid conflicting with the Flatpak runtime, these are mounted in the sandbox at /run/host/usr, /run/host/etc/ld.so.cache and so on.</p>
<p>Available since 1.7.</p> <p><b>host-etc</b></p>
<p>The host operating system's configuration from /etc.</p><p>To avoid conflicting with the Flatpak runtime, this is mounted in the sandbox at /run/host/etc.</p>
<p>Available since 1.7.</p> <p><b>host-root</b></p>
<p>The complete host operating system.</p><p>To avoid conflicting with the Flatpak runtime, this is mounted in the sandbox at /run/host/root.</p>
<p>This permission is only intended to be used as a last resort when there is no possible alternative with other filesystem permissions for applications that need the entire root filesystem of the host.</p>
<p>Please note that following symlinks under /run/host/root naively will result in a wrong path. For example, using realpath() is wrong. Instead, applications will have to implement some way of following symlinks in a way that behaves as if it were chroot'd into /run/host/root.</p>
<p>There are a few ways to do this. Modern kernels support the <b>openat2()</b>[1] call with RESOLVE_IN_ROOT. For a more portable solution with support for older kernels, see the implementation from the <b>steam-runtime-tools</b>[2] as an example.</p>
<p>Available since 1.17.</p> <p><b>xdg-desktop</b>, <b>xdg-documents</b>, <b>xdg-download</b>, <b>xdg-music</b>, <b>xdg-pictures</b>, <b>xdg-public-share</b>, <b>xdg-videos</b>, <b>xdg-templates</b></p>
<p><b>freedesktop.org special directories</b>[3]. Available since 0.3.</p>
<p><b>xdg-desktop/</b><b></b><i>path</i>, <b>xdg-documents/</b><b></b><i>path</i>, etc.</p>
<p>Subdirectories of freedesktop.org special directories. Available since 0.4.13.</p>
<p><b>xdg-cache</b>, <b>xdg-config</b>, <b>xdg-data</b></p>
<p>Directories defined by the <b>freedesktop.org Base Directory Specification</b>[4]. Available since 0.6.14.</p>
<p><b>xdg-cache/</b><b></b><i>path</i>, <b>xdg-config/</b><b></b><i>path</i>, <b>xdg-data/</b><b></b><i>path</i></p>
<p>Subdirectories of directories defined by the freedesktop.org Base Directory Specification. Available since 0.6.14.</p>
<p><b>xdg-run/</b><b></b><i>path</i></p>
<p>Subdirectories of the <b>XDG_RUNTIME_DIR</b> defined by the freedesktop.org Base Directory Specification. Note that <b>xdg-run</b> on its own is not supported. Available since 0.4.13.</p>
<p><b>/</b><b></b><i>path</i></p>
<p>An arbitrary absolute path. Available since 0.3.</p>
<p><b>~/</b><b></b><i>path</i></p>
<p>An arbitrary path relative to the home directory. Available since 0.3.</p>
<p><b>~</b></p>
<p>The same as <b>home</b>. Available since 1.10. For better compatibility with older Flatpak versions, prefer to write this as <b>home</b>.</p>
<p>One of the above followed by <b>:ro</b></p>
<p>Make the given directory available read-only.</p>
<p>One of the above followed by <b>:rw</b></p>
<p>Make the given directory available read/write. This is the default.</p>
<p>One of the above followed by <b>:create</b></p>
<p>Make the given directory available read/write, and create it if it does not already exist.</p>
 <p><b>persistent</b> (list)</p>
<p>List of homedir-relative paths to make available at the corresponding path in the per-application home directory, allowing the locations to be used for persistent data when the application does not have access to the real homedir. For instance making &quot;.myapp&quot; persistent would make &quot;~/.myapp&quot; in the sandbox a bind mount to &quot;~/.var/app/org.my.App/.myapp&quot;, thus allowing an unmodified application to save data in the per-application location. Available since 0.3.</p>
<p><b>features</b> (list)</p>
<p>List of features available or unavailable to the application, currently from the following list:</p><p><b>devel</b></p>
<p>Allow system calls used by development-oriented tools such as <b>perf</b>, <b>strace</b> and <b>gdb</b>. Available since 0.6.10.</p>
<p><b>multiarch</b></p>
<p>Allow running multilib/multiarch binaries, for example i386 binaries in an x86_64 environment. Available since 0.6.12.</p>
<p><b>bluetooth</b></p>
<p>Allow the application to use bluetooth (AF_BLUETOOTH) sockets. Note, for bluetooth to fully work you must also have network access. Available since 0.11.8.</p>
<p><b>canbus</b></p>
<p>Allow the application to use canbus (AF_CAN) sockets. Note, for this work you must also have network access. Available since 1.0.3.</p>
<p><b>per-app-dev-shm</b></p>
<p>Share a single instance of /dev/shm between all instances of this application run by the same user ID, including sub-sandboxes. If the application has the <b>shm</b> device permission in its <b>devices</b> list, then this feature flag is ignored. Available since 1.12.0.</p>
<p>A feature can be prefixed with <b>!</b> to indicate the absence of that feature, for example <b>!devel</b> if development and debugging are not allowed.</p>
<p>This option supports conditional permissions. See Conditional Permissions for details on how to allow features based conditionally on runtime conditions.</p> <p><b>unset-environment</b> (list)</p>
<p>A list of names of environment variables to unset. Note that environment variables to set to a value (possibly empty) appear in the [Environment] group instead.</p> <h3>[Instance]</h3>
<p>This group only appears in /.flatpak-info for a running app, and not in the metadata files written by application authors. It is filled in by Flatpak itself.</p>
<p><b>instance-id</b> (string)</p>
<p>The ID of the running instance. This number is used as the name of the directory in <b>XDG_RUNTIME_DIR</b>/.flatpak where Flatpak stores information about this instance.</p>
<p><b>instance-path</b> (string)</p>
<p>The absolute path on the host system of the app's persistent storage area in $HOME/.var.</p>
<p><b>app-path</b> (string)</p>
<p>The absolute path on the host system of the app's app files, as mounted at /app inside the container. Available since 0.6.10.</p><p>Since 1.12.0, if <b>flatpak run</b> was run with the <b>--app-path</b> option, this key gives the absolute path of whatever files were mounted on /app, even if that differs from the app's normal app files.</p>
<p>If <b>flatpak run</b> was run with <b>--app-path=</b> (resulting in an empty directory being mounted on /app), the value is set to the empty string.</p> <p><b>original-app-path</b> (string)</p>
<p>If <b>flatpak run</b> was run with the <b>--app-path</b> option, this key gives the absolute path of the app's original files, as mounted at /run/parent/app inside the container. Available since 1.12.0.</p><p>If this key is missing, the app files are given by <b>app-path</b>.</p> <p><b>app-commit</b> (string)</p>
<p>The commit ID of the application that is running. The filename of a deployment of this commit can be found in <b>original-app-path</b> if present, or <b>app-path</b> otherwise.</p>
<p><b>app-extensions</b> (list of strings)</p>
<p>A list of app extensions that are mounted into the running instance. The format for each list item is <b>EXTENSION_ID=COMMIT</b>. If <b>original-app-path</b> is present, the extensions are mounted below /run/parent/app; otherwise, they are mounted below /app.</p>
<p><b>branch</b> (string)</p>
<p>The branch of the app, for example stable. Available since 0.6.10.</p>
<p><b>arch</b> (string)</p>
<p>The architecture of the running instance.</p>
<p><b>flatpak-version</b> (string)</p>
<p>The version number of the Flatpak version that ran this app. Available since 0.6.11.</p>
<p><b>runtime-path</b> (string)</p>
<p>The absolute path on the host system of the app's runtime files, as mounted at /usr inside the container. Available since 0.6.10.</p><p>Since 1.12.0, if <b>flatpak run</b> was run with the <b>--usr-path</b> option, this key gives the absolute path of whatever files were mounted on /usr, even if that differs from the app's normal runtime files.</p> <p><b>original-runtime-path</b> (string)</p>
<p>If <b>flatpak run</b> was run with the <b>--runtime-path</b> option, this key gives the absolute path of the app's original runtime, as mounted at /run/parent/usr inside the container. Available since 1.12.0.</p><p>If this key is missing, the runtime files are given by <b>runtime-path</b>.</p> <p><b>runtime-commit</b> (string)</p>
<p>The commit ID of the runtime that is used. The filename of a deployment of this commit can be found in <b>original-runtime-path</b> if present, or <b>runtime-path</b> otherwise.</p>
<p><b>runtime-extensions</b> (list of strings)</p>
<p>A list of runtime extensions that are mounted into the running instance. The format for each list item is <b>EXTENSION_ID=COMMIT</b>. If <b>original-app-path</b> is present, the extensions are mounted below /run/parent/usr; otherwise, they are mounted below /usr.</p>
<p><b>extra-args</b> (string)</p>
<p>Extra arguments that were passed to flatpak run.</p>
<p><b>sandbox</b> (boolean)</p>
<p>Whether the <b>--sandbox</b> option was passed to flatpak run.</p>
<p><b>build</b> (boolean)</p>
<p>Whether this instance was created by flatpak build.</p>
<p><b>session-bus-proxy</b> (boolean)</p>
<p>True if this app cannot access the D-Bus session bus directly (either it goes via a proxy, or it cannot access the session bus at all). Available since 0.8.0.</p>
<p><b>system-bus-proxy</b> (boolean)</p>
<p>True if this app cannot access the D-Bus system bus directly (either it goes via a proxy, or it cannot access the system bus at all). Available since 0.8.0.</p> <h3>[Session Bus Policy]</h3>
<p>If the <b>sockets</b> key is not allowing full access to the D-Bus session bus, then flatpak provides filtered access.</p>
<p>The default policy for the session bus only allows the application to own its own application ID, its subnames and its own application ID as a subname of <b>org.mpris.MediaPlayer2</b>. For instance if the app is called <b>org.my.App</b>, it can only own <b>org.my.App</b>, <b>org.my.App.*</b> and <b>org.mpris.MediaPlayer2.org.my.App</b>. It is only allowed to talk to names matching those patterns, plus the bus itself (<b>org.freedesktop.DBus</b>) and the portal APIs (bus names of the form <b>org.freedesktop.portal.*</b>).</p>
<p>Additionally the app is always allowed to reply to messages sent to it, and emit broadcast signals (but these will not reach other sandboxed apps unless they are allowed to talk to your app.</p>
<p>If the <b>[Session Bus Policy]</b> group is present, it provides policy for session bus access.</p>
<p>Each key in this group has the form of a D-Bus bus name or prefix thereof, for example <b>org.gnome.SessionManager</b> or <b>org.freedesktop.portal.*</b>.</p>
<p>The possible values for an entry are the following, in increasing order of access. Each value implies all the access from any lower values:</p>
<p><b>none</b></p>
<p>The bus name is invisible to the application. Available since 0.2.</p>
<p><b>see</b></p>
<p>The bus name can be enumerated by the application. Available since 0.2.</p>
<p><b>talk</b></p>
<p>The application can send messages to, and receive replies and signals from, the bus name. Available since 0.2.</p>
<p><b>own</b></p>
<p>The application can own the bus name. Available since 0.2.</p> <h3>[System Bus Policy]</h3>
<p>If the <b>sockets</b> key is not allowing full access to the D-Bus system bus, then flatpak does not make the system bus available unless the <b>[System Bus Policy]</b> group is present and provides a policy for filtered access. Available since 0.2.</p>
<p>Entries in this group have the same form as for the <b>[Session Bus Policy]</b> group. However, the app has no permissions by default.</p> <h3>[Environment]</h3>
<p>The [Environment] group specifies environment variables to set when running the application. Available since 0.3.</p>
<p>Entries in this group have the form <b>VAR=VALUE</b> where <b>VAR</b> is the name of an environment variable to set.</p>
<p>Note that environment variables can also be unset (removed from the environment) by listing them in the <b>unset-environment</b> entry of the [Context] group.</p> <h3>[Extension NAME]</h3>
<p>Runtimes and applications can define extension points, which allow optional, additional runtimes to be mounted at a specified location inside the sandbox when they are present on the system. Typical uses for extension points include translations for applications, or debuginfo for sdks. The name of the extension point is specified as part of the group heading. Since 0.11.4, the name may optionally include a tag in the NAME in the name@tag ref syntax if you wish to use different configurations (eg, versions) of the same extension concurrently. The &quot;tag&quot; is effectively ignored, but is necessary in order to allow the same extension name to be specified more than once.</p>
<p><b>directory</b> (string)</p>
<p>The relative path at which the extension will be mounted in the sandbox. If the extension point is for an application, the path is relative to /app, otherwise it is relative to /usr. This key is mandatory. Available since 0.1.</p>
<p><b>version</b> (string)</p>
<p>The branch to use when looking for the extension. If this is not specified, it defaults to the branch of the application or runtime that the extension point is for. Available since 0.4.1.</p>
<p><b>versions</b> (string)</p>
<p>The branches to use when looking for the extension. If this is not specified, it defaults to the branch of the application or runtime that the extension point is for. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.4.</p>
<p><b>add-ld-path</b> (string)</p>
<p>A path relative to the extension point directory that will be appended to LD_LIBRARY_PATH. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.3.</p>
<p><b>merge-dirs</b> (string)</p>
<p>A list of relative paths of directories below the extension point directory that will be merged. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.3.</p>
<p><b>download-if</b> (string)</p>
<p>A condition that must be true for the extension to be auto-downloaded. As of 1.1.1 this supports multiple conditions separated by semi-colons.</p><p>These are the supported conditions:</p>
<p><b>active-gl-driver</b></p>
<p>Is true if the name of the active GL driver matches the extension point basename. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.3.</p>
<p><b>active-gtk-theme</b></p>
<p>Is true if the name of the current GTK theme (via org.gnome.desktop.interface GSetting) matches the extension point basename. Added 0.10.1.</p>
<p><b>have-intel-gpu</b></p>
<p>Is true if the i915 kernel module is loaded. Added 0.10.1.</p>
<p><b>have-kernel-module-*</b></p>
<p>Is true if the suffix (case-sensitive) is found in /proc/modules. For example have-kernel-module-nvidia. Added 1.13.1.</p>
<p><b>on-xdg-desktop-*</b></p>
<p>Is true if the suffix (case-insensitively) is in the XDG_CURRENT_DESKTOP env var. For example on-xdg-desktop-GNOME-classic. Added 1.1.1.</p> <p><b>autoprune-unless</b> (string)</p>
<p>A condition that must be false for the extension to be considered unused when pruning. For example, <b>flatpak uninstall --unused</b> and <b>flatpak update</b> use this information. The only currently recognized value is active-gl-driver, which is true if the name of the active GL driver matches the extension point basename. Available since 0.11.8.</p>
<p><b>enable-if</b> (string)</p>
<p>A condition that must be true for the extension to be enabled. As of 1.1.1 this supports multiple conditions separated by semi-colons. See <b>download-if</b> for available conditions.</p>
<p><b>subdirectory-suffix</b> (string)</p>
<p>A suffix that gets appended to the directory name. This is very useful when the extension point naming scheme is &quot;reversed&quot;. For example, an extension point for GTK+ themes would be /usr/share/themes/$NAME/gtk-3.0, which could be achieved using subdirectory-suffix=gtk-3.0. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.3.</p>
<p><b>subdirectories</b> (boolean)</p>
<p>If this key is set to true, then flatpak will look for extensions whose name is a prefix of the extension point name, and mount them at the corresponding name below the subdirectory. Available since 0.1.</p>
<p><b>no-autodownload</b> (boolean)</p>
<p>Whether to automatically download extensions matching this extension point when updating or installing a 'related' application or runtime. Available since 0.6.7.</p>
<p><b>locale-subset</b> (boolean)</p>
<p>If set, then the extensions are partially downloaded by default, based on the currently configured locales. This means that the extension contents should be a set of directories with the language code as name. Available since 0.9.13 (and 0.6.6 for any extensions called *.Locale)</p>
<p><b>autodelete</b> (boolean)</p>
<p>Whether to automatically delete extensions matching this extension point when deleting a 'related' application or runtime. Available since 0.6.7.</p>
<p><b>collection-id</b> (string)</p>
<p>The ID of the collection that this extension point belongs to. If this is unspecified, it defaults to the collection ID of the application or runtime that the extension point is for. Currently, extension points must be in the same collection as the application or runtime that they are for. Available since 0.99.1.</p> <h3>[ExtensionOf]</h3>
<p>This optional group may be present if the runtime is an extension.</p>
<p><b>ref</b> (string)</p>
<p>The ref of the runtime or application that this extension belongs to. Available since 0.9.1.</p>
<p><b>runtime</b> (string)</p>
<p>The runtime this extension will be inside of. If it is an app extension, this is the app's runtime; otherwise, this is identical to ref, without the runtime/ prefix. Available since 1.5.0.</p>
<p><b>priority</b> (integer)</p>
<p>The priority to give this extension when looking for the best match. Default is 0. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.3.</p>
<p><b>tag</b> (string)</p>
<p>The tag name to use when searching for this extension's mount point in the parent flatpak. Available since 0.11.4.</p> <h3>[Extra Data]</h3>
<p>This optional group may be present if the runtime or application uses extra data that gets downloaded separately. The data in this group gets merged into the repository summary, with the xa.extra-data-sources key.</p>
<p>If multiple extra data sources are present, their uri, size and checksum keys are grouped together by using the same suffix. If only one extra data source is present, the suffix can be omitted.</p>
<p><b>NoRuntime</b> (boolean)</p>
<p>Whether to mount the runtime while running the /app/bin/apply_extra script. Defaults to true, i.e. not mounting the runtime. Available since 0.9.1, and backported to the 0.8.x branch in 0.8.4.</p>
<p><b>uri</b><b></b><i>X</i> (string)</p>
<p>The uri for extra data source <i>X</i>. The only supported uri schemes are http and https. Available since 0.6.13.</p>
<p><b>size</b><b></b><i>X</i> (integer)</p>
<p>The size for extra data source <i>X</i>. Available since 0.6.13.</p>
<p><b>checksum</b><b></b><i>X</i> (string)</p>
<p>The sha256 sum for extra data source <i>X</i>. Available since 0.6.13.</p> <h3>[Policy SUBSYSTEM]</h3>
<p>Subsystems can define their own policies to be placed in a group whose name has this form. Their values are treated as lists, in which items can have their meaning negated by prepending ! to the value. They are not otherwise parsed by Flatpak. Available since 0.6.13.</p> <h3>[USB Devices]</h3>
<p>USB devices can be enumerable or hidden by the USB portal as specified by the keys in this group. The vendor and product ids are validated by Flatpak, but aren't otherwise used or parsed. This merely grant the permission to enumerate USB device for use by the portal. This does give access to the devices. Available since 1.15.11.</p>
<p><b>enumerable-devices</b> (string list)</p>
<p>List of enumerable USB devices. Each element is the same syntax the arguments to `--usb`. Available since 1.15.11.</p>
<p><b>hidden-devices</b> (string list)</p>
<p>List of hidden USB devices, i.e. to remove the enumerable devices list. Each element is the same syntax the arguments to `--nousb`. Hidden devices take precedence over enumerable devices. Available since 1.15.11.</p> <h2>EXAMPLE</h2> <pre>[Application]
name=org.gnome.Calculator
runtime=org.gnome.Platform/x86_64/3.20
sdk=org.gnome.Sdk/x86_64/3.20
command=gnome-calculator
[Context]
shared=network;ipc;
sockets=x11;wayland;
filesystems=xdg-run/dconf;~/.config/dconf:ro;
[Session Bus Policy]
ca.desrt.dconf=talk
[Environment]
DCONF_USER_CONFIG_DIR=.config/dconf
[USB Devices]
enumerable-devices=0fd9:*;
hidden-devices=0fd9:0063;
[Extension org.gnome.Calculator.Locale]
directory=share/runtime/locale
subdirectories=true
[Extension org.gnome.Calculator.Debug]
directory=lib/debug</pre> <p>Example using conditional permissions to support fallback from Wayland to X11:</p>
 <pre>[Application]
name=org.example.App
runtime=org.gnome.Platform/x86_64/3.20
sdk=org.gnome.Sdk/x86_64/3.20
[Context]
shared=network;ipc;
sockets=wayland;x11;if:x11:!has-wayland;</pre> <p>In this example, the application will always have access to the Wayland socket if there the app runs in a Wayland session. The X11 socket only is available if the app does not run in a wayland session (<b>!has-wayland</b>).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-flatpak/">flatpak</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-run/">flatpak-run</a></b>(1), <b><a href="/docs/linux/man/1-flatpak-override/">flatpak-override</a></b>(1)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>openat2()</dd>
</dl>
<p>https://man7.org/linux/man-pages/man2/openat2.2.html</p>
<dl> 
<dt> 2.</dt> 
<dd>steam-runtime-tools</dd>
</dl>
<p>https://gitlab.steamos.cloud/steamrt/steam-runtime-tools/-/blob/65adfdd5fc812aeb5f33986755f6ff72c9612afa/steam-runtime-tools/resolve-in-sysroot.c</p>
<dl> 
<dt> 3.</dt> 
<dd>freedesktop.org special directories</dd>
</dl>
<p>https://www.freedesktop.org/wiki/Software/xdg-user-dirs/</p>
<dl> 
<dt> 4.</dt> 
<dd>freedesktop.org Base Directory Specification</dd>
</dl>
<p>https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html</p>
