---
title: "mir_demo_server(1)"
name: "mir_demo_server"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mir_demo_server/"
description: "mir_demo_server – Mir Display Server Demo"
---

<p>mir_demo_server – Mir Display Server Demo</p>
 <h2>SYNOPSIS</h2>
<pre><code>mir_demo_server [options]</code></pre><h2>DESCRIPTION</h2>
<p>Launch a Mir server demo session.</p>
<p>The Mir demo server startup can be tweaked by:</p>
<dl> 
<dt><b>Command-line options:</b></dt> 
<dd>e.g. &quot;--host-socket=/tmp/mir_socket&quot;.</dd> 
<dt><b>Environment variables:</b></dt> 
<dd>Capitalise the long form of the command line option, prefix it with &quot;MIR_SERVER_&quot; and put &quot;_&quot; in place of &quot;-&quot;. E.g. &quot;MIR_SERVER_HOST_SOCKET=/tmp/mir_socket&quot;.</dd> 
<dt><b>Config file entries:</b></dt> 
<dd>Use the long form command line options in the configuration file. E.g. &quot;--host-socket=/tmp/mir_socket&quot;.</dd>
</dl>
<p>The config file (mir/mir_demo_server.config) is located via the XDG Base Directory Specification. ($XDG_CONFIG_HOME or $HOME/.config followed by $XDG_CONFIG_DIRS).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--host-socket</b> <i>&lt;socket-filename&gt;</i></dt> 
<dd>Host socket filename.</dd> 
<dt><b>-f</b> [ <b>--file</b> ] <i>&lt;filename&gt;</i></dt> 
<dd>Socket filename (default: $XDG_RUNTIME_DIR/mir_socket or /tmp/&lt;UID_NUMBER&gt;-runtime-dir/mir_socket).</dd> 
<dt><b>--no-file</b></dt> 
<dd>Do not provide a socket filename for client connections.</dd> 
<dt><b>--arw-file</b></dt> 
<dd>Set socket file permissions to globally read-writeable (equivalent to chmod a=rw).</dd> 
<dt><b>-p</b> [ <b>--prompt-file</b> ]</dt> 
<dd>Provide a &quot;..._trusted&quot; filename for prompt helper connections.</dd> 
<dt><b>--platform-graphics-lib</b> <i>&lt;platform_library&gt;</i></dt> 
<dd>Library to use for platform graphics support (default: autodetect).</dd> 
<dt><b>--platform-input-lib</b> <i>&lt;input_library&gt;</i></dt> 
<dd>Library to use for platform input support (default: input-stub.so).</dd> 
<dt><b>--platform-path</b> arg (=/usr/lib/x86_64-linux-gnu/mir/server-platform)</dt> 
<dd>Directory to look for platform libraries (default: /usr/lib/&lt;multi-arch&gt;/mir/server-platform).</dd> 
<dt><b>-i</b> [ <b>--enable-input</b> ] <i>{0,1}</i></dt> 
<dd>Enable input (default: 1, meaning: enabled).</dd> 
<dt><b>--compositor-report</b> <i>{log,lttng,off}</i> (=off)</dt> 
<dd>Compositor reporting, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--connector-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle the Connector report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--display-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle the Display report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--input-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle to Input report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--legacy-input-report</b> <i>{log,off}</i></dt> 
<dd>How to handle the Legacy Input report, either of <i>log</i> or <i>off</i> (default: off).</dd> 
<dt><b>--seat-report</b> <i>{log,off}</i></dt> 
<dd>How to handle to Seat report, either of <i>log</i> or <i>off</i> (default: off).</dd> 
<dt><b>--session-mediator-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle the SessionMediator report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--msg-processor-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle the MessageProcessor report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--scene-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle the scene report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: off).</dd> 
<dt><b>--shared-library-prober-report</b> <i>{log,lttng,off}</i></dt> 
<dd>How to handle the SharedLibraryProber report, either of <i>log</i>, <i>lttng</i> or <i>off</i> (default: log).</dd> 
<dt><b>--shell-report</b> <i>{log,off}</i></dt> 
<dd>How to handle the Shell report, either of <i>log</i> or <i>off</i> (default: off).</dd> 
<dt><b>--composite-delay</b> <i>&lt;msecs&gt;</i></dt> 
<dd>Compositor frame delay in milliseconds (how long to wait for new frames from clients before compositing). Higher values result in lower latency but risk causing frame skipping. A negative value means decide automatically (default: 0).</dd> 
<dt><b>--name</b> <i>&lt;name&gt;</i></dt> 
<dd>When nested, the name Mir uses when registering with the host.</dd> 
<dt><b>--nested-passthrough</b> {0,1}</dt> 
<dd>When nested, attempt to pass a client's graphics content directly to the host to avoid a composition pass (default: 1).</dd> 
<dt><b>--offscreen</b></dt> 
<dd>Render to offscreen buffers instead of the real outputs.</dd> 
<dt><b>--enable-touchspots</b></dt> 
<dd>Display visualization of touchspots (e.g. for screencasting).</dd> 
<dt><b>--cursor</b> <i>{auto,null,software}</i></dt> 
<dd>Cursor (mouse pointer) to use (default: auto).</dd> 
<dt><b>--enable-key-repeat</b> {0,1}</dt> 
<dd>Enable server generated key repeat (default: 1).</dd> 
<dt><b>--on-fatal-error-except</b></dt> 
<dd>On &quot;fatal error&quot; conditions (e.g. drivers behaving in unexpected ways) throw an exception (instead of a core dump).</dd> 
<dt><b>--debug</b></dt> 
<dd>Enable extra development debugging. This is only interesting for people doing Mir server or client development.</dd> 
<dt><b>--enable-mirclient</b></dt> 
<dd>Enable deprecated mirclient socket (for running old clients)</dd> 
<dt><b>--console-provider</b> arg (=auto)</dt> 
<dd>Console device handling how Mir handles console-related tasks (device handling, VT switching, etc.) Possible values given:</dd>
<dd><i>logind</i> - use logind vt: use the Linux VT subsystem. Requires root privileges.</dd> 
 
