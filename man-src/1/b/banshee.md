---

title: "banshee(1)"
name: "banshee"
section: "1"
letter: "b"
url: "/docs/linux/man/1-banshee/"
description: "Banshee – Media Management and Playback application Muinshee – Media Management and Playback application"
---

<p> Banshee &#8211; Media Management and Playback application<br/>
 Muinshee &#8211; Media Management and Playback application </p>
<h2>SYNOPSIS</h2>
<p> <code>banshee</code> [<i>options</i>&#8230;] [<i>files|URIs</i>&#8230;]<br/>
 <code>muinshee</code> [<i>options</i>&#8230;] [<i>files|URIs</i>&#8230;]</p>
<h2>DESCRIPTION</h2>
<p> Banshee is an media management and playback application for the GNOME desktop, allowing users to import audio from CDs, search their library, create playlists of selections of their library, sync music to/from iPods and other media devices, play and manage video files and burn selections to a CD.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--next</code></dt>
<dd> Play the next track, optionally restarting if the &#8216;restart&#8217; value is set</dd>
<dt><code>--previous</code></dt>
<dd> Play the previous track, optionally restarting if the &#8216;restart value is set</dd>
<dt><code>--restart-or-previous</code></dt>
<dd> If the current song has been played longer than 4 seconds then restart it, otherwise the same as <code>--previous</code></dd>
<dt><code>--play-enqueued</code></dt>
<dd> Automatically start playing any tracks enqueued on the command line</dd>
<dt><code>--play</code></dt>
<dd> Start playback</dd>
<dt><code>--pause</code></dt>
<dd> Pause playback</dd>
<dt><code>--toggle-playing</code></dt>
<dd> Toggle playback</dd>
<dt><code>--stop</code></dt>
<dd> Completely stop playback</dd>
<dt><code>--stop-when-finished</code></dt>
<dd> Enable or disable playback stopping after the currently playing track (value should be either &#8216;true&#8217; or &#8216;false&#8217;)</dd>
<dt><code>--set-volume</code>=<i>LEVEL</i></dt>
<dd> Set the playback volume (0-100), prefix with +/- for relative values</dd>
<dt><code>--set-position</code>=<i>POS</i></dt>
<dd> Seek to a specific point (seconds, float)</dd>
<dt><code>--set-rating</code>=<i>RATING</i></dt>
<dd> Set the currently played track&#8217;s rating (0 to 5)</dd>
<dt><code>--query-current-state</code></dt>
<dd> Current player state</dd>
<dt><code>--query-last-state</code></dt>
<dd> Last player state</dd>
<dt><code>--query-can-pause</code></dt>
<dd> Query whether the player can be paused</dd>
<dt><code>--query-can-seek</code></dt>
<dd> Query whether the player can seek</dd>
<dt><code>--query-volume</code></dt>
<dd> Player volume</dd>
<dt><code>--query-position</code></dt>
<dd> Player position in currently playing track</dd>
<dt><code>--query-uri</code></dt>
<dd> URI</dd>
<dt><code>--query-artist</code></dt>
<dd> Artist Name</dd>
<dt><code>--query-album</code></dt>
<dd> Album Title</dd>
<dt><code>--query-title</code></dt>
<dd> Track Title</dd>
<dt><code>--query-duration</code></dt>
<dd> Duration</dd>
<dt><code>--query-track-number</code></dt>
<dd> Track Number</dd>
<dt><code>--query-track-count</code></dt>
<dd> Track Count</dd>
<dt><code>--query-disc</code></dt>
<dd> Disc Number</dd>
<dt><code>--query-year</code></dt>
<dd> Year</dd>
<dt><code>--query-rating</code></dt>
<dd> Rating</dd>
<dt><code>--query-score</code></dt>
<dd> Score</dd>
<dt><code>--query-bit-rate</code></dt>
<dd> Bit Rate</dd>
<dt><code>--show</code>|&#8211;present</dt>
<dd> Present the user interface on the active workspace</dd>
<dt><code>--fullscreen</code></dt>
<dd> Enter the full-screen mode</dd>
<dt><code>--hide</code></dt>
<dd> Hide the user interface</dd>
<dt><code>--no-present</code></dt>
<dd> Do not present the user interface, regardless of any other options</dd>
<dt><code>--show-import-media</code></dt>
<dd> Present the import media dialog box</dd>
<dt><code>--show-about</code></dt>
<dd> Present the about dialog</dd>
<dt><code>--show-open-location</code></dt>
<dd> Present the open location dialog</dd>
<dt><code>--show-preferences</code></dt>
<dd> Present the preferences dialog</dd>
<dt><code>--debug</code></dt>
<dd> Enable general debugging features</dd>
<dt><code>--debug-sql</code></dt>
<dd> Enable debugging output of SQL queries</dd>
<dt><code>--debug-addins</code></dt>
<dd> Enable debugging output of Mono.Addins</dd>
<dt><code>--db</code>=<i>FILE</i></dt>
<dd> Specify an alternate database to use</dd>
<dt><code>--gconf-base-key</code>=<i>KEY</i></dt>
<dd> Specify an alternate key, default is /apps/banshee-1/</dd>
<dt><code>--uninstalled</code></dt>
<dd> Optimize instance for running uninstalled; most notably, this will create an alternate Mono.Addins database in the working directory</dd>
<dt><code>--disable-dbus</code></dt>
<dd> Disable DBus support completely</dd>
<dt><code>--no-gtkrc</code></dt>
<dd> Skip loading a custom gtkrc file (~/.config/banshee-1/gtkrc) if it exists</dd>
<dt><code>--help</code></dt>
<dd> Show this help</dd>
<dt><code>--help-playback</code></dt>
<dd> Show options for controlling playback</dd>
<dt><code>--help-query-track</code></dt>
<dd> Show options for querying the playing track</dd>
<dt><code>--help-query-player</code></dt>
<dd> Show options for querying the playing engine</dd>
<dt><code>--help-ui</code></dt>
<dd> Show options for the user interface</dd>
<dt><code>--help-debug</code></dt>
<dd> Show options for developers and debugging</dd>
<dt><code>--help-all</code></dt>
<dd> Show all option groups</dd>
<dt><code>--version</code></dt>
<dd> Show version information</dd></dl>
<p> Copyright 2005-2009 Novell, Inc. and Contributors. </p>
