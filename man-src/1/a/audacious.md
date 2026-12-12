---

title: "audacious(1)"
name: "audacious"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audacious/"
description: "audacious – an advanced audio player."
---

<p> audacious &#8211; an advanced audio player.</p>
<h2>SYNOPSIS</h2>
<p> <code>audacious</code> [OPTION] &#8230; [FILE] &#8230; </p>
<h2>DESCRIPTION</h2>
<p> Audacious is a free advanced audio player for Linux and many other UNIX-compatible systems. It focuses on low resource usage, high audio quality, and support for a wide range of audio formats. It was originally based on Beep Media Player, which was in turn based on XMMS. </p>
<h2>OPTIONS</h2>
<p> <code>Getting help:</code> </p>
<dl>
<dt><i>-h, &#8211;help</i></dt>
<dd> Show a brief list of options. </dd>
</dl>
<p> <code>Opening files:</code> </p>
<dl>
<dt><i>-e, &#8211;enqueue</i></dt>
<dd> Add the files on the command line to the current playlist but do not start playback. </dd>
<dt><i>-E, &#8211;enqueue-to-temp</i></dt>
<dd> Add the files on the command line to a temporary playlist and start playback. </dd>
</dl>
<p> <code>Controlling playback:</code> </p>
<dl>
<dt><i>-p, &#8211;play</i></dt>
<dd> If currently playing, go to the beginning of the song; otherwise, begin playing. </dd>
<dt><i>-u, &#8211;pause</i></dt>
<dd> If currently playing, pause; if paused, resume playing. </dd>
<dt><i>-t, &#8211;play-pause</i></dt>
<dd> If currently playing, pause; otherwise, begin playing. </dd>
<dt><i>-s, &#8211;stop</i></dt>
<dd> Stop playing and go to the beginning of the song. </dd>
<dt><i>-r, &#8211;rew</i></dt>
<dd> Go to the previous song in the playlist. </dd>
<dt><i>-f, &#8211;fwd</i></dt>
<dd> Go to the next song in the playlist. </dd>
</dl>
<p> <code>Miscellaneous:</code> </p>
<dl>
<dt><i>-m, &#8211;show-main-window</i></dt>
<dd> Show the Audacious window if it is hidden and bring it to the top. </dd>
<dt><i>-j, &#8211;show-jump-box</i></dt>
<dd> Show the Jump to Song window. </dd>
<dt><i>-H, &#8211;headless</i></dt>
<dd> Start in command-line mode; i.e., without any graphical user interface. </dd>
<dt><i>-q, &#8211;quit-after-play</i></dt>
<dd> Exit as soon as playback stops, or immediately if there is nothing to play. </dd>
<dt><i>-v, &#8211;version</i></dt>
<dd> Print version information and exit. </dd>
<dt><i>-V, &#8211;verbose</i></dt>
<dd> Print debugging output while running. </dd>
</dl>
<h2>KEYBINDINGS</h2>
<p> z<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Previous song</p>
<p> x<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Play</p>
<p> c, Space<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Pause</p>
<p> v<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Stop</p>
<p> b<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Next song</p>
<p> Right arrow<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Seek forward 5 seconds</p>
<p> Left arrow<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Seek backward 5 seconds</p>
<p> Control + z<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Go to beginning of playlist</p>
<p> Escape<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Scroll to current song</p>
<p> Control + a<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Select all songs in playlist</p>
<p> Shift + Control + a<tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt>Cancel selection</p>
<p> + (plus)<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Increase volume 5 percent</p>
<p> &#8211; (minus)<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Decrease volume 5 percent</p>
<p> s<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle shuffle</p>
<p> r<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle repeat</p>
<p> Control + n<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle advancing in playlist</p>
<p> Control + m<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle stopping after current song</p>
<p> Control + e<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Show elapsed time</p>
<p> Control + r<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Show time remaining</p>
<p> Alt + e<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Show/hide playlist</p>
<p> Alt + g<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Show/hide equalizer</p>
<p> Control + o<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle windows always on top</p>
<p> Control + s<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle windows on all workspaces</p>
<p> Control + w<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle rolling up main window</p>
<p> Control + Alt + w<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle rolling up equalizer</p>
<p> Shift + Control + w<tt>&nbsp;&nbsp;&nbsp;&nbsp;</tt>Toggle rolling up playlist</p>
<p> i<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Song Information dialog</p>
<p> Control + j<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Jump to Time dialog</p>
<p> j<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Jump to Song dialog</p>
<p> Control + f<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Search dialog</p>
<p> l<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Open dialog</p>
<p> f<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Add dialog</p>
<p> Control + l<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Open Internet Address dialog</p>
<p> Control + h<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Add Internet Address dialog</p>
<p> Control + p<tt>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</tt>Display Preferences dialog</p>
<h2>FILES</h2>
<dl>
<dt>~/.config/audacious/config</dt>
<dd> User&#8217;s Audacious configuration.</dd>
<dt>~/.config/audacious/playlists/1000.audpl</dt>
<dd> Default playlist usually loaded on startup.</dd>
<dt>~/.local/share/audacious/Skins, ${prefix}/share/audacious/Skins</dt>
<dd> Default location(s) where Audacious should look for skin files.</dd>
<dt>~/.local/share/audacious/Plugins</dt>
<dd> Location of user-installed plugins.</dd></dl>
<h2>ENVIRONMENT</h2>
<dl>
<dt><code>SKINSDIR</code></dt>
<dd> Colon separated list of paths where Audacious should look for skin files.</dd>
<dt><code>TARCMD</code></dt>
<dd> Tar command supporting GNU tar style decompression. Used for unpacking gzip and bzip2 compressed skins. Default is <i>tar</i>.</dd>
<dt><code>UNZIPCMD</code></dt>
<dd> Command for decompressing zip files (skins). Default is <i>unzip</i>. </dd>
</dl>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-audtool/">audtool</a></code>(1) </p>
<h2>WEBSITE</h2>
<p> <i><a rel="nofollow" href="http://audacious-media-player.org">http://audacious-media-player.org</a></i> </p>
