---
title: "uwsm(1)"
name: "uwsm"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uwsm/"
description: "UWSM – Universal Wayland Session Manager."
---

<p><b>UWSM</b> - Universal Wayland Session Manager.</p> <h2>SYNOPSIS</h2>
<pre><code>uwsm [-h|-v] {subcommand} [options ...]</code></pre><h2>DESCRIPTION</h2>
<p>Launches arbitrary wayland compositor via a set of systemd user units to provide graphical user session with environment management, XDG autostart support, clean shutdown. Provides helpers for launching applications as scopes or services.</p> <h2>SUBCOMMANDS</h2>
<table> <tr> <td><b>select</b></td> <td>Select default compositor Entry.</td> </tr> <tr> <td><b>start</b></td> <td>Start compositor and graphical session.</td> </tr> <tr> <td><b>finalize</b></td> <td>Send compositor-set variables and unit startup notification to systemd user manager.</td> </tr> <tr> <td><b>stop</b></td> <td>Stop graphical session and compositor.</td> </tr> <tr> <td><b>app</b></td> <td>Application unit launcher (with Desktop Entry support).</td> </tr> <tr> <td><b>check</b></td> <td>Perform state checks (for scripting and info).</td> </tr> <tr> <td><b>aux</b></td> <td>Technical functions for use inside units.</td> </tr>
</table>
<p>See corresponding <i>SUBCOMMANDS</i> subsections below for further info.</p>
<p>Help for each subcommand is accessible by running &quot;<b>uwsm</b> {<i>subcommand</i>} <b>-h</b>&quot;.</p> <h2>CONFIGURATION</h2> <h3>Files</h3>
<p>In XDG config hierarchy:</p>
<table> <tr> <td><b>uwsm/env</b></td> <td></td> </tr> <tr> <td><b>uwsm/env.d/</b>*</td> <td></td> </tr> <tr> <td><b>uwsm/env-</b><i>${compositor}</i></td> <td></td> </tr> <tr> <td><b>uwsm/env-</b><i>${compositor}</i><b>.d/</b>*</td> <td>Environment (shell) to be sourced for the graphical session. Sourced from directories of increasing priority, in each directory common file is sourced first, then suffixed files in the order of items listed in <b>XDG_CURRENT_SESSION</b> var (lowercased).</td> </tr> <tr> <td><b>uwsm/default-id</b></td> <td>Stores Desktop Entry ID of default compositor.</td> </tr>
</table>
<p>Fallback is also extended into the system part of XDG data hierarchy, this can be used for distro level defaults.</p> <h3>Environment vars</h3>
<table> <tr> <td><b>UWSM_UNIT_RUNG</b></td> <td>(<b>run</b>|<b>home</b>)</td> </tr> <tr> <td></td> <td>Which rung of systemd/user/ hierarchy to manage generated unit and drop-in files in: $XDG_RUNTIME_DIR or $XDG_CONFIG_HOME.</td> </tr> <tr> <td><b>UWSM_TWEAKS</b></td> <td>(boolean value)</td> </tr> <tr> <td></td> <td>Set to <i>False</i> to remove and not generate tweak drop-ins for other software.</td> </tr> <tr> <td><b>UWSM_FINALIZE_VARNAMES</b></td> <td>(whitespace-separated names of env vars)</td> </tr> <tr> <td></td> <td>Additional variables for &quot;<b>uwsm finalize</b>&quot;.</td> </tr> <tr> <td><b>UWSM_WAIT_VARNAMES</b></td> <td>(whitespace-separated names of env vars)</td> </tr> <tr> <td></td> <td>Variables to wait for in activation environment before proceeding to graphical session (in addition to <b>WAYLAND_DISPLAY</b>).</td> </tr> <tr> <td><b>UWSM_WAIT_VARNAMES_TIMEOUT</b></td> <td>(int value)</td> </tr> <tr> <td></td> <td>Seconds to wait for variables to appear in activation environment. Essentially, startup timeout (default: 10).</td> </tr> <tr> <td><b>UWSM_WAIT_VARNAMES_SETTLETIME</b></td> <td>(float value)</td> </tr> <tr> <td></td> <td>Seconds to pause after all expected vars found in activation environment (default: 0.2).</td> </tr> <tr> <td><b>UWSM_APP_UNIT_TYPE</b></td> <td>(<b>scope</b>|<b>service</b>)</td> </tr> <tr> <td></td> <td>Default unit type for launching apps (default: <b>scope</b>).</td> </tr> <tr> <td><b>UWSM_SILENT_START</b></td> <td>(int or boolean value)</td> </tr> <tr> <td></td> <td><i>True</i> or <b>1</b> to inhibit stdout messages from &quot;<b>uwsm start</b>&quot;. <b>2</b> to also inhibit warnings.</td> </tr> <tr> <td><b>DEBUG</b></td> <td>(int or boolean value)</td> </tr> <tr> <td></td> <td><i>True</i> or positive number to dump debug info to stderr.</td> </tr>
</table>
 <h2>OPERATION OVERVIEW</h2> <h3>Login Sequence Integration</h3>
