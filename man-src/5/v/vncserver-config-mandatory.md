---
title: "vncserver-config-mandatory(5)"
name: "vncserver-config-mandatory"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vncserver-config-mandatory/"
description: "tigervnc.conf – configuration files for Virtual Network Computing"
---

<p>tigervnc.conf – configuration files for Virtual Network Computing</p> <h2>SYNOPSIS</h2>
<pre><code>$variable = "someValue";
$variable = "someValue";
$variable .= "someValue";
$variable = $var1 . $var2;</code></pre><h2>DESCRIPTION</h2>
<p>This man page describes the syntax and options of the three configuration files loaded by <b>tigervncserver</b>(1), the free X server for <b>Virtual Network Computing</b> (VNC). These configuration files can be used to change the behavior of the server at startup time, although for all values suitable inbuilt defaults are preset.</p>
<p>First, <i>/etc/tigervnc/vncserver-config-defaults</i> is read specifying the system defaults. Then, <b>tigervncserver</b>(1) will proceed and read<i> $HOME/.config/tigervnc/config.pl</i>, a file that can be changed on a per-user base. The options in this file will override the system defaults. Next, command-line options overwrite both the system defaults and the settings in <i>$HOME/.config/tigervnc/config.pl</i>. Finally, the configuration file <i>/etc/tigervnc/vncserver-config-mandatory</i> is parsed. If this file exists and defines options to be passed to Xtigervnc, they will override any of the same options defined in a user's <i>$HOME/.config/tigervnc/config.pl</i> as well as options given via the command line. This file offers a mechanism to establish some basic form of system-wide policy.</p>
<p><b>WARNING! There is nothing stopping users from constructing their own start</b> <b>script that calls Xtigervnc directly to bypass any options defined in</b> <b>/etc/tigervnc/vncserver-config-mandatory.</b></p>
 <h2>EXAMPLES</h2>
<p>The system configuration file<i> /etc/tigervnc/vncserver-config-defaults</i> should come with the Debian package tigervnc-standalone-server. This file serves as an example for the user file<i> $HOME/.config/tigervnc/config.pl</i>. The system configuration file is pretty self-descriptive, and this document will mainly repeat the information that already can be found there.</p>
 <h2>OVERVIEW</h2>
<p>The file is in <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) syntax, although only variable assignment is allowed for your safety and convenience. But there still a variety of possibilities to set the string variables.</p>
<p>All variable names are prefixed by `$'. You can assign a string to a variable using the `=' operator, and you can append a string to a variable using the `.=' operator. You can concatenate two strings using the `.' operator. You can substitute variables even inside quotes. You can access the environment variables using the notation <i>$ENV{VARIABLE}</i>.</p>
<p>You can unset a variable by assigning<b> undef</b> to it. Use this to return the state of the variable from `set' to `use default'.</p>
<p>You must end a line with a semicolon.</p>
 <h2>OPTIONS</h2>
<p>The options are given with their default value if this is known.</p>

