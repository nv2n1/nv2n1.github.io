---
title: "waybar-mpd(5)"
name: "waybar-mpd"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-mpd/"
description: "waybar – mpd module"
---

<p>waybar – mpd module</p> <h2>DESCRIPTION</h2>
<p>The <b>mpd</b> module displays information about a running &quot;Music Player Daemon&quot; instance.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>mpd</b></p>
<p><b>server</b>: <br/> typeof: string <br/> The network address or Unix socket path of the MPD server. If empty, connect to the default host.</p>
<p><b>port</b>: <br/> typeof: integer <br/> The port MPD listens to. If empty, use the default port.</p>
<p><b>password</b>: <br/> typeof: string <br/> The password required to connect to the MPD server. If empty, no password is sent to MPD.</p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 5 <br/> The interval in which the connection to the MPD server is retried</p>
<p><b>timeout</b>: <br/> typeof: integer <br/> default: 30 <br/> The timeout for the connection. Change this if your MPD server has a low `connection_timeout` setting</p>
<p><b>unknown-tag</b>: <br/> typeof: string <br/> default: &quot;N/A&quot; <br/> The text to display when a tag is not present in the current song, but used in `format`</p>
<p><b>format</b>: <br/> typeof: string <br/> default: &quot;{album} - {artist} - {title}&quot; <br/> Information displayed when a song is playing.</p>
<p><b>format-stopped</b>: <br/> typeof: string <br/> default: &quot;stopped&quot; <br/> Information displayed when the player is stopped.</p>
<p><b>format-paused</b>: <br/> typeof: string <br/> This format is used when a song is paused.</p>
<p><b>format-disconnected</b>: <br/> typeof: string <br/> default: &quot;disconnected&quot; <br/> Information displayed when the MPD server can't be reached.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: &quot;MPD (connected)&quot; <br/> Tooltip information displayed when connected to MPD.</p>
<p><b>tooltip-format-disconnected</b>: <br/> typeof: string <br/> default: &quot;MPD (disconnected)&quot; <br/> Tooltip information displayed when the MPD server can't be reached.</p>
<p><b>artist-len</b>: <br/> typeof: integer <br/> Maximum length of the Artist tag.</p>
<p><b>album-len</b>: <br/> typeof: integer <br/> Maximum length of the Album tag.</p>
<p><b>album-artist-len</b>: <br/> typeof: integer <br/> Maximum length of the Album Artist tag.</p>
<p><b>title-len</b>: <br/> typeof: integer <br/> Maximum length of the Title tag.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>state-icons</b>: <br/> typeof: object <br/> default: {} <br/> Icon to show depending on the play/pause state of the player (<b>{ &quot;playing&quot;: &quot;...&quot;, &quot;paused&quot;: &quot;...&quot; }</b>)</p>
<p><b>consume-icons</b>: <br/> typeof: object <br/> default: {} <br/> Icon to show depending on the &quot;consume&quot; option (<b>{ &quot;on&quot;: &quot;...&quot;, &quot;off&quot;: &quot;...&quot; }</b>)</p>
<p><b>random-icons</b>: <br/> typeof: object <br/> default: {} <br/> Icon to show depending on the &quot;random&quot; option (<b>{ &quot;on&quot;: &quot;...&quot;, &quot;off&quot;: &quot;...&quot; }</b>)</p>
<p><b>repeat-icons</b>: <br/> typeof: object <br/> default: {} <br/> Icon to show depending on the &quot;repeat&quot; option (<b>{ &quot;on&quot;: &quot;...&quot;, &quot;off&quot;: &quot;...&quot; }</b>)</p>
<p><b>single-icons</b>: <br/> typeof: object <br/> default: {} <br/> Icon to show depending on the &quot;single&quot; option (<b>{ &quot;on&quot;: &quot;...&quot;, &quot;off&quot;: &quot;...&quot; }</b>)</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2> <h3>WHEN PLAYING/PAUSED</h3>
<p><b>{artist}</b>: The artist of the current song</p>
<p><b>{albumArtist}</b>: The artist of the current album</p>
<p><b>{album}</b>: The album of the current song</p>
<p><b>{title}</b>: The title of the current song</p>
<p><b>{date}</b>: The date of the current song</p>
<p><b>{volume}</b>: The current volume in percent</p>
<p><b>{elapsedTime}</b>: The current position of the current song. To format as a date/time (see example configuration)</p>
<p><b>{totalTime}</b>: The length of the current song. To format as a date/time (see example configuration)</p>
<p><b>{songPosition}</b>: The position of the current song.</p>
<p><b>{queueLength}</b>: The length of the current queue.</p>
<p><b>{uri}</b>: The URI of the song relative to the MPD music directory.</p>
<p><b>{filename}</b> The last part of the URI.</p>
<p><b>{stateIcon}</b>: The icon corresponding to the playing or paused status of the player (see <b>state-icons</b> option)</p>
<p><b>{consumeIcon}</b>: The icon corresponding the &quot;consume&quot; option (see <b>consume-icons</b> option)</p>
<p><b>{randomIcon}</b>: The icon corresponding the &quot;random&quot; option (see <b>random-icons</b> option)</p>
<p><b>{repeatIcon}</b>: The icon corresponding the &quot;repeat&quot; option (see <b>repeat-icons</b> option)</p>
<p><b>{singleIcon}</b>: The icon corresponding the &quot;single&quot; option (see <b>single-icons</b> option)</p> <h3>WHEN STOPPED</h3>
<p><b>{consumeIcon}</b>: The icon corresponding the &quot;consume&quot; option (see <b>consume-icons</b> option)</p>
<p><b>{randomIcon}</b>: The icon corresponding the &quot;random&quot; option (see <b>random-icons</b> option)</p>
<p><b>{repeatIcon}</b>: The icon corresponding the &quot;repeat&quot; option (see <b>repeat-icons</b> option)</p>
<p><b>{singleIcon}</b>: The icon corresponding the &quot;single&quot; option (see <b>single-icons</b> option)</p> <h3>WHEN DISCONNECTED</h3>
<p>Currently, no format replacements when disconnected.</p> <h2>EXAMPLES</h2> <pre>&quot;mpd&quot;: {
	&quot;format&quot;: &quot;{stateIcon} {consumeIcon}{randomIcon}{repeatIcon}{singleIcon}{artist} - {album} - {title} ({elapsedTime:%M:%S}/{totalTime:%M:%S}) &quot;,
	&quot;format-disconnected&quot;: &quot;Disconnected &quot;,
	&quot;format-stopped&quot;: &quot;{consumeIcon}{randomIcon}{repeatIcon}{singleIcon}Stopped &quot;,
	&quot;interval&quot;: 2,
	&quot;consume-icons&quot;: {
		&quot;on&quot;: &quot; &quot; // Icon shows only when &quot;consume&quot; is on
	},
	&quot;random-icons&quot;: {
		&quot;off&quot;: &quot;&lt;span color=&quot;#f53c3c&quot;&gt;&lt;/span&gt; &quot;, // Icon grayed out when &quot;random&quot; is off
		&quot;on&quot;: &quot; &quot;
	},
	&quot;repeat-icons&quot;: {
		&quot;on&quot;: &quot; &quot;
	},
	&quot;single-icons&quot;: {
		&quot;on&quot;: &quot;1 &quot;
	},
	&quot;state-icons&quot;: {
		&quot;paused&quot;: &quot;&quot;,
		&quot;playing&quot;: &quot;&quot;
	},
	&quot;tooltip-format&quot;: &quot;MPD (connected)&quot;,
	&quot;tooltip-format-disconnected&quot;: &quot;MPD (disconnected)&quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#mpd</b></li> <li><b>#mpd.disconnected</b></li> <li><b>#mpd.stopped</b></li> <li><b>#mpd.playing</b></li> <li><b>#mpd.paused</b></li>
</ul>
