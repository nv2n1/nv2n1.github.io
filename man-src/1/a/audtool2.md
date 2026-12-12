---

title: "audtool2(1)"
name: "audtool2"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audtool2/"
description: "audtool2 – a small tool to modify behavior of a running audacious2 instance."
---

<p> <code>audtool2</code> &#8211; a small tool to modify behavior of a running audacious2 instance.</p>
<h2>SYNOPSIS</h2>
<p> <code>audtool2</code> [&#8211;[[handler [parameters]] [&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> <code>audtool2</code> is designed to send commands to a running audacious. </p>
<p> It can handle various things like jumping to the next track in playlist or returning the current playing track title, as well as other status information.</p>
<h2>OPTIONS</h2>
<p> <code>Now playing information:</code></p>
<dl>
<dt><i>--current-song</i></dt>
<dd> Returns current song title.</dd>
<dt><i>--current-song-filename</i></dt>
<dd> Returns current song filename.</dd>
<dt><i>--current-song-length</i></dt>
<dd> Returns current song length.</dd>
<dt><i>--current-song-length-seconds</i></dt>
<dd> Returns current song length in seconds.</dd>
<dt><i>--current-song-length-frames</i></dt>
<dd> Returns current song length in frames.</dd>
<dt><i>--current-song-output-length</i></dt>
<dd> Returns current song output length.</dd>
<dt><i>--current-song-output-length-seconds</i></dt>
<dd> Returns current song output length in seconds.</dd>
<dt><i>--current-song-output-length-frames</i></dt>
<dd> Returns current song output length in frames.</dd>
<dt><i>--current-song-bitrate</i></dt>
<dd> Returns current song bitrate in bits per second.</dd>
<dt><i>--current-song-bitrate-kbps</i></dt>
<dd> Returns current song bitrate in kilobits per second.</dd>
<dt><i>--current-song-frequency</i></dt>
<dd> Returns current song frequency in hertz.</dd>
<dt><i>--current-song-frequency-khz</i></dt>
<dd> Returns current song frequency in kilohertz.</dd>
<dt><i>--current-song-channels</i></dt>
<dd> Returns current song channels.</dd>
<dt><i>--current-song-tuple-data &lt;fieldname&gt;</i></dt>
<dd> Returns the value of a tuple field for the current song.</dd>
<dt><i>--current-song-info</i></dt>
<dd> Returns current song bitrate, frequency and channels.</dd></dl>
<p> <code>Playlist manipulation:</code></p>
<dl>
<dt><i>--playlist-advance</i></dt>
<dd> Go to the next song in the playlist.</dd>
<dt><i>--playlist-reverse</i></dt>
<dd> Go to the previous song in the playlist.</dd>
<dt><i>--playlist-addurl &lt;uri&gt;</i></dt>
<dd> Adds a uri to the playlist.</dd>
<dt><i>--playlist-insurl &lt;uri&gt; &lt;position&gt;</i></dt>
<dd> Inserts a url at specified position in the playlist.</dd>
<dt><i>--playlist-delete &lt;position&gt;</i></dt>
<dd> Deletes the song at &lt;position&gt; from the playlist.</dd>
<dt><i>--playlist-length</i></dt>
<dd> Returns the total length of the playlist.</dd>
<dt><i>--playlist-song &lt;position&gt;</i></dt>
<dd> Returns the title of the song at &lt;position&gt; in the playlist.</dd>
<dt><i>--playlist-song-filename &lt;position&gt;</i></dt>
<dd> Returns the filename of the song at &lt;position&gt; in the playlist.</dd>
<dt><i>--playlist-song-length &lt;position&gt;</i></dt>
<dd> Returns the length of the song at &lt;position&gt; in the playlist.</dd>
<dt><i>--playlist-song-length-seconds &lt;position&gt;</i></dt>
<dd> Returns the length of the song at &lt;position&gt; in the playlist in seconds.</dd>
<dt><i>--playlist-song-length-frames &lt;position&gt;</i></dt>
<dd> Returns the length of the song at &lt;position&gt; in the playlist in frames.</dd>
<dt><i>--playlist-display</i></dt>
<dd> Returns the entire playlist.</dd>
<dt><i>--playlist-position</i></dt>
<dd> Returns the current position in the playlist.</dd>
<dt><i>--playlist-jump &lt;position&gt;</i></dt>
<dd> Jumps to &lt;position&gt; in the playlist.</dd>
<dt><i>--playlist-clear</i></dt>
<dd> Clears the playlist.</dd>
<dt><i>--playlist-repeat-status</i></dt>
<dd> Returns the status of playlist repeat.</dd>
<dt><i>--playlist-repeat-toggle</i></dt>
<dd> Toggles playlist repeat.</dd>
<dt><i>--playlist-shuffle-status</i></dt>
<dd> Returns the status of playlist shuffle.</dd>
<dt><i>--playlist-shuffle-toggle</i></dt>
<dd> Toggles playlist shuffle.</dd>
<dt><i>--playlist-tuple-data &lt;fieldname&gt; &lt;position&gt;</i></dt>
<dd> Returns the value of a tuple field for a song in the playlist.</dd></dl>
<p> <code>Playqueue manipulation:</code></p>
<dl>
<dt><i>--playqueue-add &lt;position&gt;</i></dt>
<dd> Adds the song at &lt;position&gt; in the playlist to the playqueue.</dd>
<dt><i>--playqueue-remove &lt;position&gt;</i></dt>
<dd> Removes the song at &lt;position&gt; in the playlist from the playqueue.</dd>
<dt><i>--playqueue-is-queued &lt;position&gt;</i></dt>
<dd> Returns OK if the song at &lt;postion&gt; in the playtlist is queued.</dd>
<dt><i>--playqueue-get-position &lt;position&gt;</i></dt>
<dd> Returns the playqueue position of the song at &lt;position&gt; in the playlist.</dd>
<dt><i>--playqueue-get-queue-position &lt;position&gt;</i></dt>
<dd> Returns the playqueue position of a song in the given &lt;position&gt; in the playlist.</dd>
<dt><i>--playqueue-get-list-position &lt;position&gt;</i></dt>
<dd> Returns the playlist position of a song in the given position in the playqueue.</dd>
<dt><i>--playqueue-length</i></dt>
<dd> Returns the length of the playqueue.</dd>
<dt><i>--playqueue-display</i></dt>
<dd> Returns a list of currently-queued songs.</dd>
<dt><i>--playqueue-clear</i></dt>
<dd> Clears the playqueue.</dd></dl>
<p> <code>Playback manipulation:</code></p>
<dl>
<dt><i>--playback-play</i></dt>
<dd> Starts/unpauses song playback.</dd>
<dt><i>--playback-pause</i></dt>
<dd> (Un)pauses song playback.</dd>
<dt><i>--playback-playpause</i></dt>
<dd> Plays/(un)pauses song playback.</dd>
<dt><i>--playback-stop</i></dt>
<dd> Stops song playback.</dd>
<dt><i>--playback-playing</i></dt>
<dd> Returns OK if audacious is playing.</dd>
<dt><i>--playback-paused</i></dt>
<dd> Returns OK if audacious is paused.</dd>
<dt><i>--playback-stopped</i></dt>
<dd> Returns OK if audacious is stopped.</dd>
<dt><i>--playback-status</i></dt>
<dd> Returns the playback status.</dd>
<dt><i>--playback-seek</i></dt>
<dd> Performs an absolute seek in milliseconds.</dd>
<dt><i>--playback-seek-relative</i></dt>
<dd> Performs a seek relative to the current position in milliseconds.</dd></dl>
<p> <code>Volume control:</code></p>
<dl>
<dt><i>--get-volume</i></dt>
<dd> Returns the current volume level in percent.</dd>
<dt><i>--set-volume &lt;level&gt;</i></dt>
<dd> Sets the current volume level in percent.</dd></dl>
<p> <code>Equalizer manipulation:</code></p>
<dl>
<dt><i>--equalizer-activate &lt;on/off&gt;</i></dt>
<dd> Activates/deactivates the equalizer.</dd>
<dt><i>--equalizer-get</i></dt>
<dd> Gets the equalizer settings.</dd>
<dt><i>--equalizer-set &lt;preamp&gt; &lt;band0&gt; &lt;band1&gt; &lt;band2&gt; &lt;band3&gt; &lt;band4&gt; &lt;band5&gt; &lt;band6&gt; &lt;band7&gt; &lt;band8&gt; &lt;band9&gt;</i></dt>
<dd> Sets the equalizer settings.</dd>
<dt><i>--equalizer-get-preamp</i></dt>
<dd> Gets the equalizer pre-amplification.</dd>
<dt><i>--equalizer-set-preamp &lt;preamp&gt;</i></dt>
<dd> Gets the equalizer pre-amplification.</dd>
<dt><i>--equalizer-get-band &lt;band&gt;</i></dt>
<dd> Gets the equalizer value in specified band.</dd>
<dt><i>--equalizer-set-band &lt;band&gt; &lt;value&gt;</i></dt>
<dd> Sets the equalizer value in specified band.</dd></dl>
<p> <code>Miscellaneous:</code></p>
<dl>
<dt><i>--mainwin-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the main window.</dd>
<dt><i>--playlist-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the playlist window.</dd>
<dt><i>--equalizer-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the equalizer window.</dd>
<dt><i>--filebrowser-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the filebrowser.</dd>
<dt><i>--jumptofile-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the jump to file window.</dd>
<dt><i>--preferences-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the preferences window.</dd>
<dt><i>--about-show &lt;on/off&gt;</i></dt>
<dd> Shows/hides the about window.</dd>
<dt><i>--activate</i></dt>
<dd> Activates and raises audacious.</dd>
<dt><i>--always-on-top &lt;on/off&gt;</i></dt>
<dd> Enables/disables always on top setting.</dd>
<dt><i>--version</i></dt>
<dd> Displays version information for the Audacious2 core.</dd>
<dt><i>--shutdown</i></dt>
<dd> Shuts down audacious.</dd></dl>
<p> <code>Help system:</code></p>
<dl>
<dt><i>--list-handlers</i></dt>
<dd> Shows handlers list.</dd>
<dt><i>--help</i></dt>
<dd> Shows handlers list.</dd></dl>
<p> Handlers may be prefixed with `&#8211;&#8216; (GNU-style long-options) or not, your choice.</p>
<h2>BUGS</h2>
<p> There are no known bugs in audtool2 at this time; if you find any please report them on <a rel="nofollow" href="http://www.atheme.org">www.atheme.org</a> in the Audacious issue tracker.</p>
<h2>AUTHORS</h2>
<p> <code>audtool2</code> was written by George Averill &lt;nhjm [at] nhjm.net&gt; and William Pitcock &lt;nenolod [at] atheme.org&gt;. </p>
<p> This manual page was written by Adam Cecile &lt;gandalf [at] le-vert.net&gt; and Kiyoshi Aman &lt;kiyoshi [at] atheme.org&gt;. Some additional tweaks were done by William Pitcock &lt;nenolod [at] atheme.org&gt; and Tony Vroon &lt;chainsaw [at] gentoo.org&gt;. </p>
<p> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 or any later version published by the Free Software Foundation. </p>
<p> The complete text of the GNU General Public License is available in the sourcecode of Audacious, and is typically included with binary packages as well. </p>
<p> If installed with an operating system, see your Operating System&#8217;s documentation for licensing details. </p>
<h2>SEE ALSO</h2>
<p> <code><a href="/docs/linux/man/1-audacious2/">audacious2</a></code>(1) </p>
<h2>WEBSITE</h2>
<p> <i><a rel="nofollow" href="http://audacious-media-player.org">http://audacious-media-player.org</a></i> </p>
