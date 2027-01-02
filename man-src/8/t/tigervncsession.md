---
title: "tigervncsession(8)"
name: "tigervncsession"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tigervncsession/"
description: "tigervncsession – start a VNC server"
---

<p>tigervncsession – start a VNC server</p> <h2>SYNOPSIS</h2>
<pre><code>tigervncsession [-D] &lt;username&gt; &lt;:display#&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>tigervncsession</b> is used to start a VNC (Virtual Network Computing) desktop. <b>tigervncsession</b> performs all the necessary steps to create a new user session, run Xtigervnc with appropriate options and starts a window manager on the VNC desktop.</p>
<p><b>tigervncsession</b> is rarely called directly and is normally started by the system service manager.</p>
 <h2>-D OPTION</h2>
<p><b>tigervncsession</b> by default forks and detaches. If the -D option is used, it does not fork and detach. This option is provided for use with system service managers that require services to run in the foreground. This option is not intended for debugging in a login shell from a terminal or for running <b>tigervncsession</b> from a terminal as an ordinary user.</p>
 <h2>FILES</h2>
<p>Several VNC-related files are found in the directory <i>$HOME/.config/tigervnc</i>:</p>
<dl> 
<dt><i>/etc/tigervnc/vncserver-config-defaults</i></dt> 
<dd>The optional system-wide equivalent of <i>$HOME/.config/tigervnc/config.pl</i>. If this file exists and defines options to be passed to Xtigervnc, they will be used as defaults for users. The user's <i>$HOME/.config/tigervnc/config.pl</i> overrides settings configured in this file. The overall configuration file load order is: this file, <i>$HOME/.config/tigervnc/config.pl</i>, and then <i>/etc/tigervnc/vncserver-config-mandatory</i>. None are required to exist.</dd> 
<dt><i>/etc/tigervnc/vncserver-config-mandatory</i></dt> 
<dd>The optional system-wide equivalent of <i>$HOME/.config/tigervnc/config.pl</i>. If this file exists and defines options to be passed to Xtigervnc, they will override any of the same options defined in a user's <i>$HOME/.config/tigervnc/config.pl</i>. This file offers a mechanism to establish some basic form of system-wide policy. WARNING! There is nothing stopping users from constructing their own tigervncsession-like script that calls Xtigervnc directly to bypass any options defined in <i>/etc/tigervnc/vncserver-config-mandatory</i>. The overall configuration file load order is: <i>/etc/tigervnc/vncserver-config-defaults</i>, <i>$HOME/.config/tigervnc/config.pl</i>, and then this file. None are required to exist.</dd> 
<dt><i>$XDG_CONFIG_HOME/tigervnc/config.pl</i></dt> 
 
<dt><i>$HOME/.config/tigervnc/config.pl</i></dt> 
<dd>An optional server config file wherein options to be passed to Xtigervnc are listed to avoid hard-coding them to the physical invocation. This file uses <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1) syntax. The special option <b>session</b> can be used to control which session type will be started. This should match one of the files in <i>/usr/share/xsessions</i>. E.g., if there is a file called <i>gnome.desktop</i>, then $session=&quot;gnome&quot;;<i> would use that session type.</i> <p>To be compatible with the upstream provided wrapper scripts, we will fall back to trying to load configuration from <i>$HOME/.config/tigervnc/config</i> if <i>config.pl</i> is not present. The <i>config</i> file lists options one per line. For those requiring an argument, simply separate the option from the argument with an equal sign, for example: &quot;geometry=2000x1200&quot; or &quot;securitytypes=VncAuth,TLSVnc&quot;. Options without an argument are simply listed as a single word, for example: &quot;localhost&quot; or &quot;alwaysshared&quot;.</p> </dd> 
<dt><i>$XDG_CONFIG_HOME/tigervnc/passwd</i></dt> 
 
<dt><i>$HOME/.config/tigervnc/passwd</i></dt> 
<dd>The VNC password file.</dd> 
<dt><i>$XDG_STATE_HOME/tigervnc/</i><i>Bhost</i><i>:</i><i>Bdisplay#</i><i>.log</i><i></i></dt> 
 
<dt><i>$HOME/.local/state/tigervnc/</i><i>Bhost</i><i>:</i><i>Bdisplay#</i><i>.log</i><i></i></dt> 
<dd>The log file for Xtigervnc and the session.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xtigervncviewer</b>(1), <b>tigervncpasswd</b>(1), <b>tigervncconfig</b>(1), <b>Xtigervnc</b>(1) <br/> https://www.tigervnc.org</p>
 <h2>AUTHOR</h2>
<p>Tristan Richardson, RealVNC Ltd., D. R. Commander and others.</p>
<p>VNC was originally developed by the RealVNC team while at Olivetti Research Ltd / AT&amp;T Laboratories Cambridge. TightVNC additions were implemented by Constantin Kaplinsky. Many other people have since participated in development, testing and support. This manual is part of the TigerVNC software suite.</p>
