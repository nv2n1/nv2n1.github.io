---
title: "miral-kiosk(1)"
name: "miral-kiosk"
section: "1"
letter: "m"
url: "/docs/linux/man/1-miral-kiosk/"
description: "miral-kiosk – Mir Display Server shall in kiosk mode"
---

<p>miral-kiosk – Mir Display Server shall in kiosk mode</p>
 <h2>SYNOPSIS</h2>
<pre><code>miral-kiosk [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>miral-kiosk</b> launches a Mir Display Server shell in kiosk mode, offering only basic window management.</p>
<p>The <b>miral-kiosk</b> startup can be tweaked by:</p>
<dl> 
<dt><b>Command-line options:</b></dt> 
<dd>e.g. &quot;--host-socket=/tmp/mir_socket&quot;.</dd> 
<dt><b>Environment variables:</b></dt> 
<dd>Capitalise the long form of the command line option, prefix it with &quot;MIR_SERVER_&quot; and put &quot;_&quot; in place of &quot;-&quot;. E.g. &quot;MIR_SERVER_HOST_SOCKET=/tmp/mir_socket&quot;.</dd> 
<dt><b>Config file entries:</b></dt> 
<dd>Use the long form command line options in the configuration file. E.g. &quot;--host-socket=/tmp/mir_socket&quot;.</dd>
</dl>
<p>The config file (mir/miral-kiosk.config) is located via the XDG Base Directory Specification. ($XDG_CONFIG_HOME or $HOME/.config followed by $XDG_CONFIG_DIRS).</p>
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
<dt><b>--display-layout</b> <i>&lt;layout&gt;</i></dt> 
<dd>Display configuration layout (default: default). from `miral-kiosk.display' (Found in $XDG_CONFIG_HOME or $HOME/.config, followed by $XDG_CONFIG_DIRS).</dd> 
<dt><b>--window-management-trace</b></dt> 
<dd>Log trace messages.</dd> 
<dt><b>--keymap</b> <i>&lt;keymap&gt;</i> (=us)</dt> 
<dd>A keymap identifier. Format: <i>&lt;layout&gt;[+&lt;variant&gt;[+&lt;options&gt;]]</i>, e,g, &quot;gb&quot;, &quot;cz+qwerty&quot; or &quot;de++compose:caps&quot; (default: us).</dd> 
<dt><b>--kiosk-startup-apps-only</b> {0,1}</dt> 
<dd>Only allow applications to connect during startup (default: 0).</dd> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Show help text and exit.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>mir-shell(1)</p>
 <h2>AUTHOR</h2>
<p>The Mir Display Server has been written by the Mir Server Team at Canonical Ltd.</p>
<p>This man page has been written for the Debian project by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt; and may be re-used by others.</p>
