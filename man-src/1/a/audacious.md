---

title: "audacious(1)"
name: "audacious"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audacious/"
description: "audacious – an advanced audio player."
---

<p>audacious – an advanced audio player.</p>
 <h2>SYNOPSIS</h2>
<pre><code>audacious [option ...] [file ...]</code></pre><h2>DESCRIPTION</h2>
<p>Audacious is a free advanced audio player for Linux and many other UNIX-compatible systems. It focuses on low resource usage, high audio quality, and support for a wide range of audio formats. It was originally based on Beep Media Player, which was in turn based on XMMS.</p>
 <h2>OPTIONS</h2> <h3>Getting help:</h3>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a brief list of options.  </dd>
</dl> <h3>Opening files:</h3>
<dl> 
<dt><b>-e, --enqueue</b></dt> 
<dd>Add the files on the command line to the current playlist but do not start playback.</dd> 
<dt><b>-E, --enqueue-to-temp</b></dt> 
<dd>Add the files on the command line to the ``Now Playing'' playlist and start playback.  </dd>
</dl> <h3>Controlling playback:</h3>
<dl> 
<dt><b>-p, --play</b></dt> 
<dd>Start playback. If paused, playback will resume from the same point. If already active and not paused, it will restart from the beginning of the song.</dd> 
<dt><b>-u, --pause</b></dt> 
<dd>Pause playback, or resume if already paused.</dd> 
<dt><b>-t, --play-pause</b></dt> 
<dd>Equivalent to <b>--pause</b> if playback is active, otherwise <b>--play</b>.</dd> 
<dt><b>-s, --stop</b></dt> 
<dd>Stop playback.</dd> 
<dt><b>-r, --rew</b></dt> 
<dd>Skip to the previous song in the playlist.</dd> 
<dt><b>-f, --fwd</b></dt> 
<dd>Skip to the next song in the playlist.  </dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>-m, --show-main-window</b></dt> 
<dd>Show the Audacious window if it is hidden and bring it to the top.</dd> 
<dt><b>-j, --show-jump-box</b></dt> 
<dd>Show the Jump to Song window.</dd> 
<dt><b>-H, --headless</b></dt> 
<dd>Start in command-line mode; i.e., without any graphical user interface.</dd> 
<dt><b>-q, --quit-after-play</b></dt> 
<dd>Exit as soon as playback stops, or immediately if there is nothing to play.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Print debugging output while running (may be used twice for even more output).</dd> 
<dt><b>-N, --new-instance</b></dt> 
<dd>Starts a new instance. The second instance started may be controlled with <b>audtool -2</b>, the third with <b>audtool -3</b>, etc. (up to 9 instances).</dd> 
<dt><b>-G, --gtk</b></dt> 
<dd>Start Audacious using the GTK+ interface.</dd> 
<dt><b>-Q, --qt</b></dt> 
<dd>Start Audacious using the Qt interface.  </dd>
</dl> <h2>KEYBINDINGS</h2>
<p>Control + Return	Play <br/> Space, Control + ,	Pause <br/> Control + .			Stop <br/> Alt + Up			Previous song <br/> Alt + Down			Next song <br/> Right arrow			Seek forward (by default 5 seconds) <br/> Left arrow			Seek backward (by default 5 seconds) <br/> Escape				Scroll to current song <br/> Control + a			Select all songs in playlist <br/> Shift + Control + a	Cancel selection <br/> Control + + (plus)	Increase volume 5 percent <br/> Control + - (minus)	Decrease volume 5 percent <br/> Control + s			Toggle shuffle <br/> Control + r			Toggle repeat <br/> Control + n			Toggle advancing in playlist <br/> Control + m			Toggle stopping after current song <br/> Control + e			Display Equalizer <br/> Control + y			Display Search Tool <br/> Control + i			Display Song Information dialog <br/> Control + k			Display Jump to Time dialog <br/> Control + j			Display Jump to Song dialog <br/> Control + p			Display Playlist Manager dialog <br/> Control + u			Display Queue Manager dialog <br/> Control + o			Display Open Files dialog <br/> Shift + Control + o	Display Add Files dialog <br/> Control + l			Display Open URL dialog <br/> Shift + Control + l	Display Add URL dialog</p>
 <h2>FILES</h2>
<dl> 
<dt>~/.config/audacious/config, ~/.config/audacious-2/config, etc.</dt> 
<dd>Configuration file for each Audacious instance.</dd> 
<dt>~/.config/audacious/playlists, ~/.config/audacious-2/playlists, etc.</dt> 
<dd>Folders in which playlists are stored.</dd> 
<dt>~/.local/share/audacious/Skins, share/audacious/Skins</dt> 
<dd>Default locations where Audacious should look for skin files.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SKINSDIR</b></dt> 
<dd>Colon separated list of paths where Audacious should look for skin files.</dd> 
<dt><b>TARCMD</b></dt> 
<dd>Tar command supporting GNU tar style decompression. Used for unpacking gzip and bzip2 compressed skins. Default is <i>tar</i>.</dd> 
<dt><b>UNZIPCMD</b></dt> 
<dd>Command for decompressing zip files (skins). Default is <i>unzip</i>.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-audtool/">audtool</a></b>(1)</p>
 <h2>WEBSITE</h2>
<p><i>https://audacious-media-player.org</i></p>
