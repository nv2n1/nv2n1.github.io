---
title: "labwc(1)"
name: "labwc"
section: "1"
letter: "l"
url: "/docs/linux/man/1-labwc/"
description: "labwc – a Wayland stacking compositor"
---

<p>labwc – a Wayland stacking compositor</p> <h2>SYNOPSIS</h2>
<pre><code>labwc [options...]</code></pre><h2>DESCRIPTION</h2>
<p>Labwc is a wlroots-based stacking compositor for wayland.</p>
<p>It is light-weight and independent with a focus on simply stacking windows well and rendering some window decorations. Where practicable it uses clients for wall-paper, panels, screenshots and so on.</p> <h2>SIGNALS</h2>
<p>The compositor will exit or reload its configuration upon receiving SIGTERM and SIGHUP respectively. For example:</p>
 <pre>kill -s &lt;signal&gt; $LABWC_PID
killall -s &lt;signal&gt; labwc</pre> <p>Each running instance of labwc sets the environment variable `LABWC_PID` to its PID. This is useful for sending signals to a specific instance and is what the `--exit` and `--reconfigure` options use.</p> <h2>OPTIONS</h2>
<p><b>-c, --config</b> &lt;config-file&gt;</p>
<p>Specify a config file with path</p>
<p><b>-C, --config-dir</b> &lt;config-directory&gt;</p>
<p>Specify a config directory</p>
<p><b>-d, --debug</b></p>
<p>Enable full logging, including debug information. See <b>ENVIRONMENT</b> <b>VARIABLES</b> section below for further options.</p>
<p><b>-e, --exit</b></p>
<p>Exit the compositor by sending SIGTERM to `$LABWC_PID`</p>
<p><b>-h, --help</b></p>
<p>Show help message and quit</p>
<p><b>-m, --merge-config</b></p>
<p>Merge user config/theme files in all XDG Base Directories</p>
<p><b>-r, --reconfigure</b></p>
<p>Reload the compositor configuration by sending SIGHUP to `$LABWC_PID`</p>
<p><b>-s, --startup</b> &lt;command&gt;</p>
<p>Run command on startup</p>
<p><b>-S, --session</b> &lt;command&gt;</p>
<p>Run command on startup and terminate compositor on exit. This is useful for session management as it allows the session client to terminate labwc by exiting itself. This is a Wayland specific use-case because under X, xinit starts the server and keeps it alive for as long as the session client. Thus either the session client starts the Window Manager, or the Window Manager can be launched independently first. On Wayland, the Compositor is both Display Server and Window Manager, so the described session management mechanisms do not work because the Compositor needs to be running before the session can function. As some session clients support both X11 and Wayland, this command line option avoids re-writes and fragmentation.</p>
<p><b>-t, --title</b> &lt;fmtstr&gt;</p>
<p>Set the window title for labwc to use when it is running in a window (i.e. nested in a compositor). &lt;fmtstr&gt; is a format string to be used as the window title, replacing `%o` with the name of the output region. This is useful when simulating multiple screens, such as with running labwc with the environment variable `WLR_WL_OUTPUTS=2`. In this case, `%o` will be unique per simulated screen.</p>
<p><b>-v, --version</b></p>
<p>Show the version number and quit</p>
<p><b>-V, --verbose</b></p>
<p>Enable more verbose logging</p> <h2>SESSION MANAGEMENT</h2>
<p>To enable the use of graphical clients launched via D-Bus or systemd service activation, labwc can update both activation environments on launch. Provided that labwc is aware of an active D-Bus user session (<b>i.e.</b>, the environment variable `DBUS_SESSION_BUS_ADDRESS` is defined), the compositor will invoke the commands</p>
 <pre>dbus-update-activation-environment
systemctl --user import-environment</pre> <p>(when available) to notify D-Bus and systemd with the values of the following environment variables:</p>
 <pre>WAYLAND_DISPLAY
DISPLAY
XDG_CURRENT_DESKTOP
XDG_SESSION_TYPE
XCURSOR_SIZE
XCURSOR_THEME
LABWC_PID</pre> <p>This behavior is enabled by default whenever labwc uses the &quot;DRM&quot; wlroots backend (which implies that labwc is the primary compositor on the console). When other backends are employed (for example, when labwc runs nested in another Wayland compositor or an X11 server), updates to the activation environment are disabled by default. Updates to the activation environment can be forced by setting the environment variable `LABWC_UPDATE_ACTIVATION_ENV` to one of the truthy values `1`, `true`, `yes` or `on`; or suppressed by setting the variable to one of the falsy values `0`, `false`, `no` or `off`.</p>
<p>Whenever labwc updates the activation environment on launch, it will also attempt to clear the activation environment on exit. For D-Bus, which does not provide a means for properly un-setting variables in the activation environment, this is accomplished by setting the session variables to empty strings. For systemd, the command `systemctl --user unset-environment` will be invoked to actually remove the variables from the activation environment.</p>
<p>A systemd user unit named `labwc-session.target` is also shipped alongside the compositor for users who want to integrate labwc with systemd. It binds to the standard `graphical-session.target`, so systemd user services can start and stop in sync with the labwc session when they declare a WantedBy or PartOf relationship to that target. Labwc does not activate the target itself; users opt in by adding lines like the following to their <b>autostart</b> and <b>shutdown</b> files:</p>
 <pre>systemctl --user --no-block start labwc-session.target
systemctl --user stop graphical-session.target</pre> <p>The example <b>autostart</b> and <b>shutdown</b> files shipped with labwc include these commented out. To have a user service automatically started with the session, enable it so the corresponding symlink under the graphical-session.target.wants directory exists, for example by running &quot;systemctl --user enable dms.service&quot;.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>Set the environment variables listed below to enable specific debug options. This can be done in either the <b>environment</b> file or on the command line, for example: <b>LABWC_DEBUG_FOO=1 labwc</b>.</p>
<p><b>LABWC_DEBUG_LIBSFDO</b></p>
<p>Enable debug and info logging for libsfdo, for example for parsing of desktop files and searching for icons. Note that libsfdo error logging is always enabled regardless of this environment variable but will only be shown with the <b>-V|--version</b> option.</p>
<p><b>LABWC_DEBUG_DIR_CONFIG_AND_THEME</b></p>
<p>Increase logging of paths for config files (for example rc.xml, autostart, environment and menu.xml) as well as titlebar buttons.</p>
<p><b>LABWC_DEBUG_CONFIG_NODENAMES</b></p>
<p>Enable logging of all nodenames (for example <b>policy.placement: Cascade</b> for <b>&lt;placement&gt;&lt;policy&gt;Cascade&lt;/policy&gt;&lt;/placement&gt;</b>) for config and menu files respectively.</p>
<p><b>LABWC_DEBUG_KEY_STATE</b></p>
<p>Enable logging of press and release events for bound keys (generally key-combinations like <b>Ctrl-Alt-t</b>).</p> <h2>SEE ALSO</h2>
<p>labwc-actions(5), labwc-config(5), labwc-menu(5), labwc-theme(5)</p>
