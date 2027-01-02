---
title: "wayvnc(1)"
name: "wayvnc"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wayvnc/"
description: "wayvnc – A VNC server for wlroots-based Wayland compositors."
---

<p>wayvnc – A VNC server for wlroots-based Wayland compositors.</p> <h2>SYNOPSIS</h2>
<pre><code>wayvnc [options] [address...]</code></pre><h2>OPTIONS</h2>
<p><b>-a, --desktop</b></p>
<p>Capture all outputs.</p>
<p><b>-C, --config=&lt;path&gt;</b></p>
<p>Select a config file.</p>
<p><b>-d, --disable-input</b></p>
<p>Disable all remote input. This allows using wayvnc without compositor support of virtual mouse / keyboard protocols.</p>
<p><b>-D, --detached</b></p>
<p>Start detached from a compositor. Run <b>wayvncctl attach</b> to attach to a compositor.</p>
<p><b>-f, --max-fps=&lt;fps&gt;</b></p>
<p>Set the rate limit (default 30).</p>
<p><b>-F, --log-filter=&lt;file&gt;</b></p>
<p>Set a log filter.</p>
<p><b>-g, --gpu</b></p>
<p>Enable features that require GPU.</p>
<p><b>-h, --help</b></p>
<p>Get help.</p>
<p><b>-k, --keyboard=&lt;layout&gt;[-variant]</b></p>
<p>Select keyboard layout. The variant can be appended if needed.</p>
<p><b>-L, --log-level</b></p>
<p>Set log level. The levels are: error, warning, info, debug, trace and quiet.</p>
<p><b>-n, --name=&lt;name&gt;</b></p>
<p>Set the desktop name. Default: WayVNC</p>
<p><b>-o, --output=&lt;name&gt;</b></p>
<p>Select output to capture.</p>
<p><b>-p, --show-performance</b></p>
<p>Show performance counters.</p>
<p><b>-r, --render-cursor</b></p>
<p>Enable overlay cursor rendering.</p>
<p><b>-R, --disable-resizing</b></p>
<p>Disable automatic desktop resizing.</p>
<p><b>-s, --seat=&lt;name&gt;</b></p>
<p>Select seat by name.</p>
<p><b>-t, --transient-seat</b></p>
<p>Create a transient seat for each client session.</p>
<p><b>-T, --toplevel=&lt;identifier&gt;</b></p>
<p>Capture a toplevel.</p>
<p><b>-S, --socket=&lt;path&gt;</b></p>
<p>Set wayvnc control socket path. Default: $XDG_RUNTIME_DIR/wayvncctl or /tmp/wayvncctl-$UID</p>
<p><b>-v, --verbose</b></p>
<p>Be more verbose. Same as setting `--log-level=info`.</p>
<p><b>-V, --version</b></p>
<p>Show version info.</p> <h2>ADDRESSES</h2>
<p>Multiple listening addresses can be specified by appending them to the argument list.</p>
<p>For a regular network address, a port number may be set by appending it to the address with <b>:</b> as a separator; e.g.: <b>localhost:5901</b>.</p>
<p>IPv6 addresses must be wrapped in square brackets if a port is specified; e.g. <b>[::]:5901</b>.</p>
<p>Different socket types may be specified by prefixing the address with the given type name with a <b>:</b> in between; e.g. <b>unix:/tmp/wayvnc.sock</b>. The socket types are: tcp, unix, fd, ws, ws-unix and ws-fd.</p>
<p>With the <b>fd</b> type, you can pass an already bound socket for the VNC server to listen on. The file descriptor is a numeric value inherited from wayvnc's parent process. Example: <b>fd:42</b>.</p>
<p>The <b>ws</b> family of prefixes encapsulates all communication over the given socket using WebSocket framing. Example: <b>ws:0.0.0.0</b>.</p> <h2>DESCRIPTION</h2>
<p>This is a VNC server for wlroots-based Wayland compositors. It attaches to a running Wayland session, creates virtual input devices and exposes a single display via the RFB protocol. The Wayland session may be a headless one, so it is also possible to run wayvnc without a physical display attached.</p> <h3>MULTIPLE OUTPUTS</h3>
<p>If the Wayland session consists of multiple outputs, only one will be captured. By default this will be the first one, but can be specified by the <i>-o</i> command line argument. The argument accepts the short name such as <i>eDP-1</i> or <i>DP-4</i>. Running wayvnc in verbose mode (<i>-v</i>) will display the names of all outputs on startup, or you can query them at runtime via the <b>wayvncctl output-list</b> command.</p>
<p>You can also change which output is being captured on the fly via the <b>wayvncctl</b> <b>output-set</b> command.</p> <h2>CONFIGURATION</h2>
<p>wayvnc searches for a config file in the location</p>
<p>~/$XDG_CONFIG_HOME/wayvnc/config</p><p>or if $XDG_CONFIG_HOME is not set</p><p>~/.config/wayvnc/config</p> <h3>SYNTAX</h3>
<p>The configuration file is composed of key-value pairs separated with an <b>equal</b> sign. Whitespace around either the key or the value is insignificant and is not considered to be part of the key or the value.</p> <h3>KEYWORDS</h3>
<p><b>address</b></p>
<p>The address to which the server shall bind, e.g. 0.0.0.0 or localhost.</p>
<p><b>certificate_file</b></p>
<p>The path to the certificate file for encryption. Only applicable when <b>enable_auth</b>=true.</p>
<p><b>enable_auth</b></p>
<p>Enable authentication and encryption. Setting this value to <b>true</b> requires also setting <b>certificate_file</b>, <b>private_key_file</b> and <b>password</b>. The <b>username</b> is optional and defaults to an empty string if not set.</p>
<p><b>enable_pam</b></p>
<p>Use PAM for authentication. When enabled, PAM overrides <b>username</b> and <b>password</b> settings. Some authentication methods such as DES do not work with PAM.</p>
<p><b>password</b></p>
<p>Choose a password for authentication. Required when <b>enable_auth</b> is set and <b>enable_pam</b> is not used.</p>
<p><b>port</b></p>
<p>The port to which the server shall bind. Default is 5900.</p>
<p><b>private_key_file</b></p>
<p>The path to the private key file for TLS encryption. Only applicable when <b>enable_auth</b>=true.</p>
<p><b>relax_encryption</b></p>
<p>Don't require encryption after the user has been authenticated. This enables some security types such as Apple Diffie-Hellman.</p>
<p><b>rsa_private_key_file</b></p>
<p>The path to the private key file for RSA-AES encryption. Only applicable when <b>enable_auth</b>=true.</p>
<p><b>username</b></p>
<p>Choose a username for authentication. If not set, defaults to an empty username.</p>
<p><b>allow_broken_crypto</b></p>
<p>Allow the use of insecure cryptographic methods such as DES authentication. When enabled, legacy VNC clients that do not support modern security types can authenticate using the <b>password</b> field. Use only for legacy client compatibility on a trusted network.</p>
<p><b>use_relative_paths</b></p>
<p>Make file paths relative to the location of the config file.</p>
<p><b>xkb_layout</b></p>
<p>The keyboard layout to use for key code lookup.</p><p>Default: <i>XKB_DEFAULT_LAYOUT</i> or system default.</p> <p><b>xkb_model</b></p>
<p>The keyboard model by which to interpret keycodes and LEDs.</p><p>Default: &quot;pc105&quot;</p> <p><b>xkb_options</b></p>
<p>A comma-separated list of options, through which the user specifies non-layout related preferences such as which key is the Compose key.</p><p>Default: <i>XKB_DEFAULT_OPTIONS</i> or system default.</p> <p><b>xkb_rules</b></p>
<p>The rules file describes how to interpret the values of the model, layout, variant and options fields.</p><p>Default: <i>XKB_DEFAULT_RULES</i> or system default.</p> <p><b>xkb_variant</b></p>
<p>The keyboard variant to use for keycode lookup.</p><p>Default: <i>XKB_DEFAULT_VARIANT</i> or system default.</p> <h3>EXAMPLE</h3> <pre>use_relative_paths=true
address=0.0.0.0
enable_auth=true
username=luser
password=p455w0rd
rsa_private_key_file=rsa_key.pem
private_key_file=tls_key.pem
certificate_file=tls_cert.pem</pre> <h2>WAYVNCCTL CONTROL SOCKET</h2>
<p>To facilitate runtime interaction and control, wayvnc opens a unix domain socket at <b>$XDG_RUNTIME_DIR</b>/wayvncctl (or a fallback of /tmp/wayvncctl-<b>$UID</b>). A client can connect and exchange JSON-formatted IPC messages to query and control the running wayvnc instance.</p> <h3>IPC COMMANDS</h3>
<p><i>HELP</i></p>
<p>The <b>help</b> command, when issued without any parameters, lists the names of all available commands.</p>
<p>If an optional <b>command</b> parameter refers to one of those commands by name, the response data will be a detailed description of that command and its parameters.</p>
<p><i>EVENT-RECEIVE</i></p>
<p>The <b>event-receive</b> command registers for asynchronous server events. See the <i>EVENTS</i> section below for details on the event message format, and the <i>IPC</i> <i>EVENTS</i> section below for a description of all possible server events.</p>
<p>Event registration registers for all available server events and is scoped to the current connection only. If a client disconnects and reconnects, it must re-register for events.</p>
<p><i>CLIENT-LIST</i></p>
<p>The <b>client-list</b> command retrieves a list of all VNC clients currently connected to wayvnc.</p>
<p><i>CLIENT-DISCONNECT</i></p>
<p>The <b>client-disconnect</b> command disconnects a single VNC client.</p>
<p>Parameters:</p>
<p><b>id</b></p>
<p>Required: The ID of the client to disconnect. This ID can be found from the <i>GET-CLIENTS</i> command or receipt of a <i>CLIENT-CONNECTED</i> event.</p>
<p><i>SET-DESKTOP-NAME</i></p>
<p>The <b>set-desktop-name</b> command changes the desktop name sent to new clients and updates the name for connected clients that support updating the desktop name.</p>
<p>Parameters:</p>
<p><b>desktop-name</b></p>
<p>Required: The desktop name.</p>
<p><i>OUTPUT-LIST</i></p>
<p>The <b>output-list</b> command retrieves a list of all outputs known to wayvnc and whether or not each one is currently being captured.</p>
<p><i>OUTPUT-CYCLE</i></p>
<p>For multi-output Wayland displays, the <b>output-cycle</b> command switches which output is actively captured by wayvnc. Running this once will switch to the next available output. If no more outputs are available, it cycles back to the first again.</p>
<p><i>OUTPUT-SET</i></p>
<p>For multi-output Wayland displays, the <b>output-set</b> command switches which output is actively captured by wayvnc by name.</p>
<p><b>output-name=name</b></p>
<p>Required: The name of the output to capture next.</p>
<p><i>VERSION</i></p>
<p>The <b>version</b> command queries the running wayvnc instance for its version information. Much like the <i>-V</i> option, the response data will contain the version numbers of wayvnc, as well as the versions of the neatvnc and aml components.</p>
<p><i>WAYVNC-EXIT</i></p>
<p>The <b>wayvnc-exit</b> command disconnects all clients and shuts down wayvnc.</p> <h3>IPC EVENTS</h3>
<p><i>CAPTURE_CHANGED</i></p>
<p>The <b>capture-changed</b> event is sent when the currently captured output changes.</p>
<p>Parameters:</p>
<p><b>output=...</b></p>
<p>The name of the output now being captured.</p>
<p><i>CLIENT-CONNECTED</i></p>
<p>The <b>client-connected</b> event is sent when a new VNC client connects to wayvnc.</p>
<p>Parameters:</p>
<p><b>id=...</b></p>
<p>A unique identifier for this client.</p>
<p><b>connection_count=...</b></p>
<p>The total number of connected VNC clients including this one.</p>
<p><b>address=...</b></p>
<p>The IP address of this client. May be null.</p>
<p><b>username=...</b></p>
<p>The username used to authenticate this client. May be null.</p>
<p><i>CLIENT-DISCONNECTED</i></p>
<p>The <b>client-disconnected</b> event is sent when a VNC client disconnects from wayvnc.</p>
<p>Parameters:</p>
<p><b>id=...</b></p>
<p>A unique identifier for this client.</p>
<p><b>connection_count=...</b></p>
<p>The total number of connected VNC clients not including this one.</p>
<p><b>address=...</b></p>
<p>The IP address of this client. May be null.</p>
<p><b>username=...</b></p>
<p>The username used to authenticate this client. May be null.</p> <h3>IPC MESSAGE FORMAT</h3>
<p>The <b>wayvncctl(1)</b> command line utility will construct properly-formatted json ipc messages, but any client will work. The client initiates the connection and sends one or more request objects, each of which will receive a corresponding response object.</p>
<p><b>Note</b>: This message format is unstable and may change substantially over the next few releases.</p>
<p><i>REQUEST</i></p>
<p>The general form of a json-ipc request message is:</p>
 <pre>{
	&quot;method&quot;: &quot;command-name&quot;,
	&quot;id&quot;: 123,
	&quot;params&quot;: {
		&quot;key1&quot;: &quot;value1&quot;,
		&quot;key2&quot;: &quot;value2&quot;,
	}
}</pre> <p>The <b>method</b> is the name of the command to be executed. Use the <b>help</b> method to query a list of all valid method names.</p>
<p>The <b>id</b> field is optional and may be any valid JSON number or string. If provided, the response to this request will contain the identical id value, which the client may use to coordinate multiple requests and responses.</p>
<p>The <b>params</b> object supplies optional parameters on a per-method basis, and may be omitted if empty.</p>
<p><i>RESPONSE</i></p>
 <pre>{
	&quot;id&quot;: 123,
	&quot;code&quot;: 0,
	&quot;data&quot;: {
		...
	}
}</pre> <p>If the request had an id, the response will have an identical value for <b>id</b>.</p>
<p>The numerical <b>code</b> provides an indication of how the request was handled. A value of <b>0</b> always signifies success. Any other value means failure, and varies depending on the method in question.</p>
<p>The <b>data</b> object contains method-specific return data. This may be structured data in response to a query, a simple error string in the case of a failed request, or it may be omitted entirely if the error code alone is sufficient.</p>
<p><i>EVENTS</i></p>
<p>Events are asynchronous messages sent from a server to all registered clients. The message format is identical to a <i>REQUEST</i>, but without an &quot;id&quot; field, and a client must not send a response.</p>
<p>Example event message:</p>
 <pre>{
	&quot;method&quot;: &quot;event-name&quot;,
	&quot;params&quot;: {
		&quot;key1&quot;: &quot;value1&quot;,
		&quot;key2&quot;: &quot;value2&quot;,
	}
}</pre> <p>In order to receive any events, a client must first register to receive them by sending an <i>event-receive</i> request IPC. Once the success response has been sent by the server, the client must expect that asynchronous event messages may be sent by the server at any time, even between a request and the associated response.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables have an effect on wayvnc:</p>
<p><i>WAYLAND_DISPLAY</i></p>
<p>Specifies the name of the Wayland display that the compositor to which wayvnc shall bind is running on.</p>
<p><i>XDG_CONFIG_HOME</i></p>
<p>Specifies the location of configuration files.</p>
<p><i>XDG_RUNTIME_DIR</i></p>
<p>Specifies the default location for the wayvncctl control socket.</p> <h2>FAQ</h2>
<p><b>Wayvnc complains that a protocol is not supported</b></p>

