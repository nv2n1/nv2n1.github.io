---

title: "xfdesktop(1)"
name: "xfdesktop"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xfdesktop/"
description: "xfdesktop – The Xfce 4 Desktop Environment's desktop manager"
---

<p>xfdesktop – The Xfce 4 Desktop Environment's desktop manager</p>
 <h2>SYNOPSIS</h2>
<pre><code>xfdesktop
xfdesktop [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>xfdesktop</b> manages the desktop itself in the Xfce 4 Desktop Environment. This includes drawing the desktop backdrop and providing a right-click applications menu and middle-click window list menu, as well as drawing icons on the desktop. Only one instance of xfdesktop can be running at a time, and should be started by running <b>xfdesktop</b> without any arguments.</p>
 <h2>OPTIONS</h2> <h3>HELP OPTIONS:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd> 
<dt><b>--help-sm-client</b></dt> 
<dd>Show session management options  </dd>
</dl> <h3>APPLICATION OPTIONS:</h3>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information</dd> 
<dt><b>-R, --reload</b></dt> 
<dd>Causes an already-running instance of <b>xfdesktop</b> to reload all its settings and redraws the desktop background.</dd> 
<dt><b>-N, --next</b></dt> 
<dd>Causes an already-running instance of <b>xfdesktop</b> to advance to the next wallpaper on the current workspace.</dd> 
<dt><b>-M, --menu</b></dt> 
<dd>Causes an already-running instance of <b>xfdesktop</b> to pop up the applications menu at the current position of the mouse cursor.</dd> 
<dt><b>-W, --windowlist</b></dt> 
<dd>Causes an already-running instance of <b>xfdesktop</b> to pop up the window list menu at the current position of the mouse cursor.</dd> 
<dt><b>-A, --arrange</b></dt> 
<dd>Automatically arrange all the icons on the desktop</dd> 
<dt><b>-D, --disable-wm-check</b></dt> 
<dd>Do not wait for a window manager on startup</dd> 
<dt><b>-e, --enable-debug</b></dt> 
<dd>Enable debug messages</dd> 
<dt><b>-d, --disable-debug</b></dt> 
<dd>Disable debug messages</dd> 
<dt><b>-Q, --quit</b></dt> 
<dd>Cause <b>xfdesktop</b> to quit</dd> 
<dt><b>--display=[DISPLAY]</b></dt> 
<dd>X display to use  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>xfdesktop</b>'s behavior is affected by the following environment variables.</p>
<dl> 
<dt><b>XDG_CONFIG_HOME</b></dt> 
<dd>Specifies the root for all user-specific configuration files. If this environment variable is not present, it defaults to <i>~/.config</i></dd> 
<dt><b>XDG_CONFIG_DIRS</b></dt> 
<dd>Specifies a colon-separated list of system directories in which to search for configuration data. If this environment variable is not present, it defaults to <i>/etc/xdg</i>  </dd>
</dl> <h2>FILES</h2>
<p><b>xfdesktop</b> searches for a menu description file in <i>$XDG_CONFIG_DIRS/menus/xfce-applications.menu</i>. <b>xfdesktop</b> can also use a user-customized menu in <i>$XDG_CONFIG_HOME/menus/</i>.</p>
 <h2>BUGS</h2>
<p>Please report any bugs to <i>https://gitlab.xfce.org/xfce/xfdesktop</i>. <br/> Development discussion should be conducted on the <i>xfce4-dev@xfce.org</i> mailing list. <br/> Usage-related questions should be directed to the <i>xfce@xfce.org</i> mailing list.</p>
 <h2>HOMEPAGE</h2>
<p><i>https://xfce.org/</i></p>
 <h2>AUTHOR</h2>
<p>Jasper Huijsmans &lt;huysmans@users.sourceforge.net&gt;, Benedikt Meurer &lt;benny@xfce.org&gt;, Brian Tarricone &lt;brian@tarricone.org&gt;, and Eric Koegel &lt;eric@xfce.org&gt;.</p>
<p>This manual page was originally written by Brian Tarricone &lt;brian@tarricone.org&gt;.</p>
