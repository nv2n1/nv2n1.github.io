---

title: "gnusim8085(1)"
name: "gnusim8085"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnusim8085/"
description: "gnusim8085 – graphical Intel 8085 simulator, assembler and debugger"
---

<p>gnusim8085 – graphical Intel 8085 simulator, assembler and debugger</p> <h2>SYNOPSIS</h2>
<pre><code>gnusim8085 [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>--load-modules</b>=<i>MODULE1</i>,MODULE2,...</dt> 
<dd>Dynamic modules to load</dd>
</dl> <h3>Help options</h3>
<dl> 
<dt><b>-?</b>, <b>--help</b></dt> 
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
</dl>
<p><b>--gxid-host</b>=<i>HOST</i></p>
<p><b>--gxid-port</b>=<i>PORT</i></p>
<dl> 
<dt><b>--gtk-debug</b>=<i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to set</dd> 
<dt><b>--gtk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to unset</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd> 
<dt><b>--gtk-module</b>=<i>MODULE</i></dt> 
<dd>Load an additional Gtk module</dd>
</dl> <h3>Bonobo activation Support</h3>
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
</dl>
<p><b>--version</b></p> <h3>Session management</h3>
<dl> 
<dt><b>--sm-client-id</b>=<i>ID</i></dt> 
<dd>Specify session management ID</dd> 
<dt><b>--sm-config-prefix</b>=<i>PREFIX</i></dt> 
<dd>Specify prefix of saved configuration</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Disable connection to session manager</dd>
</dl> <h3>GNOME GUI Library</h3>
<p><b>--disable-crash-dialog</b></p> <h2>AUTHOR</h2>
<p>Written by Sridhar Ratnakumar &lt;http://purl.org/NET/srid/&gt;.</p>
<p>This manual page was written by Shaun Jackman &lt;sjackman@debian.org&gt; for the Debian system.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to Sridhar &lt;srid@srid.ca&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2003 Sridhar &lt;srid@srid.ca&gt;.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>http://www.gnusim8085.org</p>
