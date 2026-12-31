---

title: "xfce4-session(1)"
name: "xfce4-session"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfce4-session/"
description: "xfce4-session – Starts up the Xfce Desktop Environment"
---

<p>xfce4-session – Starts up the Xfce Desktop Environment</p> <h2>SYNOPSIS</h2>
<pre><code>xfce4-session</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>xfce4-session</b> command.</p>
<p>The <b>xfce4-session</b> program starts up the Xfce Desktop Environment and is typically executed by your login manager (e.g. xdm, gdm, kdm, wdm or from your X startup scripts). It will load your last session or a default session that includes the standard Xfce programs if no saved session is available.</p>
<p><b>xfce4-session</b> is an standard X11R6 session manager that can manage any X11R6 SM compliant program, including GNOME and KDE programs.</p>
<p><b>xfce4-session</b> uses the contents of the ~/.cache/sessions/ directory for starting previously saved sessions.</p>

 <h2>OPTIONS</h2>
<p><b>xfce4-session</b> takes the following command line options:</p>
<dl> 
<dt><b>--disable-tcp</b></dt> 
<dd>Disable binding to TCP ports in the ICE layer. This is not possible on every platform. If you use this option on a platform that does not support it, <b>xfce4-session</b> will print a warning message and ignore the setting.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a help screen and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.   </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>xfce4-session</b>'s behaviour is affected by the following environment variables.</p>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>Specifies the root for all user-specific configuration files. If this environment variable is unset, it defaults to <i>~/.config/</i></dd> 
<dt><b>XDG_CONFIG_DIRS</b></dt> 
<dd>Set of preference ordered base directories relative to which configuration files should be searched in addition to the <b>$XDG_CONFIG_HOME</b> base directory. The directories should be separated with a colon.</dd> 
<dt><b>XDG_CACHE_HOME</b></dt> 
<dd>Specifies the root for all user-specific cache data. If this environment variable is unset, it defaults to <i>~/.cache/</i></dd> 
<dt><b>XFSM_VERBOSE</b></dt> 
<dd>When defined, this environment variable enables debugging messages to be saved to <i>~/.xfce4-session.verbose-log</i> The log file from the last session run with this environment variable set is retained at <i>~/.xfce4-session.verbose-log.last</i> These debugging messages are useful for troubleshooting and development.  </dd>
</dl> <h2>FILES</h2>
<p><b>xfce4-session</b> reads its configuration from Xfconf. <b>xfce4-session</b> stores its session data into <i>$XDG_CACHE_HOME/sessions/</i>.</p>
 <h2>AUTHOR</h2>
<p><b>xfce4-session</b> was written by Benedikt Meurer &lt;benny@xfce.org&gt; as part of the Xfce project. This manual page was written by Oliver M. Bolzer &lt;oliver@debian.org&gt; and Benedikt Meurer &lt;benny@xfce.org&gt;.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to https://gitlab.xfce.org/xfce/xfce4-session/.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2014 Benedikt Meurer.</p>
