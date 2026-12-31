---
title: "xserver(1)"
name: "xserver"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xserver/"
description: "Xserver – X Window System display server"
---

<p>Xserver – X Window System display server</p> <h2>SYNOPSIS</h2>
<pre><code>X [option ...]</code></pre><h2>DESCRIPTION</h2>
<p><i>X</i> is the generic name for the X Window System display server. It is frequently a link or a copy of the appropriate server binary for driving the most frequently used server on a given machine.</p> <h2>STARTING THE SERVER</h2>
<p>The X server is usually started from the X Display Manager program <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1) or a similar display manager program. This utility is run from the system boot files and takes care of keeping the server running, prompting for usernames and passwords, and starting up the user sessions.</p>
<p>Installations that run more than one window system may need to use the <i><a href="/docs/linux/man/1-xinit/">xinit</a></i>(1) utility instead of a display manager. However, <i>xinit</i> is to be considered a tool for building startup scripts and is not intended for use by end users. Site administrators are <b>strongly</b> urged to use a display manager, or build other interfaces for novice users.</p>
<p>The X server may also be started directly by the user, though this method is usually reserved for testing and is not recommended for normal operation. On some platforms, the user must have special permission to start the X server, often because access to certain devices (e.g. <i>/dev/mouse</i>) is restricted. Where applicable, the X server notifies systemd when it is ready to process requests.</p>
<p>When the X server starts up, it typically takes over the display. If you are running on a workstation whose console is the display, you may not be able to log into the console while the server is running.</p> <h2>OPTIONS</h2>
<p>Many X servers have device-specific command line options. See the manual pages for the individual servers for more details; a list of server-specific manual pages is provided in the SEE ALSO section below.</p>
<p>All of the X servers accept the command line options described below. Some X servers may have alternative ways of providing the parameters described here, but the values provided via the command line options should override values specified via other mechanisms.</p>
<dl> 
<dt><b>:<i>displaynumber</i></b></dt> 
<dd>The X server runs as the given <i>displaynumber</i>, which by default is 0. If multiple X servers are to run simultaneously on a host, each must have a unique display number. See the DISPLAY NAMES section of the <i><a href="/docs/linux/man/7-x/">X</a></i>(7) manual page to learn how to specify which display number clients should try to use.</dd> 
<dt><b>-a <i>number</i></b></dt> 
<dd>sets pointer acceleration (i.e. the ratio of how much is reported to how much the user actually moved the pointer).</dd> 
<dt><b>-ac</b></dt> 
<dd>disables host-based access control mechanisms. Enables access by any host, and permits any host to modify the access control list. Use with extreme caution. This option exists primarily for running test suites remotely.</dd> 
<dt><b>-audit <i>level</i></b></dt> 
<dd>sets the audit trail level. The default level is 1, meaning only connection rejections are reported. Level 2 additionally reports all successful connections and disconnects. Level 4 enables messages from the SECURITY extension, if present, including generation and revocation of authorizations and violations of the security policy. Level 0 turns off the audit trail. Audit lines are sent as standard error output.</dd> 
<dt><b>-auth <i>authorization-file</i></b></dt> 
<dd>specifies a file which contains a collection of authorization records used to authenticate access. See also the <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1) and <i><a href="/docs/linux/man/7-xsecurity/">Xsecurity</a></i>(7) manual pages.</dd> 
<dt><b>-background none</b></dt> 
<dd>Asks the driver not to clear the background on startup, if the driver supports that. May be useful for smooth transition with eg. fbdev driver. For security reasons this is not the default as the screen contents might show a previous user session.</dd> 
<dt><b>-br</b></dt> 
<dd>sets the default root window to solid black instead of the standard root weave pattern. This is the default unless -retro or -wr is specified.</dd> 
<dt><b>-bs</b></dt> 
<dd>disables backing store support on all screens.</dd> 
<dt><b>+byteswappedclients</b></dt> 
<dd>Allow connections from clients with an endianess different to that of the server. This is the default unless <b>-byteswappedclients</b> is specified.</dd> 
<dt><b>-byteswappedclients</b></dt> 
<dd>Prohibit connections from clients with an endianess different to that of the server.</dd> 
<dt><b>-c</b></dt> 
<dd>turns off key-click.</dd> 
<dt><b>c <i>volume</i></b></dt> 
<dd>sets key-click volume (allowable range: 0-100).</dd> 
<dt><b>-cc <i>class</i></b></dt> 
<dd>sets the visual class for the root window of color screens. The class numbers are as specified in the X protocol. Not obeyed by all servers.</dd> 
<dt><b>-core</b></dt> 
<dd>causes the server to generate a core dump on fatal errors.</dd> 
<dt><b>-displayfd <i>fd</i></b></dt> 
<dd>specifies a file descriptor in the launching process. Rather than specify a display number, the X server will attempt to listen on successively higher display numbers, and upon finding a free one, will write the display number back on this file descriptor as a newline-terminated string. The -pn option is ignored when using -displayfd.</dd> 
<dt><b>-deferglyphs <i>whichfonts</i></b></dt> 
<dd>specifies the types of fonts for which the server should attempt to use deferred glyph loading. <i>whichfonts</i> can be all (all fonts), none (no fonts), or 16 (16 bit fonts only).</dd> 
<dt><b>-dpi <i>resolution</i></b></dt> 
<dd>sets the resolution for all screens, in dots per inch. To be used when the server cannot determine the screen size(s) from the hardware.</dd> 
<dt><b>dpms</b></dt> 
<dd>enables DPMS (display power management services), where supported. The default state is platform and configuration specific.</dd> 
<dt><b>-dpms</b></dt> 
<dd>disables DPMS (display power management services). The default state is platform and configuration specific.</dd> 
<dt><b>-extension</b><i>extensionName</i></dt> 
<dd>disables named extension. If an unknown extension name is specified, a list of accepted extension names is printed.</dd> 
<dt><b>+extension</b><i>extensionName</i></dt> 
<dd>enables named extension. If an unknown extension name is specified, a list of accepted extension names is printed.</dd> 
<dt><b>-f <i>volume</i></b></dt> 
<dd>sets beep (bell) volume (allowable range: 0-100).</dd> 
<dt><b>-fakescreenfps ps<i></i></b></dt> 
<dd>sets fake presenter screen default fps (allowable range: 1-600).</dd> 
<dt><b>-fp <i>fontPath</i></b></dt> 
<dd>sets the search path for fonts. This path is a comma separated list of directories which the X server searches for font databases. See the FONTS section of this manual page for more information and the default list.</dd> 
<dt><b>-help</b></dt> 
<dd>prints a usage message.</dd> 
<dt><b>-I</b></dt> 
<dd>causes all remaining command line arguments to be ignored.</dd> 
<dt><b>-iglx</b></dt> 
<dd>Prohibit creating indirect GLX contexts. Indirect GLX is of limited use, since it lacks support for many modern OpenGL features and extensions; it's slower than direct contexts; and it opens a large attack surface for protocol parsing errors. This is the default unless +iglx is specified.</dd> 
<dt><b>+iglx</b></dt> 
<dd>Allow creating indirect GLX contexts.</dd> 
<dt><b>-maxbigreqsize <i>size</i></b></dt> 
<dd>sets the maximum big request to <i>size</i> MB.</dd> 
<dt><b>-nocursor</b></dt> 
<dd>disable the display of the pointer cursor.</dd> 
<dt><b>-nolisten <i>trans-type</i></b></dt> 
<dd>disables a transport type. For example, TCP/IP connections can be disabled with <b>-nolisten tcp</b>. This option may be issued multiple times to disable listening to different transport types. Supported transport types are platform dependent, but commonly include: <table> <tr> <td>tcp TCP over IPv4 or IPv6</td> </tr> <tr> <td>inet TCP over IPv4 only</td> </tr> <tr> <td>inet6 TCP over IPv6 only</td> </tr> <tr> <td>unix UNIX Domain Sockets</td> </tr> <tr> <td>local Platform preferred local connection method</td> </tr> </table> </dd> 
<dt><b>-listen <i>trans-type</i></b></dt> 
<dd>enables a transport type. For example, TCP/IP connections can be enabled with <b>-listen tcp</b>. This option may be issued multiple times to enable listening to different transport types.</dd> 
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
<dt><b>-retro</b></dt> 
<dd>starts the server with the classic stipple and cursor visible. The default is to start with a black root window, and to suppress display of the cursor until the first time an application calls XDefineCursor(). For kdrive servers, this implies -zap.</dd> 
<dt><b>-s <i>minutes</i></b></dt> 
<dd>sets screen-saver timeout time in minutes.</dd> 
<dt><b>-su</b></dt> 
<dd>disables save under support on all screens.</dd> 
<dt><b>-seat <i>seat</i></b></dt> 
<dd>seat to run on. Takes a string identifying a seat in a platform specific syntax. On platforms which support this feature this may be used to limit the server to expose only a specific subset of devices connected to the system.</dd> 
<dt><b>-t <i>number</i></b></dt> 
<dd>sets pointer acceleration threshold in pixels (i.e. after how many pixels pointer acceleration should take effect).</dd> 
<dt><b>-terminate <i>[delay]</i></b></dt> 
<dd>causes the server to terminate at server reset, instead of continuing to run. This overrides a previous <b>-noreset</b> command line option. If a delay in seconds is specified, the server waits for at least the delay. At the end of this grace period if no client is connected, the server terminates immediately.</dd> 
<dt><b>-tst</b></dt> 
<dd>disables all testing extensions (e.g., XTEST, XTrap, XTestExtension1, RECORD).</dd> 
<dt><b>tty<i>xx</i></b></dt> 
<dd>ignored, for servers started the ancient way (from init).</dd> 
<dt><b>v</b></dt> 
<dd>sets video-off screen-saver preference.</dd> 
<dt><b>-v</b></dt> 
<dd>sets video-on screen-saver preference.</dd> 
<dt><b>-wr</b></dt> 
<dd>sets the default root window to solid white instead of the standard root weave pattern.</dd> 
<dt><b>-x <i>extension</i></b></dt> 
<dd>loads the specified extension at init. This is a no-op for most implementations.</dd> 
<dt><b>[+-]xinerama</b></dt> 
<dd>enables(+) or disables(-) the XINERAMA extension. The default state is platform and configuration specific.</dd>
</dl> <h2>SERVER DEPENDENT OPTIONS</h2>
<p>Some X servers accept the following options:</p>
<dl> 
<dt><b>-ld <i>kilobytes</i></b></dt> 
<dd>sets the data space limit of the server to the specified number of kilobytes. A value of zero makes the data size as large as possible. The default value of -1 leaves the data space limit unchanged.</dd> 
<dt><b>-lf <i>files</i></b></dt> 
<dd>sets the number-of-open-files limit of the server to the specified number. A value of zero makes the limit as large as possible. The default value of -1 leaves the limit unchanged.</dd> 
<dt><b>-ls <i>kilobytes</i></b></dt> 
<dd>sets the stack space limit of the server to the specified number of kilobytes. A value of zero makes the stack size as large as possible. The default value of -1 leaves the stack space limit unchanged.</dd> 
<dt><b>-maxclients</b></dt> 
<dd><b>64</b>|<b>128</b>|<b>256</b>|<b>512</b> Set the maximum number of clients allowed to connect to the X server. Acceptable values are 64, 128, 256 or 512.</dd> 
<dt><b>-render</b></dt> 
<dd><b>default</b>|<b>mono</b>|<b>gray</b>|<b>color</b> sets the color allocation policy that will be used by the render extension.</dd>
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
</dl> <h2>XDMCP OPTIONS</h2>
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
<dd>XDMCP has an additional display qualifier used in resource lookup for display-specific options. This option sets that value, by default it is &quot;MIT-unspecified&quot; (not a very useful value).</dd> 
<dt><b>-cookie <i>xdm-auth-bits</i></b></dt> 
<dd>When testing XDM-AUTHENTICATION-1, a private key is shared between the server and the manager. This option sets the value of that private data (not that it is very private, being on the command line!).</dd> 
<dt><b>-displayID <i>display-id</i></b></dt> 
<dd>Yet another XDMCP specific value, this one allows the display manager to identify each display so that it can locate the shared key.</dd>
</dl> <h2>XKEYBOARD OPTIONS</h2>
<p>X servers that support the XKEYBOARD (a.k.a. &quot;XKB&quot;) extension accept the following options. All layout files specified on the command line must be located in the XKB base directory or a subdirectory, and specified as the relative path from the XKB base directory. The default XKB base directory is <i>/usr/lib/X11/xkb</i>.</p>
<dl> 
<dt><b>[+-]accessx</b> [ <i>timeout</i> [ <i>timeout_mask</i> [ <i>feedback</i> [ <i>options_mask</i> ] ] ] ]</dt> 
<dd>enables(+) or disables(-) AccessX key sequences.</dd> 
<dt><b>-xkbdir <i>directory</i></b></dt> 
<dd>base directory for keyboard layout files. This option is not available for setuid X servers (i.e., when the X server's real and effective uids are different).</dd> 
<dt><b>-ardelay <i>milliseconds</i></b></dt> 
<dd>sets the autorepeat delay (length of time in milliseconds that a key must be depressed before autorepeat starts).</dd> 
<dt><b>-arinterval <i>milliseconds</i></b></dt> 
<dd>sets the autorepeat interval (length of time in milliseconds that should elapse between autorepeat-generated keystrokes).</dd> 
<dt><b>-xkbmap <i>filename</i></b></dt> 
<dd>loads keyboard description in <i>filename</i> on server startup.</dd>
</dl> <h2>NETWORK CONNECTIONS</h2>
<p>The X server supports client connections via a platform-dependent subset of the following transport types: TCP/IP, Unix Domain sockets, and several varieties of SVR4 local connections. See the DISPLAY NAMES section of the <i><a href="/docs/linux/man/7-x/">X</a></i>(7) manual page to learn how to specify which transport type clients should try to use.</p> <h2>GRANTING ACCESS</h2>
<p>The X server implements a platform-dependent subset of the following authorization protocols: MIT-MAGIC-COOKIE-1, XDM-AUTHORIZATION-1, SUN-DES-1, Host Access, and Server Interpreted. See the <i><a href="/docs/linux/man/7-xsecurity/">Xsecurity</a></i>(7) manual page for information on the operation of these protocols.</p>
<p>Authorization data required by the above protocols is passed to the server in a private file named with the <b>-auth</b> command line option. Each time the server is about to accept the first connection after a reset (or when the server is starting), it reads this file. If this file contains any authorization records, the local host is not automatically allowed access to the server, and only clients which send one of the authorization records contained in the file in the connection setup information will be allowed access. See the <i>Xau</i> manual page for a description of the binary format of this file. See <i><a href="/docs/linux/man/1-xauth/">xauth</a></i>(1) for maintenance of this file, and distribution of its contents to remote hosts.</p>
<p>The X server also uses a host-based access control list for deciding whether or not to accept connections from clients on a particular machine. If no other authorization mechanism is being used, this list initially consists of the host on which the server is running as well as any machines listed in the file <i>/etc/X</i><b>n</b><i>.hosts</i>, where <b>n</b> is the display number of the server. Each line of the file should contain either an Internet hostname (e.g. expo.lcs.mit.edu) or a complete name in the format <i>family</i>:<i>name</i> as described in the <i><a href="/docs/linux/man/1-xhost/">xhost</a></i>(1) manual page. There should be no leading or trailing spaces on any lines. For example:</p>

<pre>joesworkstation
corporate.company.com
inet:bigcpu
local:</pre><p>Users can add or remove hosts from this list and enable or disable access control using the <i>xhost</i> command from the same machine as the server.</p>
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
<p>The default font path is /usr/share/fonts/X11/misc,/usr/share/fonts/X11/cyrillic,/usr/share/fonts/X11/100dpi/:unscaled,/usr/share/fonts/X11/75dpi/:unscaled,/usr/share/fonts/X11/Type1,/usr/share/fonts/X11/100dpi,/usr/share/fonts/X11/75dpi,built-ins .</p>
<p>A special kind of directory can be specified using the <b>catalogue</b>: prefix. Directories specified this way can contain symlinks pointing to the real font directories. See the FONTPATH.D section for details.</p>
<p>The font path can be set with the <b>-fp</b> option or by <i><a href="/docs/linux/man/1-xset/">xset</a></i>(1) after the server has started.</p> <h2>FONTPATH.D</h2>
<p>You can specify a special kind of font path in the form <b>catalogue:&lt;dir&gt;</b>. The directory specified after the catalogue: prefix will be scanned for symlinks and each symlink destination will be added as a local fontfile FPE.</p>
<p>The symlink can be suffixed by attributes such as '<b>unscaled</b>', which will be passed through to the underlying fontfile FPE. The only exception is the newly introduced '<b>pri</b>' attribute, which will be used for ordering the font paths specified by the symlinks.</p>
<p>An example configuration:</p>

<pre>    75dpi:unscaled:pri=20 -&gt; /usr/share/X11/fonts/75dpi
    ghostscript:pri=60 -&gt; /usr/share/fonts/default/ghostscript
    misc:unscaled:pri=10 -&gt; /usr/share/X11/fonts/misc
    type1:pri=40 -&gt; /usr/share/X11/fonts/Type1
    type1:pri=50 -&gt; /usr/share/fonts/default/Type1</pre>
<p>This will add /usr/share/X11/fonts/misc as the first FPE with the attribute 'unscaled', second FPE will be /usr/share/X11/fonts/75dpi, also with the attribute 'unscaled' etc. This is functionally equivalent to setting the following font path:</p>

<pre>    /usr/share/X11/fonts/misc:unscaled,
    /usr/share/X11/fonts/75dpi:unscaled,
    /usr/share/X11/fonts/Type1,
    /usr/share/fonts/default/Type1,
    /usr/share/fonts/default/ghostscript</pre>
 <h2>FILES</h2>
<dl> 
<dt><i>/etc/X<b>n</b>.hosts</i></dt> 
<dd>Initial access control list for display number <b>n</b></dd> 
<dt><i>/usr/share/fonts/X11/misc</i>,<i>/usr/share/fonts/X11/75dpi</i>,<i>/usr/share/fonts/X11/100dpi</i></dt> 
<dd>Bitmap font directories</dd> 
<dt><i>/usr/share/fonts/X11/TTF</i>,<i>/usr/share/fonts/X11/Type1</i></dt> 
<dd>Outline font directories</dd> 
<dt><i>/tmp/.X11-unix/X<b>n</b></i></dt> 
<dd>Unix domain socket for display number <b>n</b></dd> 
<dt><i>/usr/adm/X<b>n</b>msgs</i></dt> 
<dd>Error log file for display number <b>n</b> if run from <i><a href="/docs/linux/man/8-init/">init</a></i>(8)</dd> 
<dt><i>/usr/lib/X11/xdm/xdm-errors</i></dt> 
<dd>Default error log file if the server is run from <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1)</dd>
</dl> <h2>SEE ALSO</h2>
<p>General information: <i><a href="/docs/linux/man/7-x/">X</a></i>(7)</p>
<p>Protocols: <i>X Window System Protocol,</i> <i>The X Font Service Protocol,</i> <i>X Display Manager Control Protocol</i></p>
<p>Fonts: <i><a href="/docs/linux/man/1-bdftopcf/">bdftopcf</a></i>(1), <i><a href="/docs/linux/man/1-mkfontdir/">mkfontdir</a></i>(1), <i><a href="/docs/linux/man/1-mkfontscale/">mkfontscale</a></i>(1), <i>xfs</i>(1), <i><a href="/docs/linux/man/1-xlsfonts/">xlsfonts</a></i>(1), <i><a href="/docs/linux/man/1-xfontsel/">xfontsel</a></i>(1), <i><a href="/docs/linux/man/1-xfd/">xfd</a></i>(1), <i>X Logical Font Description Conventions</i></p>
<p>Keyboards: <i><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a></i>(7)</p>
<p>Security: <i><a href="/docs/linux/man/7-xsecurity/">Xsecurity</a></i>(7), <i><a href="/docs/linux/man/1-xauth/">xauth</a></i>(1), <i>Xau</i>(1), <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1), <i><a href="/docs/linux/man/1-xhost/">xhost</a></i>(1) <i>Security Extension Specification</i></p>
<p>Starting the server: <i><a href="/docs/linux/man/1-startx/">startx</a></i>(1), <i><a href="/docs/linux/man/1-xdm/">xdm</a></i>(1), <i><a href="/docs/linux/man/1-xinit/">xinit</a></i>(1)</p>
<p>Controlling the server once started: <i><a href="/docs/linux/man/1-xset/">xset</a></i>(1), <i><a href="/docs/linux/man/1-xsetroot/">xsetroot</a></i>(1), <i><a href="/docs/linux/man/1-xhost/">xhost</a></i>(1), <i><a href="/docs/linux/man/1-xinput/">xinput</a></i>(1), <i><a href="/docs/linux/man/1-xrandr/">xrandr</a></i>(1)</p>
<p>Server-specific man pages: <i><a href="/docs/linux/man/1-xorg/">Xorg</a></i>(1), <i><a href="/docs/linux/man/1-xwayland/">Xwayland</a></i>(1), <i><a href="/docs/linux/man/1-xephyr/">Xephyr</a></i>(1), <i><a href="/docs/linux/man/1-xnest/">Xnest</a></i>(1), <i><a href="/docs/linux/man/1-xvfb/">Xvfb</a></i>(1), <i>Xquartz</i>(1), <i>XWin</i>(1).</p>
<p>Server internal documentation: <i>Definition of the Porting Layer for the X v11 Sample Server</i></p> <h2>AUTHORS</h2>
<p>The sample server was originally written by Susan Angebranndt, Raymond Drewry, Philip Karlton, and Todd Newman, from Digital Equipment Corporation, with support from a large cast. It has since been extensively rewritten by Keith Packard and Bob Scheifler, from MIT. Dave Wiggins took over post-R5 and made substantial improvements.</p>
