---
title: "Xtigervnc(1)"
name: "xtigervnc"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xtigervnc/"
description: "Xtigervnc – the X VNC server"
---

<p>Xtigervnc – the X VNC server</p> <h2>SYNOPSIS</h2>
<pre><code>Xtigervnc [options] :display#</code></pre><h2>DESCRIPTION</h2>
<p><b>Xtigervnc</b> is the X VNC (Virtual Network Computing) server. It is based on a standard X server, but it has a &quot;virtual&quot; screen rather than a physical one. X applications display themselves on it as if it were a normal X display, but they can only be accessed via a VNC viewer - see <b>xtigervncviewer</b>(1).</p>
<p>So Xtigervnc is really two servers in one. To the applications it is an X server, and to the remote VNC users it is a VNC server. By convention we have arranged that the VNC server display number will be the same as the X server display number, which means you can use eg. snoopy:2 to refer to display 2 on machine &quot;snoopy&quot; in both the X world and the VNC world.</p>
<p>The best way of starting <b>Xtigervnc</b> is via <b>tigervncsession</b>. This sets up the environment appropriately and starts a desktop environment. See the manual page for <b>tigervncsession</b>(8) for more information.</p>
 <h2>OPTIONS</h2>
<p><b>Xtigervnc</b> takes lots of options - running <b>Xtigervnc -help</b> gives a list. Many of these are standard X server options, which are described in the <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1) manual page. In addition to options which can only be set via the command-line, there are also &quot;parameters&quot; which can be set both via the command-line and through the <b>tigervncconfig</b>(1) program.</p>

<dl> 
<dt><b>-depth <i>depth</i></b></dt> 
<dd>Specify the pixel depth in bits of the desktop to be created. Default is 24, other possible values are 16 and 32. Anything else is likely to cause strange behaviour by applications and may prevent the server from starting at all.</dd> 
<dt><b>-geometry <i>width</i>x<i>height</i></b></dt> 
<dd>Specify the size of the desktop to be created. Default is 1024x768.</dd> 
<dt><b>-help</b></dt> 
<dd>List all the options and parameters</dd> 
<dt><b>-inetd</b></dt> 
<dd>This significantly changes Xtigervnc's behaviour so that it can be launched from inetd. See the section below on usage with inetd.</dd> 
<dt><b>-pixelformat <i>format</i></b></dt> 
<dd>Specify pixel format for server to use (BGRnnn or RGBnnn). The default for depth 16 is RGB565 and for depth 24 and 32 is RGB888.</dd> 
<dt><b>-rendernode <i>path</i></b></dt> 
<dd>DRM render node to use for DRI3 GPU acceleration. Specify an empty path to disable DRI3. Default is <b>auto</b> which makes <b>Xtigervnc</b> pick a suitable available render node.  </dd>
</dl> <h2>PARAMETERS</h2>
<p>VNC parameters can be set both via the command-line and through the <b>tigervncconfig</b>(1) program, and with a VNC-enabled Xorg server via Options entries in the xorg.conf file.</p>
<p>Parameters can be turned on with -<i>param</i> or off with -<i>param</i>=0. Parameters which take a value can be specified as -<i>param</i> <i>value</i>. Other valid forms are <i>param</i><b>=</b><i>value</i> -<i>param</i>=<i>value</i> --<i>param</i>=<i>value</i>. Parameter names are case-insensitive.</p>

