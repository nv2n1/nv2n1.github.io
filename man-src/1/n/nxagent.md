---

title: "nxagent(1)"
name: "nxagent"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nxagent/"
description: "nxagent – nested Xserver optimized for remote computing"
---

<p>nxagent – nested Xserver optimized for remote computing</p> <h2>SYNOPSIS</h2>
<pre><code>nxagent [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>nxagent</b> is an X server for remote application/desktop access similar to Xnest or Xephyr.</p>
<p><b>nxagent</b> implements a very efficient compression of the X11 protocol, called the NX protocol.</p>
<p>The NX protocol increases performance when using X applications over high latency and low bandwidth networks, while providing a local (LAN-like) usage experience even if connecting from off-site locations (via cable modem or GSM).</p>
<p><b>nxagent</b> can be used standalone as a nested X server (with NX protocol disabled), but its real benefits are gained when using it over remote connections via the nxcomp compression library. The counterpart application on the other end (i.e. the client) is called <b>nxproxy</b>.</p>
<p>When used in proxy &lt;-&gt; agent mode, <b>nxagent</b> adds the feature of being suspendible. Sessions can be started from one client, suspended and then resumed from another (or the same) client.</p>
<p><b>nxagent</b> and <b>nxproxy</b> are utilized by various remote application/desktop frameworks for providing server-side GUI application access from remote client systems.</p>
<p>Currently, <b>nxagent</b> is co-maintained by three of these projects: The Arctica Project, TheQVD and X2Go.</p> <h2>STARTING THE SERVER</h2>
<p><b>nxagent</b> should be run in user space. Other than the system's local X.org server, <b>nxagent</b> does not require to be run as root. When bundled with a remote application framework, you normally don't have to launch <b>nxagent</b> manually. <b>nxagent</b> startup is usually managed by the underlying framework (e.g. Arctica Session Manager, X2Go Server, etc.).</p>
<p>When <b>nxagent</b> starts up (e.g. by typing 'nxagent -ac :1' in a terminal window), it typically launches in &quot;windowed desktop&quot; mode. On your local X server a new window appears being an X server itself.</p>
<p>However, <b>nxagent</b> also supports rootless (or seamless) application mode and a shadow session mode (similar to what VNC does).</p>
<p>Example: You can launch a complete desktop session inside this nested X server now:</p>
<dl> 
<dt>The Debian way...</dt> 

</dl>

<pre>    $ export DISPLAY=:1
    $ STARTUP=mate-session /etc/X11/Xsession</pre>
<dl> 
<dt>The Fedora / Gentoo / openSUSE way...</dt> 

</dl>

<pre>    ### FIXME / TODO ###</pre>
<p>However, <b>nxagent</b> also supports rootless (or seamless) application mode and a shadow session mode (similar to what VNC does).</p>
 <h2>OPTIONS</h2>
<p><b>nxagent</b> accepts a range of default X server options as described below. Those default options have to be provided via the command line.</p>
<p>Furthermore, <b>nxagent</b> accepts some nx-X11 specific options, described further below.</p>
<p>Last but not least, <b>nxagent</b> accepts several more options, the so-called nx/nx options, provided via the $DISPLAY environment variable or the <b>-options</b> command line option. See below for further details.</p>
 <h2>STANDARD XSERVER OPTIONS</h2>
<dl> 
<dt><b>:<i>displaynumber</i></b></dt> 
<dd>The X server runs as the given <i>displaynumber</i>, which by default is 0. If multiple X servers are to run simultaneously on a host, each must have a unique display number. See the DISPLAY NAMES section of the <i>X</i>(__miscmansuffix__) manual page to learn how to specify which display number clients should try to use.</dd> 
<dt><b>-a <i>number</i></b></dt> 
<dd>sets pointer acceleration (i.e. the ratio of how much is reported to how much the user actually moved the pointer).</dd> 
<dt><b>-ac</b></dt> 
<dd>disables host-based access control mechanisms. Enables access by any host, and permits any host to modify the access control list. Use with extreme caution. This option exists primarily for running test suites remotely.</dd> 
<dt><b>-audit <i>level</i></b></dt> 
<dd>sets the audit trail level. The default level is 1, meaning only connection rejections are reported. Level 2 additionally reports all successful connections and disconnects. Level 4 enables messages from the SECURITY extension, if present, including generation and revocation of authorizations and violations of the security policy. Level 0 turns off the audit trail. Audit lines are sent as standard error output.</dd> 
<dt><b>-auth <i>authorization-file</i></b></dt> 
<dd>specifies a file which contains a collection of authorization records used to authenticate access. See also the <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1) and <i>Xsecurity</i>(__miscmansuffix__) manual pages.</dd> 
<dt><b>-bs</b></dt> 
<dd>disables backing store support on all screens.</dd> 
<dt><b>-br</b></dt> 
<dd>sets the default root window to solid black (default).</dd> 
<dt><b>-wr</b></dt> 
<dd>sets the default root window to solid white.</dd> 
<dt><b>-c</b></dt> 
<dd>turns off key-click.</dd> 
<dt><b>c <i>volume</i></b></dt> 
<dd>sets key-click volume (allowable range: 0-100).</dd> 
<dt><b>-cc <i>class</i></b></dt> 
<dd>sets the visual class for the root window of color screens. The class numbers are as specified in the X protocol. Not obeyed by all servers.</dd> 
<dt><b>-co <i>filename</i></b></dt> 
<dd>This used to be the option for specifying the path to the RGB color database file. As the RGB color database is now embedded into the binary this option has no effect but is kept for compatibility. Deprecated.</dd> 
<dt><b>-core</b></dt> 
<dd>causes the server to generate a core dump on fatal errors.</dd> 
<dt><b>-displayfd <i>fd</i></b></dt> 
<dd>specifies a file descriptor in the launching process. Rather than specifying a display number, the X server will attempt to listen on successively higher display numbers, and upon finding a free one, will write the port number back on this file descriptor as a newline-terminated string. The <b>-pn</b> option is ignored when using <b>-displayfd</b>. <p>nxagent specific:</p> <p>(1) Other than in X.org's Xserver, you can use <b>-displayfd</b> in conjunction with an explicit display number. If the explicit display number is not available (i.e., already in use), nxagent tries to figure out the next available display number,</p> <p>e.g.:</p> <p> <br/> <b>nxagent</b> <i>-displayfd 2 :50</i></p> <p>(2) If <b>-displayfd</b> &lt;X&gt; is given with &lt;X&gt; equaling 2 (STDERR), then the display number string written to STDERR is beautified with some human-readable (machine-parseable) text.</p> </dd> 
<dt><b>-sync</b></dt> 
<dd>This option tells <b>nxagent</b> to synchronize its window and graphics operations with the real server. This is a useful option for debugging, but it will slow down <b>nxagent</b>'s performance considerably. It should not be used unless absolutely necessary.</dd> 
<dt><b>-full</b></dt> 
<dd>This option tells <b>nxagent</b> to utilize full regeneration of real server objects and reopen a new connection to the real server each time <b>nxagent</b> regenerates. The sample server implementation regenerates all objects in the server when the last client of this server terminates. When this happens, <b>nxagent</b> by default maintains the same top-level window and the same real server connection in each new generation. If the user selects full regeneration, even the top-level window and the connection to the real server will be regenerated for each server generation.</dd> 
<dt><b>-class <i>string</i></b></dt> 
<dd>This option specifies the default visual class of the nested server. It is similar to the <b>-cc</b> option from the set of standard options except that it will accept a string rather than a number for the visual class specification. The <i>string</i> must be one of the following six values: <b>StaticGray</b>, <b>GrayScale</b>, <b>StaticColor</b>, <b>PseudoColor</b>, <b>TrueColor</b>, or <b>DirectColor</b>. If both the <b>-class</b> and <b>-cc</b> options are specified, the last instance of either option takes precedence. The class of the default visual of the nested server need not be the same as the class of the default visual of the real server, but it must be supported by the real server. Use <b>xdpyinfo</b>(__appmansuffix__) to obtain a list of supported visual classes on the real server before starting <b>nxagent</b>. If the user chooses a static class, all the colors in the default color map will be preallocated. If the user chooses a dynamic class, colors in the default color map will be available to individual clients for allocation.</dd> 
<dt><b>-deferglyphs <i>whichfonts</i></b></dt> 
<dd>specifies the types of fonts for which the server should attempt to use deferred glyph loading. <i>whichfonts</i> can be all (all fonts), none (no fonts), or 16 (16 bit fonts only).</dd> 
<dt><b>-depth <i>int</i></b></dt> 
<dd>This option specifies the default visual depth of the nested server. The depth of the default visual of the nested server need not be the same as the depth of the default visual of the real server, but it must be supported by the real server. Use <b>xdpyinfo</b>(__appmansuffix__) to obtain a list of supported visual depths on the real server before starting <b>nxagent</b>.</dd> 
<dt><b>-geometry <i>W</i><b>x</b><i>H</i><b>+</b><i>X</i><b>+</b><i>Y</i><b></b></b></dt> 
<dd>This option specifies the geometry parameters for the top-level <b>nxagent</b> window. See “GEOMETRY SPECIFICATIONS” in <b>X</b>(__miscmansuffix__) for a discusson of this option's syntax. This window corresponds to the root window of the nested server. The width <i>W</i> and height <i>H</i> specified with this option will be the maximum width and height of each top-level <b>nxagent</b> window. <b>nxagent</b> will allow the user to make any top-level window smaller, but it will not actually change the size of the nested server root window. If this option is not specified, <b>nxagent</b> will choose <i>W</i> and <i>H</i> to be 3/4ths the dimensions of the root window of the real server. For further values accepted see the documentation of <b>geometry=&lt;string&gt;</b> below.</dd> 
<dt><b>-dpi <i>resolution</i></b></dt> 
<dd>sets the resolution for all screens, in dots per inch. If this option is not specified <b>nxagent</b> will assume 96. There's also <b>-autodpi</b> which will clone the real server's dpi. Note that the resolution specified via <b>-dpi</b> is a per session setting. It cannot be changed on reconnect! This means that clients may look &quot;wrong&quot; when reconnecting a session that had been started with a different dpi than the current real xserver.</dd> 
<dt><b>dpms</b></dt> 
<dd>enables DPMS (display power management services), where supported. The default state is platform and configuration specific.</dd> 
<dt><b>-dpms</b></dt> 
<dd>disables DPMS (display power management services). The default state is platform and configuration specific.</dd> 
<dt><b>-f <i>volume</i></b></dt> 
<dd>sets feep (bell) volume (allowable range: 0-100).</dd> 
<dt><b>-fc <i>cursorFont</i></b></dt> 
<dd>sets default cursor font.</dd> 
<dt><b>-fn <i>font</i></b></dt> 
<dd>sets the default font.</dd> 
<dt><b>-fp <i>fontPath</i></b></dt> 
<dd>sets the search path for fonts. This path is a comma separated list of directories which the X server searches for font databases. See the FONTS section of this manual page for more information and the default list.</dd> 
<dt><b>-help</b></dt> 
<dd>prints a usage message.</dd> 
<dt><b>-I</b></dt> 
<dd>causes all remaining command line arguments to be ignored.</dd> 
<dt><b>-maxbigreqsize <i>size</i></b></dt> 
<dd>sets the maximum big request to <i>size</i> MB.</dd> 
<dt><b>-name string</b></dt> 
<dd>This option specifies the name of the top-level <b>nxagent</b> window as <i>string</i>. The default value is the program name.</dd> 
<dt><b>-nolisten <i>trans-type</i></b></dt> 
<dd>disables a transport type. For example, TCP/IP connections can be disabled with <b>-nolisten tcp</b>. This option may be issued multiple times to disable listening to different transport types.</dd> 
<dt><b>-noreset</b></dt> 
<dd>prevents a server reset when the last client connection is closed. This overrides a previous <b>-terminate</b> command line option.</dd> 
<dt><b>-p <i>minutes</i></b></dt> 
<dd>sets screen-saver pattern cycle time in minutes.</dd> 
<dt><b>-pn</b></dt> 
<dd>permits the server to continue running if it fails to establish all of its well-known sockets (connection points for clients), but establishes at least one. This option is set by default.</dd> 
<dt><b>-nopn</b></dt> 
<dd>causes the server to exit if it fails to establish all of its well-known sockets (connection points for clients).</dd> 
<dt><b>-r</b></dt> 
<dd>turns off auto-repeat.</dd> 
<dt><b>r</b></dt> 
<dd>turns on auto-repeat.</dd> 
<dt><b>-s <i>minutes</i></b></dt> 
<dd>sets screen-saver timeout time in minutes.</dd> 
<dt><b>-su</b></dt> 
<dd>disables save under support on all screens.</dd> 
<dt><b>-t <i>number</i></b></dt> 
<dd>sets pointer acceleration threshold in pixels (i.e. after how many pixels pointer acceleration should take effect).</dd> 
<dt><b>-terminate</b></dt> 
<dd>causes the server to terminate at server reset, instead of continuing to run. This overrides a previous <b>-noreset</b> command line option.</dd> 
<dt><b>-to <i>seconds</i></b></dt> 
<dd>sets default connection timeout in seconds.</dd> 
<dt><b>-tst</b></dt> 
<dd>disables all testing extensions.</dd> 
<dt><b>v</b></dt> 
<dd>sets video-off screen-saver preference.</dd> 
<dt><b>-v</b></dt> 
<dd>sets video-on screen-saver preference.</dd> 
<dt><b>-wm</b></dt> 
<dd>forces the default backing-store of all windows to be WhenMapped. This is a backdoor way of getting backing-store to apply to all windows. Although all mapped windows will have backing store, the backing store attribute value reported by the server for a window will be the last value established by a client. If it has never been set by a client, the server will report the default value, NotUseful. This behavior is required by the X protocol, which allows the server to exceed the client's backing store expectations but does not provide a way to tell the client that it is doing so.</dd> 
<dt><b>[+-]xinerama</b></dt> 
<dd>enables(+) or disables(-) XINERAMA provided via the PanoramiX extension. This is set to off by default.</dd> 
<dt><b>[+-]rrxinerama</b></dt> 
<dd>enables(+) or disables(-) XINERAMA provided via the RandR extension. By default, this feature is enabled. To disable XINERAMA completely, make sure to use both options (<b>-xinerama</b> and <b>-rrxinerama</b>) on the command line.  </dd>
</dl> <h2>SERVER DEPENDENT OPTIONS</h2>
<p><b>nxagent</b> additionally accepts the following non-standard options:</p>
<dl> 
<dt><b>-logo</b></dt> 
<dd>turns on the X Window System logo display in the screen-saver. There is currently no way to change this from a client.</dd> 
<dt><b>nologo</b></dt> 
<dd>turns off the X Window System logo display in the screen-saver. There is currently no way to change this from a client.</dd> 
<dt><b>-render</b></dt> 
<dd> <p><b>default</b>|<b>mono</b>|<b>gray</b>|<b>color</b></p> <p>sets the color allocation policy that will be used by the render extension.</p> </dd>
</dl> <dl> 
<dt><i>default</i></dt> 
<dd>selects the default policy defined for the display depth of the X server.</dd> 
<dt><i>mono</i></dt> 
<dd>don't use any color cell.</dd> 
<dt><i>gray</i></dt> 
<dd>use a gray map of 13 color cells for the X render extension.</dd> 
<dt><i>color</i></dt> 
<dd>use a color cube of at most 4*4*4 colors (that is 64 color cells).</dd>
</dl> <dl> 
<dt><b>-dumbSched</b></dt> 
<dd>disables smart scheduling on platforms that support the smart scheduler.</dd> 
<dt><b>-schedInterval <i>interval</i></b></dt> 
<dd>sets the smart scheduler's scheduling interval to <i>interval</i> milliseconds.</dd>
</dl> <h2>NXAGENT SPECIFIC OPTIONS</h2>
<p>The nx-X11 system adds the following command line arguments:</p>
<dl> 
<dt><b>-forcenx</b></dt> 
<dd>force use of NX protocol messages assuming communication through <b>nxproxy</b></dd> 
<dt><b>-id <i>string</i></b></dt> 
<dd>The session id.</dd> 
<dt><b>-autograb</b></dt> 
<dd>enable autograb mode on <b>nxagent</b> startup. The autograb feature can be toggled via nxagent keystrokes</dd> 
<dt><b>-textclipboard</b></dt> 
<dd>force text-only clipboard <b>nxagent</b> startup. See option file option <b>textclipboard=&lt;bool&gt;</b> for an explanation.</dd> 
<dt><b>-nxrealwindowprop</b></dt> 
<dd>set property NX_REAL_WINDOW for each X11 client inside <b>nxagent</b>, providing the window XID of the corresponding window object on the X server that <b>nxagent</b> runs on</dd> 
<dt><b>-reportwids</b></dt> 
<dd>explicitly tell <b>nxagent</b> to report its externally exposed X11 window IDs to the session log (in machine readable form), so that external parsers can obtain that information from there</dd> 
<dt><b>-reportprivatewids</b></dt> 
<dd>explicitly tell <b>nxagent</b> to report X11 window IDs of internally created window objects to the session log (in machine readable form), so that external parsers can obtain that information from there; this creates a lot of output and may affect performance</dd> 
<dt><b>-timeout <i>int</i></b></dt> 
<dd>auto-disconnect timeout in seconds (minimum allowed: 60). Default is 0 (no timeout).</dd> 
<dt><b>-norootlessexit</b></dt> 
<dd>don't exit if there are no clients in rootless mode</dd> 
<dt><b>-autodpi</b></dt> 
<dd>detect real server's DPI and set it in the agent session; the <b>-dpi<i> cmdline option overrides</i></b> <b>-autodpi<i>.</i></b> <i>Note that using</i> <b>-autodpi</b> will also adapt the DPI on reconnect which will cause newly started clients respecting the new DPI while clients that had been started before the reconnect still use the old DPI. This may lead to applications looking &quot;weird&quot;.</dd> 
<dt><b>-nomagicpixel</b></dt> 
<dd>disable magic pixel support at session startup, can be re-enabled via nx/nx option on session resumption</dd> 
<dt><b>-norender</b></dt> 
<dd>disable the use of the render extension</dd> 
<dt><b>-nocomposite/-composite</b></dt> 
<dd>disable/enable the use of the composite extension (default ist disabled)</dd> 
<dt><b>-nopersistent</b></dt> 
<dd>disable disconnection/reconnection to the X display on SIGHUP. Non-persistent sessions will terminate on SIGHUP.</dd> 
<dt><b>-noshmem</b></dt> 
<dd>disable use of shared memory extension</dd> 
<dt><b>-shmem</b></dt> 
<dd>enable use of shared memory extension (default)</dd> 
<dt><b>-noshpix</b></dt> 
<dd>disable use of shared pixmaps</dd> 
<dt><b>-shpix</b></dt> 
<dd>enable use of shared pixmaps (default)</dd> 
<dt><b>-noignore</b></dt> 
<dd>don't ignore pointer and keyboard configuration changes mandated by clients. As a result, configuration commands like disabling the keyboard bell (xset -b) will also affect the real X server.</dd> 
<dt><b>-nokbreset</b></dt> 
<dd>don't reset keyboard device if the session is resumed</dd> 
<dt><b>-noxkblock</b></dt> 
<dd>this is only relevant if you also specify -keyboard=query. In that case <b>nxagent</b> will lock the keyboard settings and clients will get an error when trying to change keyboard settings via XKEYBOARD. With -noxkblock the lock is not applied and clients are allowed to change the keyboard settings through XKEYBOARD.</dd> 
<dt><b>-tile WxH</b></dt> 
<dd>maximum size of the tile used when sending an image to the remote display (minimum allowed: 32x32). The default depends on the link type: 64x64 for <i>modem</i> and <i>isdn</i>, 4096x4096 for all other link types)</dd> 
<dt><b>-irlimit</b></dt> 
<dd>maximum image data rate to the encoder input in kB/s. The default is no limit.</dd> 
<dt><b>-D</b></dt> 
<dd>enable desktop mode (default)</dd> 
<dt><b>-R</b></dt> 
<dd>enable rootless mode</dd> 
<dt><b>-S</b></dt> 
<dd>enable shadow mode</dd> 
<dt><b>-B</b></dt> 
<dd>enable proxy binding mode</dd> 
<dt><b>-keystrokefile</b></dt> 
<dd>define path to a keyboard shortcut definitions file. Default is <i>~/.nx/keystrokes.cfg</i> and <i>/etc/nxagent/keystroke.cfg</i> (first existing file is taken). If <b>nxagent</b> is run as <b>x2goagent</b> the defaults are <i>~/.x2go/keystrokes.cfg</i> and <i>/etc/x2go/keystrokes.cfg</i> Any keystrokes <b>nxagent</b> knows about that are not defined in this file are ignored. (Only) if no file is found built-in defaults are used. The keystroke file can be re-read by a keystroke (ctrl-alt-k by default). See <i>README.keystrokes</i> and <i>README.keystrokes.debug</i> for all keystrokes <b>nxagent</b> knows. At startup the active keystrokes are printed to the session output.</dd> 
<dt><b>-version</b></dt> 
<dd>show version information and exit</dd> 
<dt><b>-options <i>filepath|string</i></b></dt> 
<dd>path to an options file containing nx/nx options (see below). Instead of a path the options can be specified diretly on the commandline by prefixing the options strings with <i>nx/nx,</i> which is mostly useful for testing/debugging.</dd>
</dl>
<p>In addition to the command line options, <b>nxagent</b> can be configured at session startup and at runtime (i.e. when resuming a suspended session) by so-called nx/nx options. The options file is read on startup. It can be modified during runtime (but it must stay at the same path). On re-connect the modified file is then read and the changed options are applied.</p>
<p>As nx/nx options all options supported by nxcomp (see <b>nxproxy</b> man page) and all <b>nxagent</b> nx/nx options (see below) can be used. When launching an nxcomp based <b>nxagent</b> session (i.e. proxy &lt;-&gt; agent), you will normally set the $DISPLAY variable like this:</p>

