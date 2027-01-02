---
title: "tigervncserver(1)"
name: "tigervncserver"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tigervncserver/"
description: "tigervncserver – start or stop a TigerVNC standalone server"
---

<p>tigervncserver – start or stop a TigerVNC standalone server</p> <h2>SYNOPSIS</h2>
<pre><code>tigervncserver [[user@]host][:display#] [-rfbport rfbport#] [-rfbunixpath Unixsocketpath] [-rfbunixmode permissions] [-localhost [yes|no]] [-SecurityTypes sec-types] [-RequireUsername [yes|no]] [-PasswordFile|-rfbauth passwd-file] [-PlainUsers user-list] [-PAMService|-pam_service service-name] [-X509Key cert-key-file] [-X509Cert cert-file] [-RSAKey rsa-key-file] [-fg] [-useold] [-verbose] [-dry-run] [-geometry &lt;width&gt;x&lt;height&gt;] [-wmDecoration &lt;width&gt;x&lt;height&gt;] [-xdisplaydefaults] [-xstartup script] [-noxstartup] [-desktop desktop-name] [-depth depth] [-pixelformat format] [-autokill [yes|no]] [-fp font-path] [-pidfile pid-file-path] [Xtigervnc options...] [-- X session or command with optional options...]
tigervncserver -kill [[user@]host][:display#|:*] [-rfbport rfbport#] [-rfbunixpath Unixsocketpath] [-dry-run] [-verbose] [-clean]
tigervncserver -list [[user@]host][:display#|:*] [-rfbport rfbport#] [-rfbunixpath Unixsocketpath] [-cleanstale]
tigervncserver -version</code></pre><h2>DESCRIPTION</h2>
<p><b>tigervncserver is used to start a TigerVNC (Virtual Network Computing)</b> desktop. <b>tigervncserver</b> is a Perl wrapper script which simplifies the process of starting an instance of the <b>Xtigervnc</b> VNC server. It runs <b>Xtigervnc</b> with appropriate options and starts some X applications to be displayed in the TigerVNC desktop. <b>tigervncserver<b> can be run with no options at all. In this case it will</b></b> <b>choose the first available display number (usually :1), start </b><b>Xtigervnc</b><b></b> <b>as that display, and run a couple of basic applications to get you started. You</b> <b>can also specify the display number, in which case it will use that number if</b> <b>it is available and exit if not, e.g.:</b></p>

<p>tigervncserver :13</p>
<p>Moreover, a username and a hostname can be given to start the <b>tigervncserver</b> via SSH on the given machine under the provided user account, e.g.:</p>

<p>tigervncserver franz@kopernikus:13</p>
<p>Note that this <b>requires the same version</b> of the <b>tigervncserver</b> wrapper script on the remote machine as is on the local machine.</p>
<p>Creating the file <i>~/.config/tigervnc/xstartup</i> allows you to change the applications run at startup (but note that this will not affect an existing desktop).</p>
<p>System defaults for this wrapper script are found in <i>/etc/tigervnc/vncserver-config-defaults</i>. These defaults can be overwritten by the user defaults given in <i>~/.config/tigervnc/config.pl</i> (see the <b>tigervnc.conf</b>(5x) man page). Next, command-line options overwrite the settings in both tigervnc configuration files. Finally, options from <i>/etc/tigervnc/vncserver-config-mandatory</i> have the highest priority overwriting all previous settings.</p>
<p><b>WARNING! There is nothing stopping users from constructing their own wrapper</b> <b>script that calls Xtigervnc directly to bypass any options defined in the</b> <b>/etc/tigervnc/vncserver-config-mandatory configuration file.</b></p> <h2>OPTIONS</h2>
<p>You can get a list of options by giving <b>-h</b> as an option to <b>tigervncserver</b>. In addition to the options listed below, any unrecognized options will be passed to <b>Xtigervnc</b> – see the <b>Xtigervnc</b>(1) man page or &quot;<b>Xtigervnc -help</b>&quot; for details.</p>
<dl> 
<dt><i>:display#</i></dt> 
<dd>Specifies the X11 display to be created by the <b>Xtigervnc</b> server.</dd> 
<dt><b>-rfbport <i>rfbport#</i></b></dt> 
<dd>Specifies the TCP port on which <b>Xtigervnc</b> listens for connections from viewers (the protocol used in VNC is called RFB – &quot;remote framebuffer&quot;). The default is 5900 plus the display number display#. To disable, specify -1.</dd> 
<dt><b>-rfbunixpath <i>Unix socket path</i></b></dt> 
<dd>Specifies a path to be used for listening on as a Unix domain socket by the <b>Xtigervnc</b> server. No Unix domain socket is created if this option is not provided.</dd> 
<dt><b>-rfbunixmode <i>permissions</i></b></dt> 
<dd>Specifies the mode of the Unix domain socket. The default is <i>0600</i>.</dd> 
<dt><b>-localhost<i> [</i><i>yes</i><i>|</i><i>no</i><i>]</i></b></dt> 
<dd>Should the TigerVNC server only listen on localhost for incoming TigerVNC connections. Useful if you use SSH and want to stop non-SSH connections from any other hosts. If the option is not specified, then the behavior is as follows: We will only listen on localhost if the <i>sec-types</i> list does not contain any <i>TLS*</i> or <i>X509*</i> security types or if the list contains at least one <i>*None</i> security type. Otherwise, we will listen on all network addresses of the machine.</dd> 
<dt><b>-SecurityTypes <i>sec-types</i></b></dt> 
<dd>Specify which security scheme to use for incoming connections. Valid values are a comma-separated list of <i>None</i>, <i>VncAuth</i>, <i>Plain</i>, <i>TLSNone</i>, <i>TLSVnc</i>, <i>TLSPlain</i>, <i>X509None</i>, <i>X509Vnc</i>, <i>X509Plain</i>, <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, and <i>RA2ne_256</i>. Default is <i>VncAuth</i> if <b>-localhost</b> is not given and <i>VncAuth,TLSVnc</i> if <b>-localhost</b> <i>no</i> is given.</dd> 
<dt><b>-RequireUsername<i> [</i><i>yes</i><i>|</i><i>no</i><i>]</i></b></dt> 
<dd>Specifies for the <i>RSA-AES</i> security types (i.e., <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, and <i>RA2ne_256</i>) if authentication should be performed via Unix username and password (<b>-RequireUsername</b><i> yes</i><b>) or the VNC</b> <b>password file (</b><b>-RequireUsername</b><i> no</i><b>). The default is to perform</b> <b>authentication via the VNC password file.</b></dd> 
<dt><b>-PasswordFile <i>passwd-file</i> | -rfbauth <i>passwd-file</i></b></dt> 
<dd>Specifies the file containing the password used to authenticate viewers for the security types <i>VncAuth</i>, <i>TLSVnc</i>, <i>X509Vnc</i>, <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, and <i>RA2ne_256</i>. The default password file is <i>~/.config/tigervnc/passwd</i>. For the <i>RSA-AES</i> security types, authentication via the VNC password file is only performed in case <b>-RequireUsername</b> is <i>no</i>, which is the default.</dd> 
<dt><b>-PlainUsers <i>user-list</i></b></dt> 
<dd>Specifies a comma-separated list of user names that are allowed to authenticate via any of the<i> *Plain</i> security types (<i>Plain</i>, <i>TLSPlain</i>, etc.) or the <i>RSA-AES</i> security types (<i>RA2</i>, <i>RA2ne</i>, etc.) in case <b>-RequireUsername</b> is <i>yes</i>. Specify <i>*</i> to allow any user to authenticate using these security types. The default only allows the user who has started the <b>tigervncserver</b> wrapper script.</dd> 
<dt><b>-PAMService </b><i>service-name</i><b> | </b><b>-pam_service </b><i>service-name</i><b></b></dt> 
<dd>Specifies the PAM service name to use when authenticating users using any of the <i> *Plain</i> security types or the <i>RSA-AES</i> security types in case <b>-RequireUsername</b> is <i>yes</i>. Default is<b> vnc</b> if /etc/pam.d/vnc is present and <b>tigervnc</b> otherwise. The tigervnc-common package ships the <i>/etc/pam.d/tigervnc</i> PAM service configuration for use by <b>tigervncserver</b>.</dd> 
<dt><b>-X509Cert<b> </b><i>cert-path</i><b> and</b><b> -X509Key</b><b> </b><i>key-path</i><b></b></b></dt> 
<dd>Path to a X509 certificate in PEM format to be used for all <i>X509</i> based security types (i.e., <i>X509None</i>, <i>X509Vnc</i>, etc.) as well as its private key also in PEM format. If the certificate and its key are not provided via the<b> -X509Cert</b> and<b> -X509Key</b> command-line options or their corresponding configuration parameters in the configuration files <i>/etc/tigervnc/vncserver-config-defaults</i>, <i>~/.config/tigervnc/config.pl</i>, or <i>/etc/tigervnc/vncserver-config-mandatory</i>, then the <b>tigervncserver</b> wrapper script auto-generates a self-signed certificate. The auto-generated self-signed certificate and its private key are stored in the files ~/.config/tigervnc/<i>host</i>-SrvCert.pem and ~/.config/tigervnc/<i>host</i>-SrvKey.pem.</dd> 
<dt><b>-RSAKey<i> </i><i>rsa-key-path</i><i></i></b></dt> 
<dd>Path to an RSA key in PEM format used by all <i>RSA-AES</i> security types. If the RSA key is not provided via the<b> -RSAKey</b> command-line option or the corresponding configuration parameter in the configuration files <i>/etc/tigervnc/vncserver-config-defaults</i>, <i>~/.config/tigervnc/config.pl</i>, or <i>/etc/tigervnc/vncserver-config-mandatory</i>, then the <b>tigervncserver</b> wrapper script auto-generates an RSA key. The auto-generated key is stored in the file ~/.config/tigervnc/<i>host</i>-SrvRsaKey.pem.</dd> 
<dt><b>-fg</b></dt> 
<dd>Runs the <b>Xtigervnc</b> server as a foreground process. Thus, the server can be aborted with CTRL-C.</dd> 
<dt><b>-useold</b></dt> 
<dd>Only start a new TigerVNC server if a VNC server for your account is not already running on the requested display number <i>display#</i> and RFB port <i>rfbport#</i>. If no display number is requested, a new TigerVNC server will only be started if there is no TigerVNC server running under your user account. In any case, information about the newly started TigerVNC server or the reused TigerVNC server session will be printed.</dd> 
<dt><b>-verbose</b></dt> 
<dd>This will turn on some debug output.</dd> 
<dt><b>-dry-run</b></dt> 
<dd>Do not actually do anything, but only perform the checks if the requested action would be possible. For example, there will be checks performed for the availability of the requested display number display#.</dd> 
<dt><b>-geometry <i>&lt;width&gt;x&lt;height&gt;</i></b></dt> 
<dd>This option specifies the size of the desktop to be created. On default, a 1920x1200 desktop is created.</dd> 
<dt><b>-wmDecoration <i>&lt;width&gt;x&lt;height&gt;</i></b></dt> 
<dd>sets the adjustment of the dimensions derived by <b> -xdisplaydefaults</b> to accommodate the window decoration used by the X11 window manager. This is used to fully display the VNC desktop even if the VNC viewer is not in full screen mode.</dd> 
<dt><b>-xdisplaydefaults</b></dt> 
<dd>The<b> -xdisplaydefaults</b> option can be used to derive values for the above three options, i.e., <b> -geometry</b> to<b> -pixelformat</b>, from the running X session. The derived dimensions are adjusted by the <b> -wmDecoration</b> option.</dd> 
<dt><b>-xstartup <i>script</i></b></dt> 
<dd>Run a custom startup script, instead of <i>~/.config/tigervnc/xstartup</i>, after launching <b>Xtigervnc</b>. This is useful to run full-screen applications.</dd> 
<dt><b>-noxstartup</b></dt> 
<dd>Do not run the <i>~/.config/tigervnc/xstartup</i> script after launching <b>Xtigervnc</b>. This option allows you to manually start a window manager in your TigerVNC session.</dd> 
<dt><b>-desktop <i>desktop-name</i></b></dt> 
<dd>Each desktop has a name which may be displayed by the viewer. It defaults to &quot;<i>host</i>:<i>display#</i> (<i>username</i>)&quot; but you can change it with this option. It is passed in to the Xtigervnc-session script via the $VNCDESKTOP environment variable, allowing you to run a different set of applications according to the name of the desktop.</dd> 
<dt><b>-depth <i>depth</i></b></dt> 
<dd>Specify the pixel depth in bits of the desktop to be created. Default is 24, other possible values are 16 and 32. Anything else is likely to cause strange behaviour by applications and may prevent the server from starting at all.</dd> 
<dt><b>-pixelformat <i>format</i></b></dt> 
<dd>Specify pixel format for the server to use (BGRnnn or RGBnnn). The default for depth 16 is RGB565 (meaning the most significant five bits represent red, the next six green, and the least significant five represent blue) and for depth 24 and 32 is RGB888.</dd> 
<dt><b>-autokill<i> [</i><i>yes</i><i>|</i><i>no</i><i>]</i></b></dt> 
<dd>The <b>-autokill</b> option is enabled by default. If enabled, the TigerVNC server is automatically killed when the Xtigervnc-session script exits. In most cases, this has the effect of terminating <b>Xtigervnc</b> when the user logs out of the window manager. To disable this, use <b>-autokill</b> <i>no</i>.</dd> 
<dt><b>-fp <i>font-path</i></b></dt> 
<dd>Specifies a font path. Otherwise, if no font path is configured, the <b>Xtigervnc</b> server will use its own preferred method of font handling.</dd> 
<dt><b>-pidfile</b></dt> 
<dd>Specifies the file that stores the pid of the Xtigervnc server to be started.</dd> 
<dt><b>--</b><i> X session</i></dt> 
<dd>This special option can be used to control which X session type will be started. This should match one of the files in <i>/usr/share/xsessions</i>. For example, if there is a file called <i>gnome.desktop</i>, then <b>--</b> <i>gnome</i> would start this X session.</dd> 
<dt><b>-kill <i>[[</i><i>user@</i><i>]</i><i>host</i><i>][</i><i>:display#</i><i>|</i><i>:*</i><i>] [</i><b>-rfbport </b><i>rfbport#</i><b>]</b></b></dt> 
<dd>This kills a TigerVNC server previously started with <b>tigervncserver</b> or <b>x0tigervncserver</b>. It does this by killing the <b>Xtigervnc</b> process, whose process ID is stored in the file ~/.config/tigervnc/<i>host</i>:<i>rfbport#</i>.pid. This can be useful so you can write &quot;tigervncserver -kill $DISPLAY&quot;, e.g., at the end of your Xtigervnc-session file after a particular application exits. If<b></b> <b>:*</b> is given, then <b>tigervncserver</b> tries to kill all <b>Xtigervnc</b> processes with pidfiles in <i>~/.config/tigervnc</i> on the local machine. If no display number is given, then <b>tigervncserver</b> tries to kill the <b>Xtigervnc</b> processes of the user on the local machine if only one such process is running and has a pidfile in <i>~/.config/tigervnc</i>. If a <i>host</i> is specified, then <b>tigervncserver</b> will use SSH to kill a <b>Xtigervnc</b> process on the remote machine.</dd> 
<dt><b>-clean</b></dt> 
<dd>If given with<b> -kill</b>, then the logfile ~/.config/tigervnc/<i>host</i>:<i>rfbport#</i>.log is also removed.</dd> 
<dt><b>-list <i>[[</i><i>user@</i><i>]</i><i>host</i><i>][</i><i>:display#</i><i>|</i><i>:*</i><i>] [</i><b>-rfbport </b><i>rfbport#</i><b>]</b></b></dt> 
<dd>This lists all running TigerVNC servers previously started with <b>tigervncserver</b> or <b>x0tigervncserver</b>. If a<i> host</i> is specified, then <b>tigervncserver</b> will use SSH to list VNC desktops on the remote machine. Stale entries are marked with (stale) in the output.</dd> 
<dt><b>-cleanstale</b></dt> 
<dd>If given with <b>-list</b>, then stale entries – resulting from missed cleanups of pidfiles in <i>~/.config/tigervnc</i> as well as stale X11 locks and sockets in /tmp due to <b>Xtigervnc</b> or <b>X0tigervnc</b> server crashes – are cleaned up and not shown in the output of <b>-list</b>.</dd>
</dl> <h2>FILES</h2>
<p>Several TigerVNC-related files are found in the <i>~/.config/tigervnc</i> directory:</p>
<dl> 
<dt><i>~/.config/tigervnc/xstartup</i></dt> 
<dd>A shell script specifying X applications to be run when a TigerVNC desktop is started. If it doesn't exist, the system default provided in <i>/etc/tigervnc/vncserver-config-defaults</i> is used. A mandatory start script can also be given in <i>/etc/tigervnc/vncserver-config-mandatory</i>.</dd> 
<dt><i>~/.config/tigervnc/passwd</i></dt> 
<dd>The TigerVNC password file for the security types <i>VncAuth</i>, <i>TLSVnc</i>, and <i>X509Vnc</i>.</dd> 
<dt><i>~/.config/tigervnc/&lt;host&gt;:&lt;display#&gt;.log</i></dt> 
<dd>The log file for the VNC server and the applications started by Xtigervnc-session.</dd> 
<dt><i>~/.config/tigervnc/&lt;host&gt;:&lt;display#&gt;.pid</i></dt> 
<dd>Identifies the VNC server process ID, used by the<b> -kill</b> option.</dd> 
<dt><i>~/.config/tigervnc/&lt;host&gt;-SrvCert.pem<b> and </b><i>&lt;host&gt;-SrvKey.pem</i></i></dt> 
<dd>The security types <i>X509None</i>, <i>X509Vnc</i>, and <i>X509Plain</i> need a certificate and the corresponding private key. If these are not provided via the <b>-X509Cert</b> and<b> -X509Key</b> command-line options or their corresponding configuration parameters in the configuration files <i>/etc/tigervnc/vncserver-config-defaults</i>, <i>~/.config/tigervnc/config.pl</i>, or <i>/etc/tigervnc/vncserver-config-mandatory</i>, then the <b>tigervncserver</b> wrapper script auto-generates a self-signed certificate for the <b>-X509Cert</b> and<b> -X509Key</b> options of the <b>Xtigervnc</b> server. The auto-generated self-signed certificate and its private key are stored in the above given two files. If the user wants their own certificate – instead of the on-demand auto-generated one – they can either specify it via the <b>tigervncserver</b> options <b>-X509Cert</b> and<b> -X509Key</b> or replace the files ~/.config/tigervnc/<i>host</i>-SrvCert.pem and ~/.config/tigervnc/<i>host</i>-SrvKe.pem. These files will not be overwritten once generated by the <b>tigervncserver</b> wrapper script.</dd> 
<dt><i>~/.config/tigervnc/&lt;host&gt;-SrvRsaKey.pem</i></dt> 
<dd>The <i>RSA-AES</i> security types (i.e., <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, and <i>RA2ne_256</i>) need an RSA private key. If this key is not provided via the<b> -RSAKey</b> command-line option or the corresponding parameter in the configuration files <i>/etc/tigervnc/vncserver-config-defaults</i>, <i>~/.config/tigervnc/config.pl</i>, or <i>/etc/tigervnc/vncserver-config-mandatory</i>, then the <b>tigervncserver</b> wrapper script auto-generates an RSA key for the<b> -RSAKey</b> option of the <b>Xtigervnc</b> server. The auto-generated key is stored in the file ~/.config/tigervnc/<i>host</i>-SrvRsaKey.pem.</dd> 
<dt><i>~/.config/tigervnc/config.pl</i></dt> 
<dd>The user configuration file for <b>tigervncserver</b>. To be compatible with the upstream provided wrapper scripts, we will fall back to trying to load configuration from <i>~/.config/tigervnc/config</i> if <i>~/.config/tigervnc/config.pl</i> is not present. Note that the <i>config</i> file uses <b>key=value</b> lines as configuration syntax, while the <i>config.pl</i> and the <i>tigervncserver-config-*</i> files in the <i>/etc/tigervnc</i> directory use <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) syntax.</dd>
</dl>
<p>Furthermore, there are global configuration files for <b>tigervncserver</b> in the <i>/etc/tigervnc</i> directory:</p>
<dl> 
<dt><i>/etc/tigervnc/vncserver-config-defaults</i></dt> 
<dd>The global configuration file specifying the defaults for <b>tigervncserver</b>.</dd> 
<dt><i>/etc/tigervnc/vncserver-config-mandatory</i></dt> 
<dd>If this file exists and defines options to be passed to <b>Xtigervnc</b>, they will override any of the same options defined in a user's <i>config.pl</i> file or ones given on the command line of this wrapper script. This file offers a mechanism to establish some basic form of system-wide policy. <p><b>WARNING! There is nothing stopping users from constructing their own wrapper</b> <b>script that calls Xtigervnc directly to bypass any options defined in the</b> <b>/etc/tigervnc/vncserver-config-mandatory configuration file.</b></p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tigervnc.conf</b>(5x), <b>tigervncconfig</b>(1), <b>tigervncpasswd</b>(1), <b>tigervncsession</b>(8), <b>Xtigervnc</b>(1), <b>xtigervncviewer</b>(1), <b>x0tigervncserver</b>(1) <br/> http://www.tigervnc.org</p> <h2>AUTHOR</h2>
<p>Joachim Falk, Tristan Richardson, RealVNC Ltd., and others. VNC was originally developed by the RealVNC team while at Olivetti Research Ltd / AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people have since participated in development, testing and support. This manual is part of the TigerVNC Debian packaging project.</p>
