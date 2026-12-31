---

title: "xfreerdp(1)"
name: "xfreerdp"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfreerdp/"
description: "xfreerdp – FreeRDP X11 client"
---

<p>xfreerdp – FreeRDP X11 client</p> <h2>SYNOPSIS</h2>
<pre><code>xfreerdp [file] [options] [/v:server[:port]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xfreerdp</b> is an X11 Remote Desktop Protocol (RDP) client which is part of the FreeRDP project. An RDP server is built-in to many editions of Windows. Alternative servers included ogon, gnome-remote-desktop, xrdp and VRDP (VirtualBox).</p> <h2>X11 SPECIFIC OPTIONS</h2>
<p><b>+defer-alt</b></p>
<p>Defer Alt key down until another key is pressed. When enabled, Alt-Tab will not activate the remote application menu. Useful when used together with -grab-keyboard (default: off)</p> <h2>OPTIONS</h2>
<p><b>/a</b>:<i>addin</i>[,<i>options</i>], <b>/addin</b>:<i>addin</i>[,<i>options</i>]</p>
<p>Addin</p>
<p><b>/azure</b>:[tenantid:<i>id</i>],[use-tenantid[:[on|off]],[ad:<i>url</i>][avd-access:<i>format string</i>],[avd-token:<i>format string</i>],[avd-scope:<i>format string</i>],[user-agent:<i>string</i>],[auth-helper:<i>path|autodetect</i>]</p>
<p>AzureAD options</p>
<p><b>/action-script</b>:<i>file-name</i></p>
<p>Action script (default:~/.config/freerdp/action.sh)</p>
<p><b>/admin</b>, <b>/console</b></p>
<p>Admin (or console) session</p>
<p><b>+aero</b></p>
<p>desktop composition (default:off)</p>
<p><b>/app</b>:program:[<i>path</i>|<i>||alias</i>],cmd:<i>command</i>,file:<i>filename</i>,guid:<i>guid</i>,icon:<i>filename</i>,name:<i>name</i>,workdir:<i>directory</i>,hidef:[on|off]</p>
<p>Remote application program</p>
<p><b>/assistance</b>:<i>password</i></p>
<p>Remote assistance password</p>
<p><b>/auto-request-control</b>:</p>
<p>Automatically request remote assistance input control</p>
<p><b>+async-channels</b></p>
<p>Asynchronous channels (experimental) (default:off)</p>
<p><b>+async-update</b></p>
<p>Asynchronous update (default:off)</p>
<p><b>/audio-mode</b>:[[none|2]|[server|1]|[redirect|0]]</p>
<p>Audio output mode</p>
<p><b>+auth-only</b></p>
<p>Authenticate only (default:off)</p>
<p><b>/auth-pkg-list</b>:[[none],]<i>!ntlm,kerberos,!u2u</i></p>
<p>Authentication package filter (comma-separated list, use '!' to disable). By default all methods are enabled. Use explicit 'none' as first argument to disable all methods, selectively enabling only the ones following.</p>
<p><b>-authentication</b></p>
<p>Authentication (experimental) (default:on)</p>
<p><b>+auto-reconnect</b></p>
<p>Automatic reconnection (default:off)</p>
<p><b>/auto-reconnect-max-retries</b>:<i>retries</i></p>
<p>Automatic reconnection maximum retries, 0 for unlimited [0,1000]</p>
<p><b>/bpp</b>:<i>depth</i></p>
<p>Session bpp (color depth) (default:16)</p>
<p><b>/buildconfig</b></p>
<p>Print the build configuration</p>
<p><b>/cache</b>:[bitmap[:on|off],codec[:rfx|nsc],glyph[:on|off],offscreen[:on|off],persist,persist-file:<i>filename</i>]</p>

<p><b>/cert</b>:[deny,ignore,name:<i>name</i>,tofu,fingerprint:<i>hash</i>:<i>hash as hex</i>[,fingerprint:<i>hash</i>:<i>another hash</i>]]</p>
<p>Certificate accept options. Use with care!
<br/> * deny ... Automatically abort connection if the certificate does not match, no user interaction.
<br/> * ignore ... Ignore the certificate checks altogether (overrules all other options)
<br/> * name ... Use the alternate &lt;name&gt; instead of the certificate subject to match locally stored certificates
<br/> * tofu ... Accept certificate unconditionally on first connect and deny on subsequent connections if the certificate does not match
<br/> * fingerprints ... A list of certificate hashes that are accepted unconditionally for a connection</p>
<p><b>/client-build-number</b>:<i>number</i></p>
<p>Client Build Number sent to server (influences smartcard behaviour, see [MS-RDPESC])</p>
<p><b>/client-hostname</b>:<i>name</i></p>
<p>Client Hostname to send to server</p>
<p><b>/clipboard</b>:[[use-selection:<i>atom</i>],[direction-to:[all|local|remote|off]],[files-to[:all|local|remote|off]]]</p>
<p>Redirect clipboard:
<br/> * use-selection:&lt;atom&gt; ... (X11) Specify which X selection to access. Default is CLIPBOARD. PRIMARY is the X-style middle-click selection.
<br/> * direction-to:[all|local|remote|off] control enabled clipboard direction
<br/> * files-to:[all|local|remote|off] control enabled file clipboard direction (default:on)</p>
<p><b>-compression</b>, <b>-z</b></p>
<p>compression (default:on)</p>
<p><b>/compression-level</b>:<i>level</i></p>
<p>Compression level (0,1,2)</p>
<p><b>+credentials-delegation</b></p>
<p>credentials delegation (default:off)</p>
<p><b>/d</b>:<i>domain</i></p>
<p>Domain</p>
<p><b>-decorations</b></p>
<p>Window decorations (default:on)</p>
<p><b>/disp</b></p>
<p>Display control</p>
<p><b>/drive</b>:<i>name</i>,<i>path</i></p>
<p>Redirect directory &lt;path&gt; as named share &lt;name&gt;. Hotplug support is enabled with /drive:hotplug,*. This argument provides the same function as &quot;Drives that I plug in later&quot; option in MSTSC.</p>
<p><b>+drives</b></p>
<p>Redirect all mount points as shares (default:off)</p>
<p><b>/dump</b>:<i>record|replay</i>,file:<i>file</i>[,nodelay]</p>
<p>record or replay dump</p>
<p><b>/dvc</b>:<i>channel</i>[,<i>options</i>]</p>
<p>Dynamic virtual channel</p>
<p><b>+dynamic-resolution</b></p>
<p>Send resolution updates when the window is resized (default:off)</p>
<p><b>/echo</b>, <b>/echo</b></p>
<p>Echo channel</p>
<p><b>-encryption</b></p>
<p>Encryption (experimental) (default:on)</p>
<p><b>/encryption-methods</b>:[40,][56,][128,][FIPS]</p>
<p>RDP standard security encryption methods</p>
<p><b>/endpointfedauth</b>:<i>token</i></p>
<p>Endpoint FedAuth token for Hyper-V VM console-connect scenarios</p>
<p><b>/f</b></p>
<p>Fullscreen mode (&lt;Ctrl&gt;+&lt;Alt&gt;+&lt;Enter&gt; toggles fullscreen)</p>
<p><b>+fipsmode</b></p>
<p>FIPS mode (default:off)</p>
<p><b>/floatbar</b>[:sticky:[on|off],default:[visible|hidden],show:[always|fullscreen|window],position:[left|center|right]]</p>
<p>floatbar is disabled by default (when enabled defaults to sticky, centered, in fullscreen mode)</p>
<p><b>-fonts</b></p>
<p>smooth fonts (ClearType) (default:on)</p>
<p><b>+force-console-callbacks</b></p>
<p>Use default callbacks (console) for certificate/credential/... (default:off)</p>
<p><b>/frame-ack</b>:<i>number</i></p>
<p>Number of frame acknowledgement</p>
<p><b>/args-from</b>:file:<i>file</i>|stdin|fd:<i>number</i>|env:<i>name</i></p>
<p>Read command line from a file, stdin or file descriptor. This argument can not be combined with any other. Provide one argument per line.</p>
<p><b>/from-stdin</b>[:force]</p>
<p>Read credentials from stdin. With &lt;force&gt; the prompt is done before connection, otherwise on server request.</p>
<p><b>/gateway</b>:g:<i>gateway</i>[:<i>port</i>],u:<i>user</i>,d:<i>domain</i>,p:<i>password</i>,usage-method:[direct|detect],access-token:<i>token</i>,type:[rpc|http[,no-websockets][,extauth-sspi-ntlm]|auto[,no-websockets][,extauth-sspi-ntlm]]|arm,url:<i>wss://url</i>,bearer:<i>oauth2-bearer-token</i>,timeout:<i>1-600000 ms</i>, <b>/gw</b>:g:<i>gateway</i>[:<i>port</i>],u:<i>user</i>,d:<i>domain</i>,p:<i>password</i>,usage-method:[direct|detect],access-token:<i>token</i>,type:[rpc|http[,no-websockets][,extauth-sspi-ntlm]|auto[,no-websockets][,extauth-sspi-ntlm]]|arm,url:<i>wss://url</i>,bearer:<i>oauth2-bearer-token</i>,timeout:<i>1-600000 ms</i></p>
<p>Gateway Hostname</p>
<p><b>/gdi</b>:sw|hw</p>
<p>GDI rendering</p>
<p><b>/geometry</b></p>
<p>Geometry tracking channel</p>
<p><b>+gestures</b></p>
<p>Consume multitouch input locally (default:off)</p>
<p><b>/gfx</b>[:[progressive[:on|off]|RFX[:on|off]|AVC420[:on|off]AVC444[:on|off]],mask:<i>value</i>,small-cache[:on|off],thin-client[:on|off],progressive[:on|off]]]</p>
<p>RDP8 graphics pipeline</p>
<p><b>-grab-keyboard</b></p>
<p>Grab keyboard focus, forward all keys to remote (default:on)</p>
<p><b>-grab-mouse</b></p>
<p>Grab mouse focus, forward all events to remote (default:on)</p>
<p><b>/h</b>:<i>height</i></p>
<p>Height (default:768)</p>
<p><b>-heartbeat</b></p>
<p>Support heartbeat PDUs (default:on)</p>
<p><b>/help</b>, <b>/?</b></p>
<p>Print help</p>
<p><b>+home-drive</b></p>
<p>Redirect user home as share (default:off)</p>
<p><b>/ipv4</b>[:[:force]], <b>/4</b>[:[:force]]</p>
<p>Prefer IPv4 A record over IPv6 AAAA record</p>
<p><b>/ipv6</b>[:[:force]], <b>/6</b>[:[:force]]</p>
<p>Prefer IPv6 AAAA record over IPv4 A record</p>
<p><b>/jpeg</b></p>
<p>JPEG codec support</p>
<p><b>/jpeg-quality</b>:<i>percentage</i></p>
<p>JPEG quality</p>
<p><b>/kbd</b>:[layout:[0x<i>id</i>|<i>name</i>],lang:<i>0x</i><i>id</i>,fn-key:<i>value</i>,type:<i>value</i>,subtype:<i>value</i>,unicode[:on|off],remap:<i>key1</i>=<i>value1</i>,remap:<i>key2</i>=<i>value2</i>,pipe:<i>filename</i>]</p>
<p>Keyboard related options:
<br/> * layout: set the keybouard layout announced to the server
<br/> * lang: set the keyboard language identifier sent to the server
<br/> * fn-key: Function key value
<br/> * remap: RDP scancode to another one. Use /list:kbd-scancode to get the mapping. Example: To switch 'a' and 's' on a US keyboard: /kbd:remap:0x1e=0x1f,remap:0x1f=0x1e
<br/> * pipe: Name of a named pipe that can be used to type text into the RDP session</p> <p><b>/kerberos</b>:[kdc-url:<i>url</i>,lifetime:<i>time</i>,start-time:<i>time</i>,renewable-lifetime:<i>time</i>,cache:<i>path</i>,armor:<i>path</i>,pkinit-anchors:<i>path</i>,pkcs11-module:<i>name</i>]</p>
<p>Kerberos options</p>
<p><b>/load-balance-info</b>:<i>info-string</i></p>
<p>Load balance info</p>
<p><b>/list</b>:[kbd|kbd-scancode|kbd-lang[:<i>value</i>]|smartcard[:[pkinit-anchors:<i>path</i>][,pkcs11-module:<i>name</i>]]|monitor|tune|timezones]</p>
<p>List available options for subcommand (default:List available options for subcommand)</p>
<p><b>/log-filters</b>:<i>tag</i>:<i>level</i>[,<i>tag</i>:<i>level</i>[,...]]</p>
<p>Set logger filters, see <a href="/docs/linux/man/7-wlog/">wLog</a>(7) for details</p>
<p><b>/log-level</b>:[OFF|FATAL|ERROR|WARN|INFO|DEBUG|TRACE]</p>
<p>Set the default log level, see <a href="/docs/linux/man/7-wlog/">wLog</a>(7) for details</p>
<p><b>/max-fast-path-size</b>:<i>size</i></p>
<p>Specify maximum fast-path update size</p>
<p><b>/max-loop-time</b>:<i>time</i></p>
<p>Specify maximum time in milliseconds spend treating packets</p>
<p><b>+menu-anims</b></p>
<p>menu animations (default:off)</p>
<p><b>/microphone</b>[:[sys:<i>sys</i>,][dev:<i>dev</i>,][format:<i>format</i>,][rate:<i>rate</i>,][channel:<i>channel</i>]], <b>/mic</b>[:[sys:<i>sys</i>,][dev:<i>dev</i>,][format:<i>format</i>,][rate:<i>rate</i>,][channel:<i>channel</i>]]</p>
<p>Audio input (microphone)</p>
<p><b>/monitors</b>:<i>id</i>[,<i>id</i>[,...]]</p>
<p>[experimental] Select monitors to use (only effective in fullscreen or multimonitor mode)</p>
<p><b>-mouse-motion</b></p>
<p>Send mouse motion events (default:on)</p>
<p><b>+mouse-relative</b></p>
<p>Send mouse motion with relative addressing (default:off)</p>
<p><b>/mouse</b>:[relative:[on|off],grab:[on|off]]</p>
<p>Mouse related options:
<br/> * relative: send relative mouse movements if supported by server
<br/> * grab: grab the mouse if within the window</p>
<p><b>/multimon</b>:on|off|force</p>
<p>Use multiple monitors (default:off)</p>
<p><b>+multitouch</b></p>
<p>Redirect multitouch input (default:off)</p>
<p><b>-multitransport</b></p>
<p>Support multitransport protocol (default:on)</p>
<p><b>-nego</b></p>
<p>protocol security negotiation (default:on)</p>
<p><b>/network</b>:[invalid|modem|broadband|broadband-low|broadband-high|wan|lan|auto]</p>
<p>Network connection type</p>
<p><b>/nsc</b>, <b>/nscodec</b></p>
<p>NSCodec support</p>
<p><b>/orientation</b>:[0|90|180|270]</p>
<p>Orientation of display in degrees</p>
<p><b>+old-license</b></p>
<p>Use the old license workflow (no CAL and hwId set to 0) (default:off)</p>
<p><b>/p</b>[:<i>password</i>]</p>
<p>Password. Pass /p without arguments to silences interactive password prompts if no credentials are required for the connection.</p>
<p><b>/parallel</b>[:<i>name</i>[,<i>path</i>]]</p>
<p>Redirect parallel device</p>
<p><b>/parent-window</b>:<i>window-id</i></p>
<p>Parent window id</p>
<p><b>/pcb</b>:<i>blob</i></p>
<p>Preconnection Blob</p>
<p><b>/pcid</b>:<i>id</i></p>
<p>Preconnection Id</p>
<p><b>/pheight</b>:<i>height</i></p>
<p>Physical height of display (in millimeters)</p>
<p><b>/play-rfx</b>:<i>pcap-file</i></p>
<p>Replay rfx pcap file</p>
<p><b>/port</b>:<i>number</i></p>
<p>Server port</p>
<p><b>-suppress-output</b></p>
<p>suppress output when minimized (default:on)</p>
<p><b>+print-reconnect-cookie</b></p>
<p>Print base64 reconnect cookie after connecting (default:off)</p>
<p><b>/printer</b>[:<i>name</i>[,<i>driver</i>[,default]]]</p>
<p>Redirect printer device</p>
<p><b>/proxy</b>:[ignore|[<i>proto</i>://][<i>user</i>:<i>password</i>@]<i>host</i>[:<i>port</i>]]</p>
<p>Proxy settings: override env. var (see also environment variable below). Protocol &quot;socks5&quot; should be given explicitly where &quot;http&quot; is default.</p>
<p><b>/pth</b>:<i>password-hash</i>, <b>/pass-the-hash</b>:<i>password-hash</i></p>
<p>Pass the hash (restricted admin mode)</p>
<p><b>/pwidth</b>:<i>width</i></p>
<p>Physical width of display (in millimeters)</p>
<p><b>/rdp2tcp</b>:<i>executable path[:arg...]</i></p>
<p>TCP redirection</p>
<p><b>/reconnect-cookie</b>:<i>base64-cookie</i></p>
<p>Pass base64 reconnect cookie to the connection</p>
<p><b>/redirect-prefer</b>:<i>FQDN|IP|NETBIOS</i>,[...]</p>
<p>Override the preferred redirection order</p>
<p><b>/relax-order-checks</b>, <b>/relax-order-checks</b></p>
<p>Do not check if a RDP order was announced during capability exchange, only use when connecting to a buggy server</p>
<p><b>/restricted-admin</b>, <b>/restrictedAdmin</b></p>
<p>Restricted admin mode</p>
<p><b>/remoteGuard</b>, <b>/remoteGuard</b></p>
<p>Remote guard credentials</p>
<p><b>/rfx</b></p>
<p>RemoteFX</p>
<p><b>/rfx-mode</b>:[image|video]</p>
<p>RemoteFX mode</p>
<p><b>/scale</b>:[100|140|180]</p>
<p>Scaling factor of the display (default:100)</p>
<p><b>/scale-desktop</b>:<i>percentage</i></p>
<p>Scaling factor for desktop applications (value between 100 and 500) (default:100)</p>
<p><b>/scale-device</b>:100|140|180</p>
<p>Scaling factor for app store applications (default:100)</p>
<p><b>/sec</b>:rdp[:[on|off]]|tls[:[on|off]]|nla[:[on|off]]|ext[:[on|off]]|aad[:[on|off]]</p>
<p>Force specific protocol security. e.g. /sec:nla enables NLA and disables all others, while /sec:nla:[on|off] just toggles NLA</p>
<p><b>/serial</b>[:<i>name</i>[,<i>path</i>[,<i>driver</i>[,permissive]]]], <b>/tty</b>[:<i>name</i>[,<i>path</i>[,<i>driver</i>[,permissive]]]]</p>
<p>Redirect serial device</p>
<p><b>/server-name</b>:<i>name</i></p>
<p>User-specified server name to use for validation (TLS, Kerberos)</p>
<p><b>/shell</b>:<i>shell</i></p>
<p>Alternate shell</p>
<p><b>/shell-dir</b>:<i>dir</i></p>
<p>Shell working directory</p>
<p><b>/size</b>:<i>width</i>x<i>height</i> or <i>percent</i>%[wh]</p>
<p>Screen size (default:1024x768)</p>
<p><b>/smart-sizing</b>:<i>width</i>x<i>height</i>|on|off</p>
<p>Scale remote desktop to window size (default:off)</p>
<p><b>/smartcard</b>[:<i>str</i>[,<i>str</i>...]]</p>
<p>Redirect the smartcard devices containing any of the &lt;str&gt; in their names.</p>
<p><b>/smartcard-logon</b>[:[[cert:<i>path</i>|cert:<i>base64(PEM)</i>],[key:<i>path</i>|key:<i>base64(PEM)</i>],pin:<i>pin</i>,csp:<i>csp name</i>,reader:<i>reader</i>,card:<i>card</i>]]</p>
<p>Activates Smartcard (optional certificate) Logon authentication.</p>
<p><b>/sound</b>[:[sys:<i>sys</i>,][dev:<i>dev</i>,][format:<i>format</i>,][rate:<i>rate</i>,][channel:<i>channel</i>,][latency:<i>latency</i>,][quality:<i>quality</i>]], <b>/audio</b>[:[sys:<i>sys</i>,][dev:<i>dev</i>,][format:<i>format</i>,][rate:<i>rate</i>,][channel:<i>channel</i>,][latency:<i>latency</i>,][quality:<i>quality</i>]]</p>
<p>Audio output (sound). &lt;format&gt; is a format tag (e.g. 0x704F) or its WAVE_FORMAT_ name with or without the prefix (e.g. opus, pcm, alaw, aac_ms)</p>
<p><b>/span</b></p>
<p>Span screen over multiple monitors</p>
<p><b>/spn-class</b>:<i>service-class</i></p>
<p>SPN authentication service class</p>
<p><b>/ssh-agent</b>, <b>/ssh-agent</b></p>
<p>SSH Agent forwarding channel</p>
<p><b>/sspi-module</b>:<i>SSPI module path</i></p>
<p>SSPI shared library module file path</p>
<p><b>/winscard-module</b>:<i>WinSCard module path</i></p>
<p>WinSCard shared library module file path</p>
<p><b>/disable-output</b></p>
<p>Deactivate all graphics decoding in the client session. Useful for load tests with many simultaneous connections</p>
<p><b>/t</b>:<i>title</i>, <b>/title</b>:<i>title</i></p>
<p>Window title</p>
<p><b>-themes</b></p>
<p>themes (default:on)</p>
<p><b>/timeout</b>:<i>time in ms</i>, <b>/timeout</b>:<i>time in ms</i></p>
<p>Advanced setting for high latency links: Adjust connection timeout, use if you encounter timeout failures with your connection (default:9000)</p>
<p><b>/timezone</b>:<i>windows timezone</i></p>
<p>Use supplied windows timezone for connection (requires server support), see /list:timezones for allowed values</p>
<p><b>/tls</b>:[ciphers|seclevel|secrets-file|enforce]</p>
<p>TLS configuration options: * ciphers:[netmon|ma|&lt;cipher names&gt;]
<br/> * seclevel:&lt;level&gt;, default: 1, range: [0-5] Override the default TLS security level, might be required for older target servers. Details at https://docs.openssl.org/3.0/man3/SSL_CTX_set_security_level/
<br/> * secrets-file:&lt;filename&gt;
<br/> * enforce[:[ssl3|1.0|1.1|1.2|1.3]] Force use of SSL/TLS version for a connection. Some servers have a buggy TLS version negotiation and might fail without this. Defaults to TLS 1.2 if no argument is supplied. Use 1.0 for windows 7</p>
<p><b>-toggle-fullscreen</b></p>
<p>Alt+Ctrl+Enter to toggle fullscreen (default:on)</p>
<p><b>/tune</b>:<i>setting:value</i>,<i>setting:value</i></p>
<p>[experimental] directly manipulate freerdp settings, use with extreme caution! (default:)</p>
<p><b>/u</b>:[[<i>domain</i>]<i>user</i>|<i>user</i>[@<i>domain</i>]]</p>
<p>Username</p>
<p><b>+unmap-buttons</b></p>
<p>Let server see real physical pointer button (default:off)</p>
<p><b>/usb</b>:[dbg,][id:<i>vid</i>:<i>pid</i>#...,][addr:<i>bus</i>:<i>addr</i>#...,][auto,][filter:<i>class</i>#...|none]</p>
<p>Redirect USB device</p>
<p><b>/v</b>:<i>server</i>[:port]</p>
<p>Server hostname|URL|IPv4|IPv6 or vsock://&lt;number&gt; or /some/path/to/pipe or |:1234 to pass a TCP socket to use</p>
<p><b>/vc</b>:<i>channel</i>[,<i>options</i>]</p>
<p>Static virtual channel</p>
<p><b>/version</b></p>
<p>Print version</p>
<p><b>/video</b></p>
<p>Video optimized remoting channel</p>
<p><b>/prevent-session-lock</b>[:<i>time in sec</i>]</p>
<p>Prevent session locking by injecting fake mouse motion events to the server when the connection is idle (default interval: 180 seconds)</p>
<p><b>/vmconnect</b>[:<i>vmid</i>]</p>
<p>Hyper-V console (use port 2179, disable negotiation)</p>
<p><b>/w</b>:<i>width</i></p>
<p>Width (default:1024)</p>
<p><b>-wallpaper</b></p>
<p>wallpaper (default:on)</p>
<p><b>+window-drag</b></p>
<p>full window drag (default:off)</p>
<p><b>/window-position</b>:<i>xpos</i>x<i>ypos</i></p>
<p>window position</p>
<p><b>/wm-class</b>:<i>class-name</i></p>
<p>Set the WM_CLASS hint for the window instance</p>
<p><b>/workarea</b></p>
<p>Use available work area</p> <h2>KEYBOARD SHORTCUTS</h2>
<p>&lt;Right CTRL&gt;</p>
<p>releases keyboard and mouse grab.
<br/>
If keyboard is grabbed the local system shortcuts do no longer work and are sent to the remote system.
<br/>
If the Mouse is grabbed (optional) local gesture detection does not work and the mouse might not be able to leave the RDP window. Mouse events are not altered.</p>
<p>&lt;CTRL&gt;+&lt;ALT&gt;+&lt;Return&gt;</p>
<p>toggles fullscreen state of the application</p>
<p>&lt;CTRL&gt;+&lt;ALT&gt;+&lt;m&gt;</p>
<p>Minimizes the application</p>
<p>&lt;CTRL&gt;+&lt;ALT&gt;+c</p>
<p>toggles remote control in a remote assistance session</p>
<p>&lt;CTRL&gt;+&lt;ALT&gt;+&lt;d&gt;</p>
<p>Disconnect the session and terminate application</p>
<p>Action Script</p>
<p>executes a predefined script on key press. Should the script not exist it is ignored. Scripts can be provided at the default location <i>$XDG_CONFIG_HOME/freerdp/action.sh</i> or as command line argument <i>/action:script:&lt;path&gt;</i>. The script will receive the current key combination as argument. The output of the script is parsed for <i>key-local</i> which tells that the script used the key combination, otherwise the combination is forwarded to the remote.</p> <h2>ENVIRONMENT VARIABLES</h2>
<p>wlog environment variables</p>
<p>xfreerdp uses wLog as its log facility, you can refer to the corresponding man page (<a href="/docs/linux/man/7-wlog/">wlog</a>(7)) for more information. Arguments passed via the <i>/log-level</i> or <i>/log-filters</i> have precedence over the environment variables.
</p>
<p>freerdp environment variables</p>
<p>Various configurations of the core library can be configured with environment variables as well. Consult (freerdp(7)) for more information.</p>

<p>FREERDP_ASKPASS</p>
<p>Set a program to ask for passwords similar to <i>SSH_ASKPASS</i></p> <h2>GLOBAL CONFIGURATION (client common)</h2>
<p>Format and Location:</p>
<p>The configuration files are stored in global system configuration.</p><p>The common certificate settings location is <i>/etc/FreeRDP/certificates.json</i></p>
<p>File format is JSON</p> <p>Supported options:</p> <p><i>deny</i></p> 
<p><i>JSON boolean</i></p><p>Deny the certificate if the check against system SSL store was not successful</p> <p><i>ignore</i></p> 
<p><i>JSON boolean</i></p><p>Ignore certificate failures, just ignore the certificate</p> <p><i>deny-userconfig</i></p> 
<p><i>JSON boolean</i></p><p>If the checks in the global configuration do not accept the certificate do not ask the user</p> <p><i>certificate-db</i></p> <p><i>JSON array</i></p>
<p>An array of <i>JSON objects</i> with:</p><p><i>type</i></p>
<p><i>JSON string</i></p><p>a string identifying the hash algorithm used, e.g. <i>sha256</i></p>

 <p><i>hash</i></p>
<p><i>JSON string</i></p><p>a string of hex integer values representing the certificate hash, e.g. <i>0123456789abcdef</i></p> <h2>GLOBAL CONFIGURATION (X11 client)</h2>
<p>The X11 client configuration location is <i>/etc/FreeRDP/xfreerdp.json</i></p>
<p>File format is JSON <br/>
</p>
<p>Supported options:</p> <p><i>isActionScriptAllowed</i></p> 
<p><i>JSON boolean</i></p><p>Allow or block action scripts. Default (if option is not set) is to allow action scripts.</p> <h2>EXAMPLES</h2>  <pre>#!/bin/bash
# we got a key combination
if [ &quot;$1&quot; = &quot;key&quot; ];
then
	# we only got one argument 'key'
	# list all supported combinations with echo
	if [ $# -eq 1 ];
	then
		echo &quot;ctrl+alt+f1&quot;
		echo &quot;ctrl+alt+f2&quot;
	else
		# We want the action for a single combination
		# use 'key-local' to not forward to RDP session
		if [ &quot;$2&quot; = &quot;ctrl+alt+f1&quot; ];
		then
			echo &quot;key-local&quot;
		fi
		if [ &quot;$2&quot; = &quot;ctrl+alt+f2&quot; ];
		then
				echo &quot;/usr/local/bin/somescript.sh&quot;
		fi
	fi
fi
if [ &quot;$1&quot; = &quot;xevent&quot; ];
	then
		if [ $# -eq 1 ];
		then
			echo &quot;FocusIn&quot;
			echo &quot;SelectionClear&quot;
		else
			if [ &quot;$2&quot; = &quot;SelectionNotify&quot; ];
			then
				echo &quot;/usr/local/bin/someprogram&quot;
			fi
		fi
	fi</pre>
<p>Example action script for key events, listing <i>ctrl+alt+f1</i> to be handled by local window manager and <i>ctrl+alt+f2</i> executing a script</p><p>The return value of the program determines if the key is handled locally or remotely (0 for local, &gt; 0 for remote, &lt; 0 for errors)</p> <p><b>xfreerdp connection.rdp /p:Pwd123! /f</b></p>
<p>Connect in fullscreen mode using a stored configuration <i>connection.rdp</i> and the password <i>Pwd123!</i></p>
<p><b>xfreerdp /u:USER /size:50%h /v:rdp.contoso.com</b></p>
<p>Connect to host <i>rdp.contoso.com</i> with user <i>USER</i> and a size of <i>50 percent of the height</i>. If width (w) is set instead of height (h) like /size:50%w. 50 percent of the width is used.</p>
<p><b>xfreerdp /u:CONTOSO\\JohnDoe /p:Pwd123! /v:rdp.contoso.com</b></p>
<p>Connect to host <i>rdp.contoso.com</i> with user <i>CONTOSO\\JohnDoe</i> and password <i>Pwd123!</i></p>
<p><b>xfreerdp /u:JohnDoe /p:Pwd123! /w:1366 /h:768 /v:192.168.1.100:4489</b></p>
<p>Connect to host <i>192.168.1.100</i> on port <i>4489</i> with user <i>JohnDoe</i>, password <i>Pwd123!</i>. The screen width is set to <i>1366</i> and the height to <i>768</i></p>
<p><b>xfreerdp /u:JohnDoe /p:Pwd123! /vmconnect:C824F53E-95D2-46C6-9A18-23A5BB403532 /v:192.168.1.100</b></p>
<p>Establish a connection to host <i>192.168.1.100</i> with user <i>JohnDoe</i>, password <i>Pwd123!</i> and connect to Hyper-V console (use port 2179, disable negotiation) with VMID <i>C824F53E-95D2-46C6-9A18-23A5BB403532</i></p>
<p><b>+clipboard</b></p>
<p>Activate clipboard redirection</p>
<p><b>/drive:home,/home/user</b></p>
<p>Activate drive redirection of <i>/home/user</i> as home drive</p>
<p><b>/smartcard:&lt;device&gt;</b></p>
<p>Activate smartcard redirection for device <i>device</i></p>
<p><b>/printer:&lt;device&gt;,&lt;driver&gt;</b></p>
<p>Activate printer redirection for printer <i>device</i> using driver <i>driver</i></p>
<p><b>/serial:&lt;device&gt;</b></p>
<p>Activate serial port redirection for port <i>device</i></p>
<p><b>/parallel:&lt;device&gt;</b></p>
<p>Activate parallel port redirection for port <i>device</i></p>
<p><b>/sound:sys:alsa</b></p>
<p>Activate audio output redirection using device <i>sys:alsa</i></p>
<p><b>/microphone:sys:alsa</b></p>
<p>Activate audio input redirection using device <i>sys:alsa</i></p>
<p><b>/dvc:rdpecam,sys:v4l</b></p>
<p>Activate camera redirection using the <i>sys:v4l</i> backend (the platform default when <i>sys</i> is omitted)</p>
<p><b>/dvc:rdpecam,sys:movie,file:/path/to/movie.ogv,name:Webcam</b></p>
<p>Announce a camera named <i>Webcam</i> that plays the given movie file in a loop instead of capturing a real camera. The only mode announced is the size (cropped to even dimensions) and frame rate of the movie. <i>name</i> is optional and defaults to <i>Movie: &lt;file name&gt;</i>. Requires a build with FFmpeg.</p>
<p><b>/dvc:rdpecam,sys:gst,pipeline-file:/path/to/pipeline.txt,name:Webcam</b></p>
<p>Announce a camera named <i>Webcam</i> whose frames come from the GStreamer pipeline (gst-launch syntax) stored in the given file, for instance <i>pipewiresrc target-object=&lt;serial&gt; ! video/x-raw,width=640,height=480</i>. The pipeline can also be given inline with <i>pipeline:&lt;pipeline&gt;</i>; as it usually contains commas, the whole option must then be quoted, e.g. <i>'&quot;pipeline:videotestsrc ! video/x-raw,width=640&quot;'</i>. <i>file:&lt;path&gt;</i> plays a media file instead. The only mode announced is the size (cropped to even dimensions) and frame rate the pipeline negotiates. A pipeline that ends is played again unless <i>loop:off</i> is given. Requires a build with GStreamer.</p>
<p><b>/multimedia:sys:alsa</b></p>
<p>Activate multimedia redirection using device <i>sys:alsa</i></p>
<p><b>/usb:id,dev:054c:0268</b></p>
<p>Activate USB device redirection for the device identified by <i>054c:0268</i></p>
<p><b>/kbd:remap:29=58,remap:58=29</b></p>
<p>Swap left Control (<i>29</i>) and Caps Lock (<i>58</i>).</p> <h2>LINKS</h2>
<p><b>http://www.freerdp.com/</b></p> <h2>AUTHOR</h2>
<p>The FreeRDP Team</p>