<pre>  $ export DISPLAY=nx/nx,listen=&lt;proxy-port&gt;,options=&lt;options.file&gt;:&lt;nx-display-port&gt;
  $ nxagent &lt;command-line-options&gt; :&lt;nx-display-port&gt;</pre>
<p>The value for &lt;nx-display-port&gt; is some value of a not-yet-used X11 display (e.g. :50).</p>
<p>Using an options file is recommended, but you can also put available nx/nx options (see below) into the DISPLAY variable directly. Note, that the $DISPLAY variable field is of limited length.</p>
<p>As &lt;proxy-port&gt; you can pick an arbitrary (unused) TCP port or Unix socket file path. This is the port / socket that you have to connect to with the <b>nxproxy</b> application.</p>
<p>The right hand side of an option (the part following the &quot;=&quot; character) can include URL encoded characters. It is required to URL encode at least &quot;,&quot; (as %2D) and &quot;=&quot; (as %3D) to avoid wrong parsing of the options string.</p>
<p>Available <b>nxagent</b> options (as an addition to nx/nx options supported by nxcomp already):</p>
<dl> 
<dt><b>options=&lt;string&gt;</b></dt> 
<dd>read options from file, this text file can contain a single loooong line with comma-separated nx/nx options</dd> 
<dt><b>rootless=&lt;bool&gt;</b></dt> 
<dd>start <b>nxagent</b> in rootless mode, matches -R given on the command line, no-op when resuming (default: <i>0</i>, disabled)</dd> 
<dt><b>geometry=&lt;string&gt;</b></dt> 
<dd>desktop geometry when starting or resuming a session, no-op in rootless mode (default 66% of the underlying X server geometry). You can either specify a standard X geometry string (WxH+X+Y) or <i>allscreens</i> for a window covering all available screens or onescreen for a window covering only one screen. For historical reasons <i>fullscreen</i> (as a synonym to <i>allscreens</i>) is also accepted.</dd> 
<dt><b>fullscreen=&lt;int&gt;</b></dt> 
<dd>start or resume a session in fullscreen mode (default: <i>0</i>, off). Specify <i>1</i> for a fullscreen window covering all available screens or <i>2</i> for a fullscreen window covering only the first screen.</dd> 
<dt><b>resize=&lt;bool&gt;</b></dt> 
<dd>set resizing support (default: <i>1</i>, enabled)</dd> 
<dt><b>keyboard=&lt;string&gt; or kbtype=&lt;string&gt;</b></dt> 
<dd> <p><b>query</b>|<b>clone</b>|<b>&lt;model&gt;/&lt;layout&gt;</b>|<b>rmlvo/&lt;rules&gt;#&lt;model&gt;#&lt;layout&gt;#&lt;variant&gt;#&lt;options&gt;</b></p>  </dd>
</dl> <dl> 
<dt><i>query</i></dt> 
<dd>use the default XKB keyboard layout (see below) and only allow clients to query the settings but prevent any changes. <i>query</i> is especially helpful for setups where you need to set/modify the actual keyboard layout using core X protocol functions (e.g. via <b>xmodmap</b>). It is used for MacOS X clients to handle some keyboard problems that are special for this platform. Note that in this case XKEYBOARD will always report the default layout which will most likely not match the experienced settings.</dd> 
<dt><i>clone</i></dt> 
<dd>ask the real X server for the keyboard settings using XKEYBOARD protocol functions and clone them. This is the recommended setting. For compatibility reasons it is not the default.</dd> 
<dt><i>&lt;model&gt;/&lt;layout&gt;</i></dt> 
<dd>use the given model and layout. A value of <i>null/null</i> is equivalent to <i>clone</i>. You can not modify keyboard rules, variant or options this way. Instead preset values are used. These are <i>base</i> for rules and empty strings for variant and options.</dd> 
<dt><i>rmlvo/&lt;rules&gt;#&lt;model&gt;#&lt;layout&gt;#&lt;variant&gt;#&lt;options&gt;</i></dt> 
<dd>configure the keyboard according to the rmlvo (Rules+Model+Layout+Variant+Options) description given after the / and separated by #. This can be used to fully pass the keyboard configuration of <b>nxagent</b> right after the start. Example: rmlvo/base#pc105#de,us#nodeadkeys#lv3:rwin_switch</dd>
</dl> <p>If <i>keyboard</i> is omitted the internal defaults of <b>nxagent</b> will be used (rules: <i>base</i>, layout: <i>us</i>, model: <i>pc102</i>, empty variant and options).</p>

