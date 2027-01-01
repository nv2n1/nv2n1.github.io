---

title: "totem(1)"
name: "totem"
section: "1"
letter: "t"
url: "/docs/linux/man/1-totem/"
description: "GNOME Videos – Movie player"
---

<p>GNOME Videos – Movie player</p> <h2>SYNOPSIS</h2>
<pre><code>totem [option...] [filenames|URI]</code></pre><h2>DESCRIPTION</h2>
<p><b>Videos</b> is a movie player for the GNOME desktop. Through use of the <b>GStreamer</b> backend many popular file and streaming formats are supported including: H.264 (AVC) and H.265 (HEVC) MPEG-4, WebM and AV1, MPEG-2 and MPEG-1, as well as legacy videos types: Ogg, AVI, ASF, MOV, WMV, QuickTime, and more. Playback of DVDs is also possible.</p>
<p>For additional documentation on interactive use of <b>Videos</b> select the <i>Help</i> menu option. The menus allow access to some features not available through keybindings or command-line options.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-?, --help</b></dt> 
<dd>Output a longer help message then quit. (Any discrepancies between this man page and the output of <b>totem --help</b> should be reported as a documentation bug.)</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information then quit.</dd>
</dl>
<p>The following options command an already-running instance of <b>Videos</b> to do something; they are useful for remote-control scripting. If <b>Videos</b> is not already running, these commands will launch a new instance of <b>Videos</b> but will not do anything further.</p>
<dl> 
<dt><b>--play-pause</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to toggle between play and pause.</dd> 
<dt><b>--play</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to play (has no effect if already playing)</dd> 
<dt><b>--pause</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to pause (has no effect if already paused)</dd> 
<dt><b>--next</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to skip to the next movie or chapter in the playlist.</dd> 
<dt><b>--previous</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to return to the previous movie or chapter in the playlist.</dd> 
<dt><b>--seek-fwd</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to seek forwards 15 seconds in the current movie.</dd> 
<dt><b>--seek-bwd</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to seek backwards 15 seconds in the current movie.</dd> 
<dt><b>--volume-up</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to raise the volume by 8%.</dd> 
<dt><b>--volume-down</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to lower the volume by 8%.</dd> 
<dt><b>--mute</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to toggle between muted and unmuted audio.</dd> 
<dt><b>--fullscreen</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to toggle fullscreen mode.</dd> 
<dt><b>--quit</b></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to quit.</dd> 
<dt><b>--enqueue </b><i>filename|URI</i></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to add a new stream to the playlist.</dd> 
<dt><b>--replace </b><i>filename|URI</i></dt> 
<dd>Tell an already-running instance of <b>Videos</b> to play from the playlist.</dd>
</dl> <h2>KEYBINDINGS</h2>
<p>Information about keybindings is available once the application is started by typing <b>Ctrl+Question Mark</b> which might require pressing Shift in some keyboard configurations.</p> <h2>FILES</h2>
<p><i>/usr/lib/totem/plugins/</i></p>
<p>The global plugins directory, which contains all the system-installed plugins.</p><p><i>~/.local/share/totem/plugins/</i></p><p>The user plugins directory, containing plugins available only to that user. It is always in the &quot;totem/plugins&quot; subdirectory of your <b>XDG_DATA_HOME</b> directory.</p><p><i>~/.config/totem/state.ini</i></p><p>The configuration file for the main window's appearance, stored in a simple INI format.</p> <h2>BUGS</h2>
<p><b>Videos</b> cannot play files using some proprietary codecs.</p> <h2>AUTHOR</h2>
<p><b>Videos</b> was written by Bastien Nocera &lt;hadess@hadess.net&gt;. This manual page was written by Andre Lehovich for the Debian Project.</p> <h2>DISTRIBUTION</h2>
<p>The latest version of Videos may be downloaded from <a href="https://flathub.org/apps/details/org.gnome.Totem">&lt;https://flathub.org/apps/details/org.gnome.Totem&gt;</a></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-totem-video-thumbnailer/">totem-video-thumbnailer</a></b>(1),</p>
<p>The online documentation available through the program's <i>Help</i> menu.</p>
