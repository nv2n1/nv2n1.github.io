---
title: "bluetoothctl-player(1)"
name: "bluetoothctl-player"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-player/"
description: "bluetoothctl-player – Media Player Submenu"
---

<p>bluetoothctl-player - Media Player Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [player.commands]</p><p>This submenu controls media playback using the org.bluez.MediaPlayer(5) interface.</p><h2>Media Player Commands</h2> <h3>list</h3>
<p>List available players.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list</b></dd> 
<dt><b>Example Display all available media players (local and remote)</b></dt> 
<dd> <pre><b>&gt; list</b></pre>  </dd>
</dl><h3>show</h3>
<p>Show player information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show [player]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> properties</dd> 
<dt><b>[player]</b></dt> 
<dd>Media player path or identifier (optional, shows currently selected player if omitted)</dd> 
<dt><b>Example Show information for currently selected player</b></dt> 
<dd> <pre><b>&gt; show</b></pre>  </dd> 
<dt><b>Example Show remote player information</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/dev_00_11_22_33_44_55/player0</b></pre>  </dd>
</dl><h3>select</h3>
<p>Select default player.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; select &lt;player&gt;</b></dd> 
<dt><b>&lt;player&gt;</b></dt> 
<dd>Media player path or identifier to select as default</dd> 
<dt><b>Example Select remote Bluetooth media player</b></dt> 
<dd> <pre><b>&gt; select /org/bluez/hci0/dev_00_11_22_33_44_55/player0</b></pre>  </dd>
</dl><h3>play</h3>
<p>Start playback.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; play [item]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>Play</b></dd> 
<dt><b>[item]</b></dt> 
<dd>Media item path to play (optional, starts playback of current item if omitted)</dd> 
<dt><b>Example Start playback on current player</b></dt> 
<dd> <pre><b>&gt; play</b></pre>  </dd> 
<dt><b>Example Play specific item from media browser</b></dt> 
<dd> <pre><b>&gt; play /org/bluez/item/1</b></pre>  </dd> 
<dt><b>Example Play named track item</b></dt> 
<dd> <pre><b>&gt; play /org/bluez/item/track_001</b></pre>  </dd> 
<dt><b>Example Play track from specific album folder</b></dt> 
<dd> <pre><b>&gt; play /org/bluez/item/album_rock/track_05</b></pre>  </dd>
</dl><h3>pause</h3>
<p>Pause playback.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; pause</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>Pause</b></dd> 
<dt><b>Example Pause current playback</b></dt> 
<dd> <pre><b>&gt; pause</b></pre>  </dd>
</dl><h3>stop</h3>
<p>Stop playback.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; stop</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>Stop</b></dd> 
<dt><b>Example Stop current playback</b></dt> 
<dd> <pre><b>&gt; stop</b></pre>  </dd>
</dl><h3>next</h3>
<p>Jump to next item.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; next</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>Next</b></dd> 
<dt><b>Example Skip to next track</b></dt> 
<dd> <pre><b>&gt; next</b></pre>  </dd>
</dl><h3>previous</h3>
<p>Jump to previous item.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; previous</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>Previous</b></dd> 
<dt><b>Example Go back to previous track</b></dt> 
<dd> <pre><b>&gt; previous</b></pre>  </dd>
</dl><h3>fast-forward</h3>
<p>Fast forward playback.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; fast-forward</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>FastForward</b></dd> 
<dt><b>Example Enable fast forward mode</b></dt> 
<dd> <pre><b>&gt; fast-forward</b></pre>  </dd>
</dl><h3>rewind</h3>
<p>Rewind playback.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; rewind</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> method <b>Rewind</b></dd> 
<dt><b>Example Enable rewind mode</b></dt> 
<dd> <pre><b>&gt; rewind</b></pre>  </dd>
</dl><h3>equalizer</h3>
<p>Enable/Disable equalizer.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; equalizer &lt;on/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> property <b>Equalizer</b></dd> 
<dt><b>&lt;on/off&gt;</b></dt> 
<dd>Enable (on) or disable (off) the equalizer</dd> 
<dt><b>Example Enable equalizer</b></dt> 
<dd> <pre><b>&gt; equalizer on</b></pre>  </dd> 
<dt><b>Example Disable equalizer</b></dt> 
<dd> <pre><b>&gt; equalizer off</b></pre>  </dd>
</dl><h3>repeat</h3>
<p>Set repeat mode.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; repeat &lt;singletrack/alltrack/group/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> property <b>Repeat</b></dd> 
<dt><b>&lt;singletrack/alltrack/group/off&gt;</b></dt> 
<dd>Set repeat mode - singletrack (current track), alltrack (all tracks), group (current group/album), or off (no repeat)</dd> 
<dt><b>Example Disable repeat mode</b></dt> 
<dd> <pre><b>&gt; repeat off</b></pre>  </dd> 
<dt><b>Example Repeat current track</b></dt> 
<dd> <pre><b>&gt; repeat singletrack</b></pre>  </dd> 
<dt><b>Example Repeat entire playlist/queue</b></dt> 
<dd> <pre><b>&gt; repeat alltrack</b></pre>  </dd> 
<dt><b>Example Repeat current group/album</b></dt> 
<dd> <pre><b>&gt; repeat group</b></pre>  </dd>
</dl><h3>shuffle</h3>
<p>Set shuffle mode.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; shuffle &lt;alltracks/group/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> property <b>Shuffle</b></dd> 
<dt><b>&lt;alltracks/group/off&gt;</b></dt> 
<dd>Set shuffle mode - alltracks (shuffle all tracks), group (shuffle within current group), or off (no shuffle)</dd> 
<dt><b>Example Disable shuffle mode</b></dt> 
<dd> <pre><b>&gt; shuffle off</b></pre>  </dd> 
<dt><b>Example Shuffle all tracks in playlist</b></dt> 
<dd> <pre><b>&gt; shuffle alltracks</b></pre>  </dd> 
<dt><b>Example Shuffle tracks within current group</b></dt> 
<dd> <pre><b>&gt; shuffle group</b></pre>  </dd>
</dl><h3>scan</h3>
<p>Set scan mode.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; scan &lt;alltracks/group/off&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaPlayer(5)</b> property <b>Scan</b></dd> 
<dt><b>&lt;alltracks/group/off&gt;</b></dt> 
<dd>Set scan mode - alltracks (scan through all tracks), group (scan within current group), or off (no scan)</dd> 
<dt><b>Example Disable scan mode</b></dt> 
<dd> <pre><b>&gt; scan off</b></pre>  </dd> 
<dt><b>Example Scan through all tracks</b></dt> 
<dd> <pre><b>&gt; scan alltracks</b></pre>  </dd> 
<dt><b>Example Scan through current group only</b></dt> 
<dd> <pre><b>&gt; scan group</b></pre>  </dd>
</dl><h3>change-folder</h3>
<p>Change current folder.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; change-folder &lt;item&gt;</b></dd> 
<dt><b>&lt;item&gt;</b></dt> 
<dd>Folder path to navigate to, or &quot;..&quot; to go up one directory level</dd> 
<dt><b>Example Navigate to Albums folder</b></dt> 
<dd> <pre><b>&gt; change-folder /org/bluez/item/Albums</b></pre>  </dd> 
<dt><b>Example Navigate to Artists folder</b></dt> 
<dd> <pre><b>&gt; change-folder /org/bluez/item/Artists</b></pre>  </dd> 
<dt><b>Example Navigate to Playlists folder</b></dt> 
<dd> <pre><b>&gt; change-folder /org/bluez/item/Playlists</b></pre>  </dd> 
<dt><b>Example Go up one directory level</b></dt> 
<dd> <pre><b>&gt; change-folder ..</b></pre>  </dd>
</dl><h3>list-items</h3>
<p>List items of current folder.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list-items [start] [end]</b></dd> 
<dt><b>[start]</b></dt> 
<dd>Starting index for item list (optional, defaults to 0)</dd> 
<dt><b>[end]</b></dt> 
<dd>Ending index for item list (optional, lists all items from start if omitted)</dd> 
<dt><b>Example List all items in current folder</b></dt> 
<dd> <pre><b>&gt; list-items</b></pre>  </dd> 
<dt><b>Example List first 10 items (0-10)</b></dt> 
<dd> <pre><b>&gt; list-items 0 10</b></pre>  </dd> 
<dt><b>Example List items 5 through 15</b></dt> 
<dd> <pre><b>&gt; list-items 5 15</b></pre>  </dd> 
<dt><b>Example List items 10 through 20</b></dt> 
<dd> <pre><b>&gt; list-items 10 20</b></pre>  </dd> 
<dt><b>Example List first 50 items</b></dt> 
<dd> <pre><b>&gt; list-items 0 50</b></pre>  </dd>
</dl><h3>search</h3>
<p>Search items containing string.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; search &lt;string&gt;</b></dd> 
<dt><b>&lt;string&gt;</b></dt> 
<dd>Search term to find matching items (songs, albums, artists, etc.)</dd> 
<dt><b>Example Search for Beatles songs/albums</b></dt> 
<dd> <pre><b>&gt; search &quot;The Beatles&quot;</b></pre>  </dd> 
<dt><b>Example Search for items containing &quot;rock&quot;</b></dt> 
<dd> <pre><b>&gt; search &quot;rock&quot;</b></pre>  </dd> 
<dt><b>Example Search for items from 2023</b></dt> 
<dd> <pre><b>&gt; search &quot;2023&quot;</b></pre>  </dd> 
<dt><b>Example Search for playlists</b></dt> 
<dd> <pre><b>&gt; search &quot;playlist&quot;</b></pre>  </dd>
</dl><h3>queue</h3>
<p>Add item to playlist queue.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; queue &lt;item&gt;</b></dd> 
<dt><b>&lt;item&gt;</b></dt> 
<dd>Media item path to add to the playback queue</dd> 
<dt><b>Example Add specific track to queue</b></dt> 
<dd> <pre><b>&gt; queue /org/bluez/item/track_001</b></pre>  </dd> 
<dt><b>Example Add entire album to queue</b></dt> 
<dd> <pre><b>&gt; queue /org/bluez/item/album_rock</b></pre>  </dd> 
<dt><b>Example Add playlist to queue</b></dt> 
<dd> <pre><b>&gt; queue /org/bluez/item/playlist_favorites</b></pre>  </dd>
</dl><h3>show-item</h3>
<p>Show item information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show-item &lt;item&gt;</b></dd> 
<dt><b>&lt;item&gt;</b></dt> 
<dd>Media item path to display detailed information for</dd> 
<dt><b>Example Show details of specific track</b></dt> 
<dd> <pre><b>&gt; show-item /org/bluez/item/track_001</b></pre>  </dd> 
<dt><b>Example Show details of album</b></dt> 
<dd> <pre><b>&gt; show-item /org/bluez/item/album_rock</b></pre>  </dd> 
<dt><b>Example Show details of artist</b></dt> 
<dd> <pre><b>&gt; show-item /org/bluez/item/artist_beatles</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
