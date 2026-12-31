---

title: "x-window-manager(1)"
name: "x-window-manager"
section: "1"
letter: "x"
url: "/docs/linux/man/1-x-window-manager/"
description: "openbox – A minimalistic, highly configurable, next generation window manager with extensive standards support."
---

<p>openbox – A minimalistic, highly configurable, next generation window manager with extensive standards support.</p> <h2>SYNOPSIS</h2>
<pre><code>openbox [--help] [--version] [--replace] [--reconfigure] [--restart] [--sm-disable] [--sync] [--debug] [--debug-focus] [--debug-xinerama]</code></pre><h2>DESCRIPTION</h2>
<p>Openbox is minimalistic, highly configurable, next generation window manager with extensive standards support.</p>
<p>You can start Openbox in three ways:</p>
<p>If you run a display manager such as GDM, you will find 3 entries in the login session type menu for Openbox: <b>GNOME/Openbox</b>, <b>KDE/Openbox</b> and <b>Openbox</b>. If you want to use Openbox within GNOME or KDE, you can choose the appropriate entry, and it will launch GNOME or KDE with Openbox as the window manager.</p>
<p>The third option at log in, which is <b>Openbox</b> without a session manager, uses the <b>openbox-session</b> command to start Openbox. On log in, <b>openbox</b> will run the ~/.config/openbox/autostart.sh script if it exists, and will run the system-wide script /etc/xdg/openbox/autostart.sh otherwise. You may place anything you want to run automatically in those files, for example:</p>

 
<pre>xsetroot -solid grey &amp; 
gnome-settings-daemon &amp; </pre> <p>Make sure that each line is followed by a &quot;&amp;&quot; or else the script will stop there and further commands will not be executed. You can use the /etc/xdg/openbox/autostart.sh file as an example for creating your own.</p>
<p>The default /etc/xdg/openbox/autostart.sh runs a number of things with Openbox.</p>
<p>Lastly, if you use <b>startx</b> to launch your X session, you can set up a ~/.xinitrc file to run <b>openbox-session</b> and follow the same directions as above regarding the autostart.sh file.</p>
<p>You can use the <b>obconf</b> tool to configure Openbox easily with a graphical interface, however more in-depth configuration is possible by editing the configuration files by hand.</p>
<p>The default configuration and menu files are installed in /etc/xdg/openbox/, and the user configuration is placed in ~/.config/openbox/. You can copy the default configuration and menus to ~/.config/openbox and edit it to your liking.</p> <h2>OPTIONS</h2>
<p>These are the possible options that <b>openbox</b> accepts:</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show a summary of the command line options available and exit.</dd> 
<dt><b>--version</b></dt> 
<dd>Show the version of the program and exit.</dd> 
<dt><b>--replace</b></dt> 
<dd>Replace the currently running window manager.</dd> 
<dt><b>--config-file FILE</b></dt> 
<dd>Specify the path to the config file to use.</dd> 
<dt><b>--reconfigure</b></dt> 
<dd>If Openbox is already running on the display, tell it to reload its configuration.</dd> 
<dt><b>--restart</b></dt> 
<dd>If Openbox is already running on the display, tell it to restart. This is useful if you have upgraded Openbox and don't want to restart X.</dd> 
<dt><b>--exit</b></dt> 
<dd>Exit Openbox.</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Do not connect to the session manager.</dd> 
<dt><b>--sync</b></dt> 
<dd>Run in synchronous mode (for debugging).</dd> 
<dt><b>--startup CMD</b></dt> 
<dd>Run CMD after starting.</dd> 
<dt><b>--debug</b></dt> 
<dd>Display debugging output.</dd> 
<dt><b>--debug-focus</b></dt> 
<dd>Display debugging output for focus handling.</dd> 
<dt><b>--debug-session</b></dt> 
<dd>Display debugging output for session management.</dd> 
<dt><b>--debug-xinerama</b></dt> 
<dd>Split the display into two fake xinerama regions, if xinerama is not already enabled. This is for debugging xinerama support.</dd>
</dl> <h2>SEE ALSO</h2>
<p>obconf (1), <a href="/docs/linux/man/1-openbox-session/">openbox-session</a>(1), <a href="/docs/linux/man/1-openbox-gnome-session/">openbox-gnome-session</a>(1), <a href="/docs/linux/man/1-openbox-kde-session/">openbox-kde-session</a>(1).</p>
<p>The program's full documentation is available on the website: <b>http://openbox.org/</b></p>
<p>Please report bugs to: <b>http://bugzilla.icculus.org/</b> <b></b></p>
