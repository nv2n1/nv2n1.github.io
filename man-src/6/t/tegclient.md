---
title: "tegclient(6)"
name: "tegclient"
section: "6"
letter: "t"
url: "/docs/linux/man/6-tegclient/"
description: "tegclient – Tenes Empanadas Graciela client"
---

<p>tegclient – Tenes Empanadas Graciela client</p> <h2>SYNOPSIS</h2>
<pre><code>tegclient [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>GNOME options</p>
<dl> 
<dt><b>--disable-sound</b></dt> 
<dd>Disable sound server usage</dd> 
<dt><b>--enable-sound</b></dt> 
<dd>Enable sound server usage</dd> 
<dt><b>--espeaker</b>=<i>HOSTNAME</i>:PORT</dt> 
<dd>Host:port on which the sound server to use is running</dd>
</dl>
<p><b>--version</b></p>
<p>Help options</p>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl>
<p>GTK options</p>
<dl> 
<dt><b>--gdk-debug</b>=<i>FLAGS</i></dt> 
<dd>Gdk debugging flags to set</dd> 
<dt><b>--gdk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>Gdk debugging flags to unset</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>--sync</b></dt> 
<dd>Make X calls synchronous</dd> 
<dt><b>--no-xshm</b></dt> 
<dd>Don't use X shared memory extension</dd> 
<dt><b>--name</b>=<i>NAME</i></dt> 
<dd>Program name as used by the window manager</dd> 
<dt><b>--class</b>=<i>CLASS</i></dt> 
<dd>Program class as used by the window manager</dd>
</dl>
<p><b>--gxid_host</b>=<i>HOST</i></p>
<p><b>--gxid_port</b>=<i>PORT</i></p>
<p><b>--xim-preedit</b>=<i>STYLE</i></p>
<p><b>--xim-status</b>=<i>STYLE</i></p>
<dl> 
<dt><b>--gtk-debug</b>=<i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to set</dd> 
<dt><b>--gtk-no-debug</b>=<i>FLAGS</i></dt> 
<dd>Gtk+ debugging flags to unset</dd> 
<dt><b>--g-fatal-warnings</b></dt> 
<dd>Make all warnings fatal</dd> 
<dt><b>--gtk-module</b>=<i>MODULE</i></dt> 
<dd>Load an additional Gtk module</dd>
</dl>
<p>GNOME GUI options</p>
<p><b>--disable-crash-dialog</b></p>
<p>Session management options</p>
<dl> 
<dt><b>--sm-client-id</b>=<i>ID</i></dt> 
<dd>Specify session management ID</dd> 
<dt><b>--sm-config-prefix</b>=<i>PREFIX</i></dt> 
<dd>Specify prefix of saved configuration</dd> 
<dt><b>--sm-disable</b></dt> 
<dd>Disable connection to session manager</dd>
</dl>
<p>Tegclient options</p>
<dl> 
<dt><b>--ggz</b></dt> 
<dd>Enables GGZ mode</dd> 
<dt><b>--observe</b></dt> 
<dd>Observe the game, don't play it</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>This manual page was written by Davide Puricelli &lt;evo@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