<p>The error might look like this:</p>
<pre>wl_registry@2: error 0: invalid version for global zxdg_output_manager_v1 (4): have 2, wanted 3
ERROR: ../src/main.c: 388: Screencopy protocol not supported by compositor. Exiting. Refer to FAQ section in man page.
ERROR: ../src/main.c: 1024: Failed to initialise wayland</pre> <p>This means that your Wayland compositor does not implement the screencopy protocol and wayvnc won't work with it. Screencopy is implemented by wlroots-based compositors such as Sway and Wayfire.</p> <p><b>How can I run wayvnc in headless mode/over an SSH session?</b></p>

<p>Set the environment variables <i>WLR_BACKENDS</i>=headless and <i>WLR_LIBINPUT_NO_DEVICES</i>=1 before starting the compositor, then run wayvnc as normal.</p>
<p><b>How can I pass my mod-key from Sway to the remote desktop session?</b></p>

<p>Create an almost empty mode in your sway config. Example:</p>
<pre>mode passthrough {
	bindsym $mod+Pause mode default
}
bindsym $mod+Pause mode passthrough</pre>
<p>This makes it so that when you press $mod+Pause, all keybindings, except the one to switch back, are disabled.</p>
<p><b>Not all symbols show up when I'm typing. What can I do to fix this?</b></p>

<p>Try setting the keyboard layout in wayvnc to the one that most closely matches the keyboard layout that you're using on the client side. An exact layout isn't needed, just one that has all the symbols that you use.</p>
<p><b>How do I enable the Compose key?</b></p>

<p>Set &quot;xkb_options=compose:menu&quot; in the config file. Any key that is not otherwise used will work. There just needs to be some key for wayvnc to match against.</p> <h2>AUTHORS</h2>
<p>Maintained by Andri Yngvason &lt;andri@yngvason.is&gt;. Up-to-date sources can be found at https://github.com/any1/wayvnc and bug reports or patches can be submitted to GitHub's issue tracker.</p> <h2>SEE ALSO</h2>
<p><b>wayvncctl(1)</b></p>
