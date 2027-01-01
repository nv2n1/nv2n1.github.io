---

title: "gnomad2(1)"
name: "gnomad2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnomad2/"
description: "gnomad2 – transfer files between a host and a Creative Labs Nomad Jukebox, Zen jukebox or Dell Digital Jukebox (DJ)."
---

<p>gnomad2 – transfer files between a host and a Creative Labs Nomad Jukebox, Zen jukebox or Dell Digital Jukebox (DJ).</p> <h2>SYNOPSIS</h2>
<pre><code>gnomad2 [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Gnomad 2 is a GUI built on top of GTK/GNOME 2, id3lib and libnjb that makes it possible to transfer tracks and files from/to a Creative Nomad Jukebox (all brands) and the Dell DJ. It is designed much like an ordinary graphical FTP program, in commander-style.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b>[<i>DEBUGLEVEL</i>]</dt> 
<dd>A debug level is a number between 1 and 15, identical to the debug level value of libnjb.</dd> 
<dt><b>--load-modules</b>=[<i>MODULE</i>]...</dt> 
<dd>Dynamic modules to load</dd>
</dl> <h3>Help options</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h3>GTK+</h3>
<dl> 
<dt><b>--gdk-debug</b>=<i>FLAGS</i></dt> 
<dd>Gdk debugging flags to set</dd> 
<dt><b>--gdk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>Gdk debugging flags to unset</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>--screen</b>=<i>SCREEN</i></dt> 
<dd>X screen to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>Program class as used by the window manager</dd> 
<dt><b>--gtk-debug</b>=<i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to set</dd> 
<dt><b>--gtk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to unset</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd> 
<dt><b>--gtk-module</b>=<i>MODULE</i></dt> 
<dd>Load an additional Gtk module</dd>
</dl> <h3>Bonobo activation support</h3>
<dl> 
<dt><b>--oaf-ior-fd</b>=<i>FD</i></dt> 
<dd>File descriptor to print IOR on</dd> 
<dt><b>--oaf-activate-iid</b>=<i>IID</i></dt> 
<dd>IID to activate</dd> 
<dt><b>--oaf-private</b></dt> 
<dd>Prevent registering of server with OAF</dd>
</dl> <h3>GNOME Library</h3>
<dl> 
<dt><b>--disable-sound</b></dt> 
<dd>Disable sound server usage</dd> 
<dt><b>--enable-sound</b></dt> 
<dd>Enable sound server usage</dd> 
<dt><b>--espeaker</b>=<i>HOSTNAME</i>:PORT</dt> 
<dd>Host:port on which the sound server to use is running</dd> 
<dt><b>--version</b></dt> 
<dd>2.6.1.1</dd>
</dl> <h3>Session management</h3>
<dl> 
<dt><b>--sm-client-id</b>=<i>ID</i></dt> 
<dd>Specify session management ID</dd> 
<dt><b>--sm-config-prefix</b>=<i>PREFIX</i></dt> 
<dd>Specify prefix of saved configuration</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Disable connection to session manager</dd>
</dl> <h3>GNOME GUI Library</h3>
<dl> 
<dt><b>--disable-crash-dialog</b></dt> 
<dd>Disable crash dialog</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Linus Walleij.</p>
<p>This manual page was written by Shaun Jackman &lt;sjackman@debian.org&gt; for the Debian system.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Linus Walleij &lt;triad@df.lth.se&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003 Linus Walleij</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>http://gnomad2.sourceforge.net/</p>
