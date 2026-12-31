---

title: "remote-viewer(1)"
name: "remote-viewer"
section: "1"
letter: "r"
url: "/docs/linux/man/1-remote-viewer/"
description: "remote-viewer – a simple remote desktop client"
---

<p>remote-viewer – a simple remote desktop client</p> <h2>SYNOPSIS</h2>
<pre><code>remote-viewer [OPTIONS] -- [URI]</code></pre><h2>DESCRIPTION</h2>
<p><b>remote-viewer</b> is a simple remote display client. The supported protocols are SPICE and VNC.</p>
<p>Starting remote-viewer without URI will open a simple dialog with an entry and a list of previously successfully accessed URI.</p>
<p>The URI can also point to a connection settings file, see the CONNECTION FILE section for a description of the format.</p>
<p>If URI is '-', then remote-viewer will read the standard input as a connection settings file and attempt to connect using it.</p>
<p>In some circumstances the viewer may need to grab the mouse pointer. The default key sequence for releasing the grab is &quot;Ctrl_L&quot;+&quot;Alt_L&quot;, however, this can be overridden using the &quot;--hotkeys&quot; argument documented below.</p> <h2>OPTIONS</h2>
<p>The following options are accepted when running &quot;remote-viewer&quot;:</p>
<dl> 
<dt>-h, --help</dt> 
<dd>Display command line help summary</dd> 
<dt>-V, --version</dt> 
<dd>Display program version number</dd> 
<dt>-v, --verbose</dt> 
<dd>Display information about the connection</dd> 
<dt>-z PCT, --zoom=PCT</dt> 
<dd>Zoom level of the display window in percentage. Range 10-400.</dd> 
<dt>-f, --full-screen</dt> 
<dd>Start with the windows maximized to fullscreen. <p>If supported, the remote display will be reconfigured to match the physical client monitor configuration, by enabling or disabling extra monitors as necessary. This is currently implemented by the Spice backend only and can be disabled by the &quot;--auto-resize&quot; arguemnt.</p> <p>To specify which client monitors are used in fullscreen mode, see the CONFIGURATION section below.</p> </dd> 
<dt>--auto-resize &lt;always|never&gt;</dt> 
<dd>Controls whether it is permitted to attempt to resize the remote framebuffer to match the local window size. This currently defaults to on, but note that not all servers will support this.</dd> 
<dt>-t TITLE, --title TITLE</dt> 
<dd>Set the window title to <b>TITLE</b></dd> 
<dt>-s, --shared</dt> 
<dd>Permitted a shared session with multiple clients</dd> 
<dt>--cursor auto|local</dt> 
<dd>Control how the mouse cursor is rendered. &quot;auto&quot; is the default behaviour, which will honour the behaviour requested by the remote server. This may involve the server remote rendering the cursor into the framebuffer, or sending the cursor details to the client to render. &quot;local&quot; overrides this default to request that the local desktop cursor is always rendered regardless of what the server requests. The latter is rarely needed, but can be used if the server has a bad configuration that results in its own cursor being hidden.</dd> 
<dt>--debug</dt> 
<dd>Print debugging information</dd> 
<dt>-H HOTKEYS, --hotkeys HOTKEYS</dt> 
<dd>Set global hotkey bindings. By default, keyboard shortcuts only work when the guest display widget does not have focus. Any actions specified in <b>HOTKEYS</b> will be effective even when the guest display widget has input focus. The format for <b>HOTKEYS</b> is &lt;action1&gt;=&lt;key1&gt;[+&lt;key2&gt;][,&lt;action2&gt;=&lt;key3&gt;[+&lt;key4&gt;]]. Key-names are case-insensitive. Valid actions are: toggle-fullscreen, release-cursor, zoom-in, zoom-out, zoom-reset, secure-attention, usb-device-reset, smartcard-insert and smartcard-remove. The &quot;secure-attention&quot; action sends a secure attention sequence (Ctrl+Alt+Del) to the guest. Examples:  <pre>  --hotkeys=toggle-fullscreen=shift+f11,release-cursor=shift+f12
  --hotkeys=release-cursor=ctrl+alt
    </pre> <p>Note that hotkeys for which no binding is given are disabled. Although the hotkeys specified here are handled by the client, it is still possible to send these key combinations to the guest via a menu item.</p> </dd> 
