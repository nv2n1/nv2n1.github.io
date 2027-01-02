---
title: "wdm(1)"
name: "wdm"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wdm/"
description: "wdm – WINGs Display Manager"
---

<p>wdm – WINGs Display Manager</p> <h2>SYNOPSIS</h2>
<pre><code>wdm [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>wdm</b> is an X display manager based on the original X11 X Display Manager (xdm). It features numerous functionality improvements, including the ability to reboot or halt the machine (once the proper password has been supplied) and to select from a list of available X sessions to start. The look of the login panel is somewhat configurable, too.</p> <h2>OPTIONS</h2>
<p>Except for <b>-config</b>, all of these options can be specified as resources.</p>
<dl> 
<dt><b>-config</b> <i>configuration_file</i></dt> 
<dd>Names the configuration file, which specifies resources to control the behavior of <i>wdm</i>. <i>#configdir#/wdm-config</i> is the default.</dd> 
<dt><b>-nodaemon</b></dt> 
<dd>Specifies ``false'' as the value for the <b>DisplayManager.daemonMode</b> resource. This suppresses the normal daemon behavior, which is for <i>wdm</i> to close all file descriptors, disassociate itself from the controlling terminal, and put itself in the background when it first starts up.</dd> 
<dt><b>-debug</b> <i>debug_level</i></dt> 
<dd>Specifies the numeric value for the <b>DisplayManager.debugLevel</b> resource. A non-zero value causes <i>wdm</i> to print lots of debugging statements to the terminal; it also disables the <b>DisplayManager.daemonMode</b> resource, forcing <i>wdm</i> to run synchronously. To interpret these debugging messages, a copy of the source code for <i>wdm</i> is almost a necessity. No attempt has been made to rationalize or standardize the output.</dd> 
<dt><b>-error</b> <i>error_log_file</i></dt> 
<dd>Specifies the value for the <b>DisplayManager.errorLogFile</b> resource. This file contains errors from <i>wdm</i> as well as anything written to stderr by the various scripts and programs run during the progress of the session.</dd> 
<dt><b>-syslog</b> <i>facility</i></dt> 
<dd>Specifies the value for the <b>DisplayManager.syslogFacility</b> resource. This is factility to use with all messages if log is redirected to syslog.</dd> 
<dt><b>-usesyslog</b></dt> 
<dd>Specifies ``true'' as the value for the <b>DisplayManager.useSyslog</b> resource. This will force all messages go to syslog with facility specified by <b>DisplayManager.syslogFacility</b> resource.</dd> 
<dt><b>-useerrfile</b></dt> 
<dd>Specifies ``false'' as the value for the <b>DisplayManager.useSyslog</b> resource. This will force all messages go to log file specified by <b>DisplayManager.errorLogFile</b> resource.</dd> 
<dt><b>-resources</b> <i>resource_file</i></dt> 
<dd>Specifies the value for the <b>DisplayManager*resources</b> resource. This file is loaded using <i>xrdb</i> to specify configuration parameters for the authentication widget.</dd> 
<dt><b>-server</b> <i>server_entry</i></dt> 
<dd>Specifies the value for the <b>DisplayManager.servers</b> resource.</dd> 
<dt><b>-udpPort</b> <i>port_number</i></dt> 
<dd>Specifies the value for the <b>DisplayManager.requestPort</b> resource. This sets the port-number which <i>wdm</i> will monitor for XDMCP requests. As XDMCP uses the registered well-known UDP port 177, this resource should not be changed except for debugging. If set to 0 wdm will not listen for XDMCP or Chooser requests.</dd> 
<dt><b>-session</b> <i>session_program</i></dt> 
<dd>Specifies the value for the <b>DisplayManager*session</b> resource. This indicates the program to run as the session after the user has logged in.</dd> 
<dt><b>-xrm</b> <i>resource_specification</i></dt> 
<dd>Allows an arbitrary resource to be specified, as in most X Toolkit applications.</dd>
</dl> <h2>RESOURCES</h2>
<p>At many stages the actions of <i>wdm</i> can be controlled through the use of its configuration file, which is in the X resource format. Some resources modify the behavior of <i>wdm</i> on all displays, while others modify its behavior on a single display. Where actions relate to a specific display, the display name is inserted into the resource name between ``DisplayManager'' and the final resource name segment.</p>
<p>For local displays, the resource name and class are as read from the <i>Xservers</i> file.</p>
<p>For remote displays, the resource name is what the network address of the display resolves to. See the <b>removeDomain</b> resource. The name must match exactly; <i>wdm</i> is not aware of all the network aliases that might reach a given display. If the name resolve fails, the address is used. The resource class is as sent by the display in the XDMCP Manage request.</p>
<p>Because the resource manager uses colons to separate the name of the resource from its value and dots to separate resource name parts, <i>wdm</i> substitutes underscores for both dots and colons when generating the resource name. For example, <b>DisplayManager.expo_x_org_0.startup</b> is the name of the resource which defines the startup shell file for the ``expo.x.org:0'' display.</p>
<dl> 
<dt><b>DisplayManager.servers</b></dt> 
<dd>This resource either specifies a file name full of server entries, one per line (if the value starts with a slash), or a single server entry. See the section <b>Local Server Specification</b> for the details.</dd> 
<dt><b>DisplayManager.requestPort</b></dt> 
<dd>This indicates the UDP port number which <i>wdm</i> uses to listen for incoming XDMCP requests. Unless you need to debug the system, leave this with its default value of 177.</dd> 
<dt><b>DisplayManager.errorLogFile</b></dt> 
<dd>Error output is normally directed at the system console. To redirect it, set this resource to a file name. A method to send these messages to <i>syslog</i> should be developed for systems which support it; however, the wide variety of interfaces precludes any system-independent implementation. This file also contains any output directed to stderr by the <i>Xsetup, Xstartup, Xsession</i> and <i>Xreset</i> files, so it will contain descriptions of problems in those scripts as well.</dd> 
<dt><b>DisplayManager.debugLevel</b></dt> 
<dd>If the integer value of this resource is greater than zero, reams of debugging information will be printed. It also disables daemon mode, which would redirect the information into the bit-bucket, and allows non-root users to run <i>wdm,</i> which would normally not be useful.</dd> 
<dt><b>DisplayManager.daemonMode</b></dt> 
<dd>Normally, <i>wdm</i> attempts to make itself into a daemon process unassociated with any terminal. This is accomplished by forking and leaving the parent process to exit, then closing file descriptors and releasing the controlling terminal. In some environments this is not desired (in particular, when debugging). Setting this resource to ``false'' will disable this feature.</dd> 
<dt><b>DisplayManager.pidFile</b></dt> 
<dd>The filename specified will be created to contain an ASCII representation of the process-id of the main <i>wdm</i> process. <i>Xdm</i> also uses file locking on this file to attempt to eliminate multiple daemons running on the same machine, which would cause quite a bit of havoc.</dd> 
<dt><b>DisplayManager.lockPidFile</b></dt> 
<dd>This is the resource which controls whether <i>wdm</i> uses file locking to keep multiple display managers from running amok. On System V, this uses the <i>lockf</i> library call, while on BSD it uses <i>flock.</i></dd> 
<dt><b>DisplayManager.authDir</b></dt> 
<dd>This names a directory under which <i>wdm</i> stores authorization files while initializing the session. The default value is <i>#configdir#.</i> Can be overridden for specific displays by DisplayManager.<i>DISPLAY</i>.authFile.</dd> 
<dt><b>DisplayManager.autoRescan</b></dt> 
<dd>This boolean controls whether <i>wdm</i> rescans the configuration, servers, access control and authentication keys files after a session terminates and the files have changed. By default it is ``true.'' You can force <i>wdm</i> to reread these files by sending a SIGHUP to the main process.</dd> 
<dt><b>DisplayManager.removeDomainname</b></dt> 
<dd>When computing the display name for XDMCP clients, the name resolver will typically create a fully qualified host name for the terminal. As this is sometimes confusing, <i>wdm</i> will remove the domain name portion of the host name if it is the same as the domain name of the local host when this variable is set. By default the value is ``true.''</dd> 
<dt><b>DisplayManager.keyFile</b></dt> 
<dd>XDM-AUTHENTICATION-1 style XDMCP authentication requires that a private key be shared between <i>wdm</i> and the terminal. This resource specifies the file containing those values. Each entry in the file consists of a display name and the shared key. By default, <i>wdm</i> does not include support for XDM-AUTHENTICATION-1, as it requires DES which is not generally distributable because of United States export restrictions.</dd> 
<dt><b>DisplayManager.accessFile</b></dt> 
<dd>To prevent unauthorized XDMCP service and to allow forwarding of XDMCP IndirectQuery requests, this file contains a database of hostnames which are either allowed direct access to this machine, or have a list of hosts to which queries should be forwarded to. The format of this file is described in the section <b>XDMCP Access Control.</b></dd> 
<dt><b>DisplayManager.exportList</b></dt> 
<dd>A list of additional environment variables, separated by white space, to pass on to the <i>Xsetup</i>, <i>Xstartup</i>, <i>Xsession</i>, and <i>Xreset</i> programs.</dd> 
<dt><b>DisplayManager.randomFile</b></dt> 
<dd>A file to checksum to generate the seed of authorization keys. This should be a file that changes frequently. The default is <i>/dev/urandom</i>.</dd> 
<dt><b>DisplayManager.greeterLib</b></dt> 
<dd>On systems that support a dynamically-loadable greeter library, the name of the library. The default is <i>/usr/lib/X11/xdm/libXdmGreet.so</i>. <i>This not used in Debian.</i></dd> 
<dt><b>DisplayManager.choiceTimeout</b></dt> 
<dd>Number of seconds to wait for display to respond after user has selected a host from the chooser. If the display sends an XDMCP IndirectQuery within this time, the request is forwarded to the chosen host. Otherwise, it is assumed to be from a new session and the chooser is offered again. Default is 15.</dd> 
<dt><b>DisplayManager.sourceAddress</b></dt> 
<dd>Use the numeric IP address of the incoming connection on multihomed hosts instead of the host name. This is to avoid trying to connect on the wrong interface which might be down at this time.</dd> 
<dt><b>DisplayManager.willing</b></dt> 
<dd>This specifies a program which is run (as) root when an an XDMCP BroadcastQuery is received and this host is configured to offer XDMCP display management. The output of this program may be displayed on a chooser window. If no program is specified, the string <i>Willing to manage</i> is sent.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.resources</b></dt> 
<dd>This resource specifies the name of the file to be loaded by <i>xrdb</i> as the resource database onto the root window of screen 0 of the display. The <i>Xsetup</i> program, the Login widget, and <i>chooser</i> will use the resources set in this file. This resource data base is loaded just before the authentication procedure is started, so it can control the appearance of the login window. See the section <b>Authentication Widget,</b> which describes the various resources that are appropriate to place in this file. There is no default value for this resource, but <i>#configdir#/Xresources</i> is the conventional name.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.chooser</b></dt> 
<dd>Specifies the program run to offer a host menu for Indirect queries redirected to the special host name CHOOSER. <i>/usr/lib/X11/xdm/chooser</i> is the default. See the sections <b>XDMCP Access Control</b> and <b>Chooser</b>.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.xrdb</b></dt> 
<dd>Specifies the program used to load the resources. By default, <i>wdm</i> uses <i>/usr/bin/xrdb</i>.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.cpp</b></dt> 
<dd>This specifies the name of the C preprocessor which is used by <i>xrdb</i>.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.setup</b></dt> 
<dd>This specifies a program which is run (as root) before offering the Login window. This may be used to change the appearance of the screen around the Login window or to put up other windows (e.g., you may want to run <i>xconsole</i> here). By default, no program is run. The conventional name for a file used here is <i>Xsetup</i>. See the section <b>Setup Program.</b></dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.startup</b></dt> 
<dd>This specifies a program which is run (as root) after the authentication process succeeds. By default, no program is run. The conventional name for a file used here is <i>Xstartup</i>. See the section <b>Startup Program.</b></dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.session</b></dt> 
<dd>This specifies the session to be executed (not running as root). By default, <i>/usr/bin/x-terminal-emulator</i> is run. The conventional name is <i>Xsession</i>. See the section <b>Session Program.</b></dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.reset</b></dt> 
<dd>This specifies a program which is run (as root) after the session terminates. By default, no program is run. The conventional name is <i>Xreset</i>. See the section <b>Reset Program.</b></dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.openDelay</b></dt> 
 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.openRepeat</b></dt> 
 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.openTimeout</b></dt> 
 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.startAttempts</b></dt> 
<dd>These numeric resources control the behavior of <i>wdm</i> when attempting to open intransigent servers. <b>openDelay</b> is the length of the pause (in seconds) between successive attempts, <b>openRepeat</b> is the number of attempts to make, <b>openTimeout</b> is the amount of time to wait while actually attempting the open (i.e., the maximum time spent in the <i><a href="/docs/linux/man/2-connect/">connect</a></i>(2) system call) and <b>startAttempts</b> is the number of times this entire process is done before giving up on the server. After <b>openRepeat</b> attempts have been made, or if <b>openTimeout</b> seconds elapse in any particular attempt, <i>wdm</i> terminates and restarts the server, attempting to connect again. This process is repeated <b>startAttempts</b> times, at which point the display is declared dead and disabled. Although this behavior may seem arbitrary, it has been empirically developed and works quite well on most systems. The default values are 5 for <b>openDelay</b>, 5 for <b>openRepeat</b>, 30 for <b>openTimeout</b> and 4 for <b>startAttempts</b>.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.pingInterval</b></dt> 
 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.pingTimeout</b></dt> 
<dd>To discover when remote displays disappear, <i>wdm</i> occasionally pings them, using an X connection and <i>XSync</i> calls. <b>pingInterval</b> specifies the time (in minutes) between each ping attempt, <b>pingTimeout</b> specifies the maximum amount of time (in minutes) to wait for the terminal to respond to the request. If the terminal does not respond, the session is declared dead and terminated. By default, both are set to 5 minutes. If you frequently use X terminals which can become isolated from the managing host, you may wish to increase this value. The only worry is that sessions will continue to exist after the terminal has been accidentally disabled. <i>wdm</i> will not ping local displays. Although it would seem harmless, it is unpleasant when the workstation session is terminated as a result of the server hanging for NFS service and not responding to the ping.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.terminateServer</b></dt> 
<dd>This boolean resource specifies whether the X server should be terminated when a session terminates (instead of resetting it). This option can be used when the server tends to grow without bound over time, in order to limit the amount of time the server is run. The default value is ``false.''</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.userPath</b></dt> 
<dd><i>Xdm</i> sets the PATH environment variable for the session to this value. It should be a colon separated list of directories; see <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) for a full description. ``:/bin:/usr/bin:/usr/games'' is a common setting. The default value can be specified at build time in the X system configuration file with DefaultUserPath.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.systemPath</b></dt> 
<dd><i>Xdm</i> sets the PATH environment variable for the startup and reset scripts to the value of this resource. The default for this resource is specified at build time by the DefaultSystemPath entry in the system configuration file; ``/etc:/bin:/usr/bin'' is a common choice. Note the absence of ``.'' from this entry. This is a good practice to follow for root; it avoids many common Trojan Horse system penetration schemes.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.systemShell</b></dt> 
<dd><i>Xdm</i> sets the SHELL environment variable for the startup and reset scripts to the value of this resource. It is <i>/bin/sh</i> by default.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.failsafeClient</b></dt> 
<dd>If the default session fails to execute, <i>wdm</i> will fall back to this program. This program is executed with no arguments, but executes using the same environment variables as the session would have had (see the section <b>Session Program</b>). By default, <i>/usr/bin/x-terminal-emulator</i> is used.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.grabServer</b></dt> 
 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.grabTimeout</b></dt> 