<dl> 
<dt><b>-AcceptCutText</b></dt> 
<dd>Accept clipboard updates from clients. Default is on.</dd> 
<dt><b>-AcceptKeyEvents</b></dt> 
<dd>Accept key press and release events from clients. Default is on.</dd> 
<dt><b>-AcceptPointerEvents</b></dt> 
<dd>Accept pointer movement and button events from clients. Default is on.</dd> 
<dt><b>-AcceptSetDesktopSize</b></dt> 
<dd>Accept requests to resize the size of the desktop. Default is on.</dd> 
<dt><b>-AllowOverride</b></dt> 
<dd>Comma separated list of parameters that can be modified using VNC extension. Parameters can be modified for example using <b>tigervncconfig</b>(1) program from inside a running session.</dd> 
<dt><b>-AlwaysShared</b></dt> 
<dd>Always treat incoming connections as shared, regardless of the client-specified setting. Default is off.</dd> 
<dt><b>-AvoidShiftNumLock</b></dt> 
<dd>Key affected by NumLock often require a fake Shift to be inserted in order for the correct symbol to be generated. Turning on this option avoids these extra fake Shift events but may result in a slightly different symbol (e.g. a Return instead of a keypad Enter).</dd> 
<dt><b>-BlacklistThreshold <i>count</i></b></dt> 
<dd>The number of unauthenticated connection attempts allowed from any individual host before that host is black-listed. Default is 5.</dd> 
<dt><b>-BlacklistTimeout <i>seconds</i></b></dt> 
<dd>The initial timeout applied when a host is first black-listed. The host cannot re-attempt a connection until the timeout expires. Default is 10.</dd> 
<dt><b>-CompareFB <i>mode</i></b></dt> 
<dd>Perform pixel comparison on framebuffer to reduce unnecessary updates. Can be either <b>0</b> (off), <b>1</b> (always) or <b>2</b> (auto). Default is <b>2</b>.</dd> 
<dt><b>-desktop <i>desktop-name</i></b></dt> 
<dd>Each desktop has a name which may be displayed by the viewer. It defaults to &quot;&lt;user&gt;@&lt;hostname&gt;&quot;.</dd> 
<dt><b>-DisconnectClients</b></dt> 
<dd>Disconnect existing clients if an incoming connection is non-shared. Default is on. If <b>DisconnectClients</b> is false, then a new non-shared connection will be refused while there is a client active. When combined with <b>NeverShared</b> this means only one client is allowed at a time.</dd> 
<dt><b>-FrameRate <i>fps</i></b></dt> 
<dd>The maximum number of updates per second sent to each client. If the screen updates any faster then those changes will be aggregated and sent in a single update to the client. Note that this only controls the maximum rate and a client may get a lower rate when resources are limited. Default is <b>60</b>.</dd> 
<dt><b>-GnuTLSPriority <i>priority</i></b></dt> 
<dd>GnuTLS priority string that controls the TLS session’s handshake algorithms. See the GnuTLS manual for possible values. For GnuTLS &lt; 3.6.3 the default value will be <b>NORMAL</b> to use upstream default. For newer versions of GnuTLS system-wide crypto policy will be used.</dd> 
<dt><b>-IdleTimeout <i>seconds</i></b></dt> 
<dd>The number of seconds after which an idle VNC connection will be dropped. Default is 0, which means that idle connections will never be dropped.</dd> 
<dt><b>-ImprovedHextile</b></dt> 
<dd>Use improved compression algorithm for Hextile encoding which achieves better compression ratios by the cost of using slightly more CPU time. Default is on.</dd> 
<dt><b>-interface <i>IP address</i></b></dt> 
<dd>Listen on interface. By default Xtigervnc listens on all available interfaces.</dd> 
<dt><b>-localhost</b></dt> 
<dd>Only allow connections from the same machine. Useful if you use SSH and want to stop non-SSH connections from any other hosts.</dd> 
<dt><b>-Log <i>logname</i>:<i>dest</i>:<i>level</i>[, ...]</b></dt> 
<dd>Configures the debug log settings. <i>dest</i> can currently be <b>stderr</b>, <b>stdout</b> or <b>syslog</b>, and <i>level</i> is between 0 and 100, 100 meaning most verbose output. <i>logname</i> is usually <b>*</b> meaning all, but you can target a specific source file if you know the name of its &quot;LogWriter&quot;. Default is <b>*:stderr:30</b>.</dd> 
<dt><b>-MaxConnectionTime <i>seconds</i></b></dt> 
<dd>Terminate when a client has been connected for <i>N</i> seconds. Default is 0.</dd> 
<dt><b>-MaxCutText <i>bytes</i></b></dt> 
<dd>The maximum size of a clipboard update that will be accepted from a client. Default is <b>262144</b>.</dd> 
<dt><b>-MaxDisconnectionTime <i>seconds</i></b></dt> 
<dd>Terminate when no client has been connected for <i>N</i> seconds. Default is 0.</dd> 
<dt><b>-MaxIdleTime <i>seconds</i></b></dt> 
<dd>Terminate after <i>N</i> seconds of user inactivity. Default is 0.</dd> 
<dt><b>-NeverShared</b></dt> 
<dd>Never treat incoming connections as shared, regardless of the client-specified setting. Default is off.</dd> 
<dt><b>-pam_service <i>name</i>, -PAMService <i>name</i></b></dt> 
<dd>PAM service name to use when authentication users using any of the &quot;Plain&quot; security types. Default is <b>vnc</b>.</dd> 
<dt><b>-Password <i>password</i></b></dt> 
<dd>Obfuscated binary encoding of the password which clients must supply to access the server. Using this parameter is insecure, use <b>PasswordFile</b> parameter instead.</dd> 
<dt><b>-PasswordFile <i>passwd-file</i>, -rfbauth <i>passwd-file</i></b></dt> 
<dd>Password file for VNC authentication. There is no default, you should specify the password file explicitly. Password file should be created with the <b>tigervncpasswd</b>(1) utility. The file is accessed each time a connection comes in, so it can be changed on the fly.</dd> 
<dt><b>-PlainUsers <i>user-list</i></b></dt> 
<dd>A comma separated list of user names that are allowed to authenticate via any of the &quot;Plain&quot; security types (Plain, TLSPlain, etc.). Specify <b>*</b> to allow any user to authenticate using this security type. Specify <b>%u</b> to allow the user of the server process. Default is to deny all users.</dd> 
<dt><b>-Protocol3.3</b></dt> 
<dd>Always use protocol version 3.3 for backwards compatibility with badly-behaved clients. Default is off.</dd> 
<dt><b>-QueryConnect</b></dt> 
<dd>Prompts the user of the desktop to explicitly accept or reject incoming connections. Default is off. <p>The <b>tigervncconfig</b>(1) program must be running on the desktop in order for QueryConnect to be supported.</p> </dd> 
<dt><b>-QueryConnectTimeout <i>seconds</i></b></dt> 
<dd>Number of seconds to show the Accept connection dialog before rejecting the connection. Default is <b>10</b>.</dd> 
<dt><b>-RawKeyboard</b></dt> 
<dd>Send keyboard events straight through and avoid mapping them to the current keyboard layout. This effectively makes the keyboard behave according to the layout configured on the server instead of the layout configured on the client. Default is off.</dd> 
<dt><b>-RemapKeys <i>mapping</i></b></dt> 
<dd>Sets up a keyboard mapping. <i>mapping</i> is a comma-separated string of character mappings, each of the form <i>char</i>-&gt;<i>char</i>, or <i>char</i>&lt;&gt;<i>char</i>, where <i>char</i> is a hexadecimal keysym. For example, to exchange the &quot; and @ symbols you would specify the following:  </dd>
</dl>
<p>RemapKeys=0x22&lt;&gt;0x40</p>
<dl> 
<dt><b>-RequireUsername</b></dt> 
<dd>Require username for the RSA-AES security types. Default is off.</dd> 
<dt><b>-rfbport <i>port</i></b></dt> 
<dd>Specifies the TCP port on which Xtigervnc listens for connections from viewers (the protocol used in VNC is called RFB - &quot;remote framebuffer&quot;). The default is 5900 plus the display number. Specify <b>-1</b> to disable listening on a TCP port.</dd> 
<dt><b>-rfbunixmode <i>mode</i></b></dt> 
<dd>Specifies the mode of the Unix domain socket. The default is 0600.</dd> 
<dt><b>-rfbunixpath <i>path</i></b></dt> 
<dd>Specifies the path of a Unix domain socket on which Xtigervnc listens for connections from viewers.</dd> 
<dt><b>-RSAKey <i>path</i></b></dt> 
<dd>Path to the RSA key for the RSA-AES security types (<b>RA2</b>, <b>RA2ne</b>, <b>RA2_256</b> and <b>RA2ne_256</b>) in PEM format.</dd> 
<dt><b>-SecurityTypes <i>sec-types</i></b></dt> 
<dd>Specify which security scheme to use for incoming connections. Valid values are a comma separated list of <b>None</b>, <b>VncAuth</b>, <b>Plain</b>, <b>TLSNone</b>, <b>TLSVnc</b>, <b>TLSPlain</b>, <b>X509None</b>, <b>X509Vnc</b>, <b>X509Plain</b>, <b>RA2</b>, <b>RA2ne</b>, <b>RA2_256</b> and <b>RA2ne_256</b>. Default is <b>TLSVnc,VncAuth</b>.</dd> 
<dt><b>-SendCutText</b></dt> 
<dd>Send clipboard changes to clients. Default is on.</dd> 
<dt><b>-SendPrimary</b></dt> 
<dd>Send the primary selection and cut buffer to the server as well as the clipboard selection. Default is on.</dd> 
<dt><b>-SetPrimary</b></dt> 
<dd>Set the primary selection as well as the clipboard selection. Default is on.</dd> 
<dt><b>-UseBlacklist</b></dt> 
<dd>Temporarily reject connections from a host if it repeatedly fails to authenticate. Default is on.</dd> 
<dt><b>-UseIPv4</b></dt> 
<dd>Use IPv4 for incoming and outgoing connections. Default is on.</dd> 
<dt><b>-UseIPv6</b></dt> 
<dd>Use IPv6 for incoming and outgoing connections. Default is on.</dd> 
<dt><b>-X509Cert <i>path</i></b></dt> 
<dd>Path to a X509 certificate in PEM format to be used for all X509 based security types (X509None, X509Vnc, etc.).</dd> 
<dt><b>-X509Key <i>path</i></b></dt> 
<dd>Private key counter part to the certificate given in <b>X509Cert</b>. Must also be in PEM format. <p>Allowing override of parameters such as <b>PAMService</b> or <b>PasswordFile</b> can negatively impact security if Xtigervnc runs under different user than the programs allowed to override the parameters.</p> <p>When <b>NoClipboard</b> parameter is set, allowing override of <b>SendCutText</b> and <b>AcceptCutText</b> has no effect.</p> <p>Default is <b>desktop,AcceptPointerEvents,SendCutText,AcceptCutText,SendPrimary,SetPrimary</b>.</p>  </dd>
</dl> <h2>USAGE WITH INETD</h2>
<p>By configuring the <b>inetd</b>(1) service appropriately, Xtigervnc can be launched on demand when a connection comes in, rather than having to be started manually. When given the <b>-inetd</b> option, instead of listening for TCP connections on a given port it uses its standard input and standard output. There are two modes controlled by the wait/nowait entry in the inetd.conf file.</p>
<p>In the nowait mode, Xtigervnc uses its standard input and output directly as the connection to a viewer. It never has a listening socket, so cannot accept further connections from viewers (it can however connect out to listening viewers by use of the tigervncconfig program). Further viewer connections to the same TCP port result in inetd spawning off a new Xtigervnc to deal with each connection. When the connection to the viewer dies, the Xtigervnc and any associated X clients die. This behaviour is most useful when combined with the XDMCP options -query and -once. An typical example in inetd.conf might be (all on one line):</p>
<p>5950 stream tcp nowait nobody /usr/local/bin/Xtigervnc Xtigervnc -inetd -query localhost -once securitytypes=none</p>
<p>In this example a viewer connection to :50 will result in a new Xtigervnc for that connection which should display the standard XDM login screen on that machine. It is usually OK to accept connections without a VNC password, since the user still needs to log in via XDM in this case.</p>
<p>In the wait mode, when the first connection comes in, inetd gives the listening socket to Xtigervnc. This means that for a given TCP port, there is only ever one Xtigervnc at a time. Further viewer connections to the same port are accepted by the same Xtigervnc in the normal way. Even when the original connection is broken, the Xtigervnc will continue to run. If this is used with the XDMCP options -query and -once, the Xtigervnc and associated X clients will die when the user logs out of the X session in the normal way. It is important to use a VNC password in this case. A typical entry in inetd.conf might be:</p>
<p>5951 stream tcp wait james /usr/local/bin/Xtigervnc Xtigervnc -inetd -query localhost -once passwordFile=/home/james/.config/tigervnc/passwd</p>
<p>In fact typically, you would have one entry for each user who uses VNC regularly, each of whom has their own dedicated TCP port which they use. In this example, when user &quot;james&quot; connects to :51, he enters his VNC password, then gets the XDM login screen where he logs in in the normal way. However, unlike the previous example, if he disconnects, the session remains persistent, and when he reconnects he will get the same session back again. When he logs out of the X session, the Xtigervnc will die, but of course a new one will be created automatically the next time he connects.</p>
 <h2>SEE ALSO</h2>
<p><b>tigervncconfig</b>(1), <b>tigervncpasswd</b>(1), <b>xtigervncviewer</b>(1), <b>tigervncsession</b>(8), <b><a href="/docs/linux/man/1-xserver/">Xserver</a></b>(1), <b>inetd</b>(1) <br/> https://www.tigervnc.org</p>
 <h2>AUTHOR</h2>
<p>Tristan Richardson, RealVNC Ltd. and others.</p>
<p>VNC was originally developed by the RealVNC team while at Olivetti Research Ltd / AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people have since participated in development, testing and support. This manual is part of the TigerVNC software suite.</p>
