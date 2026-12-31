---

title: "nvlc(1)"
name: "nvlc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvlc/"
description: "vlc, qvlc, svlc, nvlc, rvlc, cvlc – the VLC media player"
---

<p>vlc, qvlc, svlc, nvlc, rvlc, cvlc – the VLC media player</p> <h2>SYNOPSIS</h2>
<pre><code>vlc [OPTIONS] [ITEMS]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>VLC</b> multimedia player and server.</p>
 <h2>OPTIONS</h2>
<p><b>VLC</b> follows the usual GNU command line syntax, with long options starting with two dashes (`-'). For a precise description of options, please use &quot;vlc --help&quot;.</p>
<p>The complete list of <b>VLC</b> options depends on what plugins are installed because they automatically add their own options. Please use &quot;vlc --longhelp --advanced&quot; for a complete list of available options.</p>
 <h2>ITEMS</h2>
<p><b>VLC</b> recognizes several URL-style items:</p>
<dl> 
<dt><b>*.mpg, *.vob, *.avi, *.mp3, *.ogg, *.opus</b></dt> 
<dd>Various multimedia file formats</dd> 
<dt><b>dvd://[&lt;device&gt;][@&lt;raw device&gt;][#[&lt;title&gt;][:[&lt;chapter&gt;][:&lt;angle&gt;]]]</b></dt> 
<dd>DVD device (for instance dvd:///dev/dvd). The raw device is optional and must have been prepared beforehand.</dd> 
<dt><b>vcd://[&lt;device&gt;][@{E|P|E|T|S}[&lt;number&gt;]]</b></dt> 
<dd>VCD device (for instance vcd:///dev/cdrom).</dd> 
<dt><b>udp://[@[&lt;multicast address&gt;][:&lt;local port&gt;]]</b></dt> 
<dd>UDP stream, such as one sent by VLS or another VLC. Usually &quot;udp://&quot; is enough.</dd> 
<dt><b>http://&lt;server address&gt;[:&lt;server port&gt;]/[&lt;file&gt;]</b></dt> 
<dd>HTTP stream</dd> 
<dt><b>rtsp://&lt;server address&gt;[:&lt;server port&gt;]/&lt;stream name&gt;</b></dt> 
<dd>RTSP Video On Demand stream</dd> 
<dt><b>vlc://&lt;command&gt;</b></dt> 
<dd>Execute a playlist command. Commands are: <b>pause</b> (pause execution of other items), and <b>quit</b> (close VLC).  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables may affect VLC:</p>

<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>The X11 display server address.  </dd> 
<dt><b>http_proxy</b></dt> 
<dd>The HTTP proxy server URL.  </dd> 
<dt><b>OSSAUDIO_DEV</b></dt> 
<dd>The default audio output device, used by the OSSv4 output plugin.  </dd> 
<dt><b>VLC_DATA_PATH</b></dt> 
<dd>The directory containing VLC run-time data files (e.g. /usr/share/vlc).  </dd> 
<dt><b>VLC_PLUGIN_PATH</b></dt> 
<dd>An extra directory to load VLC plugins from.  </dd> 
<dt><b>VLC_VERBOSE</b></dt> 
<dd>The level of verbosity for log messages (0: silent, 1: error/info, 2: warning, 3: debug).  </dd> 
<dt><b>XDG_CACHE_DIR XDG_CONFIG_DIR XDG_DATA_DIR</b></dt> 
<dd>The directories to store user cached data, user configuration files and user data files respectively.  </dd> 
<dt><b>XDG_DOCUMENTS_DIR XDG_DOWNLOAD_DIR XDG_MUSIC_DIR XDG_PICTURES_DIR XDG_VIDEO_DIR</b></dt> 
<dd>The directories to fetch or store user text files, downloads, music, pictures (i.e. snapshots), and video respectively.  </dd> 
<dt><b>XDG_SESSION_COOKIE</b></dt> 
<dd>The unique identifier of the desktop session, used by the PulseAudio output plugin.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>Online documentation: http://www.videolan.org/doc/</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sam Hocevar &lt;sam@zoy.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
