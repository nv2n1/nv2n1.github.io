---

title: "gnomad2(1)"
name: "gnomad2"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnomad2/"
description: "gnomad2 – transfer files between a host and a Creative Labs Nomad Jukebox, Zen jukebox or Dell Digital Jukebox (DJ)."
---

<p> gnomad2 &#8211; transfer files between a host and a Creative Labs Nomad Jukebox, Zen jukebox or Dell Digital Jukebox (DJ).</p>
<h2>SYNOPSIS</h2>
<p> <code>gnomad2</code> [<i>OPTION</i>]&#8230;</p>
<h2>DESCRIPTION</h2>
<p> Gnomad 2 is a GUI built on top of GTK/GNOME 2, id3lib and libnjb that makes it possible to transfer tracks and files from/to a Creative Nomad Jukebox (all brands) and the Dell DJ. It is designed much like an ordinary graphical FTP program, in commander-style.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>-D</code>[<i>DEBUGLEVEL</i>]</dt>
<dd> A debug level is a number between 1 and 15, identical to the debug level value of libnjb.</dd>
<dt><code>--load-modules</code>=[<i>MODULE</i>]&#8230;</dt>
<dd> Dynamic modules to load</dd></dl>
<h3>Help options</h3>
<dl>
<dt>-?, <code>--help</code></dt>
<dd> Show this help message</dd>
<dt><code>--usage</code></dt>
<dd> Display brief usage message</dd></dl>
<h3>GTK+</h3>
<dl>
<dt><code>--gdk-debug</code>=<i>FLAGS</i></dt>
<dd> Gdk debugging flags to set</dd>
<dt><code>--gdk-no-debug</code>=<i>FLAGS</i></dt>
<dd> Gdk debugging flags to unset</dd>
<dt><code>--display</code>=<i>DISPLAY</i></dt>
<dd> X display to use</dd>
<dt><code>--screen</code>=<i>SCREEN</i></dt>
<dd> X screen to use</dd>
<dt><code>--sync</code></dt>
<dd> Make X calls synchronous</dd>
<dt><code>--name</code>=<i>NAME</i></dt>
<dd> Program name as used by the window manager</dd>
<dt><code>--class</code>=<i>CLASS</i></dt>
<dd> Program class as used by the window manager</dd>
<dt><code>--gtk-debug</code>=<i>FLAGS</i></dt>
<dd> Gtk+ debugging flags to set</dd>
<dt><code>--gtk-no-debug</code>=<i>FLAGS</i></dt>
<dd> Gtk+ debugging flags to unset</dd>
<dt><code>--g-fatal-warnings</code></dt>
<dd> Make all warnings fatal</dd>
<dt><code>--gtk-module</code>=<i>MODULE</i></dt>
<dd> Load an additional Gtk module</dd></dl>
<h3>Bonobo activation support</h3>
<dl>
<dt><code>--oaf-ior-fd</code>=<i>FD</i></dt>
<dd> File descriptor to print IOR on</dd>
<dt><code>--oaf-activate-iid</code>=<i>IID</i></dt>
<dd> IID to activate</dd>
<dt><code>--oaf-private</code></dt>
<dd> Prevent registering of server with OAF</dd></dl>
<h3>GNOME Library</h3>
<dl>
<dt><code>--disable-sound</code></dt>
<dd> Disable sound server usage</dd>
<dt><code>--enable-sound</code></dt>
<dd> Enable sound server usage</dd>
<dt><code>--espeaker</code>=<i>HOSTNAME</i>:PORT</dt>
<dd> Host:port on which the sound server to use is running</dd>
<dt><code>--version</code></dt>
<dd> 2.6.1.1</dd></dl>
<h3>Session management</h3>
<dl>
<dt><code>--sm-client-id</code>=<i>ID</i></dt>
<dd> Specify session management ID</dd>
<dt><code>--sm-config-prefix</code>=<i>PREFIX</i></dt>
<dd> Specify prefix of saved configuration</dd>
<dt><code>--sm-disable</code></dt>
<dd> Disable connection to session manager</dd></dl>
<h3>GNOME GUI Library</h3>
<dl>
<dt><code>--disable-crash-dialog</code></dt>
<dd> Disable crash dialog</dd></dl>
<h2>AUTHOR</h2>
<p> Written by Linus Walleij. </p>
<p> This manual page was written by Shaun Jackman &lt;sjackman [at] debian.org&gt; for the Debian system.</p>
<h2>REPORTING BUGS</h2>
<p> Report bugs to Linus Walleij &lt;triad [at] df.lth.se&gt;.</p>
<h2>COPYRIGHT</h2>
<p> Copyright 2003 Linus Walleij </p>
<p> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<h2>SEE ALSO</h2>
<p> <a rel="nofollow" href="http://gnomad2.sourceforge.net/">http://gnomad2.sourceforge.net/</a> </p>