<p><b>uwsm</b> can be launched by using conditional <b>exec</b> in shell profile to replace login shell (see <i>Shell Profile Integration</i> section).</p>
<p>Alternatively &quot;<b>uwsm start</b> ...&quot; command can be put into wayland session's Desktop Entry to be launched by a display manager (see <i>Use Inside Desktop</i> <i>Entry</i> section).</p> <h3>Compositor Selection</h3>
<p><b>uwsm</b> can run arbitrary compositor command line or a Desktop Entry by ID (specifying Action ID is also supported).</p>
<p>Desktop Entry can also be selected via a <b>whiptail</b> menu (see <i>select</i> subcommand section).</p> <h3>Startup</h3>
<p>See <i>start</i> subcommand section for command syntax.</p>
<p>UWSM uses a set of units bound to standard user session targets:</p>

<dl> 
<dt>•</dt> 
<dd><b>wayland-session-pre@.target</b> (bound to <b>graphical-session-pre.target</b>)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>wayland-wm-env@.service</b> (environment preloader service)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>wayland-session@.target</b> (bound to <b>graphical-session.target</b>)</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>wayland-wm@.service</b> (service for the selected compositor)</dd>
</dl> <ul> <li><b>wayland-session-xdg-autostart@.target</b> (bound to <b>xdg-desktop-autostart.target</b>)</li> <li><b>wayland-session-envelope@.target</b> (lives through entire lifecycle)</li> <li><b>wayland-session-shutdown.target</b> (conflicts with targets above for shutdown)</li> <li><b>wayland-session-bindpid@.service</b> (PID-tracking session killswitch)</li> <li><b>wayland-session-waitenv.service</b> (delays graphical session until vars appear)</li>
</ul>
<p>Compositor ID (Desktop Entry ID or executable name) becomes the specifier for all templated units.</p>
<p>At the stage of <b>graphical-session-pre.target</b>, the environment saved from &quot;<b>uwsm start</b>&quot; context is loaded (or POSIX shell profile is sourced), uwsm environment <i>files</i> are sourced. The delta is exported to the systemd and D-Bus activation environments by the environment preloader service and is marked for cleanup at shutdown stage. Preloader shell context for convenience has <b>IN_UWSM_ENV_PRELOADER</b> var set to <b>true</b>.</p>
<p>At the stage of <b>graphical-session.target</b> (before it) the main compositor unit <b>wayland-wm@</b><i>${ID}</i><b>.service</b> and <b>wayland-session-waitenv.service</b> are started.</p>
<p>Compositor should at least put <b>WAYLAND_DISPLAY</b> variable to systemd activation environment. This will trigger uwsm's automatic finalization logic. Without <b>WAYLAND_DISPLAY</b> in activation environment startup will timeout in 10 seconds.</p>
<p>Manual finalization is possible by running &quot;<b>uwsm finalize</b>&quot; (see <i>finalize</i> subcommand section), also in combination with tweaking <b>UWSM_WAIT_VARNAMES</b> and <b>UWSM_WAIT_VARNAMES_SETTLETIME</b> vars (see <i>Environment vars</i> section).</p>
<p>Successful activation of compositor unit and existence of <b>WAYLAND_DISPLAY</b> in activation environment will allow <b>graphical-session.target</b> to be declared reached.</p>
<p>Finally, <b>xdg-desktop-autostart.target</b> is activated.</p> <h3>Inside session</h3>
<p>It is highly recommended to configure the compositor or app launcher to launch apps as scopes or services in special user session slices (<b>app.slice</b>, <b>background.slice</b>, <b>session.slice</b>). <b>uwsm</b> provides custom nested slices for apps to live in and be terminated on session end:</p>
<ul> <li><b>app-graphical.slice</b></li> <li><b>background-graphical.slice</b></li> <li><b>session-graphical.slice</b></li>
</ul>
<p>A helper <b>app</b> subcommand is provided to handle all the systemd-run invocations for you (see <i>app</i> subcommand section).</p>
<p>The compositor is launched in <b>session.slice</b> by default (as recommended by <b><a href="/docs/linux/man/7-systemd-special/">systemd.special</a></b>(7)).</p> <h3>Shutdown</h3>
<p>Can be initiated by either:</p>
<ul> <li>running <b>uwsm stop</b></li> <li>stopping <b>wayland-wm@*.service</b> or <b>wayland-session-envelope@*.target</b></li> <li>starting <b>wayland-session-shutdown.target</b></li>
</ul>
<p>Systemd stops all user units in reverse, as it usually does. During deactivation of <b>graphical-session-pre.target</b>, the environment preloader service cleans activation environments by unsetting all variables that were marked for removal during startup and finalization stages.</p>
<p>Do not use compositor's native exit mechanism or kill its process directly.</p> <h2>SUBCOMMANDS</h2> <h3>select</h3>
<p>Selects default wayland session compositor Desktop Entry.</p>

