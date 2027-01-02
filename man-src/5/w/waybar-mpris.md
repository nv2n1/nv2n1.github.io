---
title: "waybar-mpris(5)"
name: "waybar-mpris"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-mpris/"
description: "waybar – MPRIS module"
---

<p>waybar – MPRIS module</p> <h2>DESCRIPTION</h2>
<p>The <b>mpris</b> module displays currently playing media via libplayerctl.</p> <h2>CONFIGURATION</h2>
<p><b>player</b>: <br/> typeof: string <br/> default: playerctld <br/> Name of the MPRIS player to attach to. Using the default value always follows the currently active player.</p>
<p><b>ignored-players</b>: <br/> typeof: []string <br/> Ignore updates of the listed players, when using playerctld.</p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 0 <br/> Refresh MPRIS information on a timer.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {player} ({status}) {dynamic} <br/> The text format.</p>
<p><b>format-[status]</b>: <br/> typeof: string <br/> The status-specific text format.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: {player} ({status}) {dynamic} <br/> The tooltip text format.</p>
<p><b>tooltip-format-[status]</b>: <br/> typeof: string <br/> The status-specific tooltip format.</p>
<p><b>artist-len</b>: <br/> typeof: integer <br/> Maximum length of the Artist tag (Wide/Fullwidth Unicode characters count as two). Set to zero to hide the artist in `{dynamic}` tag.</p>
<p><b>album-len</b>: <br/> typeof: integer <br/> Maximum length of the Album tag (Wide/Fullwidth Unicode characters count as two). Set to zero to hide the album in `{dynamic}` tag.</p>
<p><b>title-len</b>: <br/> typeof: integer <br/> Maximum length of the Title tag (Wide/Fullwidth Unicode characters count as two). Set to zero to hide the title in `{dynamic}` tag.</p>
<p><b>dynamic-len</b>: <br/> typeof: integer <br/> Maximum length of the Dynamic tag (Wide/Fullwidth Unicode characters <br/> count as two). The dynamic tag will not truncate any tags beyond their <br/> set length limits, instead, it will attempt to fit as much of the <br/> available tags as possible. It is recommended you set title-len to <br/> something less than or equal to this value, so the title will always be <br/> displayed.</p>
<p><b>dynamic-order</b>: <br/> typeof: []string <br/> default: [&quot;title&quot;, &quot;artist&quot;, &quot;album&quot;, &quot;position&quot;, &quot;length&quot;] <br/> Order of the tags shown by Dynamic tag. The position and length tags <br/> will always be combined in the format [{position}/{length}]. The order <br/> of these tags in relation to other tags will be determined based on the <br/> declaration of the first among the two tags. Absence in this list means <br/> force exclusion.</p>
<p><b>dynamic-importance-order</b>: <br/> typeof: []string <br/> default: [&quot;title&quot;, &quot;artist&quot;, &quot;album&quot;, &quot;position&quot;, &quot;length&quot;] <br/> Priority of the tags when truncating the Dynamic tag. The final ones <br/> will be the first to be truncated. Absence in this list means force <br/> inclusion.</p>
<p><b>dynamic-separator</b>: <br/> typeof: string <br/> default: &quot; - &quot; <br/> These characters will be used to separate two different tags, except <br/> when one of these tags is position and length.</p>
<p><b>truncate-hours</b>: <br/> typeof: bool <br/> default: true <br/> Whether to hide hours when media duration is less than an hour long.</p>
<p><b>enable-tooltip-len-limits</b>: <br/> typeof: bool <br/> default: false <br/> Option to enable the length limits for the tooltip as well. By default, the tooltip ignores all length limits.</p>
<p><b>ellipsis</b>: <br/> typeof: string <br/> default: &quot;…&quot; <br/> This character will be used when any of the tags exceed their maximum length. If you don't want to use an ellipsis, set this to empty string.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> default: play-pause <br/> Overwrite default action toggles.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> default: previous track <br/> Overwrite default action toggles.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> default: next track <br/> Overwrite default action toggles.</p>
<p><b>player-icons</b>: <br/> typeof: map[string]string <br/> Allows setting <i>{player_icon}</i> based on player-name property.</p>
<p><b>status-icons</b>: <br/> typeof: map[string]string <br/> Allows setting <i>{status_icon}</i> based on player status (playing, paused, stopped).</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{player}</b>: The name of the current media player</p>
<p><b>{status}</b>: The current status (playing, paused, stopped)</p>
<p><b>{artist}</b>: The artist of the current track</p>
<p><b>{album}</b>: The album title of the current track</p>
<p><b>{title}</b>: The title of the current track</p>
<p><b>{length}</b>: Length of the track, formatted as HH:MM:SS</p>
<p><b>{dynamic}</b>: Use <i>{artist}</i>, <i>{album}</i>, <i>{title}</i> and <i>{length}</i>, automatically omit <br/> empty values</p>
<p><b>{player_icon}</b>: Chooses an icon from <i>player-icons</i> based on <i>{player}</i></p>
<p><b>{status_icon}</b>: Chooses an icon from <i>status-icons</i> based on <i>{status}</i></p> <h2>EXAMPLES</h2> <pre>&quot;mpris&quot;: {
	&quot;format&quot;: &quot;{player_icon} {dynamic}&quot;,
	&quot;format-paused&quot;: &quot;{status_icon} &lt;i&gt;{dynamic}&lt;/i&gt;&quot;,
	&quot;player-icons&quot;: {
		&quot;default&quot;: &quot;▶&quot;,
		&quot;mpv&quot;: &quot;🎵&quot;
	},
	&quot;status-icons&quot;: {
		&quot;paused&quot;: &quot;⏸&quot;
	},
	// &quot;ignored-players&quot;: [&quot;firefox&quot;]
}</pre> <h2>STYLE</h2>
<ul> <li><b>#mpris</b></li> <li><b>#mpris.${status}</b></li> <li><b>#mpris.${player}</b></li>
</ul>