<dd>To improve security, <i>wdm</i> grabs the server and keyboard while reading the login name and password. The <b>grabServer</b> resource specifies if the server should be held for the duration of the name/password reading. When ``false,'' the server is ungrabbed after the keyboard grab succeeds, otherwise the server is grabbed until just before the session begins. The default is ``false.'' The <b>grabTimeout</b> resource specifies the maximum time <i>wdm</i> will wait for the grab to succeed. The grab may fail if some other client has the server grabbed, or possibly if the network latencies are very high. This resource has a default value of 3 seconds; you should be cautious when raising it, as a user can be spoofed by a look-alike window on the display. If the grab fails, <i>wdm</i> kills and restarts the server (if possible) and the session.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.authorize</b></dt> 
 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.authName</b></dt> 
<dd><b>authorize</b> is a boolean resource which controls whether <i>wdm</i> generates and uses authorization for the local server connections. If authorization is used, <b>authName</b> is a list of authorization mechanisms to use, separated by white space. XDMCP connections dynamically specify which authorization mechanisms are supported, so <b>authName</b> is ignored in this case. When <b>authorize</b> is set for a display and authorization is not available, the user is informed by having a different message displayed in the login widget. By default, <b>authorize</b> is ``true.'' <b>authName</b> is ``MIT-MAGIC-COOKIE-1,'' or, if XDM-AUTHORIZATION-1 is available, ``XDM-AUTHORIZATION-1 MIT-MAGIC-COOKIE-1.''</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.authFile</b></dt> 
<dd>This file is used to communicate the authorization data from <i>wdm</i> to the server, using the <b>-auth</b> server command line option. It should be kept in a directory which is not world-writable as it could easily be removed, disabling the authorization mechanism in the server. If not specified, a name is generated from DisplayManager.authDir and the name of the display.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.authComplain</b></dt> 
<dd>If set to ``false,'' disables the use of the <b>unsecureGreeting</b> in the login window. See the section <b>Authentication Widget.</b> The default is ``true.''</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.resetSignal</b></dt> 
<dd>The number of the signal <i>wdm</i> sends to reset the server. See the section <b>Controlling the Server.</b> The default is 1 (SIGHUP).</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.termSignal</b></dt> 
<dd>The number of the signal <i>wdm</i> sends to terminate the server. See the section <b>Controlling the Server.</b> The default is 15 (SIGTERM).</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.resetForAuth</b></dt> 
<dd>The original implementation of authorization in the sample server reread the authorization file at server reset time, instead of when checking the initial connection. As <i>wdm</i> generates the authorization information just before connecting to the display, an old server would not get up-to-date authorization information. This resource causes <i>wdm</i> to send SIGHUP to the server after setting up the file, causing an additional server reset to occur, during which time the new authorization information will be read. The default is ``false,'' which will work for all MIT servers.</dd> 
<dt><b>DisplayManager.</b><i>DISPLAY</i><b>.userAuthDir</b></dt> 
<dd>When <i>wdm</i> is unable to write to the usual user authorization file ($HOME/.Xauthority), it creates a unique file name in this directory and points the environment variable XAUTHORITY at the created file. It uses <i>/tmp</i> by default.</dd> 
<dt><b>DisplayManager.wdmLogin</b></dt> 
<dd>Specifies the path to <i>wdmLogin</i>(1x)</dd> 
<dt><b>DisplayManager.wdmWm</b></dt> 
<dd>Is a colon separated list of window managers to use as options in the login panel. Note that if you include the path to the window manager, it will look <i>ugly</i>. You may set this resource to None if you want only NoChange to appear.</dd> 
<dt><b>DisplayManager.wdmLogo</b></dt> 
<dd>Path to the logo pixmap, several formats are accepted, read <i>wdmLogin</i>(1x) to find out more.</dd> 
<dt><b>DisplayManager.wdmHelpFile</b></dt> 
<dd>Path to a text file which will be displayed in the help panel, read <i>wdmLogin</i>(1x) to find out more.</dd> 
<dt><b>DisplayManager.wdmDefaultUser</b></dt> 
<dd>a default username which will be used if no username is typed.</dd> 
<dt><b>DisplayManager.wdmDefaultPasswd</b></dt> 
<dd>the clear text password of the default user above. BE VERY CAREFUL when using this two resources, and don't forget to do: chmod 600 wdm-config ; chown root.root wdm-config</dd> 
<dt><b>DisplayManager.wdmBg</b></dt> 
<dd>Background specification. Read the <b>BACKGROUND IMAGE SPECIFICATION</b> section to find out about the format. If this is not specified, then the background is <b>not</b> set.</dd> 
<dt><b>DisplayManager.wdmReboot</b></dt> 
<dd>Reboot command.</dd> 
<dt><b>DisplayManager.wdmHalt</b></dt> 
<dd>Halt command.</dd> 
<dt><b>DisplayManager.wdmVerify</b></dt> 
<dd>If true, verify user's identity for reboot/halt/exit.</dd> 
<dt><b>DisplayManager.wdmRoot</b></dt> 
<dd>If true, user must be root to exit.</dd> 
<dt><b>DisplayManager.wdmAnimations</b></dt> 
<dd>If true, enable animations consisting of shaking the panel (if an error) and rolling up the panel (when closing it). If false, animations are disabled.</dd> 
<dt><b>DisplayManager.wdmLocale</b></dt> 
<dd>LANG environment variable will be set to value of this resource before starting wdmLogin.</dd> 
<dt><b>DisplayManger.wdmCursorTheme</b></dt> 
<dd>If you have recent version of XFree with support for transparent cursors you can select cursor theme to use on login panel. XCURSOR_THEME environment variable will be set to value of this resource before starting wdmLogin.</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>The default location of the <i>wdm</i> configuration file is <i>#configdir#/wdm-config</i></p>
<p>Here is a reasonable configuration file, which could be named <i>wdm-config</i>:</p>
<pre>	DisplayManager.servers:	/usr/lib/X11/xdm/Xservers
	DisplayManager.errorLogFile:	/usr/lib/X11/xdm/xdm-errors
	DisplayManager*resources:	/usr/lib/X11/xdm/Xresources
	DisplayManager*startup:	/usr/lib/X11/xdm/Xstartup
	DisplayManager*session:	/usr/lib/X11/xdm/Xsession
	DisplayManager.pidFile:	/usr/lib/X11/xdm/xdm-pid
	DisplayManager._0.authorize:	true
	DisplayManager*authorize:	false