<p><b>uwsm</b> select</p>
<p>Invokes a whiptail menu to select default session among Desktop Entries in <b>wayland-sessions</b> XDG data hierarchy. Writes to <b>${XDG_CONFIG_HOME}/uwsm/default-id</b>. Nothing else is done. Returns <b>1</b> if selection is cancelled. Can be used for scripting launch condition in shell profile.</p> <h3>check</h3>
<p>Performs tests, returns <b>0</b> on success, <b>1</b> on failure.</p>
<p><b>is-active</b>:</p>

<p><b>uwsm</b> check is-active [-h] [-v] [<i>compositor</i>]</p>

<table> <tr> <td> <b>-v</b></td> <td>show additional info</td> </tr> <tr> <td> <i>compositor</i></td> <td>check for specific compositor</td> </tr>
</table>

<p>Checks if unit of specific <b>compositor</b> or <b>graphical-session*.target</b> in general is in active or activating state.</p>
<p><b>may-start</b>:</p>

<p><b>uwsm</b> check may-start [-h] [-g [<i>S</i>]] [-v|-q] [<i>N</i> ...]</p>

<table> <tr> <td> <i>N</i> ...</td> <td>allowed VT numbers (default: 1)</td> </tr> <tr> <td> <b>-g</b> <i>S</i></td> <td>wait <i>S</i> seconds for graphical.target in queue (default: 60; 0 or less disables check).</td> </tr> <tr> <td> <b>-i</b></td> <td>do not check for login shell</td> </tr> <tr> <td> <b>-r</b></td> <td>do not check for local session (allow remote session)</td> </tr> <tr> <td> <b>-v</b></td> <td>show all failed tests</td> </tr> <tr> <td> <b>-q</b></td> <td>be quiet</td> </tr>
</table>

<p>Checks whether it is OK to launch a wayland session via the following conditions:</p>
<ul> <li><b>DBUS_SESSION_BUS_ADDRESS</b> is set</li> <li>Running from login shell</li> <li>System is at <b>graphical.target</b></li> <li>User <b>graphical-session*.target</b> units are not yet active</li> <li>Foreground VT is among allowed (default: 1)</li> <li>Login session's VT is matching</li>
</ul> <h3>start</h3>
<p>Generates units for given compositor command line or Desktop Entry and starts them.</p>

<p><b>uwsm</b> start [-h] [-D <i>name</i>[:<i>name</i>...]] [-a|-e] [-N <i>Name</i>] [-C <i>Comment</i>] [-U {run|home}] [-t] [-o] [-n] -- <i>compositor</i> [<i>args</i> ...]</p>

