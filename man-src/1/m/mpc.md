---

title: "mpc(1)"
name: "mpc"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mpc/"
description: "mpc – Program for controlling Music Player Daemon (MPD)"
---

<p>mpc – mpc Documentation</p> <h2>DESCRIPTION</h2>
<p>mpc is a command-line client for the Music Player Daemon &lt;http://www.musicpd.org/&gt; (MPD). It connects to a MPD and controls it according to commands and arguments passed to it. If no command is given, the current status is printed (same as &quot;<b>mpc status</b>&quot;).</p> <h2>SYNOPSIS</h2>
<p>mpc [options] &lt;command&gt; [--] [&lt;arguments&gt;]</p><p>After --, all parameters are considered to be arguments, not options, even if they start with a dash.</p><h2>OPTIONS</h2> <dl> 
<dt><b>-f, --format</b></dt> 
<dd>Configure the format used to display songs. <p>The metadata delimiters are:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%name%</td> <td>A name for this song. This is not the song title. The exact meaning of this tag is not well-defined. It is often used by badly configured internet radio stations with broken tags to squeeze both the artist name and the song title in one tag.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%artist%</td> <td>Artist file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%album%</td> <td>Album file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%albumartist%</td> <td>Album Artist file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%comment%</td> <td>Comment file tag (not enabled by default in <b>mpd.conf</b>'s metadata_to_use)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%composer%</td> <td>Composer file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%date%</td> <td>Date file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%originaldate%</td> <td>Original Date file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%disc%</td> <td>Disc file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%genre%</td> <td>Genre file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%performer%</td> <td>Performer file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%title%</td> <td>Title file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%track%</td> <td>Track file tag</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%time%</td> <td>Duration of file</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%file%</td> <td>Path of file, relative to MPD's <b>music_directory</b> variable</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%position%</td> <td>Queue track number</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%id%</td> <td>Queue track id number</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%prio%</td> <td>Priority in the (random) queue.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%mtime%</td> <td>Date and time of last file modification</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%mdate%</td> <td>Date of last file modification</td> </tr> <tr> <td style="border-right-style: solid;">%audioformat%</td> <td>The audio format of the song.</td> </tr> </table> <p>The <b>[]</b> operator is used to group output such that if no metadata delimiters are found or matched between <b>[</b> and <b>]</b>, then none of the characters between <b>[</b> and <b>]</b> are output. <b>&amp;</b> and <b>|</b> are logical operators for and and or. <b>#</b> is used to escape characters. Some useful examples for format are: &quot;<b>%file%</b>&quot; and &quot;<b>[[%artist% - ]%title%]|[%file%]</b>&quot;. This command also takes the following defined escape sequences:</p> <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\</td> <td>backslash</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\[</td> <td>left bracket</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\]</td> <td>right bracket</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\a</td> <td>alert</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\b</td> <td>backspace</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\e</td> <td>escape</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\t</td> <td>tab</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\n</td> <td>newline</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\v</td> <td>vertical tab</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">\f</td> <td>form-feed</td> </tr> <tr> <td style="border-right-style: solid;">\r</td> <td>carriage return</td> </tr> </table> <p>If not given, the value of the environment variable <b>MPC_FORMAT</b> is used.</p> </dd>
</dl><dl> 
<dt><b>--wait</b></dt> 
<dd>Wait for operation to finish (e.g. database update).</dd>
</dl><dl> 
<dt><b>--range=[START]:[END]</b></dt> 
<dd>Operate on a range (e.g. when loading a playlist). START is the first index of the range, END is the first index after the range (i.e. excluding). START and END may be omitted, making the range open to that end. Indexes start with zero.</dd>
</dl><dl> 
<dt><b>--with-prio</b></dt> 
<dd>Show only songs that have a non-zero priority.</dd>
</dl><dl> 
<dt><b>-q, --quiet, --no-status</b></dt> 
<dd>Prevents the current song status from being printed on completion of some of the commands.</dd>
</dl><dl> 
<dt><b>--verbose</b></dt> 
<dd>Verbose output.</dd>
</dl><dl> 
<dt><b>--host=HOST</b></dt> 
<dd>The MPD server to connect to. This can be a hostname, IPv4/IPv6 address, an absolute path (i.e. local socket) or a name starting with <b>@</b> (i.e. an abstract socket, Linux only). <p>To use a password, provide a value of the form &quot;<b>password@host</b>&quot;.</p> <p>If not given, the value of the environment variable <b>MPD_HOST</b> is used.</p> </dd>
</dl><dl> 
<dt><b>--port=PORT, -p PORT</b></dt> 
<dd>The TCP port of the MPD server to connect to. <p>If not given, the value of the environment variable <b>MPD_PORT</b> is used.</p> </dd>
</dl><dl> 
<dt><b>--partition=PARTITION, -a PARTITION</b></dt> 
<dd>The partition of the MPD server to operate on. <p>If not given, the default partition is used.</p> </dd>
</dl><h2>COMMANDS</h2>
<p>Commands can be used from the least unambiguous prefix (e.g insert or ins).</p> <h3>Player Commands</h3> <dl> 
<dt><b>consume &lt;on|off&gt;</b> - Toggle consume mode if state (<b>on</b></dt> 
<dd>or <b>off</b>) is not specified.</dd> 
<dt><b>crossfade [&lt;seconds&gt;]</b> - Gets and sets the current amount of</dt> 
<dd>crossfading between songs (<b>0</b> disables crossfading).</dd> 
<dt><b>current [--wait]</b> - Show the currently playing song. With</dt> 
<dd><b>--wait</b>, mpc waits until the song changes (or until playback is started/stopped) before it queries the current song from the server.</dd>
</dl><p><b>queued</b> - Show the currently queued (next) song.</p> <dl> 
<dt><b>mixrampdb [&lt;db&gt;]</b> - Gets and sets the volume level at which</dt> 
<dd>songs with MixRamp tags will be overlapped. This disables the fading of the crossfade command and simply mixes the songs. <b>-50.0</b> will effectively remove any gaps, <b>0.0</b> will mash tracks together. The amount of overlap is limited by the audio_buffer_size MPD configuration parameter.</dd> 
<dt><b>mixrampdelay [&lt;seconds&gt;]</b> - Gets and sets the current amount</dt> 
<dd>of extra delay added to the value computed from the MixRamp tags. (A negative value disables overlapping with MixRamp tags and restores the previous value of crossfade).</dd>
</dl><p><b>next</b> - Starts playing next song on queue.</p>
<p><b>pause</b> - Pauses playing.</p> <dl> 
<dt><b>play &lt;position&gt;</b> - Starts playing the song-number</dt> 
<dd>specified. If none is specified, plays number 1.</dd>
</dl><p><b>prev</b> - Starts playing previous song.</p> <dl> 
<dt><b>random &lt;on|off&gt;</b> - Toggle random mode if state (<b>on</b></dt> 
<dd>or <b>off</b>) is not specified.</dd> 
<dt><b>repeat &lt;on|off&gt;</b> - Toggle repeat mode if state (<b>on</b></dt> 
<dd>or <b>off</b>) is not specified.</dd> 
<dt><b>replaygain [&lt;off|track|album&gt;]</b> - Sets the replay gain mode.</dt> 
<dd>Without arguments, it prints the replay gain mode.</dd> 
<dt><b>single &lt;on|once|off&gt;</b> - Toggle single mode if state (<b>on</b>,</dt> 
<dd><b>once</b>, or <b>off</b>) is not specified. <b>once</b> toggles to <b>off</b>.</dd> 
<dt><b>seek [+-][&lt;HH:MM:SS&gt;] or &lt;[+-]&lt;0-100&gt;%&gt;</b> - Seeks by hour,</dt> 
<dd>minute or seconds, hours or minutes can be omitted. If seeking by percentage, seeks within the current song in the specified manner. If a <b>+</b> or <b>-</b> is used, the seek is done relative to the current song position. Absolute seeking by default.</dd> 
<dt><b>seekthrough [+-][&lt;HH:MM:SS&gt;]</b> - Seeks by hour,</dt> 
<dd>minute or seconds, hours or minutes can be omitted, relatively to the current position. If the duration exceeds the limit of the current song, the seek command proceeds to seek through the playlist until the duration is reached. If a <b>+</b> is used, the seek is forward. If a <b>-</b> is used, the seek is backward. Forward seeking by default.</dd>
</dl><p><b>stop</b> - Stops playing.</p> <dl> 
<dt><b>toggle</b> - Toggles between play and pause. If stopped starts</dt> 
<dd>playing. Does not support start playing at song number (use play).</dd>
</dl><h3>Queue Commands</h3> <dl> 
<dt><b>add &lt;file&gt;</b> - Adds a song from the music database to the</dt> 
<dd>queue. Can also read input from pipes. Use &quot;<b>mpc add /</b>&quot; to add all files to the queue.</dd> 
<dt><b>insert &lt;file&gt;</b> - The insert command works similarly to</dt> 
<dd><b>add</b> except it adds song(s) after the currently playing one, rather than at the end. When random mode is enabled, the new song is queued after the current song.</dd>
</dl><p><b>clear</b> - Empties the queue.</p> <dl> 
<dt><b>crop</b> - Remove all songs except for the currently playing</dt> 
<dd>song.</dd> 
<dt><b>del &lt;songpos&gt;</b> - Removes a queue number from the queue. Can</dt> 
<dd>also read input from pipes (<b>0</b> deletes the current playing song).</dd> 
<dt><b>mv, move &lt;from&gt; &lt;to&gt;</b> - Moves song at position &lt;from&gt; to the</dt> 
<dd>position &lt;to&gt; in the queue.</dd> 
<dt><b>searchplay &lt;type&gt; &lt;query&gt; [&lt;type&gt; &lt;query&gt;]...</b> - Search the</dt> 
<dd>queue for a matching song and play it.</dd>
</dl><p><b>shuffle</b> - Shuffles all songs on the queue.</p> <h3>Playlist Commands</h3> <dl> 
<dt><b>load &lt;file&gt;</b> - Loads &lt;file&gt; as queue. The option</dt> 
<dd><b>--range</b> may be used to load only a portion of the file</dd>
</dl><p><b>lsplaylists</b>: - Lists available playlists.</p> <dl> 
<dt><b>playlist [&lt;playlist&gt;]</b> - Lists all songs in &lt;playlist&gt;. If</dt> 
<dd>no &lt;playlist&gt; is specified, lists all songs in the current queue.</dd>
</dl><p><b>rm &lt;file&gt;</b> - Deletes a specific playlist.</p>
<p><b>save &lt;file&gt;</b> - Saves playlist as &lt;file&gt;.</p> <dl> 
<dt><b>addplaylist &lt;playlist&gt; &lt;file&gt;</b> - Adds a song from the music database to the</dt> 
<dd>playlist. The playlist will be created if it does not exist. Can also read input from pipes.</dd> 
<dt><b>delplaylist &lt;playlist&gt; &lt;songpos&gt;</b> - Removes the song at given position from the playlist. Can</dt> 
<dd>also read input from pipes.</dd> 
<dt><b>moveplaylist &lt;playlist&gt; &lt;from&gt; &lt;to&gt;</b> - Moves the song at given &lt;from&gt; position</dt> 
<dd>to the &lt;to&gt; position in the playlist.</dd>
</dl><p><b>renplaylist &lt;playlist&gt; &lt;new playlist&gt;</b> - Rename a playlist.</p>
<p><b>clearplaylist &lt;playlist&gt;</b> - Clear the playlist name (i.e. truncate playlist.m3u).</p> <h3>Database Commands</h3> <dl> 
<dt><b>listall [&lt;file&gt;]</b> - Lists &lt;file&gt; from database. If no</dt> 
<dd><b>file</b> is specified, lists all songs in the database.</dd> 
<dt><b>ls [&lt;directory&gt;]</b> - Lists all files/folders in</dt> 
<dd><b>directory</b>. If no <b>directory</b> is specified, lists all files in music directory.</dd> 
<dt><b>lsdirs [&lt;directory&gt;]</b> - List subdirectories of</dt> 
<dd><b>directory</b>. If no <b>directory</b> is specified, lists subdirectories in music directory.</dd> 
<dt><b>search &lt;type&gt; &lt;query&gt; [&lt;type&gt; &lt;query&gt;]...</b> - Searches for</dt> 
<dd>substrings in song tags. Any number of tag type and query combinations can be specified. Possible tag types are: artist, album, title, track, name, genre, date, composer, performer, comment, disc, filename, or any (to match any tag).</dd> 
<dt><b>search &lt;expression&gt;</b> - Searches with a filter expression,</dt> 

</dl> <p>e.g.:</p> 
<pre>mpc search '((artist == &quot;Kraftwerk&quot;) AND (title == &quot;Metall auf
Metall&quot;))'
</pre>
<p>Check the MPD protocol documentation &lt;https://www.musicpd.org/doc/protocol/filter_syntax.html&gt; for details. This syntax can be used with <b>find</b> and <b>findadd</b> as well. (Requires libmpdclient 2.16 and MPD 0.21)</p>
<dl> 
<dt><b>find &lt;type&gt; &lt;query&gt; [&lt;type&gt; &lt;query&gt;]...</b> - Same as</dt> 
<dd><b>search</b>, but tag values must match <b>query</b> exactly instead of doing a substring match.</dd> 
<dt><b>findadd &lt;type&gt; &lt;query&gt; [&lt;type&gt; &lt;query&gt;]...</b> - Same as</dt> 
<dd><b>find</b>, but add the result to the current queue instead of printing them.</dd> 
<dt><b>list &lt;type&gt; [&lt;type&gt; &lt;query&gt;]... [group &lt;type&gt;]...</b> - Return</dt> 
<dd>a list of all tags of given tag <b>type</b>. Optional search <b>type</b>/<b>query</b> limit results in a way similar to search. Results can be grouped by one or more tags. Example:</dd>
</dl> 
<pre>mpc list album group artist
</pre>
<p><b>stats</b> - Displays statistics about MPD.</p> <dl> 
<dt><b>update [--wait] [&lt;path&gt;]</b> - Scans for updated files in the</dt> 
<dd>music directory. The optional parameter <b>path</b> (relative to the music directory) may limit the scope of the update. <p>With <b>--wait</b>, mpc waits until MPD has finished the update.</p> </dd> 
<dt><b>rescan [--wait] [&lt;path&gt;]</b> - Like update, but also rescans</dt> 
<dd>unmodified files.</dd>
</dl><h3>File Commands</h3> <dl> 
<dt><b>albumart &lt;file&gt;</b> - Download album art for the given song and</dt> 
<dd>write it to stdout.</dd> 
<dt><b>readpicture &lt;file&gt;</b> - Download a picture embedded in the</dt> 
<dd>given song and write it to stdout.</dd>
</dl><h3>Mount Commands</h3>
<p><b>mount</b> - Lists all mounts.</p> <dl> 
<dt><b>mount &lt;mount-path&gt; &lt;storage-uri&gt;</b> - Create a new mount:</dt> 
<dd>mounts a storage on the given path. Example:</dd>
</dl> 
<pre>mpc mount server nfs://10.0.0.5/mp3
mpc mount stick udisks://by-id-ata-FOO-part2
</pre>
<p><b>unmount &lt;mount-path&gt;</b> - Remove a mount.</p> <dl> 
<dt><b>listneighbors</b> - Print a list of &quot;neighors&quot;</dt> 
<dd>(i.e. automatically detected storages which can be mounted). This requires enabling at least one neighbor plugin &lt;https://mpd.readthedocs.io/en/stable/user.html#configuring-neighbor-plugins&gt; in <b>mpd.conf</b>. Example:</dd>
</dl> 
<pre>$ mpc listneighbors
upnp://uuid:01234567-89ab-cdef-0123-456789abcdef/urn:schemas-upnp-org:service:ContentDirectory:1
udisks://by-id-dm-name-_dev_sdb3
udisks://by-id-ata-FOO-part2
</pre>
<h3>Sticker Commands</h3>
<p>The <b>sticker</b> command allows you to get and set song stickers.</p> <dl> 
<dt><b>sticker &lt;file&gt; set &lt;key&gt; &lt;value&gt;</b> - Set the value of a song</dt> 
<dd>sticker.</dd> 
<dt><b>sticker &lt;file&gt; get &lt;key&gt;</b> - Print the value of a song</dt> 
<dd>sticker.</dd>
</dl><p><b>sticker &lt;file&gt; list</b> - List all stickers of a song.</p>
<p><b>sticker &lt;file&gt; delete &lt;key&gt;</b> - Delete a song sticker.</p> <dl> 
<dt><b>sticker &lt;dir&gt; find &lt;key&gt;</b> - Search for stickers with the</dt> 
<dd>specified name, below the specified directory.</dd>
</dl><h3>Output Commands</h3> <dl> 
<dt><b>volume [+-]&lt;num&gt;</b> - Sets the volume to &lt;num&gt; (0-100). If</dt> 
<dd><b>+</b> or <b>-</b> is used, then it adjusts the volume relative to the current volume.</dd>
</dl><p><b>outputs</b> - Lists all available outputs</p> <dl> 
<dt><b>disable [only] &lt;output # or name&gt; [...]</b> - Disables the</dt> 
<dd>output(s); a list of one or more names or numbers is required. If <b>only</b> is the first argument, all other outputs are enabled.</dd> 
<dt><b>enable [only] &lt;output # or name&gt; [...]</b> - Enables the</dt> 
<dd>output(s); a list of one or more names or numbers is required. If <b>only</b> is the first argument, all other outputs are disabled.</dd> 
<dt><b>toggleoutput &lt;output # or name&gt; [...]</b> - Changes the</dt> 
<dd>status for the given output(s); a list of one or more names or numbers is required.</dd> 
<dt><b>moveoutput &lt;output # or name&gt;</b> - Moves the given output</dt> 
<dd>to the current partition (see --partition).</dd>
</dl><h3>Partition Commands</h3>
<p><b>partitions</b> - Lists all available partitions</p>
<p><b>makepart &lt;name&gt; [...]</b> - Creates new partitions</p>
<p><b>delpart &lt;name&gt; [...]</b> - Deletes partitions</p> <h3>Client-to-client Commands</h3> <dl> 
<dt><b>channels</b> - List the channels that other clients have</dt> 
<dd>subscribed to.</dd> 
<dt><b>sendmessage &lt;channel&gt; &lt;message&gt;</b> - Send a message to the</dt> 
<dd>specified channel.</dd> 
<dt><b>waitmessage &lt;channel&gt;</b> - Wait for at least one message on</dt> 
<dd>the specified channel.</dd> 
<dt><b>subscribe &lt;channel&gt;</b> - Subscribe to the specified channel</dt> 
<dd>and continuously receive messages.</dd>
</dl><h3>Other Commands</h3> <dl> 
<dt><b>idle [events]</b> - Waits until an event occurs. Prints a list</dt> 
<dd>of event names, one per line. See the MPD protocol documentation for further information. <p>If you specify a list of events, only these events are considered.</p> </dd> 
<dt><b>idleloop [events]</b> - Similar to <b>idle</b>, but</dt> 
<dd>re-enters &quot;idle&quot; state after events have been printed. <p>If you specify a list of events, only these events are considered.</p> </dd> 
<dt><b>status [format]</b> - Without an argument print a three line status</dt> 
<dd>output equivalent to &quot;mpc&quot; with no arguments. If a format string is given then the delimiters are processed exactly as how they are for metadata. See the '-f' option in Options <table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Name</td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%totaltime%</td> <td>The total duration of the song.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%currenttime%</td> <td>The time that the client is currently at.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%percenttime%</td> <td>The percentage of time elapsed for the current song.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%songpos%</td> <td>The position of the current song within the playlist.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%length%</td> <td>The number of songs within the playlist</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%state%</td> <td>Either 'playing', 'paused' or 'stopped'</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%volume%</td> <td>The current volume spaced out to 4 characters including a percent sign</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%random%</td> <td>Current status of random mode. 'on' or 'off'</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%repeat%</td> <td>Current status of repeat mode. 'on' or 'off'</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%single%</td> <td>Current status of single mode. 'on', 'once', or 'off'</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%consume%</td> <td>Current status of consume mode. 'on' or 'off'</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%kbitrate%</td> <td>The bit rate in kbps for the current song.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%audioformat%</td> <td>The audio format which MPD is currently playing as 'samplerate:bits:channels'.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%samplerate%</td> <td>The sample rate in Hz extracted from the current MPD audio format.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">%bits%</td> <td>The number of significant bits per sample size extracted from the current MPD audio format.</td> </tr> <tr> <td style="border-right-style: solid;">%channels%</td> <td>The number of channels extracted from the current MPD audio format.</td> </tr> </table> </dd> 
<dt><b>version</b> - Reports the version of the protocol spoken, not the real</dt> 
<dd>version of the daemon.</dd>
</dl><h2>ENVIRONMENT VARIABLES</h2>
<p>All environment variables are overridden by any values specified via command line switches.</p> <dl> 
<dt><b>MPC_FORMAT</b></dt> 
<dd>Configure the format used to display songs. See option <b>--format</b>.</dd>
</dl><dl> 
<dt><b>MPD_HOST</b></dt> 
<dd>The MPD server to connect to. See option <b>--host</b>.</dd>
</dl><dl> 
<dt><b>MPD_PORT</b></dt> 
<dd>The TCP port of the MPD server to connect to. See option <b>--port</b>.</dd>
</dl><h2>BUGS</h2>
<p>Report bugs on &lt;https://github.com/MusicPlayerDaemon/mpc/issues&gt;</p>
<p>Since MPD uses UTF-8, mpc needs to convert characters to the charset used by the local system. If you get character conversion errors when you're running mpc you probably need to set up your locale. This is done by setting any of the LC_CTYPE, LANG or LC_ALL environment variables (LC_CTYPE only affects character handling).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mpd/">mpd</a>(1)</b></p> <h2>AUTHOR</h2>
<p>See &lt;https://raw.githubusercontent.com/MusicPlayerDaemon/mpc/master/AUTHORS&gt;</p> <h2>Author</h2>
<p>Max Kellermann</p> <h2>Copyright</h2>
<p>Copyright 2003-2021 The Music Player Daemon Project</p>
