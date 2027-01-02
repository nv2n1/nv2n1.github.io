---
title: "cmus-remote(1)"
name: "cmus-remote"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmus-remote/"
description: "cmus-remote – control cmus"
---

<p>cmus-remote – control cmus</p> <h2>SYNOPSIS</h2>
<pre><code>cmus-remote [OPTION]... [FILE|DIR|PLAYLIST]...
cmus-remote -C COMMAND...
cmus-remote</code></pre><h2>DESCRIPTION</h2>
<p>Add <i>FILE/DIR/PLAYLIST</i> to playlist, library (<b>-l</b>) or play queue (<b>-q</b>).</p>
<p>If no arguments are given cmus-remote reads raw commands from stdin (one command per line). Raw commands are cmus' command mode commands. These same commands are used in configuration files and key bindings. <b>cmus</b>(1) contains full list of commands. For consistency also searching is supported: <b>-C /text</b>.</p>
<p>If <b>-C</b> is given, all command line arguments are treated as raw commands.</p> <h2>OPTIONS</h2>
<p>--server SOCKET</p>
<p>Connect using socket <b>SOCKET</b> instead of <i>$XDG_RUNTIME_DIR/cmus-socket</i>.</p>
<p>--passwd PASSWD</p>
<p>password to use for TCP/IP connection</p>
<p>--help</p>
<p>Display usage information and exit.</p>
<p>--version</p>
<p>Display version information and exit.</p>
<p>-p, --play</p>
<p>Start playing.</p>
<p>-u, --pause</p>
<p>Toggle pause.</p>
<p>-U, --pause-playback</p>
<p>Pause if currently playing.</p>
<p>-s, --stop</p>
<p>Stop playing.</p>
<p>-n, --next</p>
<p>Skip forward in playlist.</p>
<p>-r, --prev</p>
<p>Skip backward in playlist.</p>
<p>-R, --repeat</p>
<p>Toggle repeat.</p>
<p>-S, --shuffle</p>
<p>Toggle shuffle.</p>
<p>-v, --volume VOL</p>
<p>Change volume. See <b>vol</b> command in <b>cmus</b>(1).</p>
<p>-k, --seek SEEK</p>
<p>Seek. See <b>seek</b> command in <b>cmus</b>(1).</p>
<p>-f, --file FILE</p>
<p>Play from file.</p>
<p>-Q</p>
<p>Get player status information. Same as <b>-C status</b>. Note that <b>status</b> is a special command only available to cmus-remote.</p>
<p>-l, --library</p>
<p>Modify library instead of playlist.</p>
<p>-P, --playlist</p>
<p>Modify playlist (default).</p>
<p>-q, --queue</p>
<p>Modify play queue instead of playlist.</p>
<p>-c, --clear</p>
<p>Clear playlist, library (<b>-l</b>) or play queue (<b>-q</b>).</p>
<p>-C, --raw</p>
<p>Treat arguments (instead of stdin) as raw commands.</p> <h2>REMOTE COMMANDS</h2>
<p>Special commands only available to cmus-remote.</p>
<p>status</p>
<p>Print information about currently playing track.</p>
<p>format_print</p>
<p>Print arguments as <i>Format Strings</i>. Each argument starts a new line.</p> <h2>EXAMPLES</h2>
<p>Add playlists/files/directories/URLs to library view (1 &amp; 2):</p>
 <pre>$ cmus-remote -l music.m3u \
http://live.urn1350.net:8080/urn_high.ogg</pre> <p>Load (clear and add) playlist to playlist view (3):</p>
 <pre>$ cmus-remote -c music.m3u</pre> <p>Three different ways to toggle repeat:</p>
 <pre>$ cmus-remote -R
$ cmus-remote -C &quot;toggle repeat&quot;
$ cmus-remote
toggle repeat
^D</pre> <p>Query settings or key bindings:</p>
 <pre>$ cmus-remote -C &quot;set repeat?&quot;
setting: 'repeat=false'
$ cmus-remote -C &quot;showbind common a&quot;
bind common a win-add-l</pre> <p>Dump the playlist to stdout:</p>
 <pre>$ cmus-remote -C &quot;save -p -&quot;
[...]</pre> <p>Search works too:</p>
 <pre>$ cmus-remote -C /beatles</pre> <h2>SEE ALSO</h2>
<p><b>cmus</b>(1)</p> <h2>AUTHOR</h2>
<p>Written by Timo Hirvonen &lt;tihirvon@gmail.com&gt;</p>
