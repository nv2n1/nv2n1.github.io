---

title: "ghex(1)"
name: "ghex"
section: "1"
letter: "g"
url: "/docs/linux/man/1-ghex/"
description: "ghex – A GNOME Hex Editor"
---

<p> ghex &#8211; A GNOME Hex Editor </p>
<h2>SYNOPSIS</h2>
<p> <code>ghex</code> [<i>options</i>]<i> files</i>&#8230;</p>
<h2>DESCRIPTION</h2>
<p> This manual page documents briefly the <code>ghex</code> command. This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the GNOME help system. </p>
<p> <code>ghex</code> allows the user to load data from any file, view and edit it in either hex or ascii. A must for anyone playing games that use non-ascii format for saving.</p>
<h2>OPTIONS</h2>
<p> These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-&#8216;). A summary of options is included below. </p>
<p> Usage: ghex [OPTION&#8230;] </p>
<p> GNOME options<br/>
&nbsp;&nbsp;&#8211;disable-sound&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Disable sound server usage<br/>
&nbsp;&nbsp;&#8211;enable-sound&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Enable sound server usage<br/>
&nbsp;&nbsp;&#8211;espeaker=HOSTNAME:PORT&nbsp;&nbsp;&nbsp;&nbsp;Host:port on which the sound server to use is<br/>
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;running<br/>
&nbsp;&nbsp;&#8211;version </p>
<p> Help options<br/>
&nbsp;&nbsp;-?, &#8211;help&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Show this help message<br/>
&nbsp;&nbsp;&#8211;usage&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Display brief usage message </p>
<p> GTK options<br/>
&nbsp;&nbsp;&#8211;gdk-debug=FLAGS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Gdk debugging flags to set<br/>
&nbsp;&nbsp;&#8211;gdk-no-debug=FLAGS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Gdk debugging flags to unset<br/>
&nbsp;&nbsp;&#8211;display=DISPLAY&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;X display to use<br/>
&nbsp;&nbsp;&#8211;sync&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Make X calls synchronous<br/>
&nbsp;&nbsp;&#8211;no-xshm&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Don&#8217;t use X shared memory extension<br/>
&nbsp;&nbsp;&#8211;name=NAME&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Program name as used by the window manager<br/>
&nbsp;&nbsp;&#8211;class=CLASS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Program class as used by the window manager<br/>
&nbsp;&nbsp;&#8211;gxid_host=HOST<br/>
&nbsp;&nbsp;&#8211;gxid_port=PORT<br/>
&nbsp;&nbsp;&#8211;xim-preedit=STYLE<br/>
&nbsp;&nbsp;&#8211;xim-status=STYLE<br/>
&nbsp;&nbsp;&#8211;gtk-debug=FLAGS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Gtk+&nbsp;debugging flags to set<br/>
&nbsp;&nbsp;&#8211;gtk-no-debug=FLAGS&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Gtk+&nbsp;debugging flags to unset<br/>
&nbsp;&nbsp;&#8211;g-fatal-warnings&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Make all warnings fatal<br/>
&nbsp;&nbsp;&#8211;gtk-module=MODULE&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Load an additional Gtk module </p>
<p> GNOME GUI options<br/>
&nbsp;&nbsp;&#8211;disable-crash-dialog </p>
<p> Session management options<br/>
&nbsp;&nbsp;&#8211;sm-client-id=ID&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Specify session management ID<br/>
&nbsp;&nbsp;&#8211;sm-config-prefix=PREFIX&nbsp;&nbsp;&nbsp;Specify prefix of saved configuration<br/>
&nbsp;&nbsp;&#8211;sm-disable&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Disable connection to session manager </p>
<h2>AUTHOR</h2>
<p> This manual page was written by Eric Gillespie, Jr. &lt;epg [at] debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). </p>