<dl> 
<dt><b>keyconv=&lt;string&gt;</b></dt> 
<dd>set keycode conversion mode <p><b>auto</b>|<b>on</b>|<b>off</b></p> <p>by default (<i>auto</i>) <b>nxagent</b> will activate keycode conversion if it detects an evdev XKEYBOARD setup on the <b>nxproxy</b> side (the standard on Linux systems nowadays). Keycode conversion means that certain keycodes are mapped to make the keyboard appear as an pc105 model. Using <i>off</i> this conversion can be suppressed and with <i>on</i> it will be forced.</p>  </dd> 
<dt><b>clipboard=&lt;string&gt;</b></dt> 
<dd> <p><b>both</b>|<b>client</b>|<b>server</b>|<b>none</b></p>  </dd>
</dl> <dl> 
<dt><i>both</i></dt> 
<dd>Allow clipboard data exchange both from nxagent to real X server and vice-versa. This is the default.</dd> 
<dt><i>client</i></dt> 
<dd>Limit clipboard data exchange to work only in one direction: from real X server to nxagent. Clipboard will still work inside nxagent. This setting effectively prevents data leakage from the nxagent session to the outside.</dd> 
<dt><i>server</i></dt> 
<dd>Limit clipboard data exchange to work only in one direction: from nxagent to real X server.</dd> 
<dt><i>none</i></dt> 
<dd>Disable any clipboard data exchange. Clipboard will still work inside the nxagent and on the real X server, but no data exchange will be possible.</dd>
</dl> <dl> 
<dt><b>textclipboard=&lt;bool&gt;</b></dt> 
<dd>enable (set to <i>1</i>) or disable (set to <i>0</i>) text-only clipboard. Text-only clipboard is the old (&lt;= 3.5.99.26) clipboard behaviour where you could only copy and paste text strings (no graphics, no rich text, ...). Using this mode been seen as a security feature as it effectively prevents transferring dangerous binary data, e.g. manipulated graphics by accident. On the other hand it's also less comfortable. (default: disabled)</dd> 
<dt><b>streaming=&lt;bool&gt;</b></dt> 
<dd>enable (set to <i>1</i>) or disable (set to <i>0</i>) streaming support for images, not fully implemented yet and thus non-functional. (default: disabled)</dd> 
<dt><b>backingstore=&lt;bool&gt;</b></dt> 
<dd>disable (set to <i>0</i>) or enforce (set to <i>1</i>) backing store support (default: enforced). In rootless mode backingstore is always disabled.</dd> 
<dt><b>composite=&lt;bool&gt;</b></dt> 
<dd>enable (set to <i>1</i>) or disable (set to <i>0</i>) Composite support in <b>nxagent</b> (default: enabled)</dd> 
<dt><b>xinerama=&lt;bool&gt;</b></dt> 
<dd>enable (set to <i>1</i>) or disable (set to <i>0</i>) XINERAMA support in <b>nxagent</b> (default: enabled)</dd> 
<dt><b>shmem=&lt;bool&gt;</b></dt> 
<dd>enable/disable using shared memory. Accepted values: <i>1</i> (enable, default), <i>0</i> (disable)</dd> 
<dt><b>shpix=&lt;bool&gt;</b></dt> 
<dd>enable/disable shared pixmaps support. Accepted values: <i>1</i> (enable, default), <i>0</i> (disable)</dd> 
<dt><b>client=&lt;string&gt;</b></dt> 
<dd>type of connecting operating system (supported: <i>linux</i>, <i>windows</i>, <i>solaris</i> and <i>macosx</i>)</dd> 
<dt><b>clients=&lt;string&gt;</b></dt> 
<dd>filename where to log output of the nxagent's clients. This is ignored if no session id has been provided. It then points to stderr. Default: &lt;sessiondir&gt;/clients.</dd> 
<dt><b>shadow=&lt;string&gt;</b></dt> 
<dd>define the display that should be shadowed</dd> 
<dt><b>shadowuid=&lt;int&gt;</b></dt> 
<dd>unique identifier for the shadow session</dd> 
<dt><b>shadowmode=&lt;bool&gt;</b></dt> 
<dd>full access (set to <i>1</i>) or viewing-only (set to <i>0</i>, default)</dd> 
<dt><b>state=&lt;string&gt;</b></dt> 
<dd>filename where to store the state of the nxagent (for easier interoperation with software like x2go. Default: sessiondir/state.</dd> 
<dt><b>defer=&lt;int&gt;</b></dt> 
<dd>defer image updates (enabled for all connection types except LAN), accepts values <i>0</i>, <i>1</i> and <i>2</i> <p>The default value can be set via the command line (-defer). The value provided as nx/nx option is set when resuming a session, thus it overrides the command line default.</p> <p>The default depends on the link type (see man nxproxy).</p> <p>Each defer level adds the following rules to the previous ones:</p> </dd>
</dl> <dl> 
<dt><i>0</i></dt> 
<dd>Eager encoding. <p>Default for link speed <i>lan</i> and <i>local</i>.</p> </dd> 
<dt><i>1</i></dt> 
<dd>No data is put or copied on pixmaps, marking them always as corrupted and synchronizing them on demand, i.e. when a copy area to a window is requested, the source is synchronized before copying it. <p>Default for link speed <i>wan</i>.</p> </dd> 
<dt><i>2</i></dt> 
<dd>The put images over the windows are skipped marking the destination as corrupted. The same happens for copy area and composite operations, spreading the corrupted regions of involved drawables. <p>Default for link speed <i>adsl</i>, <i>isdn</i> and <i>modem</i>.</p> </dd>
</dl> 
<dl> 
<dt><b>tile=&lt;string&gt;</b></dt> 
<dd>set the maximum tile size in pixels (<i>&lt;W&gt;x&lt;H&gt;</i>) for bitmap data sent over the wire <p>The default value can be set via the command line (-tile). The value provided as nx/nx option is set when resuming a session, thus it overrides the command line default.</p> </dd> 
<dt><b>menu=&lt;bool&gt;</b></dt> 
<dd>support pulldown menu in <b>nxagent</b> session (only available on proxy &lt;-&gt; agent remote sessions) (default: <i>1</i>, enabled)</dd> 
<dt><b>magicpixel=&lt;bool&gt;</b></dt> 
<dd>enable/disable magic pixel support in fullscreen mode (default: <i>1</i>, enabled)</dd> 
<dt><b>copysize=&lt;int&gt;</b></dt> 
<dd>Maximum number of bytes that can be pasted from an NX session into an external application. Default is unlimited.</dd> 
<dt><b>autodpi=&lt;bool&gt;</b></dt> 
<dd>enable/disable deriving session DPI automatically from real server (default: <i>0</i>, disabled); only takes effect on session startups, gets ignored when reconnecting to a suspended session</dd> 
<dt><b>sleep=&lt;int&gt;</b></dt> 
<dd>delay X server operations when suspended (provided in milliseconds), set to <i>0</i> to keep <b>nxagent</b> session fully functional when suspended (e.g. useful when mirroring an <b>nxagent</b> session via VNC). Graphic intensive applications will be affected by this more than others. The default is 50ms.</dd> 
<dt><b>tolerancechecks=&lt;string&gt;</b></dt> 
<dd> <p><b>strict|safe|risky|bypass</b></p> </dd>
</dl> <dl> 
<dt><i>strict</i></dt> 
<dd>means that the number of internal and external pixmap formats must match exactly and every internal pixmap format must be available in the external pixmap format array. This is the default.</dd> 
<dt><i>safe</i></dt> 
<dd>means that the number of pixmap formats might diverge, but all internal pixmap formats must also be included in the external pixmap formats array. This is recommended, because it allows clients with more pixmap formats to still connect, but not lose functionality.</dd> 
<dt><i>risky</i></dt> 
<dd>means that the internal pixmap formats array is allowed to be smaller than the external pixmap formats array, but at least one pixmap format must be included in both. This is potentially unsafe.</dd> 
<dt><i>bypass</i></dt> 
<dd>means that all of these checks are essentially deactivated. This is a very bad idea.</dd>
</dl> <dl> 
<dt><b>autograb=&lt;bool&gt;</b></dt> 
<dd>enable or disable autograb (default: <i>0</i>, disabled). Can be toggled during session via keystroke.</dd>
</dl>
<p>If you want to use <b>nxagent</b> as a replacement for Xnest or Xephyr you can pass options like this:</p>

<pre>  $ echo nx/nx,fullscreen=1$DISPLAY &gt;/tmp/opt
  $ nxagent &lt;command-line-options&gt; -options /tmp/opt :&lt;nx-display-port&gt;</pre>
 <h2>XDMCP OPTIONS</h2>
<p>X servers that support XDMCP have the following options. See the <i>X Display Manager Control Protocol</i> specification for more information.</p>
<dl> 
<dt><b>-query <i>hostname</i></b></dt> 
<dd>enables XDMCP and sends Query packets to the specified <i>hostname</i>.</dd> 
<dt><b>-broadcast</b></dt> 
<dd>enable XDMCP and broadcasts BroadcastQuery packets to the network. The first responding display manager will be chosen for the session.</dd> 
<dt><b>-multicast [<i>address</i> [<i>hop count</i>]]</b></dt> 
<dd>Enable XDMCP and multicast BroadcastQuery packets to the network. The first responding display manager is chosen for the session. If an address is specified, the multicast is sent to that address. If no address is specified, the multicast is sent to the default XDMCP IPv6 multicast group. If a hop count is specified, it is used as the maximum hop count for the multicast. If no hop count is specified, the multicast is set to a maximum of 1 hop, to prevent the multicast from being routed beyond the local network.</dd> 
<dt><b>-indirect <i>hostname</i></b></dt> 
<dd>enables XDMCP and send IndirectQuery packets to the specified <i>hostname</i>.</dd> 
<dt><b>-port <i>port-number</i></b></dt> 
<dd>uses the specified <i>port-number</i> for XDMCP packets, instead of the default. This option must be specified before any -query, -broadcast, -multicast, or -indirect options.</dd> 
<dt><b>-from <i>local-address</i></b></dt> 
<dd>specifies the local address to connect from (useful if the connecting host has multiple network interfaces). The <i>local-address</i> may be expressed in any form acceptable to the host platform's <i><a href="/docs/linux/man/3-gethostbyname/">gethostbyname</a></i>(3) implementation.</dd> 
<dt><b>-once</b></dt> 
<dd>causes the server to terminate (rather than reset) when the XDMCP session ends.</dd> 
<dt><b>-class <i>display-class</i></b></dt> 
<dd>XDMCP has an additional display qualifier used in resource lookup for display-specific options. This option sets that value, by default it is &quot;MIT-Unspecified&quot; (not a very useful value).</dd> 
<dt><b>-cookie <i>xdm-auth-bits</i></b></dt> 
<dd>When testing XDM-AUTHENTICATION-1, a private key is shared between the server and the manager. This option sets the value of that private data (not that it is very private, being on the command line!).</dd> 
<dt><b>-displayID <i>display-id</i></b></dt> 
<dd>Yet another XDMCP specific value, this one allows the display manager to identify each display so that it can locate the shared key.  </dd>
</dl> <h2>XKEYBOARD OPTIONS</h2>
<p>X servers that support the XKEYBOARD (a.k.a. &quot;XKB&quot;) extension accept the following options. All layout files specified on the command line must be located in the XKB base directory or a subdirectory, and specified as the relative path from the XKB base directory. The default XKB base directory is <i>/usr/share/X11/xkb</i>.</p>
<dl> 
<dt><b>[+-]kb</b></dt> 
<dd>enables(+) or disables(-) the XKEYBOARD extension.</dd> 
<dt><b>[+-]accessx</b> [ <i>timeout</i> [ <i>timeout_mask</i> [ <i>feedback</i> [ <i>options_mask</i> ] ] ] ]</dt> 
<dd>enables(+) or disables(-) AccessX key sequences.</dd> 
<dt><b>-xkbdir <i>directory</i></b></dt> 
<dd>base directory for keyboard layout files. This option is not available for setuid X servers (i.e., when the X server's real and effective uids are different).</dd> 
<dt><b>-ardelay <i>milliseconds</i></b></dt> 
<dd>sets the autorepeat delay (length of time in milliseconds that a key must be depressed before autorepeat starts).</dd> 
<dt><b>-arinterval <i>milliseconds</i></b></dt> 
<dd>sets the autorepeat interval (length of time in milliseconds that should elapse between autorepeat-generated keystrokes).</dd> 
<dt><b>-xkbmap <i>filename</i></b></dt> 
<dd>loads keyboard description in <i>filename</i> on server startup.  </dd>
</dl> <h2>SECURITY EXTENSION OPTIONS</h2>
<p>X servers that support the SECURITY extension accept the following option:</p>
<dl> 
<dt><b>-sp <i>filename</i></b></dt> 
<dd>causes the server to attempt to read and interpret filename as a security policy file with the format described below. The file is read at server startup and reread at each server reset.</dd>
</dl>
<p>The syntax of the security policy file is as follows. Notation: &quot;*&quot; means zero or more occurrences of the preceding element, and &quot;+&quot; means one or more occurrences. To interpret &lt;foo/bar&gt;, ignore the text after the /; it is used to distinguish between instances of &lt;foo&gt; in the next section.</p>

<pre>&lt;policy file&gt; ::= &lt;version line&gt; &lt;other line&gt;*
&lt;version line&gt; ::= &lt;string/v&gt; '\n'
&lt;other line &gt; ::= &lt;comment&gt; | &lt;access rule&gt; | &lt;site policy&gt; | &lt;blank line&gt;
&lt;comment&gt; ::= # &lt;not newline&gt;* '\n'
&lt;blank line&gt; ::= &lt;space&gt; '\n'
&lt;site policy&gt; ::= sitepolicy &lt;string/sp&gt; '\n'
&lt;access rule&gt; ::= property &lt;property/ar&gt; &lt;window&gt; &lt;perms&gt; '\n'
&lt;property&gt; ::= &lt;string&gt;
&lt;window&gt; ::= any | root | &lt;required property&gt;
&lt;required property&gt; ::= &lt;property/rp&gt; | &lt;property with value&gt;
&lt;property with value&gt; ::= &lt;property/rpv&gt; = &lt;string/rv&gt;
&lt;perms&gt; ::= [ &lt;operation&gt; | &lt;action&gt; | &lt;space&gt; ]*
&lt;operation&gt; ::= r | w | d
&lt;action&gt; ::= a | i | e
&lt;string&gt; ::= &lt;dbl quoted string&gt; | &lt;single quoted string&gt; | &lt;unquoted string&gt;
&lt;dbl quoted string&gt; ::= &lt;space&gt; &quot; &lt;not dqoute&gt;* &quot; &lt;space&gt;
&lt;single quoted string&gt; ::= &lt;space&gt; ' &lt;not squote&gt;* ' &lt;space&gt;
&lt;unquoted string&gt; ::= &lt;space&gt; &lt;not space&gt;+ &lt;space&gt;
&lt;space&gt; ::= [ ' ' | '\t' ]*
Character sets:
&lt;not newline&gt; ::= any character except '\n'
&lt;not dqoute&gt;  ::= any character except &quot;
&lt;not squote&gt;  ::= any character except '
&lt;not space&gt;   ::= any character except those in &lt;space&gt;</pre>
<p>The semantics associated with the above syntax are as follows.</p>
<p>&lt;version line&gt;, the first line in the file, specifies the file format version. If the server does not recognize the version &lt;string/v&gt;, it ignores the rest of the file. The version string for the file format described here is &quot;version-1&quot; .</p>
<p>Once past the &lt;version line&gt;, lines that do not match the above syntax are ignored.</p>
<p>&lt;comment&gt; lines are ignored.</p>
<p>&lt;sitepolicy&gt; lines are currently ignored. They are intended to specify the site policies used by the XC-QUERY-SECURITY-1 authorization method.</p>
<p>&lt;access rule&gt; lines specify how the server should react to untrusted client requests that affect the X Window property named &lt;property/ar&gt;. The rest of this section describes the interpretation of an &lt;access rule&gt;.</p>
<p>For an &lt;access rule&gt; to apply to a given instance of &lt;property/ar&gt;, &lt;property/ar&gt; must be on a window that is in the set of windows specified by &lt;window&gt;. If &lt;window&gt; is any, the rule applies to &lt;property/ar&gt; on any window. If &lt;window&gt; is root, the rule applies to &lt;property/ar&gt; only on root windows.</p>
<p>If &lt;window&gt; is &lt;required property&gt;, the following apply. If &lt;required property&gt; is a &lt;property/rp&gt;, the rule applies when the window also has that &lt;property/rp&gt;, regardless of its value. If &lt;required property&gt; is a &lt;property with value&gt;, &lt;property/rpv&gt; must also have the value specified by &lt;string/rv&gt;. In this case, the property must have type STRING and format 8, and should contain one or more null-terminated strings. If any of the strings match &lt;string/rv&gt;, the rule applies.</p>
<p>The definition of string matching is simple case-sensitive string comparison with one elaboration: the occurrence of the character '*' in &lt;string/rv&gt; is a wildcard meaning &quot;any string.&quot; A &lt;string/rv&gt; can contain multiple wildcards anywhere in the string. For example, &quot;x*&quot; matches strings that begin with x, &quot;*x&quot; matches strings that end with x, &quot;*x*&quot; matches strings containing x, and &quot;x*y*&quot; matches strings that start with x and subsequently contain y.</p>
<p>There may be multiple &lt;access rule&gt; lines for a given &lt;property/ar&gt;. The rules are tested in the order that they appear in the file. The first rule that applies is used.</p>
<p>&lt;perms&gt; specify operations that untrusted clients may attempt, and the actions that the server should take in response to those operations.</p>
<p>&lt;operation&gt; can be r (read), w (write), or d (delete). The following table shows how X Protocol property requests map to these operations in The Open Group server implementation.</p>

<pre>GetProperty	r, or r and d if delete = True
ChangeProperty	w
RotateProperties	r and w
DeleteProperty	d
ListProperties	none, untrusted clients can always list all properties</pre>
<p>&lt;action&gt; can be a (allow), i (ignore), or e (error). Allow means execute the request as if it had been issued by a trusted client. Ignore means treat the request as a no-op. In the case of GetProperty, ignore means return an empty property value if the property exists, regardless of its actual value. Error means do not execute the request and return a BadAtom error with the atom set to the property name. Error is the default action for all properties, including those not listed in the security policy file.</p>
<p>An &lt;action&gt; applies to all &lt;operation&gt;s that follow it, until the next &lt;action&gt; is encountered. Thus, irwad means ignore read and write, allow delete.</p>
<p>GetProperty and RotateProperties may do multiple operations (r and d, or r and w). If different actions apply to the operations, the most severe action is applied to the whole request; there is no partial request execution. The severity ordering is: allow &lt; ignore &lt; error. Thus, if the &lt;perms&gt; for a property are ired (ignore read, error delete), and an untrusted client attempts GetProperty on that property with delete = True, an error is returned, but the property value is not. Similarly, if any of the properties in a RotateProperties do not allow both read and write, an error is returned without changing any property values.</p>
<p>Here is an example security policy file.</p>

<pre>version-1
# Allow reading of application resources, but not writing.
property RESOURCE_MANAGER	root	ar iw
property SCREEN_RESOURCES	root	ar iw
# Ignore attempts to use cut buffers.  Giving errors causes apps to crash,
# and allowing access may give away too much information.
property CUT_BUFFER0	root	irw
property CUT_BUFFER1	root	irw
property CUT_BUFFER2	root	irw
property CUT_BUFFER3	root	irw
property CUT_BUFFER4	root	irw
property CUT_BUFFER5	root	irw
property CUT_BUFFER6	root	irw
property CUT_BUFFER7	root	irw
# If you are using Motif, you probably want these.
property _MOTIF_DEFAULT_BINDINGS	root	ar iw
property _MOTIF_DRAG_WINDOW	root	ar iw
property _MOTIF_DRAG_TARGETS	any	ar iw
property _MOTIF_DRAG_ATOMS	any	ar iw
property _MOTIF_DRAG_ATOM_PAIRS	any	ar iw
# The next two rules let xwininfo -tree work when untrusted.
property WM_NAME	any	ar
# Allow read of WM_CLASS, but only for windows with WM_NAME.
# This might be more restrictive than necessary, but demonstrates
# the &lt;required property&gt; facility, and is also an attempt to
# say &quot;top level windows only.&quot;
property WM_CLASS	WM_NAME	ar
# These next three let xlsclients work untrusted.  Think carefully
# before including these; giving away the client machine name and command
# may be exposing too much.
property WM_STATE	WM_NAME	ar
property WM_CLIENT_MACHINE	WM_NAME	ar
property WM_COMMAND	WM_NAME	ar
# To let untrusted clients use the standard colormaps created by
# xstdcmap, include these lines.
property RGB_DEFAULT_MAP	root	ar
property RGB_BEST_MAP	root	ar
property RGB_RED_MAP	root	ar
property RGB_GREEN_MAP	root	ar
property RGB_BLUE_MAP	root	ar
property RGB_GRAY_MAP	root	ar
# To let untrusted clients use the color management database created
# by xcmsdb, include these lines.
property XDCCC_LINEAR_RGB_CORRECTION	root	ar
property XDCCC_LINEAR_RGB_MATRICES	root	ar
property XDCCC_GRAY_SCREENWHITEPOINT	root	ar
property XDCCC_GRAY_CORRECTION	root	ar
# To let untrusted clients use the overlay visuals that many vendors
# support, include this line.
property SERVER_OVERLAY_VISUALS	root	ar
# Dumb examples to show other capabilities.
# oddball property names and explicit specification of error conditions
property &quot;property with spaces&quot;	'property with &quot;'	aw er ed
# Allow deletion of Woo-Hoo if window also has property OhBoy with value
# ending in &quot;son&quot;.  Reads and writes will cause an error.
property Woo-Hoo	OhBoy = &quot;*son&quot;	ad
</pre> <h2>NETWORK CONNECTIONS</h2>
<p>The X server supports client connections via a platform-dependent subset of the following transport types: TCPIP, Unix Domain sockets and several varieties of SVR4 local connections. See the DISPLAY NAMES section of the <i>X</i>(__miscmansuffix__) manual page to learn how to specify which transport type clients should try to use.</p>
 <h2>GRANTING ACCESS</h2>
<p>The X server implements a platform-dependent subset of the following authorization protocols: MIT-MAGIC-COOKIE-1, XDM-AUTHORIZATION-1, XDM-AUTHORIZATION-2, SUN-DES-1, and MIT-KERBEROS-5. See the <i>Xsecurity</i>(__miscmansuffix__) manual page for information on the operation of these protocols.</p>
<p>Authorization data required by the above protocols is passed to the server in a private file named with the <b>-auth</b> command line option. Each time the server is about to accept the first connection after a reset (or when the server is starting), it reads this file. If this file contains any authorization records, the local host is not automatically allowed access to the server, and only clients which send one of the authorization records contained in the file in the connection setup information will be allowed access. See the <i>Xau</i> manual page for a description of the binary format of this file. See <i><a href="/docs/linux/man/1-xauth/">xauth</a></i>(1) for maintenance of this file, and distribution of its contents to remote hosts.</p>
<p>The X server also uses a host-based access control list for deciding whether or not to accept connections from clients on a particular machine. If no other authorization mechanism is being used, this list initially consists of the host on which the server is running as well as any machines listed in the file <i>/etc/X</i><b>n</b><i>.hosts</i>, where <b>n</b> is the display number of the server. Each line of the file should contain either an Internet hostname (e.g. expo.lcs.mit.edu) or a complete name in the format <i>family</i>:<i>name</i> as described in the <i><a href="/docs/linux/man/1-xhost/">xhost</a></i>(1) manual page. There should be no leading or trailing spaces on any lines. For example:</p>

<pre>joesworkstation
corporate.company.com
star::
inet:bigcpu
local:</pre><p>Users can add or remove hosts from this list and enable or disable access control using the <i>xhost</i> command from the same machine as the server.</p>
<p>If the X FireWall Proxy (<i>xfwp</i>) is being used without a sitepolicy, host-based authorization must be turned on for clients to be able to connect to the X server via the <i>xfwp</i>. If <i>xfwp</i> is run without a configuration file and thus no sitepolicy is defined, if <i>xfwp</i> is using an X server where xhost + has been run to turn off host-based authorization checks, when a client tries to connect to this X server via <i>xfwp</i>, the X server will deny the connection. See <i>xfwp</i>(1) for more information about this proxy.</p>
<p>The X protocol intrinsically does not have any notion of window operation permissions or place any restrictions on what a client can do; if a program can connect to a display, it has full run of the screen. X servers that support the SECURITY extension fare better because clients can be designated untrusted via the authorization they use to connect; see the <i><a href="/docs/linux/man/1-xauth/">xauth</a></i>(1) manual page for details. Restrictions are imposed on untrusted clients that curtail the mischief they can do. See the SECURITY extension specification for a complete list of these restrictions.</p>
<p>Sites that have better authentication and authorization systems might wish to make use of the hooks in the libraries and the server to provide additional security models.</p> <h2>SIGNALS</h2>
<p>The X server attaches special meaning to the following signals:</p>
<dl> 
<dt><i>SIGHUP</i></dt> 
<dd>This signal causes the server to close all existing connections, free all resources, and restore all defaults. It is sent by the display manager whenever the main user's main application (usually an <i>xterm</i> or window manager) exits to force the server to clean up and prepare for the next user.</dd> 
<dt><i>SIGTERM</i></dt> 
<dd>This signal causes the server to exit cleanly.</dd> 
<dt><i>SIGUSR1</i></dt> 
<dd>This signal is used quite differently from either of the above. When the server starts, it checks to see if it has inherited SIGUSR1 as SIG_IGN instead of the usual SIG_DFL. In this case, the server sends a SIGUSR1 to its parent process after it has set up the various connection schemes. <i>Xdm</i> uses this feature to recognize when connecting to the server is possible.</dd>
</dl> <h2>FONTS</h2>
<p>The X server can obtain fonts from directories and/or from font servers. The list of directories and font servers the X server uses when trying to open a font is controlled by the <i>font path</i>.</p>
<p>The default font path is __default_font_path__ .</p>
<p>The font path can be set with the <b>-fp</b> option or by <i><a href="/docs/linux/man/1-xset/">xset</a></i>(1) after the server has started.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/X<b>n</b>.hosts</i></dt> 
<dd>Initial access control list for display number <b>n</b></dd> 
<dt><i>/usr/share/fonts/X11/misc,</i></dt> 
<dd>/usr/share/fonts/X11/75dpi, <br/> /usr/share/fonts/X11/100dpi Bitmap font directories</dd> 
<dt><i>/usr/share/fonts/X11/Type1</i></dt> 
<dd>Outline font directories</dd> 
<dt><i>/usr/share/nx/rgb</i></dt> 
<dd>Color database</dd> 
<dt><i>/tmp/.X11-unix/X<b>n</b></i></dt> 
<dd>Unix domain socket for display number <b>n</b></dd> 
<dt><i>/tmp/rcX<b>n</b></i></dt> 
<dd>Kerberos 5 replay cache for display number <b>n</b></dd>
</dl> <h2>SEE ALSO</h2>
<p>Protocols: <i>X Window System Protocol,</i> <i>NX Compression Protocol,</i> <i>The X Font Service Protocol,</i> <i>X Display Manager Control Protocol</i></p>
<p>Fonts: <i><a href="/docs/linux/man/1-bdftopcf/">bdftopcf</a></i>(1), <i><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></i>(1), <i><a href="/docs/linux/man/1-mkfontscale/">mkfontscale</a></i>(1), <i>xfs</i>(1), <i><a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a></i>(1), <i><a href="/docs/linux/man/1-xfontsel/">xfontsel</a></i>(1), <i><a href="/docs/linux/man/1-xfd/">xfd</a></i>(1), <i>X Logical Font Description Conventions</i></p>
<p>Security: <i>Xsecurity</i>(__miscmansuffix__), <i><a href="/docs/linux/man/1-xauth/">xauth</a></i>(1), <i>Xau</i>(1), <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1), <i><a href="/docs/linux/man/1-xhost/">xhost</a></i>(1), <i>xfwp</i>(1), <i>Security Extension Specification</i></p>
<p>Starting the server: <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1), <i><a href="/docs/linux/man/1-xinit/">xinit</a></i>(1)</p>
<p>Controlling the server once started: <i><a href="/docs/linux/man/1-xset/">xset</a></i>(1), <i><a href="/docs/linux/man/1-xsetroot/">xsetroot</a></i>(1), <i><a href="/docs/linux/man/1-xhost/">xhost</a></i>(1)</p>
<p>Server-specific man pages: <i>Xdec</i>(1), <i>XmacII</i>(1), <i>Xsun</i>(1), <i><a href="/docs/linux/man/1-xnest/">Xnest</a></i>(1), <i><a href="/docs/linux/man/1-xvfb/">Xvfb</a></i>(1), <i>XFree86</i>(1), <i>XDarwin</i>(1).</p>
<p>Server internal documentation: <i>Definition of the Porting Layer for the X v11 Sample Server</i></p> <h2>AUTHORS</h2>
<p>The first sample X server was originally written by Susan Angebranndt, Raymond Drewry, Philip Karlton, and Todd Newman, from Digital Equipment Corporation, with support from a large cast. It has since been extensively rewritten by Keith Packard and Bob Scheifler, from MIT. Dave Wiggins took over post-R5 and made substantial improvements.</p>
<p>The first implementation of nx-X11 (version 1.x up to 3.5.x) was written by NoMachine (maintained until 2011).</p>
<p>The current implementation of nx-X11 is maintained by various projects, amongst others The Arctica Project, TheQVD (Qindel Group) and X2Go.</p>
<p>This manual page was written by Per Hansen &lt;spamhans@yahoo.de&gt;, and modified by Marcelo Boveto Shima &lt;marceloshima@gmail.com&gt; and Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;. In 2016, the original Xserver.man page shipped with nx-X11 was merged into the <b>nxagent</b> man page and received a major update by Mike Gabriel &lt;mike.gabriel@das-netzwerkteam.de&gt;.</p>