</pre>
<p>Note that this file mostly contains references to other files. Note also that some of the resources are specified with ``*'' separating the components. These resources can be made unique for each different display, by replacing the ``*'' with the display-name, but normally this is not very useful. See the <b>Resources</b> section for a complete discussion. If the entry is a host name, all comparisons are done using network addresses, so any name which converts to the correct network address may be used. For patterns, only canonical host names are used in the comparison, so ensure that you do not attempt to match aliases. Preceding either a host name or a pattern with a `!' character causes hosts which match that entry to be excluded.</p>
<p>To only respond to Direct queries for a host or pattern, it can be followed by the optional ``NOBROADCAST'' keyword. This can be used to prevent an wdm server from appearing on menus based on Broadcast queries.</p>
<p>An Indirect entry also contains a host name or pattern, but follows it with a list of host names or macros to which indirect queries should be sent.</p>
<p>A macro definition contains a macro name and a list of host names and other macros that the macro expands to. To distinguish macros from hostnames, macro names start with a `%' character. Macros may be nested.</p>
<p>Indirect entries may also specify to have <i>wdm</i> run <i>chooser</i> to offer a menu of hosts to connect to. See the section <b>Chooser</b>.</p>
<p>When checking access for a particular display host, each entry is scanned in turn and the first matching entry determines the response. Direct and Broadcast entries are ignored when scanning for an Indirect entry and vice-versa.</p>
<p>Blank lines are ignored, `#' is treated as a comment delimiter causing the rest of that line to be ignored, and `\<i>newline</i>' causes the newline to be ignored, allowing indirect host lists to span multiple lines.</p>
<p>Here is an example Xaccess file:</p>