<dt>-K, --keymap</dt> 
<dd>Remap and/or block supplied keypresses to the host. All key identifiers are case-sensitive and follow the naming convention as defined in gdkkeysyms.h without the GDK_KEY_ prefix. <p>Running the application with --debug will display keypress symbols in the following way: <br/> &quot;Key pressed was keycode='0x63', gdk_keyname='c'&quot; <br/> &quot;Key pressed was keycode='0xffeb', gdk_keyname='Super_L'&quot;</p> <p>The format for supplying a keymap is: &lt;srcKeySym1&gt;=[&lt;destKeySym1&gt;][+&lt;destKeySym2][,&lt;srckeySym2&gt;=[&lt;destKeySym1]</p> <p>To block a keypress simply assign an empty parameter to the srcKeySym.</p> <p>Example: <br/> --keymap=Super_L=,Alt_L=,1=Shift_L+F1,2=Shift_L+F2</p> <p>This will block the Super_L (typically Windows Key) and ALT_L keypresses and remap key 1 to Shift F1, 2 to Shift F2.</p> </dd> 
<dt>-k, --kiosk</dt> 
<dd>Start in kiosk mode. In this mode, the application will start in fullscreen with minimal UI. It will prevent the user from quitting or performing any interaction outside of usage of the remote desktop session. <p>Note that it can't offer a complete secure solution by itself. Your kiosk system must have additional configuration and security settings to lock down the OS. In particular, you must configure or disable the window manager, limit the session capabilities, use some restart/watchdog mechanism, disable VT switching etc.</p> </dd> 
<dt>--kiosk-quit &lt;never|on-disconnect&gt;</dt> 
<dd>By default, when kiosk mode is enabled, virt-viewer will remain open when the connection to the remote server is terminated. By setting kiosk-quit option to &quot;on-disconnect&quot; value, virt-viewer will quit instead.</dd>
</dl> <h2>HOTKEY</h2>
<p>A key binding combination is described by a series of key strings separated by '+' that must be pressed together in order to activate the associated action.</p>
<p>It must be composed of modifiers (shift, ctrl or alt) and a non-modifier key. For example, &quot;shift+f11&quot;.</p> <h2>CONNECTION FILE</h2>
<p><b>remote-viewer</b> connection file is of INI file format, with a mandatory [virt-viewer] group and &quot;type&quot; key.</p> <h3>Example</h3>
<p>Opening a file with the following content will start remote-viewer in fullscreen and connect to the host &quot;betsiboka&quot; using the SPICE protocol:</p>

<pre> [virt-viewer]
 type=spice
 host=betsiboka
 port=5900
 fullscreen=1
</pre> <h3>Key list</h3>
<dl> 
<dt>&quot;version&quot; (string)</dt> 
<dd>If remote-viewer version number isn't greater or equal to the required version, an error is raised with the expected version. <p>The version format accepted is a list of integers separated by '.'. It can be followed by a dash '-' and an additional build number with the same format.</p> <p>Version comparison is done by comparing each integer from the list one by one. If any of the component is not a number, the version comparison will fail and consider that the 2 versions are considered to be the same.</p> </dd> 
<dt>&quot;versions&quot; (osid:version list)</dt> 
<dd>This is a list of osid:version couples separated by ';'. osid is an arbitrary string, version is a version number in the same format as in the 'version' field. A given couple indicates that remote-viewer builds matching the given 'osid' (fedora22, debian7, ...) must be at least version 'version'. For consistency, it's recommended to use libosinfo OS shortids as the osid.</dd> 
<dt>&quot;newer-version-url&quot; (string)</dt> 
<dd>If specified, this field is an URL which will be displayed to the user when a version check fails.</dd> 
<dt>&quot;type&quot; (string, mandatory)</dt> 
<dd>The session type, either &quot;spice&quot;, &quot;vnc&quot; or &quot;ovirt&quot;.</dd> 
<dt>&quot;unix-path&quot; (string)</dt> 
<dd>The server to connect to, using a Unix socket path. (supported with spice, since 8.0) <p>This option is incompatible with &quot;host&quot;, &quot;port&quot; and &quot;tls-port&quot;.</p> </dd> 
<dt>&quot;host&quot; (string)</dt> 
<dd>The server host to connect to.</dd> 
<dt>&quot;port&quot; (integer)</dt> 
<dd>The server port to connect to.</dd> 
<dt>&quot;tls-port&quot; (integer)</dt> 
<dd>The server TLS/SSL port to connect to.</dd> 
<dt>&quot;username&quot; (string)</dt> 
<dd>The username for the session authentication.</dd> 
<dt>&quot;password&quot; (string)</dt> 
<dd>The password for the session authentication.</dd> 
<dt>&quot;disable-channels&quot; (string list)</dt> 
<dd>The list of session channels to disable. <p>The current SPICE channels are: main, display, inputs, cursor, playback, record, smartcard, usbredir.</p> </dd> 
<dt>&quot;tls-ciphers&quot; (string)</dt> 
<dd>Set the cipher list to use for the secure connection, in textual OpenSSL cipher list format. (see <b>ciphers</b>(1))</dd> 
<dt>&quot;title&quot; (string)</dt> 
<dd>String to present in the window title.</dd> 
<dt>&quot;fullscreen&quot; (boolean)</dt> 
<dd>Opens the client windows in fullscreen.</dd> 
<dt>&quot;ca&quot; (string)</dt> 
<dd>CA certificate in PEM format (using &quot;\n&quot; to separate the lines). This will be used to verify the SSL certificate used for SPICE TLS sessions.</dd> 
<dt>&quot;host-subject&quot; (string)</dt> 
<dd>Verify the certificate subject matches with the given subject.</dd> 
<dt>&quot;toggle-fullscreen&quot; (hotkey string)</dt> 
<dd>Key binding for entering and leaving fullscreen mode. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;release-cursor&quot; (hotkey string)</dt> 
<dd>Key binding for releasing cursor grab. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;zoom-in&quot; (hotkey string)</dt> 
<dd>Key binding for zooming in and enlarging client window size. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;zoom-out&quot; (hotkey string)</dt> 
<dd>Key binding for zooming out and reducing client window size. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;zoom-reset&quot; (hotkey string)</dt> 
<dd>Key binding for reseting zoom and client window size. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;smartcard-insert&quot; (hotkey string)</dt> 
<dd>Key binding for inserting emulated smartcard. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;smartcard-remove&quot; (hotkey string)</dt> 
<dd>Key binding for removing emulated smartcard. (see HOTKEY for description of expected string)</dd> 
<dt>&quot;color-depth&quot; (integer)</dt> 
<dd>Set the color depth of the guest display (16 or 32).</dd> 
<dt>&quot;disable-effects&quot; (string list)</dt> 
<dd>A list of desktop effects to disable in the remote guest. <p>The effects that can be disabled with SPICE are: wallpaper, font-smooth, animation or all.</p> </dd> 
<dt>&quot;enable-smartcard&quot; (boolean)</dt> 
<dd>Set to 1 to enable client smartcard redirection.</dd> 
<dt>&quot;enable-usbredir&quot; (boolean)</dt> 
<dd>Set to 1 to enable client USB device redirection.</dd> 
<dt>&quot;enable-usb-autoshare&quot; (boolean)</dt> 
<dd>Set to 1 to enable client USB devices auto-sharing.</dd> 
<dt>&quot;usb-filter&quot; (string)</dt> 
<dd>Set a string specifying a filter to use to determine which USB devices to autoconnect when plugged in, a filter consists of one or more rules. Where each rule has the form of: <p>&quot;class,vendor,product,version,allow&quot;</p> <p>Use -1 for class/vendor/product/version to accept any value.</p> <p>And the rules themselves are concatenated like this:</p> <p>&quot;rule1|rule2|rule3&quot;</p> </dd> 
<dt>&quot;secure-channels&quot; (string list)</dt> 
<dd>The list of session channels to secure. <p>The current SPICE channels are: main, display, inputs, cursor, playback, record, smartcard, usbredir.</p> </dd> 
<dt>&quot;delete-this-file&quot; (boolean)</dt> 
<dd>Set to 1 for the client to remove this connection file (if it can't, it will fail silently)</dd> 
<dt>&quot;proxy&quot; (string)</dt> 
<dd>A proxy URL to tunnel the connection through. <p>At the time of writing this documentation, the only supported proxy method with Spice is HTTP CONNECT.</p> <p>For example, to tunnel connection through foobar host HTTP proxy on port 8080, use the value &quot;http://foobar:8080&quot;.</p> </dd>
</dl> <h3>oVirt Support</h3>
<p>The connection file can also carry some oVirt-specific options when oVirt support is compiled in. These options are used to interact with oVirt REST API. This is currently only used in order to show a menu allowing to change the CD image being used by the virtual machine from remote-viewer user interface. These options go in an optional [ovirt] group.</p>
<dl> 
<dt>&quot;host&quot; (string, mandatory)</dt> 
<dd>The oVirt instance to connect to. This corresponds to the hostname one would connect to access the oVirt user or admin portal.</dd> 
<dt>&quot;vm-guid&quot; (string, mandatory)</dt> 
<dd>GUID of the oVirt virtual machine to connect to.</dd> 
<dt>&quot;jsessionid&quot; (string)</dt> 
<dd>Value to set the 'jsessionid' cookie to. With oVirt 3.6, setting this authentication cookie to a valid value will allow to interact with the oVirt REST API without being asked for credentials.</dd> 
<dt>&quot;sso-token&quot; (string)</dt> 
<dd>Value to set the 'Authorization' header to. With oVirt 4.0 or newer, setting this authentication header to a valid value will allow to interact with the oVirt REST API without being asked for credentials.</dd> 
<dt>&quot;ca&quot; (string)</dt> 
<dd>CA certificate in PEM format (using &quot;\n&quot; to separate the lines). This will be used to validate the certificate used for the oVirt REST https session remote-viewer will establish.</dd>
</dl> <h2>CONFIGURATION</h2>
<p>A small number of configuration options can be controlled by editing the settings file located in the user configuration directory:</p>

<pre>    &lt;USER-CONFIG-DIR&gt;/virt-viewer/settings
</pre>
<p>This file is a text file in INI format, with application options in the [virt-viewer] group and per-guest options in a group identified by the guest's UUID. The application options should not be edited manually. There is also a special [fallback] group which specifies options for all guests that don't have an explicit group.</p>
<p>For each guest, the initial fullscreen monitor configuration can be specified by using the <b>monitor-mapping</b> key. This configuration only takes effect when the -f/--full-screen option is specified.</p>
<p>The value of this key is a list of mappings between a guest display and a client monitor. Each mapping is separated by a semicolon character, and the mappings have the format &lt;GUEST-DISPLAY-ID&gt;:&lt;CLIENT-MONITOR-ID&gt;.</p>
<p>For example, to map guest displays 1 and 2 to client monitors 2 and 3 for the guest with a UUID of e4591275-d9d3-4a44-a18b-ef2fbc8ac3e2, use:</p>

<pre>    [e4591275-d9d3-4a44-a18b-ef2fbc8ac3e2]
    monitor-mapping=1:2;2:3
</pre>
<p>The monitor-mapping must contain ids of all displays from 1 to the last desired display id, e.g. &quot;monitor-mapping=3:3&quot; is invalid because mappings for displays 1 and 2 are not specified.</p>
<p>Configuration key <b>share-clipboard</b> contains a boolean value. If it's &quot;true&quot;, then clipboard is shared with guests if clipboard sharing is supported by used protocol.</p> <h2>EXAMPLES</h2>
<p>To connect to SPICE server on host &quot;makai&quot; with port 5900</p>

<pre>   remote-viewer spice://makai:5900
</pre>
<p>To connect to VNC server on host &quot;tsingy&quot; with port 5900</p>

<pre>   remote-viewer vnc://tsingy:5900
</pre>
<p>To connect to a virtual machine named &quot;toliara&quot; on an oVirt server at example.org</p>

<pre>   remote-viewer ovirt://[username@]example.org/toliara
</pre> <h2>BUGS</h2>
<p>Report bugs to https://gitlab.com/virt-viewer/virt-viewer/-/issues</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2012-2020 Red Hat, Inc., and various contributors. This is free software. You may redistribute copies of it under the terms of the GNU General Public License &quot;https://www.gnu.org/licenses/gpl-2.0.html&quot;. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>&quot;<a href="/docs/linux/man/1-virt-viewer/">virt-viewer</a>(1)&quot;, &quot;<a href="/docs/linux/man/1-spice-client/">spice-client</a>(1)&quot;, the project website &quot;http://gitlab.com/virt-viewer/virt-viewer&quot;</p>
