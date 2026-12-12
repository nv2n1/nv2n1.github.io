---

title: "openbox(1)"
name: "openbox"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openbox/"
description: "openbox — A minimalistic, highly configurable, next generation window manager with extensive standards support."
---

<p> openbox &#8212; A minimalistic, highly configurable, next generation window manager with extensive standards support.</p>
<h2>SYNOPSIS</h2>
<p> <code>openbox</code> [<code>--help</code>] [<code>--version</code>] [<code>--replace</code>] [<code>--reconfigure</code>] [<code>--restart</code>] [<code>--sm-disable</code>] [<code>--sync</code>] [<code>--debug</code>] [<code>--debug-focus</code>] [<code>--debug-xinerama</code>]</p>
<h2>DESCRIPTION</h2>
<p> Openbox is minimalistic, highly configurable, next generation window manager with extensive standards support. </p>
<p> You can start Openbox in three ways: </p>
<p> If you run a display manager such as GDM, you will find 3 entries in the login session type menu for Openbox: <code>GNOME/Openbox</code>, <code>KDE/Openbox</code> and <code>Openbox</code>. If you want to use Openbox within GNOME or KDE, you can choose the appropriate entry, and it will launch GNOME or KDE with Openbox as the window manager. </p>
<p> The third option at log in, which is <code>Openbox</code> without a session manager, uses the <code>openbox-session</code> command to start Openbox. On log in, <code>openbox</code> will run the ~/.config/openbox/autostart.sh script if it exists, and will run the system-wide script /etc/xdg/openbox/autostart.sh otherwise. You may place anything you want to run automatically in those files, for example:<br/>
&nbsp; </p>
<dl>
<dd>
<pre>
xsetroot -solid grey &amp; 
gnome-settings-daemon &amp; 
</pre>
</dd></dl>
<p> Make sure that each line is followed by a &quot;&amp;&quot; or else the script will stop there and further commands will not be executed. You can use the /etc/xdg/openbox/autostart.sh file as an example for creating your own. </p>
<p> The default /etc/xdg/openbox/autostart.sh runs a number of things with Openbox. </p>
<p> Lastly, if you use <code>startx</code> to launch your X session, you can set up a ~/.xinitrc file to run <code>openbox-session</code> and follow the same directions as above regarding the autostart.sh file. </p>
<p> You can use the <code>obconf</code> tool to configure Openbox easily with a graphical interface, however more in-depth configuration is possible by editing the configuration files by hand. </p>
<p> The default configuration and menu files are installed in /etc/xdg/openbox/, and the user configuration is placed in ~/.config/openbox/. You can copy the default configuration and menus to ~/.config/openbox and edit it to your liking.</p>
<h2>OPTIONS</h2>
<p> These are the possible options that <code>openbox</code> accepts:</p>
<dl>
<dt><code>--help</code></dt>
<dd> Show a summary of the command line options available and exit.</dd>
<dt><code>--version</code></dt>
<dd> Show the version of the program and exit.</dd>
<dt><code>--replace</code></dt>
<dd> Replace the currently running window manager.</dd>
<dt><code>--config-file FILE</code></dt>
<dd> Specify the path to the config file to use.</dd>
<dt><code>--reconfigure</code></dt>
<dd> If Openbox is already running on the display, tell it to reload its configuration.</dd>
<dt><code>--restart</code></dt>
<dd> If Openbox is already running on the display, tell it to restart. This is useful if you have upgraded Openbox and don&#8217;t want to restart X.</dd>
<dt><code>--exit</code></dt>
<dd> Exit Openbox.</dd>
<dt><code>--sm-disable</code></dt>
<dd> Do not connect to the session manager.</dd>
<dt><code>--sync</code></dt>
<dd> Run in synchronous mode (for debugging).</dd>
<dt><code>--startup CMD</code></dt>
<dd> Run CMD after starting.</dd>
<dt><code>--debug</code></dt>
<dd> Display debugging output.</dd>
<dt><code>--debug-focus</code></dt>
<dd> Display debugging output for focus handling.</dd>
<dt><code>--debug-session</code></dt>
<dd> Display debugging output for session management.</dd>
<dt><code>--debug-xinerama</code></dt>
<dd> Split the display into two fake xinerama regions, if xinerama is not already enabled. This is for debugging xinerama support.</dd></dl>
<h2>SEE ALSO</h2>
<p> obconf (1), <a href="/docs/linux/man/1-openbox-session/">openbox-session</a>(1), <a href="/docs/linux/man/1-openbox-gnome-session/">openbox-gnome-session</a>(1), <a href="/docs/linux/man/1-openbox-kde-session/">openbox-kde-session</a>(1). </p>
<p> The program&#8217;s full documentation is available on the website: <code><a rel="nofollow" href="http://openbox.org/">http://openbox.org/</a></code> </p>
<p> Please report bugs to: <code><a rel="nofollow" href="http://bugzilla.icculus.org/">http://bugzilla.icculus.org/</a> </code> </p>