<dd><i>none</i> - support no console-related tasks. Useful for nested platforms which do not need raw device access and which don't have a VT concept</dd> 
 
<dd><i>auto</i> - detect the appropriate provider.</dd></dl>
<dl> 
<dt><b>--vt</b> {0,1}</dt> 
<dd>VT to run on or 0 to use current (default: 0).</dd>
<dd>Usage of this option requires <b>--console-provider</b>=<i>vt</i></dd></dl>
<dl> 
<dt><b>--bypass</b> {0,1}</dt> 
<dd>[platform-specific] utilize the bypass optimization for fullscreen surfaces (default: 1).</dd> 
<dt><b>--x11-output</b> <i>&lt;sizes&gt;</i></dt> 
<dd>[mir-on-X specific] Colon separated list of WIDTHxHEIGHT sizes for &quot;output&quot; windows (default: 1280x1024).</dd> 
<dt><b>--wayland-host</b> <i>&lt;socket-name&gt;</i></dt> 
<dd>Socket name for host compositor.</dd> 
<dt><b>--startup-apps</b> <i>&lt;list-of-applications&gt;</i></dt> 
<dd>Colon separated list of startup applications.</dd> 
<dt><b>--env-hacks</b> <i>&lt;env-vars&gt;</i></dt> 
<dd>Colon separated list of environment variable settings.</dd> 
<dt><b>--display-config</b> <i>{clone,sidebyside,single,static=&lt;filename&gt;}</i></dt> 
<dd>Display configuration, either of <i>clone</i>, <i>sidebyside</i>, <i>single</i>, or <i>static=&lt;filename&gt;</i> (default: sidebyside).</dd> 
<dt><b>--translucent</b> {on,off}</dt> 
<dd>Select a display mode with alpha (default: off).</dd> 
<dt><b>--log-host-lifecycle</b></dt> 
<dd>Write lifecycle events from host to log.</dd> 
<dt><b>--glog</b></dt> 
<dd>Use google::GLog for logging.</dd> 
<dt><b>--glog-stderrthreshold</b> <i>&lt;level&gt;</i></dt> 
<dd>Copy log messages at or above this level to stderr in addition to logfiles (default: 2).</dd>
<dd>The numbers of severity levels INFO, WARNING, ERROR, and FATAL are 0, 1, 2, and 3, respectively.</dd></dl>
<dl> 
<dt><b>--glog-minloglevel</b> arg (=0)</dt> 
<dd>Log messages at or above this level. The numbers of severity levels INFO, WARNING, ERROR, and FATAL are 0, 1, 2, and 3, respectively (default: 0).</dd> 
<dt><b>--glog-log-dir</b> <i>&lt;directory-path&gt;</i></dt> 
<dd>Log files are written into this directory.</dd> 
<dt><b>--x11-display-experimental</b> <i>&lt;x11-display-number&gt;</i></dt> 
<dd>DISPLAY socket to use for experimental X11 support (default: none).</dd> 
<dt><b>--xwayland-path</b> <i>&lt;fullpath-to-Xwayland&gt;</i></dt> 
<dd>Path to Xwayland executable (default: /usr/bin/Xwayland).</dd> 
<dt><b>--wayland-extensions</b> <i>&lt;wayland-extensions-list&gt;</i></dt> 
<dd>Colon separated list of wayland extensions to enable (enabled by default:  </dd>
<dd>wl_shellxdg_wm_base</dd> 
 
<dd>zwlr_layer_shell_v1</dd> 
 
<dd>zxdg_output_manager_v1</dd> 
 
<dd>zxdg_shell_v6 <p>).</p> </dd></dl>
<dl> 
<dt><b>--window-management-trace</b></dt> 
<dd>Log trace messages.</dd> 
<dt><b>--custom-compositor</b> <i>{adorning,default}</i></dt> 
<dd>Select an alternative compositor (default: default)</dd> 
<dt><b>--background-color</b> <i>{purple,blue,grey,black}</i></dt> 
<dd>Fill the background of the adorning compositor with a color, either of purple, blue, grey, or black (default: black.)</dd> 
<dt><b>--disable-while-typing</b> <i>{0,1}</i></dt> 
<dd>Disable touchpad while typing on keyboard configuration (default: 0).</dd> 
<dt><b>--mouse-acceleration</b> <i>{none,adaptive}</i></dt> 
<dd>Select acceleration profile for mice and trackballs (default: adaptive).</dd> 
<dt><b>--mouse-cursor-acceleration-bias</b> <i>&lt;accel&gt;</i></dt> 
<dd>Constant factor (+1) to velocity or bias to the acceleration curve within the range [-1.0, 1.0] for mice (default: 0).</dd> 
<dt><b>--mouse-scroll-speed-scale</b> <i>&lt;speed-scale&gt;</i></dt> 
<dd>Scales mice scroll events, use negative values for natural scrolling (default: 1).</dd> 
<dt><b>--touchpad-cursor-acceleration-bias</b> <i>&lt;accel&gt;</i></dt> 
<dd>Constant factor (+1) to velocity or bias to the acceleration curve within the range [-1.0, 1.0] for touchpads (default: 0).</dd> 
<dt><b>--touchpad-scroll-speed-scale</b> <i>&lt;speed-scale&gt;</i></dt> 
<dd>Scales touchpad scroll events, use negative values for natural scrolling (default: -1).</dd> 
<dt><b>--touchpad-scroll-mode</b> <i>&lt;mode&gt;</i></dt> 
<dd>Select scroll mode for touchpads, with <i>&lt;mode&gt;</i> being either of <i>two-finger</i> or <i>edge</i> (default: two-finger).</dd> 
<dt><b>--touchpad-click-mode</b> <i>{area,finger-count}</i></dt> 
<dd>Select click mode for touchpads (default: finger-count).</dd> 
<dt><b>--timeout</b> <i>&lt;secs&gt;</i></dt> 
<dd>Seconds to run before exiting.</dd> 
<dt><b>--cursor-theme</b> <i>&lt;cursor-theme&gt;</i></dt> 
<dd>Colon separated cursor theme list (e.g. &quot;DMZ-Black&quot;, default: DMZ-White).</dd> 
<dt><b>--print-input-events</b></dt> 
<dd>List input events on std::cout.</dd> 
<dt><b>--screen-rotation</b></dt> 
<dd>Rotate screen on Ctrl-Alt-&lt;Arrow&gt;.</dd> 
<dt><b>--test-client</b> <i>&lt;executable&gt;</i></dt> 
<dd>Client executable.</dd> 
<dt><b>--test-timeout</b> <i>&lt;secs&gt;</i></dt> 
<dd>Seconds to run before sending SIGTERM to client (default: 10).</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Show this help text and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>miral-shell(1)</p>
 <h2>AUTHOR</h2>
<p>The Mir Display Server has been written by the Mir Server Team at Canonical Ltd.</p>
<p>This man page has been written for the Debian project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; and may be re-used by others.</p>