<dl> 
<dt><i>$fontPath </i>= &quot;<i>&lt;font_dir&gt;,&lt;font_dir&gt;,...</i>&quot;;</dt> 
<dd>Should be a comma-separated list of fonts to be added to the font path. If not specified, the default will apply.</dd> 
<dt><i>$PAMService </i>= &quot;<i>tigervnc</i>&quot;;</dt> 
<dd>This parameter specifies the PAM service utilized for Unix username and password authentication. This service is used for the <i>*Plain</i> security types (i.e., <i>Plain</i>, <i>TLSPlain</i>, and <i>X509Plain</i>) or when <b>$RequireUsername</b> is &quot;<i>yes</i>&quot; and any of the <i>RSA-AES</i> security types (i.e., <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, and <i>RA2ne_256</i>) is used to establish the connection to the VNC server. If <i>/etc/pam.d/vnc</i> is not present, then <b>tigervncserver</b>(1) expects to use the<b> tigervnc</b> PAM service for Unix username and password authentication. Note that the tigervnc-common package provides the PAM service configuration file <i>/etc/pam.d/tigervnc</i>. Otherwise, if <i>/etc/pam.d/vnc</i> is present, the<b> vnc</b> PAM service will be used.</dd>
</dl>
<p><i>$sslAutoGenCertCommand </i>= &quot;<i>openssl req</i></p>
<p><i>-newkey ec:/etc/tigervnc/openssl-ecparams.pem</i></p>
<p><i>-x509 -days 2190 -nodes</i>&quot;;</p>
<p>The command specified by the<i> $sslAutoGenCertCommand</i> parameter is used to auto-generate the certificate for the <b>-X509Cert</b> and <b>-X509Key</b> options of <b>Xtigervnc</b>(1)<b>.</b> The configuration for <b>openssl</b>(1SSL) is taken from <i>/etc/tigervnc/openssl.cnf</i> where we substitute<b> @HostName@</b> by the fully qualified domain name of the host.</p>
<p><i>$sslAutoGenRSAKeyCommand </i>= &quot;<i>openssl genrsa</i></p>
<p><i>-out RSAKeyFile 4096</i>&quot;;</p>
<p>The command specified by the<i> $sslAutoGenRSAKeyCommand</i> parameter is used to auto-generate an RSA key for the RSA-AES security types.</p>
<dl> 
<dt><i>$vncUserDir </i>= &quot;<i>$ENV{HOME}/.config/tigervnc</i>&quot;;</dt> 
<dd>Contains the filename for the log files directory of Xtigervnc (the server) and the viewers that are connected to it.</dd> 
<dt><i>$vncPasswdFile </i>= <i>$vncUserDir </i>. &quot;<i>/passwd</i>&quot;;</dt> 
<dd>Contains the filename of the password file for Xtigervnc. This file is only used for the security types <i>VncAuth</i>, <i>TLSVnc</i>, and <i>X509Vnc</i>.</dd> 
<dt><i>$vncStartup </i>= &quot;<i>/etc/X11/Xtigervnc-session</i>&quot;;</dt> 
<dd>Points to a script that will be started at the very beginning when <i>$vncUserDir/xstartup</i> is not present. If <i>$vncUserDir/xstartup<i>.</i></i> <i>is present, it will be used. Otherwise, we use the</i> <i>$vncStartup</i> script. If <i>$vncStartup</i> is specified in <i>$vncUserDir/config.pl<i>,</i></i> <i>then this script is used unconditionally. That is without checking for the presence of</i> <i>$vncUserDir/xstartup<i>.</i></i></dd> 
<dt><i>$session </i>= <i>undef</i>;</dt> 
<dd>This option can be used to control which X session type will be started. This should match one of the files in <i>/usr/share/xsessions</i>. For example, if there is a file called <i>gnome.desktop</i>, then <i>$session = &quot;gnome&quot;</i> would start this X session. The command to start the session is passed to the <i>$vncStartup</i> script. If this is not specified, then <i>/etc/X11/Xtigervnc-session</i> will start the session specified by <i>/usr/bin/x-session-manager<i>.</i></i></dd> 
<dt><i>$xauthorityFile </i>= &quot;<i>$ENV{HOME}/.Xauthority</i>&quot;;</dt> 
<dd>Specifies the path to the X authority file that should be used by your Xtigervnc server.</dd> 
<dt><i>$desktopName </i>= &quot;<i>${HOSTFQDN}:nn ($ENV{LOGNAME})</i>&quot;;</dt> 
<dd>Should be set to the default name of the desktop. This can be changed at the command line with <b>-desktop</b>.</dd> 
<dt><i>$geometry </i>= &quot;<i>&lt;width&gt;x&lt;height&gt;</i>&quot;;</dt> 
<dd>This sets the framebuffer width &amp; height to be used by the <b>Xtigervnc</b> server. On default, <i>1920x1200</i> is used. A values for this option as well as the <i>$depth</i> and <i>$pixelformat</i> options can be derived if the <b>tigervncserver</b>(1) is run in a X session – either $ENV{DISPLAY} or the session given by<i> $getDefaultFrom</i> – with the <b>-xdisplaydefaults</b> option. The geometry can also be changed at the command line with the <b>-geometry</b> option. Otherwise, the fixed defaults given here as well as in the following two configuration parameter documentations will be used.</dd> 
<dt><i>$depth </i>= &quot;<i>32</i>&quot;;</dt> 
<dd>This sets the framebuffer color depth, i.e., the number of bits per pixel to use. It must be either 16, 24, or 32.</dd> 
<dt><i>$pixelformat </i>= &quot;<i>rgb888</i>&quot;;</dt> 
<dd>Specifies the pixel format for the <b>Xtigervnc</b>(1) server to use (BGRnnn or RGBnnn). The default for depth 16 is RGB565 (meaning the most significant five bits represent red, the next six green, and the least significant five represent blue) and for depth 24 and 32 is RGB888.</dd> 
<dt><i>$wmDecoration </i>= &quot;<i>8x64</i>&quot;;</dt> 
<dd>Sets the adjustment of<i> $geometry</i> to accommodate the window decoration used by the X11 window manager. This is used to fully display the VNC desktop even if the VNC viewer is not in full screen mode.</dd> 
<dt><i>$getDefaultFrom</i></dt> 
<dd>This option lets you set the display from which you can query the default of the above three options, if you don't want to start tigervncserver from within a running X server. It will be added to the call of xdpyinfo. It is useful to get the default from the X server you will run xtigervncviewer in, because the data has not to be recalculated then. <p><i>$getDefaultFrom </i>= &quot;<i>-display localhost:0</i>&quot;; is an example how to do this.</p> </dd> 
<dt><i>$scrapingGeometry </i>= &quot;<i>&lt;width&gt;x&lt;height&gt;+&lt;xoffset&gt;+&lt;yoffset&gt;</i>&quot;;</dt> 
<dd>is only used by the scraping TigerVNC server. It specifies the screen area that will be shown to VNC clients, e.g., <i>640x480+320+240</i>. The format is <i>&lt;width&gt;x&lt;height&gt;+&lt;xoffset&gt;+&lt;yoffset&gt;</i>, where `+' signs can be replaced with `-' signs to specify offsets from the right and/or from the bottom of the screen. Offsets are optional, +0+0 is assumed by default (top left corner). If the variable is not defined, full screen is shown to VNC clients (this is the default).</dd> 
<dt><i>$localhost </i>= &quot;<i>yes</i>&quot;;</dt> 
<dd>Should the TigerVNC server only listen on localhost for incoming TigerVNC connections. This is useful if you use SSH and want to stop non-SSH connections from any other hosts. Hence, <i>$localhost </i>= &quot;<i>yes</i>&quot; is the default if security types are not specified. In this case, only the security type <i>VncAuth</i> will be offered. If the security types are specified, either via the option <b>-SecurityTypes</b> given to <b>tigervncserver</b>(1) or via the <i>$SecurityTypes</i> configuration parameter in <i>/etc/tigervnc/vncserver-config-defaults</i> or in <i>$HOME/.config/tigervnc/config.pl</i>, then the default depends on the specified security types. The default will be <i>$localhost </i>= &quot;<i>no</i>&quot; if the specified security types contain at least one of the <i>TLS*</i> or <i>X509*</i> secutity types and also contain none of the <i>*None</i> security types. As always, the defaults can be overwritten on the command line via the <b>-localhost</b> option or via the <i>$localhost</i> configuration parameter in <i>/etc/tigervnc/vncserver-config-defaults</i> or in <i>$HOME/.config/tigervnc/config.pl</i>.</dd> 
<dt><i>$SecurityTypes </i>= &quot;<i><i>VncAuth</i></i>&quot;;</dt> 
<dd>The <i>$SecurityTypes</i> parameter contains a comma-separated list of the default security types the Xtigervnc server will offer. Available security types are <i>None</i>, <i>VncAuth</i>, <i>Plain</i>, <i>TLSNone</i>, <i>TLSVnc</i>, <i>TLSPlain</i>, <i>X509None</i>, <i>X509Vnc</i>, <i>X509Plain</i>, <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, and <i>RA2ne_256</i>. The <i>*None</i> security types do not offer any kind of user authentication for connecting VNC sessions. Hence, combining a <i>*None</i> security type and <i>$localhost </i>= &quot;<i>no</i>&quot; is a very bad idea. The <i>TLS*</i> and <i>X509*</i> security types do enforce SSL encryption for data transmission. Hence, combining a <i>TLS*</i> or <i>X509*</i> security type and <i>$localhost </i>= &quot;<i>yes</i>&quot; is a senseless idea. Thus, in the case of <i>$localhost </i>= &quot;<i>no</i>&quot;, the default for <i>$SecurityTypes</i> will be extended from <i>VncAuth</i> to <i>VncAuth,TLSVnc</i>.</dd> 
<dt><i>$RequireUsername </i>= &quot;<i>no</i>&quot;;</dt> 
<dd>The <i>$RequireUsername</i> configuration parameter specifies if authentication should be performed via Unix username and password (<i>yes</i>) or the VNC password file (<i>no</i>) when utilizing one of the <i>RSA-AES</i> security types (i.e., <i>RA2</i>, <i>RA2ne</i>, <i>RA2_256</i>, or <i>RA2ne_256</i>).</dd> 
<dt><i>$PlainUsers </i>= &quot;<i>$ENV{LOGNAME}</i>&quot;;</dt> 
<dd>The <i>$PlainUsers</i> configuration parameter contains a comma-separated list of user names that are allowed to access the VNC server via any of the <i>*Plain</i> security types (i.e., <i>Plain</i>, <i>TLSPlain</i>, etc.) or the <i>RSA-AES</i> security types in the case that <b>$RequireUsername</b> is &quot;<i>yes</i>&quot;. Specify &quot;<i>*</i>&quot; to allow any user to authenticate using these security types. The default only allows the user who has started the VNC server. The VNC server checks the password for a user via the PAM service given by the <i>$PAMService</i> configuration variable or the <b>-PAMService</b> option.</dd> 
<dt><i>$X509Cert</i> and <i>$X509Key</i></dt> 

