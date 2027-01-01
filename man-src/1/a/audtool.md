---

title: "audtool(1)"
name: "audtool"
section: "1"
letter: "a"
url: "/docs/linux/man/1-audtool/"
description: "audtool – a small tool to control Audacious from the command line."
---

<p><b>audtool</b> - a small tool to control Audacious from the command line.</p>
 <h2>SYNOPSIS</h2>
<pre><code>audtool [instance] command [parameter ...] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>audtool</b> sends commands to a running instance of Audacious.</p>
<p>It can send many common commands, such as to skip to the next song in the playlist, and can also print status information, such as the title of the current song.</p>
<p><i>instance</i> may be given as <b>-1</b>, <b>-2</b>, etc. (up to <b>-9</b>) to specify which instance of Audacious to control when multiple instances have been started.</p>
 <h2>COMMANDS</h2> <h3>Current song information:</h3>
<dl> 
<dt><b>--current-song</b></dt> 
<dd>Print the formatted title of the current song. Depending on Audacious settings, this may include information such as the artist and album name. To print only the song title, use <b>--current-song-tuple-data title</b> instead.</dd> 
<dt><b>--current-song-filename</b></dt> 
<dd>Print the file name (full path or URI) of the current song.</dd> 
<dt><b>--current-song-length</b></dt> 
<dd>Print the length of the current song in M:SS format.</dd> 
<dt><b>--current-song-length-seconds</b></dt> 
<dd>Print the length of the current song in seconds.</dd> 
<dt><b>--current-song-length-frames</b></dt> 
<dd>Print the length of the current song in milliseconds.</dd> 
<dt><b>--current-song-output-length</b></dt> 
<dd>Print the playback time counter in M:SS format.</dd> 
<dt><b>--current-song-output-length-seconds</b></dt> 
<dd>Print the playback time counter in seconds.</dd> 
<dt><b>--current-song-output-length-frames</b></dt> 
<dd>Print the playback time counter in milliseconds.</dd> 
<dt><b>--current-song-bitrate</b></dt> 
<dd>Print the streaming bitrate in bits per second.</dd> 
<dt><b>--current-song-bitrate-kbps</b></dt> 
<dd>Print the streaming bitrate in kilobits per second (1 kilobit = 1000 bits).</dd> 
<dt><b>--current-song-frequency</b></dt> 
<dd>Print the sampling rate in hertz.</dd> 
<dt><b>--current-song-frequency-khz</b></dt> 
<dd>Print the sampling rate in kilohertz.</dd> 
<dt><b>--current-song-channels</b></dt> 
<dd>Print the number of audio channels.</dd> 
<dt><b>--current-song-tuple-data <i>field</i></b></dt> 
<dd>Print the value of a named field (<b>artist</b>, <b>year</b>, <b>genre</b>, etc.) for the current song. If the field name is omitted, a list of allowed fields will be printed.</dd> 
<dt><b>--current-song-info</b></dt> 
<dd>Print the streaming bitrate, sampling rate, and number of audio channels.  </dd>
</dl> <h3>Playback commands:</h3>
<dl> 
<dt><b>--playback-play</b></dt> 
<dd>Start playback. If paused, playback will resume from the same point. If already active and not paused, it will restart from the beginning of the song.</dd> 
<dt><b>--playback-pause</b></dt> 
<dd>Pause playback, or resume if already paused.</dd> 
<dt><b>--playback-playpause</b></dt> 
<dd>Equivalent to <b>--playback-pause</b> if playback is active, otherwise <b>--playback-play</b>.</dd> 
<dt><b>--playback-stop</b></dt> 
<dd>Stop playback.</dd> 
<dt><b>--playback-playing</b></dt> 
<dd>Return an exit code of 0 (true) if playback is active.</dd> 
<dt><b>--playback-paused</b></dt> 
<dd>Return an exit code of 0 (true) if playback is paused.</dd> 
<dt><b>--playback-stopped</b></dt> 
<dd>Return an exit code of 0 (true) if playback is not active.</dd> 
<dt><b>--playback-status</b></dt> 
<dd>Print the playback status (``playing'', ``paused'', or ``stopped'').</dd> 
<dt><b>--playback-seek <i>time</i></b></dt> 
<dd>Seek to the given time in seconds, relative to the beginning of the song.</dd> 
<dt><b>--playback-seek-relative <i>time</i></b></dt> 
<dd>Seek to the given time in seconds, relative to the current time counter.</dd> 
<dt><b>--playback-record</b></dt> 
<dd>Toggle recording of the output stream (using FileWriter).</dd> 
<dt><b>--playback-recording</b></dt> 
<dd>Return an exit code of 0 (true) if stream recording is enabled.  </dd>
</dl> <h3>Playlist selection:</h3>
<dl> 
<dt><b>--select-displayed</b></dt> 
<dd>Specifies that any subsequent playlist commands should apply to the playlist currently displayed by Audacious, regardless of which playlist is playing. This setting takes effect until it is overridden by <b>--select-playing</b> or Audacious is restarted. <p>The following commands are also affected:</p> </dd>
</dl> <p>--current-song
<br/>
--current-song-filename
<br/>
--current-song-length[-seconds,-frames]
<br/>
--current-song-tuple-data</p> <dl> 
<dt><b>--select-playing</b></dt> 
<dd>Specifies that when playback is active, any subsequent playlist commands should apply to the playlist currently playing. When playback is stopped, the behavior is the same as <b>--select-displayed</b>. This setting is the default.  </dd>
</dl> <h3>Playlist commands:</h3>
<dl> 
<dt><b>--playlist-advance</b></dt> 
<dd>Skip to the next song in the playlist.</dd> 
<dt><b>--playlist-reverse</b></dt> 
<dd>Skip to the previous song in the playlist.</dd> 
<dt><b>--playlist-addurl <i>path</i></b></dt> 
<dd>Add a song to end of the playlist. Either a URI or a local file path (absolute or relative) may be given.</dd> 
<dt><b>--playlist-insurl <i>path</i> <i>position</i></b></dt> 
<dd>Insert a song at the given position (one-based) in the playlist.</dd> 
<dt><b>--playlist-addurl-to-new-playlist <i>path</i></b></dt> 
<dd>Add a song to the ``Now Playing'' playlist, creating the playlist if necessary, and begin to play the song. Depending on Audacious settings, the playlist may first be cleared.</dd> 
<dt><b>--playlist-delete <i>position</i></b></dt> 
<dd>Remove the song at the given position from the playlist.</dd> 
<dt><b>--playlist-length</b></dt> 
<dd>Print the number of songs in the playlist.</dd> 
<dt><b>--playlist-song <i>position</i></b></dt> 
<dd>Print the formatted title of a song in the playlist.</dd> 
<dt><b>--playlist-song-filename <i>position</i></b></dt> 
<dd>Print the file name (full path or URI) of a song in the playlist.</dd> 
<dt><b>--playlist-song-length <i>position</i></b></dt> 
<dd>Print the length of a song in the playlist in M:SS format.</dd> 
<dt><b>--playlist-song-length-seconds <i>position</i></b></dt> 
<dd>Print the length of a song in the playlist in seconds.</dd> 
<dt><b>--playlist-song-length-frames <i>position</i></b></dt> 
<dd>Print the length of a song in the playlist in milliseconds.</dd> 
<dt><b>--playlist-tuple-data <i>field</i> <i>position</i></b></dt> 
<dd>Print the value of a named field for a song in the playlist.</dd> 
<dt><b>--playlist-display</b></dt> 
<dd>Print the titles of all the songs in the playlist.</dd> 
<dt><b>--playlist-position</b></dt> 
<dd>Print the position of the current song in the playlist.</dd> 
<dt><b>--playlist-jump <i>position</i></b></dt> 
<dd>Skip to the song at the given position in the playlist.</dd> 
<dt><b>--playlist-clear</b></dt> 
<dd>Clear the playlist.</dd> 
<dt><b>--playlist-auto-advance-status</b></dt> 
<dd>Print the status of playlist auto-advance (``on'' or ``off'').</dd> 
<dt><b>--playlist-auto-advance-toggle</b></dt> 
<dd>Toggle playlist auto-advance.</dd> 
<dt><b>--playlist-repeat-status</b></dt> 
<dd>Print the status of playlist repeat (``on'' or ``off'').</dd> 
<dt><b>--playlist-repeat-toggle</b></dt> 
<dd>Toggle playlist repeat.</dd> 
<dt><b>--playlist-shuffle-status</b></dt> 
<dd>Print the status of playlist shuffle (``on'' or ``off'').</dd> 
<dt><b>--playlist-shuffle-toggle</b></dt> 
<dd>Toggle playlist shuffle.</dd> 
<dt><b>--playlist-stop-after-status</b></dt> 
<dd>Print the ``stop after current song'' option (``on'' or ``off'').</dd> 
<dt><b>--playlist-stop-after-toggle</b></dt> 
<dd>Toggle the ``stop after current song'' option.  </dd>
</dl> <h3>More playlist commands:</h3>
<dl> 
<dt><b>--number-of-playlists</b></dt> 
<dd>Print the number of open playlists.</dd> 
<dt><b>--current-playlist</b></dt> 
<dd>Print the number of the current playlist, where &quot;current&quot; is interpreted according to <b>--select-displayed</b> or <b>--select-playing</b>.</dd> 
<dt><b>--play-current-playlist</b></dt> 
<dd>Start playback in the current playlist, resuming from the last point played if possible. When <b>--select-displayed</b> is in effect, this command can be used to switch playback to the displayed playlist.</dd> 
<dt><b>--set-current-playlist <i>playlist</i></b></dt> 
<dd>Display the given playlist. When <b>--select-playing</b> is in effect and a different playlist is playing, this command will also switch playback to the given playlist. The <b>--select-displayed</b> option disables this behavior.</dd> 
<dt><b>--current-playlist-name</b></dt> 
<dd>Print the title of the current playlist.</dd> 
<dt><b>--set-current-playlist-name <i>title</i></b></dt> 
<dd>Set the title of the current playlist.</dd> 
<dt><b>--new-playlist</b></dt> 
<dd>Insert a new playlist after the current one and switch to it as if <b>--set-current-playlist</b> were used.</dd> 
<dt><b>--delete-current-playlist</b></dt> 
<dd>Remove the current playlist.  </dd>
</dl> <h3>Playlist queue commands:</h3>
<dl> 
<dt><b>--playqueue-add <i>position</i></b></dt> 
<dd>Add the song at the given playlist position to the queue.</dd> 
<dt><b>--playqueue-remove <i>position</i></b></dt> 
<dd>Remove the song at the given playlist position from the queue.</dd> 
<dt><b>--playqueue-is-queued <i>position</i></b></dt> 
<dd>Return an exit code of 0 (true) if the song at the given playlist position is in the queue.</dd> 
<dt><b>--playqueue-get-queue-position <i>position</i></b></dt> 
<dd>Print the queue position of the song at the given playlist position.</dd> 
<dt><b>--playqueue-get-list-position <i>position</i></b></dt> 
<dd>Print the playlist position of the song at the given queue position.</dd> 
<dt><b>--playqueue-length</b></dt> 
<dd>Print the number of songs in the queue.</dd> 
<dt><b>--playqueue-display</b></dt> 
<dd>Print the titles of all the songs in the queue.</dd> 
<dt><b>--playqueue-clear</b></dt> 
<dd>Clear the queue.  </dd>
</dl> <h3>Volume control and equalizer:</h3>
<dl> 
<dt><b>--get-volume</b></dt> 
<dd>Print the current volume level in percent.</dd> 
<dt><b>--set-volume <i>level</i></b></dt> 
<dd>Set the current volume level in percent.</dd> 
<dt><b>--equalizer-activate [on|off]</b></dt> 
<dd>Activate or deactivate the equalizer.</dd> 
<dt><b>--equalizer-get</b></dt> 
<dd>Print the equalizer settings (preamp and gain for all bands) in decibels.</dd> 
<dt><b>--equalizer-set <i>preamp</i> <i>band0</i> <i>band1</i> <i>band2</i> <i>band3</i> <i>band4</i> <i>band5</i> <i>band6</i> <i>band7</i> <i>band8</i> <i>band9</i></b></dt> 
<dd>Set the equalizer settings (preamp and gain for all bands) in decibels.</dd> 
<dt><b>--equalizer-get-preamp</b></dt> 
<dd>Print the equalizer pre-amplification in decibels.</dd> 
<dt><b>--equalizer-set-preamp <i>preamp</i></b></dt> 
<dd>Set the equalizer pre-amplification in decibels.</dd> 
<dt><b>--equalizer-get-band <i>band</i></b></dt> 
<dd>Print the gain of the given equalizer band (0-9) in decibels.</dd> 
<dt><b>--equalizer-set-band <i>band</i> <i>gain</i></b></dt> 
<dd>Set the gain of the given equalizer band (0-9) in decibels.  </dd>
</dl> <h3>Miscellaneous:</h3>
<dl> 
<dt><b>--mainwin-show [on|off]</b></dt> 
<dd>Show or hide the Audacious window.</dd> 
<dt><b>--filebrowser-show [on|off]</b></dt> 
<dd>Show or hide the Add Files window.</dd> 
<dt><b>--jumptofile-show [on|off]</b></dt> 
<dd>Show or hide the Jump to Song window.</dd> 
<dt><b>--preferences-show [on|off]</b></dt> 
<dd>Show or hide the Settings window.</dd> 
<dt><b>--about-show [on|off]</b></dt> 
<dd>Show or hide the About window.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version information.</dd> 
<dt><b>--plugin-is-enabled <i>plugin</i></b></dt> 
<dd>Return an exit code of 0 (true) if the given plugin is enabled. The plugin is specified using its installed filename minus the folder path and suffix: for example, <b>crossfade</b> for <i>lib/aarch64-linux-gnu/audacious/Effect/crossfade.so</i>.</dd> 
<dt><b>--plugin-enable <i>plugin</i> [on|off]</b></dt> 
<dd>Enable or disable the given plugin. Note that interface and output plugins cannot be disabled directly since one of each must always be active. Enabling an interface or output plugin will automatically disable the previous plugin.</dd> 
<dt><b>--config-get [<i>section</i>:]<i>name</i></b></dt> 
<dd>Print the value of a configuration setting. Any use of this command is entirely unsupported. How to find the <i>section</i> and <i>name</i> of a given setting is left as an exercise for the reader.</dd> 
<dt><b>--config-set [<i>section</i>:]<i>name</i> <i>value</i></b></dt> 
<dd>Change the value of a configuration setting. This command is unsupported and dangerous. It might have unexpected side effects (such as crashing Audacious), or it might have no effect at all. Use it at your own risk!</dd> 
<dt><b>--shutdown</b></dt> 
<dd>Shut down Audacious.</dd> 
<dt><b>--help</b></dt> 
<dd>Print a brief summary of audtool commands.</dd>
</dl>
<p>Commands may be prefixed with `--' (GNU-style long options) or not, your choice.</p>
 <h2>BUGS</h2>
<p>There are no known bugs in audtool at this time; if you find any please report them at <i>https://github.com/audacious-media-player/audacious/issues</i>.</p>
 <h2>AUTHORS</h2>
<p><b>audtool</b> was written by George Averill &lt;nhjm@nhjm.net&gt; and Ariadne Conill &lt;ariadne@dereferenced.org&gt;.</p>
<p>This manual page was written by Adam Cecile &lt;gandalf@le-vert.net&gt; and Kiyoshi Aman &lt;kiyoshi@atheme.org&gt;. Some additional tweaks were done by Ariadne Conill &lt;ariadne@dereferenced.org&gt; and Tony Vroon &lt;chainsaw@gentoo.org&gt;. The manual page was updated for Audacious 3.7 and later by John Lindgren &lt;john@jlindgren.net&gt;.</p>
<p>This work is licensed under a Creative Commons Attribution 3.0 Unported License &lt;https://creativecommons.org/licenses/by/3.0/&gt;.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-audacious/">audacious</a></b>(1)</p>
 <h2>WEBSITE</h2>
<p><i>https://audacious-media-player.org</i></p>
