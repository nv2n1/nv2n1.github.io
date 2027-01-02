---
title: "mpd_sima.cfg(5)"
name: "mpd_sima-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mpd_sima-cfg/"
description: "mpd_sima.cfg – mpd-sima configuration."
---

<p>mpd_sima.cfg – mpd-sima configuration.</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly <b>mpd-sima</b> configuration options available in user configuration file (see FILES).</p> <h2>EXAMPLES</h2> <h3>File tags queue mode (offline mode).</h3>
<p>Here is an example of autoqueue using file tags only.</p> 
<pre>[MPD]
# Uses defaults for MPD connection
#host = localhost
#port = 6600
#password = s3cr3t
[sima] # Setup internal plugins
# Tags plugin falls back to Random if nothing is found then Crop the queue
internal = Tags, Random, Crop
history_duration = 48  # 48h / 24 = 2 days
queue_length = 2       # triggers autoqueue when 2 tracks remains to play
[tags]
# Look for files with tagged with genre &quot;electronica&quot; OR &quot;IDM&quot; OR &quot;glitch&quot;
genre = electronica, IDM, glitch
[crop]
# keep 30 played tracks in playlist
consume = 30
</pre>
<h3>Album queue mode using last.fm recommendations (online mode).</h3>
<p>Here is an example of album queue configuration using online recommendations system.</p> 
<pre>[sima]
history_duration = 96  # 4 days in hours, get a larger history for album mode
queue_length = 5
[crop]
consume = 20
[lastfm]
queue_mode = album
album_to_add = 1
</pre>
<h2>CONFIGURATION FILE</h2>
<p>The configuration file consists of sections, led by a <b>[section]</b> header and followed by <b>name: value</b> entries, with continuations in the style of <b>RFC 822</b> &lt;https://datatracker.ietf.org/doc/html/rfc822.html&gt; (see section 3.1.1, “LONG HEADER FIELDS”); <b>name=value</b> is also accepted. Lines beginning with <b>'#'</b> or <b>';'</b> are ignored and may be used to provide comments (<i>Nota Bene:</i> inline comment are possible using <b>'#'</b>).</p>
<p>The default values are used in the options lists below.</p> <h3>MPD section</h3>
<p>This section is meant to configure MPD access, MPD host address / port and password if necessary.</p>
<p><b>[MPD]</b></p> <dl> 
<dt><b>host=localhost</b></dt> 
<dd>Set MPD host. Use IP or FQDN.</dd> 
<dt><b>port=6600</b></dt> 
<dd>Set host port to access MPD to.</dd> 
<dt><b>password=s3cr3t</b></dt> 
<dd>Set MPD password to use. Do not use this option if you don't have enabled password protected access on your MPD server.</dd>
</dl><h3>log section</h3>
<p>Configure logging.</p>
<p><b>[log]</b></p> <dl> 
<dt><b>logfile=</b></dt> 
<dd>File to log to, usually in dæmon mode.Default (empty or unset) is to log to stdin/stdout.</dd> 
<dt><b>verbosity=info</b></dt> 
<dd>Logging verbosity among debug, info, warning, error.</dd>
</dl><h3>Process daemonization</h3>
<p>Configure process daemon.</p>
<p><b>[daemon]</b></p> <dl> 
<dt><b>daemon=false</b></dt> 
<dd>Whether to daemonize process or not.</dd> 
<dt><b>pidfile=</b></dt> 
<dd>Where to store process ID.</dd>
</dl><h3>sima section</h3>
<p>Core mpd-sima configuration.</p>
<p><b>[sima]</b></p> <dl> 
<dt><b>internal=Lastfm, Random, Crop</b></dt> 
<dd>mpd-sima's plugin management for internal source plugin and contrib (ie. external plugins). <p>Plugins list is a comma separated string list.</p> <p>Optional plugin's configuration lays in its own section. For instance a &quot;AwesomePlugin&quot; declared here gets its configuration from the corresponding section &quot;[awesomeplugin]&quot;.</p> <p>The default list of plugins to load at startup: Lastfm,Random,Crop.</p> <p>Crop is an utility plugin, it does not queue any tracks (cf. below).</p> <p>Random will queue a track at random if other plugins did not return any tracks.</p> <p>You can add, combine here as many plugins you want.</p> <p>The priority may be used to order them.</p> </dd> 
<dt><b>history_duration=8</b></dt> 
<dd>How far to look back in history to avoid to play twice the same track/title (duration in hours). <p>The history_duration is also used to give priority to not recently played artists. Artist/tracks not in the scope of history have higther priority.</p> </dd> 
<dt><b>queue_length=2</b></dt> 
<dd>Threshold value triggering queue process.</dd> 
<dt><b>musicbrainzid=true</b></dt> 
<dd>Use MusicBrainzIdentifier to search music (mainly for artists). Default is True, switch to False if you don't have MusicBrainzIdentifier set for at least 80% of you music library. <p>Consider using these metadata as it enhances a lot artist/album/tracks identification. Use Picard to tag your file: &lt;https://picard.musicbrainz.org/&gt;.</p> </dd> 
<dt><b>repeat_disable_queue=true</b></dt> 
<dd>Prevent disabling queuing in repeat play mode.</dd> 
<dt><b>single_disable_queue=true</b></dt> 
<dd>Prevent disabling queuing in single play mod</dd>
</dl><h3>Crop section</h3>
<p>crop plugin's configuration:</p>
<p><b>[crop]</b></p> <dl> 
<dt><b>consume=10</b></dt> 
<dd>How many played tracks to keep in the queue. Allows you to maintain a fixed length queue. Set to some negative integer to keep all played tracks.</dd> 
<dt><b>priority=10</b></dt> 
<dd>Plugin priority</dd>
</dl><h3>Random section</h3>
<p>When no similar tracks are found, falling back to random queuing.</p>
<p>Random plugin's configuration:</p>
<p><b>[random]</b></p> <dl> 
<dt><b>track_to_add=1</b></dt> 
<dd>How many track(s) to add.</dd> 
<dt><b>flavour=sensible</b></dt> 
<dd>Different mode, aka random flavour, are available: <b>pure</b>, <b>sensible</b>,</dd>
</dl> <ul> <li><b>pure</b>: pure random choice, even among recently played track.</li> <li><b>sensible</b>: use play history to filter chosen tracks.</li>
</ul>
<dl> 
<dt><b>priority=50</b></dt> 
<dd>Plugin priority</dd>
</dl><h3>LastFm section</h3>
<p>LastFM plugin's configuration.</p>
<p><b>[lastfm]</b></p>
<p><b>queue_mode=track</b></p> <p>Queue mode to use among track, top and album (see QUEUE MODE section for info about queue modes).</p><p><b>max_art=20</b></p> <p>Maximum number of similar artist to retrieve from local media library. When set to something superior to zero, it tries to get as much similar artists from media library.</p><dl> 
<dt><b>depth=1</b></dt> 
<dd>How many artists to base on similar artists search. The first is the last played artist and so on back in the history. Highter depth generates wider suggestions, it might help to reduce looping over same artists.</dd> 
<dt><b>single_album=false</b></dt> 
<dd>Prevent from queueing a track from the same album (it often happens with OST). Only relevant in &quot;track&quot; queue mode.</dd> 
<dt><b>track_to_add=1</b></dt> 
<dd>How many track(s) to add. Only relevant in <b>top</b> and <b>track</b> queue modes. This is actually an upper limit, min(<b>max_art</b>, <b>track_to_add</b>) will be used.</dd> 
<dt><b>album_to_add=1</b></dt> 
<dd>How many album(s) to add. Only relevant in <b>album</b> queue modes.</dd> 
<dt><b>track_to_add_from_album=0</b></dt> 
<dd>How many track(s) to add from each selected albums. Only relevant in <b>album</b> queue modes. When set to 0 or lower the whole album is queued.</dd> 
<dt><b>cache=True</b></dt> 
<dd>Whether or not to use on-disk persistent http cache.When set to &quot;true&quot;, sima will use a persistent cache for its http client. The cache is written along with the dbfile in: <b>$XDG_DATA_HOME/mpd_sima/http/WEB_SERVICE</b>. If set to &quot;false&quot;, caching is still done but in memory.</dd> 
<dt><b>priority=100</b></dt> 
<dd>Plugin priority</dd>
</dl><h3>Genre section</h3>
<p>Genre plugin's configuration.</p>
<p>This plugin permits offline autoqueuing based on files genre tag only.</p>
<p>It will try to queue tracks with similar genres (track's genre being read from tags).</p>
<p><b>[genre]</b></p> <dl> 
<dt><b>queue_mode=track</b></dt> 
<dd>Queue mode to use among track, album (see QUEUE MODE section for more info).</dd> 
<dt><b>single_album=false</b></dt> 
<dd>Prevent from queueing a track from the same album (it often happens with OST). Only relevant in &quot;track&quot; queue mode.</dd> 
<dt><b>priority=80</b></dt> 
<dd>Plugin priority</dd> 
<dt><b>track_to_add=1</b></dt> 
<dd>How many track(s) to add.</dd> 
<dt><b>album_to_add=1</b></dt> 
<dd>How many album(s) to add. Only relevant in <b>album</b> queue mode.</dd>
</dl><h3>Tags section</h3>
<p>Tags plugin's configuration. There is no default configuration for this plugin, it does not work out of the box.</p>
<p>This plugin permits offline autoqueuing based on files tags only. Supported tags are <b>'comment'</b>, <b>'date'</b>, <b>'genre'</b>, <b>'label'</b> and <b>'originaldate'</b>.</p>
<p>In addition to supported tags above you can use an MPD filter. Please refer to MPD protocol documentation for more.</p>
<p>All tag entries in this section are ANDed as a single MPD filter to look for titles in the library. Moreover, for each tags, comma separated values are also ORed. For instance setting &quot;<b>genre=rock</b>&quot; and &quot;<b>date=1982,1983,1984,1985,1986,1987,1988,1989</b>&quot; will end up looking for track tagged with genre <b>rock</b> and date within 1982 through 1989. Using an MPD filter to replace <b>date</b> you can achieve the same with the following setting: &quot;<b>genre=rock</b>&quot; and &quot;<b>filter=(date =~ '198[2-9]+')</b>&quot; (provided your MPD server was compiled with libpcre).</p>
<p><b>[tags]</b></p> <dl> 
<dt><b>queue_mode=track</b></dt> 
<dd>Queue mode to use among track, album (see QUEUE MODES section for info).</dd> 
<dt><b>single_album=false</b></dt> 
<dd>Prevent from queueing a track from the same album (it often happens with OST). Only relevant in &quot;track&quot; queue mode.</dd> 
<dt><b>filter=</b></dt> 
<dd>You can use here any valid MPD filter as defined in MPD protocol documentation.</dd>
</dl><p><b>comment=</b></p>
<p><b>date=</b></p>
<p><b>genre=</b></p>
<p><b>label=</b></p>
<p><b>originaldate=</b></p> <dl> 
<dt><b>priority=80</b></dt> 
<dd>Plugin priority</dd> 
<dt><b>track_to_add=1</b></dt> 
<dd>How many track(s) to add.</dd> 
<dt><b>album_to_add=1</b></dt> 
<dd>How many album(s) to add. Only relevant in <b>album</b> queue mode.</dd>
</dl><h2>QUEUE MODES</h2>
<p>Different queue modes are available with some plugins (check for <b>queue_mode</b> presence in plugin config).</p>
<p>mpd-sima tries preferably to chose among unplayed artists or at least not recently played artist.</p> <dl> 
<dt><b><b>track</b></b></dt> 
<dd>Queue a similar track chosen at random from a similar artist.</dd> 
<dt><b><b>top</b></b></dt> 
<dd>Queue a track from a similar artist, chosen among &quot;top tracks&quot; according to last.fm data mining.</dd> 
<dt><b><b>album</b></b></dt> 
<dd>Queue a whole album chosen at random from a similar artist. <p><i>Nota Bene:</i> Due to the track point of view of database build upon tracks tags an album lookup for a specific artist will return albums as soon as this artist appears in a single track of the album. For instance looking for album from &quot;The Velvet Underground&quot; will fetch &quot;Last Days&quot; and &quot;Juno&quot; OSTs because the band appears on the soundtrack of these two movies. A solution is for you to set AlbumArtists tag to something different than the actual artist of the track. For compilations, OSTs etc. a strong convention is to use &quot;Various Artists&quot; for this tag.</p> <p>mpd-sima is currently looking for AlbumArtists tags and avoid album where this tag is set with &quot;Various Artists&quot;. If a single track within an album is found with AlbumArtists:&quot;Various Artists&quot; the complete album is skipped and won't be queued.</p> </dd>
</dl><h2>FILES</h2> <dl> 
<dt><b><b>$</b><i>{XDG_CONFIG_HOME</i><b>}/mpd_sima/mpd_sima.cfg</b></b></dt> 
<dd>Configuration file.</dd> 
<dt><b><b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/sima.db</b></b></dt> 
<dd>SQLite internal DB file. Stores play history and blocklists.</dd> 
<dt><b><b>$</b><i>{XDG_DATA_HOME</i><b>}/mpd_sima/WEB_SERVICE/</b></b></dt> 
<dd>HTTP cache.</dd>
</dl><p>Usually <b>XDG_DATA_HOME</b> is set to <b>$</b><i>{HOME</i><b>}/.local/share</b> and <b>XDG_CONFIG_HOME</b> to <b>$</b><i>{HOME</i><b>}/.config</b> (for regular users). You may override them using command line option <b>--var-dir</b> and <b>--config</b> (cf. <b>mpd-sima(1)</b>)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mpc/">mpc</a>(1)</b>, <b><a href="/docs/linux/man/1-mpd/">mpd</a>(1)</b></p> <h2>FEEDBACK/BUGS</h2>
<p>The maintainer would be more than happy to ear from you, don't hesitate to send feedback, &lt;https://kaliko.me/contact/&gt;</p>
<p>XMPP users are welcome to join the dedicated chat room at &lt;kaliko.me@conf.azylum.org&gt;</p> <h2>Author</h2>
<p>kaliko</p> <h2>Copyright</h2>
<p>2009-2026, kaliko</p>