<table> <tr> <td> <b>-F</b></td> <td>Hardcode mode, always write command line to unit drop-ins and use full paths.</td> </tr> <tr> <td> <b>-D</b> <i>name</i>[:<i>name</i>...]</td> <td>Names to fill <b>XDG_CURRENT_DESKTOP</b> with (:-separated). Existing var content is a starting point if no active session is running.</td> </tr> <tr> <td> <b>-a</b></td> <td>Append desktop names set by -D to other sources (default).</td> </tr> <tr> <td> <b>-e</b></td> <td>Use desktop names set by -D exclusively, discard other sources.</td> </tr> <tr> <td> <b>-N</b> <i>Name</i></td> <td>Fancy name for compositor (filled from Desktop Entry by default).</td> </tr> <tr> <td> <b>-C</b> <i>Comment</i></td> <td>Fancy description for compositor (filled from Desktop Entry by default).</td> </tr> <tr> <td> <b>-U</b> {<b>run</b>|<b>home</b>}</td> <td>Select rung for generated unit files: <b>run</b>: $XDG_RUNTIME_DIR/systemd/user (default), or <b>home</b>: $XDG_CONFIG_HOME/systemd/user. Permanent destination will save some time by removing need for reloading systemd. Managed files from other rung will be removed. Can be preset with <b>UWSM_UNIT_RUNG</b> environment var.</td> </tr> <tr> <td> <b>-t</b></td> <td>Do not generate (and remove) tweak unit files. Can be preset with <b>UWSM_TWEAKS=false</b> environment var.</td> </tr> <tr> <td> <b>-T</b></td> <td>Generate tweak unit files for other software. This is default behavior.</td> </tr> <tr> <td> <b>-g</b> <i>S</i></td> <td>Wait for S seconds for system graphical.target in queue and warn if timed out or not in queue (default: 60, negative to disable).</td> </tr> <tr> <td> <b>-G</b> <i>S</i></td> <td>Wait for S seconds for system graphical.target in queue and abort if timed out or not in queue (overrides -g, default: -1, (disabled)).</td> </tr> <tr> <td> <b>-o</b></td> <td>Only generate units, but do not start.</td> </tr> <tr> <td> <b>-n</b></td> <td>Dry run, do not write or start anything.</td> </tr>
</table>
<p>The first argument of the compositor command line acts as an ID and should be either one of:</p>
<ul> <li>Executable name</li> <li>Desktop Entry ID (optionally with &quot;<b>:</b>&quot;-delimited action ID)</li> <li>Special value:</li>
</ul> <ul> <li><b>select</b> - invoke menu to select compositor.</li> <li><b>default</b> - run previously selected compositor (or select if no selection was saved).</li>
</ul> <p>If given as path, hardcode mode will be used implicitly.</p>
<p>Always use &quot;<b>--</b>&quot; to disambiguate dashed arguments intended for compositor itself.</p>
<p>After units are (re)generated, <b>wayland-session-bindpid@</b><i>${PID}</i><b>.service</b> is started, to track the PID of invoking <b>uwsm</b>, then <b>uwsm</b> process replaces itself with <b>systemctl</b> execution that starts <b>wayland-wm@</b><i>${ID}</i><b>.service</b> and waits for it to finish.</p>
<p>In order to complete the startup sequence, the compositor has to put <b>WAYLAND_DISPLAY</b> into the systemd activation environment. This can be done explicitly by making compositor run &quot;<b>uwsm finalize</b>&quot; command (see the next subsection).</p> <h3>finalize</h3>
<p>For running by a compositor on startup.</p>

<p><b>uwsm</b> finalize [-h] [<i>VAR_NAME</i> ...]</p>
<p>Exports <b>WAYLAND_DISPLAY</b>, <b>DISPLAY</b> and any defined vars mentioned by names in arguments or in <b>UWSM_FINALIZE_VARNAMES</b> variable (whitespace-separated). Then sends startup notification for the unit to systemd user manager.</p>
<p><b>This is required</b> if compositor itself does not put <b>WAYLAND_DISPLAY</b> to systemd activation environment, otherwise <b>wayland-session@.service</b> unit or a dedicated <b>wayland-session-waitenv.service</b> unit will terminate due to startup timeout.</p>
<p><b>UWSM_FINALIZE_VARNAMES</b> variable can be prefilled by plugins.</p>
<p>Direct assignment as <i>VAR_NAME</i>=<i>value</i> is also possible, but recommended only for creating flags for <b>UWSM_WAIT_VARNAMES</b> mechanism.</p> <h3>stop</h3>
<p>Stops compositor and optionally removes generated units.</p>