<pre>#
# Xaccess - XDMCP access control file
#
#
# Direct/Broadcast query entries
#
!xtra.lcs.mit.edu	# disallow direct/broadcast service for xtra
bambi.ogi.edu	# allow access from this particular display
*.lcs.mit.edu	# allow access from any display in LCS
*.deshaw.com	NOBROADCAST	# allow only direct access
*.gw.com			# allow direct and broadcast
#
# Indirect query entries
#
%HOSTS	expo.lcs.mit.edu xenon.lcs.mit.edu \
	excess.lcs.mit.edu kanga.lcs.mit.edu
extract.lcs.mit.edu	xenon.lcs.mit.edu	#force extract to contact xenon
!xtra.lcs.mit.edu	dummy	#disallow indirect access
*.lcs.mit.edu	%HOSTS	#all others get to choose</pre> <h2>RESOURCES FILE</h2>
<p>The <i>Xresources</i> file is loaded onto the display as a resource database using <i>xrdb.</i> As the authentication widget reads this database before starting up, it usually contains parameters for that widget:</p>
<pre>	xlogin*login.translations: #override\
		Ctrl&lt;Key&gt;R: abort-display()\n\
		&lt;Key&gt;F1: set-session-argument(failsafe) finish-field()\n\
		&lt;Key&gt;Return: set-session-argument() finish-field()
	xlogin*borderWidth: 3
	xlogin*greeting: CLIENTHOST
	#ifdef COLOR
	xlogin*greetColor: CadetBlue
	xlogin*failColor: red
	#endif