</dl>
<p>These two options contain the filenames for a certificate and its key used for the security types <i>X509None</i>, <i>X509Vnc</i>, and <i>X509Plain</i>. If nothing is specified – the default case – then a self-signed certificate is auto-generated by <b>tigervncserver</b>(1) and stored in <i>$HOME/.config/tigervnc/${HOSTFQDN}-SrvCert.pem</i> and <i>$HOME/.config/tigervnc/${HOSTFQDN}-SrvKey.pem</i>, respectively. If filenames are given for <i>$X509Cert</i> and <i>$X509Key</i> either here or on the command line via <b>-X509Cert</b> and <b>-X509Key</b> options, then the auto-generation is disabled and, the user has to take care that a usable certificate is present.</p>
<dl> 
<dt><i>$RSAKey</i></dt> 

</dl>
<p>This option contains the filenames for an RSA key in PEM format used by the <i>RSA-AES</i> security types. If nothing is specified – the default case – then an RSA key is auto-generated by <b>tigervncserver</b>(1) and stored in <i>$HOME/.config/tigervnc/${HOSTFQDN}-SrvRsaKey.pem</i>. If a filename is given for <i>$RSAKey</i> either here or on the command line via the <b>-RSAKey</b> option, then the auto-generation is disabled, and the user has to take care that a usable RSA key is present.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/tigervnc/vncserver-config-defaults</i></dt> 
<dd>The global configuration file specifying the defaults for <b>tigervncserver</b> and <b>x0tigervncserver</b>.</dd> 
<dt><i>~/.config/tigervnc/config.pl</i></dt> 
<dd>The user's <b>tigervnc.conf</b>(5x) configuration file. To be compatible with the upstream provided wrapper scripts, we will fall back to trying to load configuration from <i>~/.config/tigervnc/config</i> if <i>tigervnc.conf</i> is not present. Note that <i>~/.config/tigervnc/config</i> uses <b>key=value</b> lines as configuration syntax.</dd> 
<dt><i>/etc/tigervnc/vncserver-config-mandatory</i></dt> 
<dd>If this file exists and defines options, they will override any of the same options defined in a user's <i>config.pl</i> file or ones given on the command line of the wrapper scripts <b>tigervncserver</b> and <b>x0tigervncserver</b>. This file offers a mechanism to establish some basic form of system-wide policy. <p><b>WARNING! There is nothing stopping users from constructing their own wrapper</b> <b>script that calls Xtigervnc or X0tigervnc directly to bypass any options</b> <b>defined in the /etc/tigervnc/vncserver-config-mandatory configuration file.</b></p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>tigervncconfig</b>(1), <b>tigervncpasswd</b>(1), <b>tigervncserver</b>(1), <b>tigervncsession</b>(8), <b>x0tigervncserver</b>(1), <b>Xtigervnc</b>(1), <b>X0tigervnc</b>(1), <b>xtigervncviewer</b>(1)</p> <h2>AUTHOR</h2>
<p>2024 - Modified for TigerVNC 1.14.1 by Joachim Falk (Joachim.Falk@gmx.de) 2024 - Modified for TigerVNC 1.13.1 by Joachim Falk (Joachim.Falk@gmx.de) 2022 - Modified for TigerVNC 1.12.0 by Joachim Falk (Joachim.Falk@gmx.de) 2021 - Modified for TigerVNC 1.11.0 by Joachim Falk (Joachim.Falk@gmx.de) 2016 - Modified for TigerVNC 1.7 by Joachim Falk (Joachim.Falk@gmx.de) 2006 - Modified for vnc 4.1.2 by Joachim Falk (Joachim.Falk@gmx.de) 1998 - Originally written by Marcus Brinkmann (Marcus.Brinkmann@ruhr-uni-bochum.de) for the Debian GNU/Linux Distribution.</p>