<p><b>uwsm</b> stop [-h] [-r [<i>compositor</i>] [-U {run|home}] [-n]</p>

<table> <tr> <td> <b>-r</b> [<i>compositor</i>]</td> <td>Also remove units (all or only <i>compositor</i>-specific).</td> </tr> <tr> <td> <b>-U</b> {<b>run</b>|<b>home</b>}</td> <td>Select rung for generated unit files: <b>run</b>: $XDG_RUNTIME_DIR/systemd/user (default), or <b>home</b>: $XDG_CONFIG_HOME/systemd/user. Permanent destination will save some time by removing need for reloading systemd. Managed files from other rung will be removed. Can be preset with <b>UWSM_UNIT_RUNG</b> environment var.</td> </tr> <tr> <td> <b>-n</b></td> <td>Dry run, do not stop or remove anything.</td> </tr>
</table>
 <h3>app</h3>
<p>Application-to-unit launcher with Desktop Entry support.</p>

<p><b>uwsm</b> app [-h] [-s {<b>a</b>,<b>b</b>,<b>s</b>,<i>custom</i>.slice}] [-t {scope,service}] [-a <i>app_name</i>] [-u <i>unit_name</i>] [-d <i>unit_description</i>] [-S ] [-T] -- <i>application</i> [<i>args</i> ...]</p>

<table> <tr> <td> <b>-s</b> {<b>a</b>,<b>b</b>,<b>s</b>,<i>custom</i>.slice}</td> <td>Slice selector (default: <b>a</b>):</td> </tr> <tr> <td></td> <td> <b>a</b> - <b>app-graphical.slice</b></td> </tr> <tr> <td></td> <td> <b>b</b> - <b>background-graphical.slice</b></td> </tr> <tr> <td></td> <td> <b>s</b> - <b>session-graphical.slice</b></td> </tr> <tr> <td></td> <td> any slice by full name</td> </tr> <tr> <td> <b>-t</b> {<b>scope</b>,<b>service</b>}</td> <td>Type of unit to launch (default: <b>scope</b>, can be preset by <b>UWSM_APP_UNIT_TYPE</b> env var).</td> </tr> <tr> <td> <b>-a</b> <i>app_name</i></td> <td>Override app name (a substring in unit name).</td> </tr> <tr> <td> <b>-u</b> <i>unit_name</i></td> <td>Override the whole autogenerated unit name.</td> </tr> <tr> <td> <b>-d</b> <i>unit_description</i></td> <td>Unit Description.</td> </tr> <tr> <td> <b>-p</b> <i>Property</i>=<i>value</i></td> <td>Set additional unit property (option is repeatable).</td> </tr> <tr> <td> <b>-S</b> {<b>out</b>,<b>err</b>,<b>both</b>}</td> <td>Silence stdout, stderr, or both.</td> </tr> <tr> <td> <b>-T</b></td> <td>Launch app in a terminal. Allows command to be empty to just launch a terminal.</td> </tr>
</table>

<p>Application can be provided as a command with optional arguments, or a Desktop Entry ID, optionally suffixed with &quot;<b>:</b>&quot;-delimited Action ID. If Desktop Entry is being launched, arguments should be compatible with it.</p>
<p>Always use &quot;<b>--</b>&quot; to disambiguate dashed arguments intended for application itself.</p> <h3>aux</h3>
<p>For use in systemd user services. Can only be called by systemd user manager.</p>

<table> <tr> <td><b>prepare-env</b></td> <td>Prepares environment (for use in ExecStart in <b>wayland-wm-env@.service</b> bound to <b>wayland-session-pre@.target</b>).</td> </tr> <tr> <td><b>cleanup-env</b></td> <td>Cleans up environment (for use ExecStop in in <b>wayland-wm-env@.service</b> bound to <b>wayland-session-pre@.target</b>).</td> </tr> <tr> <td><b>exec</b></td> <td>Executes a command with arguments or a desktop entry (for use in Exec in <b>wayland-wm@.service</b> bound to <b>wayland-session@.target</b>).</td> </tr> <tr> <td><b>app-daemon</b></td> <td>Daemon for faster app argument generation, used by <b>uwsm-app</b> client.</td> </tr>
</table>
 <h2>APP DAEMON</h2>
<p>Provided as <b>wayland-wm-app-daemon.service</b> to be started on-demand.</p>
<p>Daemon receives app arguments from <b>${XDG_RUNTIME_DIR}/uwsm-app-daemon-in</b> pipe. Resulting arguments are formatted as shell code and written to <b>${XDG_RUNTIME_DIR}/uwsm-app-daemon-out</b> pipe.</p>
<p>Arguments are expected to be <b>\0</b>-delimited, leading <b>\0</b> are stripped. One command is received per write+close.</p>
<p>The first argument determines the behavior:</p>

<ul> <li><b>app</b>	the rest is processed the same as in &quot;uwsm app&quot;</li> <li><b>ping</b>	just &quot;pong&quot; is returnedn</li> <li><b>stop</b>	daemon is stoppedn</li>
</ul>
<p>Single commands are prepended with <b>exec</b>, iterated commands are assembled with trailing <b>&amp;</b> each, followed by <b>wait</b>.</p>
<p>The purpose of all this is to skip all the expensive Python startup and import routines that slow things down every time &quot;<b>uwsm app</b>&quot; is called. Instead the daemon does it once and then listens for requests, while a simple shell script may dump arguments to one pipe and run the code received from another via eval, which is much faster.</p>
<p>The simplest script is:</p>
 <pre>	#!/bin/sh
	printf '0%s' app &quot;$@&quot; &gt; &quot;${XDG_RUNTIME_DIR}/uwsm-app-daemon-in&quot;
	IFS='' read -r cmd &lt; &quot;${XDG_RUNTIME_DIR}/uwsm-app-daemon-out&quot;
	eval &quot;$cmd&quot;</pre> <p>Provided <b>uwsm-app</b> client script is a bit smarter: it can start the daemon, applies timeouts, and supports newlines in returned args.</p> <h2>SHELL PROFILE INTEGRATION</h2>
<p>To launch <b>uwsm</b> automatically on login, add one of constructs below (or similar) to shell profile.</p>
<p>This asks to select a compositor (or refuse and continue with login shell) when logged in on VT 1:</p>
 <pre>	if uwsm check may-start &amp;&amp; uwsm select; then
		exec systemd-cat -t uwsm_start uwsm start default
	fi</pre> <p>This just starts a specific compositor depending on foreground VT:</p>
 <pre>	if uwsm check may-start 1; then
		exec systemd-cat -t uwsm_start uwsm start sway.desktop
	elif uwsm check may-start 2; then
		exec systemd-cat -t uwsm_start uwsm start labwc.desktop
	fi</pre> <p>Using &quot;<b>uwsm check may-start</b>&quot; as a condition is <b>essential</b>, not only to prevent accidental startup attempts where they are not expected, but also since startup may involve sourcing shell profile, which might lead to nasty loops.</p>
<p>See <i>check</i> subcommand section for info on <b>may-start</b> checker.</p>
<p><b>exec</b> allows uwsm to replace login shell in order to properly bind to user session and handle session termination.</p>
<p>&quot;<b>systemd-cat -t uwsm_start</b>&quot; (optional) executes the command given to it (<b>uwsm</b>) with its stdout and stderr connected to the systemd journal, tagged with identifier &quot;uwsm_start&quot;. See <i><a href="/docs/linux/man/1-systemd-cat/">systemd-cat</a>(1)</i> for more options.</p> <h2>USE INSIDE DESKTOP ENTRY</h2>
<p>To launch <b>uwsm</b> from a display/login manager, &quot;<b>uwsm start</b>&quot; can be used inside Desktop Entries. Example <b>/usr/local/share/wayland-sessions/my-compositor.desktop</b>:</p>
 <pre>	[Desktop Entry]
	Name=My compositor (with UWSM)
	Comment=My cool compositor
	Exec=uwsm start -N &quot;My compositor&quot; -D mycompositor -C &quot;My cool compositor&quot; mywm
	DesktopNames=mycompositor
	Type=Application</pre> <p>Things to keep in mind:</p>

<ul> <li>For consistency, command line arguments should mirror the keys of the entry</li> <li>Command in <b>Exec=</b> should start with &quot;<b>uwsm start</b>&quot;</li> <li>It should not point to itself (as a combination of Desktop Entry ID and Action ID)</li> <li>It should not point to a Desktop Entry ID and Action ID that also uses `uwsm`</li>
</ul>
<p>Potentially such entries may be found and used by <b>uwsm</b> itself, i.e. in shell profile integration situation, or when launched manually. Following the principles above ensures <b>uwsm</b> will properly recognize itself and parse requested arguments inside the entry without any side effects.</p> <h2>SEE ALSO</h2>
<p><b>uwsm-plugins</b>(3), <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1), <b><a href="/docs/linux/man/1-systemd-cat/">systemd-cat</a></b>(1), <b><a href="/docs/linux/man/7-systemd-special/">systemd.special</a></b>(7)</p>