</pre>
<p>Please note the translations entry; it specifies a few new translations for the widget which allow users to escape from the default session (and avoid troubles that may occur in it). Note that if #override is not specified, the default translations are removed and replaced by the new value, not a very useful result as some of the default translations are quite useful (such as ``&lt;Key&gt;: insert-char ()'' which responds to normal typing).</p>
<p>This file may also contain resources for the setup program and <i>chooser</i>.</p> <h2>SETUP PROGRAM</h2>
<p>The <i>Xsetup</i> file is run after the server is reset, but before the Login window is offered. The file is typically a shell script. It is run as root, so should be careful about security. This is the place to change the root background or bring up other windows that should appear on the screen along with the Login widget.</p>
<p>In addition to any specified by <b>DisplayManager.exportList</b>, the following environment variables are passed:</p>
<pre>	DISPLAY	the associated display name
	PATH	the value of <b>DisplayManager.</b><i>DISPLAY</i><b>.systemPath</b>
	SHELL	the value of <b>DisplayManager.</b><i>DISPLAY</i><b>.systemShell</b>
	XAUTHORITY	may be set to an authority file</pre>
<p>Note that since <i>wdm</i> grabs the keyboard, any other windows will not be able to receive keyboard input. They will be able to interact with the mouse, however; beware of potential security holes here. If <b>DisplayManager.</b><i>DISPLAY</i><b>.grabServer</b> is set, <i>Xsetup</i> will not be able to connect to the display at all. Resources for this program can be put into the file named by <b>DisplayManager.</b><i>DISPLAY</i><b>.resources</b>.</p>
<p>Here is a sample <i>Xsetup</i> script:</p>
<pre>	#!/bin/sh
	# Xsetup_0 - setup script for one workstation
	xcmsdb &lt; /usr/local/lib/monitors/alex.0
	xconsole -geometry 480x130-0-0 -notify -verbose -exitOnFail &amp;
</pre> <h2>BACKGROUND IMAGE SPECIFICATION</h2>
<p>There are several possible ways of specifying a background image. The generic format is <i>type</i>:<i>image</i>. <i>type</i> can be any of:</p>
<dl> 
<dt><b>none</b></dt> 
<dd>The backgound is <b>not</b> set.</dd> 
<dt><b>solid</b></dt> 
<dd>it renders a solid background, and <i>image</i> is a color name</dd> 
<dt><b>hgradient</b>, <b>vgradient</b>, <b>dgradient</b></dt> 
<dd>a gradient (either horizontal, vertical or diagonal) will be rendered. <i>image</i> is <b>comma separated</b> of color names, and any number of colors can be specified.</dd> 
<dt><b>pixmap</b></dt> 
<dd>a pixmap will be used for the background. <i>image</i> is the full path to an image file (tiff, png, jpeg and xpm allowed) and it will be scaled to use the full screen.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>wdmLogin</b>(1x)</p> <h2>AUTHOR</h2>
<p>wdm was written by Gene Czarcinski &lt;genec@mindspring.com&gt;. wdm is based on work by Tom Rothamel and xdm, (c) 1988 X Consortium</p>
<p>This man page was written by Marcelo Magallon &lt;mmagallo@debian.org&gt; and extensively modified by Noah Meyerhans &lt;noahm@debian.org&gt;. Much of the content was taken from xdm's manual page.</p>
