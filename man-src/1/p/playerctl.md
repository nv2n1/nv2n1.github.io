---
title: "playerctl(1)"
name: "playerctl"
section: "1"
letter: "p"
url: "/docs/linux/man/1-playerctl/"
description: "playerctl – control media players via MPRIS"
---

<p><code>playerctl</code> – control media players via MPRIS</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>playerctl</code></td> <td>[<code>-aFhlV</code>] [<code>-f</code> <var>FORMAT</var>] [<code>-i</code> <var>NAME</var>] [<code>-p</code> <var>NAME</var>] <code>command</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>playerctl</code> utility controls MPRIS-enabled media players. In addition to offering play, pause and stop control, <code>playerctl</code> also offers previous and next track support, the ability to seek backwards and forwards in a track, and volume control. <code>playerctl</code> also supports displaying metadata (e.g., artist, title, album) for the current track, and showing the status of the player.</p>
<p>Players that can be controlled using <code>playerctl</code> include <a href="/docs/linux/man/1-audacious/">audacious</a>(1), <a href="/docs/linux/man/1-cmus/">cmus</a>(1), mopidy(1), <a href="/docs/linux/man/1-mpd/">mpd</a>(1), <a href="/docs/linux/man/1-quodlibet/">quodlibet</a>(1), <a href="/docs/linux/man/1-rhythmbox/">rhythmbox</a>(1), <a href="/docs/linux/man/1-vlc/">vlc</a>(1) and <a href="/docs/linux/man/1-xmms2/">xmms2</a>(1). However, any player that implements the MPRIS interface specification can be controlled using <code>playerctl</code> including web browsers.</p>
<p>Playerctl also comes with a daemon called <code>playerctld</code> which keeps track of media player activity. When <code>playerctld</code> is running, <code>playerctl</code> commands will act on the media player with the most recent activity. Run the command <code>playerctld daemon</code> to start the daemon.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code>, <code>--all-players</code></dt> 
<dd>Apply command to all available players.</dd> 
<dt><code>-F</code>, <code>--follow</code></dt> 
<dd>Block and output the updated query when it changes.</dd> 
<dt><code>-f</code> <var>FORMAT</var>, <code>--format</code> <var>FORMAT</var></dt> 
<dd>Set the output of the current command to <var>FORMAT</var>. See Format Strings.</dd> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Print this help, then exit.</dd> 
<dt><code>-i</code> <var>NAME</var>, <code>--ignore-player</code> <var>NAME</var></dt> 
<dd>Ignore the specific player <var>NAME</var>. Multiple players can be specified in a comma-separated list.</dd> 
<dt><code>-l</code>, <code>--list-all</code></dt> 
<dd>List the names of running players that can be controlled.</dd> 
<dt><code>-p</code> <var>NAME</var>, <code>--player</code> <var>NAME</var></dt> 
<dd>Control the specific player <var>NAME</var>. Multiple players can be specified in a comma-separated list. Defaults to the first available player. The name &quot;name&quot; matches both &quot;name&quot; and &quot;name.{INSTANCE}&quot;. Additionally, the name &quot;%any&quot; matches any player.</dd> 
<dt><code>-s,</code> <code>--no-messages</code></dt> 
<dd>Silence some diagnostic and error messages.</dd> 
<dt><code>-V</code>, <code>--version</code></dt> 
<dd>Print version number, then exit.</dd>
</dl>
<p>The commands are as follows:</p>
<dl> 
<dt><code>status</code></dt> 
<dd>Get the current status of the player.</dd> 
<dt><code>play</code></dt> 
<dd>Command the player to play.</dd> 
<dt><code>pause</code></dt> 
<dd>Command the player to pause.</dd> 
<dt><code>play-pause</code></dt> 
<dd>Command the player to toggle between play and pause.</dd> 
<dt><code>stop</code></dt> 
<dd>Command the player to stop.</dd> 
<dt><code>next</code></dt> 
<dd>Command the player to skip to the next track.</dd> 
<dt><code>previous</code></dt> 
<dd>Command the player to skip to the previous track.</dd> 
<dt><code>position</code> [<var>OFFSET</var>[<var>+</var>|<var>-</var>]]</dt> 
<dd>Print the position of the current track in seconds. With <var>OFFSET</var> specified, seek to <var>OFFSET</var> seconds from the start of the current track. With the optional [<var>+</var>|<var>-</var>] appended, seek forward or backward <var>OFFSET</var> seconds from the current position.</dd> 
<dt><code>volume</code> [<var>LEVEL</var>[+|<var>-</var>]]</dt> 
<dd>Print the player's volume scaled from 0.0 (0%) to 1.0 (100%). With <var>LEVEL</var> specified, set the player's volume to <var>LEVEL</var>. With the optional [<var>+</var>|<var>-</var>] appended, increase or decrease the player's volume by <var>LEVEL</var>.</dd> 
<dt><code>metadata</code> [<var>KEY</var>]</dt> 
<dd>Print all metadata properties for the current track set by the current player. If <var>KEY</var> is specified only the value of <var>KEY</var> is printed.</dd> 
<dt><code>open</code> <var>URI</var></dt> 
<dd>Open <var>URI</var> in the player. <var>URI</var> may be the name of a file or an external URL.</dd> 
<dt><code>shuffle</code> [<code>On</code> | <code>Off</code> | <code>Toggle</code>]</dt> 
<dd>Print the shuffle status of the player. With the shuffle status specified, set the shuffle status to either <code>On</code> , <code>Off</code> , or <code>Toggle</code></dd> 
<dt><code>loop</code> [<code>None</code> | <code>Track</code> | <code>Playlist</code>]</dt> 
<dd>Print the loop status of the player. With the loop status specified, set the loop status to <code>None</code> (disable looping), <code>Track</code> (loop the current track), or <code>Playlist</code> (loop the current playlist).</dd>
</dl> <h3>Format Strings</h3>
<p>The output of the <code>position</code>, <code>metadata</code>, <code>status</code> and <code>volume</code> commands can be controlled using a format string. Variables set by these commands can be included in the format string by enclosing them in curly braces: ‘<code>&#123;&#123;<var>var</var>}}</code>’. These will then be expanded on output.</p>
<p>Each command has access to the following variables:</p>
<dl> 
<dt><var>playerName</var></dt> 
<dd>The name of the current player.</dd> 
<dt><var>playerInstance</var></dt> 
<dd>The name and instance of the current player, in playerName.instance1234 format.</dd> 
<dt><var>position</var></dt> 
<dd>The time position of the current track, in microseconds.</dd> 
<dt><var>status</var></dt> 
<dd>The status of the current player.</dd> 
<dt><var>volume</var></dt> 
<dd>The player's volume scaled from 0.0 (0%) to 1.0 (100%).</dd>
</dl>
<p>Each property listed in the <code>metadata</code> command are also set as variables. It is recommended to check this list for each player, as different players may not set the same properties. See the MPRIS v2 metadata guidelines for a list of all properties in the MPRIS specification. The most common properties are as follows:</p>
<dl> 
<dt><var>album</var>, <var>xesam:album</var></dt> 
<dd>The album of the current track.</dd> 
<dt><var>artist</var>, <var>xesam:artist</var></dt> 
<dd>The artist of the current track.</dd> 
<dt><var>title</var>, <var>xesam:title</var></dt> 
<dd>The title of the current track.</dd>
</dl>
<p>Helper functions are also available to transform expanded variables into other representations. They are called in the form ‘<code>&#123;&#123;<code>func</code>(<var>var</var>)}}</code>’. The helper functions are as follows:</p>
<dl> 
<dt><code>lc</code>(<var>str</var>)</dt> 
<dd>Convert string <var>str</var> to lowercase.</dd> 
<dt><code>uc</code>(<var>str</var>)</dt> 
<dd>Convert string <var>str</var> to uppercase.</dd> 
<dt><code>markup_escape</code>(<var>str</var>)</dt> 
<dd>Escape XML characters in string <var>str</var>.</dd> 
<dt><code>default</code>(<var>str1</var>, <var>str2</var>)</dt> 
<dd>Print <var>str1</var> if set, else print <var>str2</var>.</dd> 
<dt><code>duration</code>(<var>time</var>)</dt> 
<dd>Reformat the microsecond timestamp <var>time</var> in the form ‘<code>hh:mm:ss</code>’. Can only be called with <var>position</var> or <var>mpris:length</var>.</dd> 
<dt><code>emoji</code>(<var>key</var>)</dt> 
<dd>Try to convert the value for <var>key</var> to an emoji representation. Currently implemented for <var>status</var> and <var>volume</var>.</dd> 
<dt><code>trunc</code>(<var>str</var>, <var>len</var>)</dt> 
<dd>Truncate <var>str</var> to a maximum of <var>len</var> characters, adding an ellipsis (…) if necessary.</dd>
</dl>
<p>The template language is also able to perform basic math operations.</p>
<p>References to unknown functions will cause <code>playerctl</code> to exit with an error. References to unknown variables will be expanded to empty strings. Text not enclosed in braces will be printed verbatim.</p> <h2>EXIT STATUS</h2>
<p>The <code>playerctl</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>EXAMPLES</h2>
<p>Print the player name, playback status in lowercase, and position and length in human readable form:</p> <pre>$ playerctl metadata --format '{{playerName}}: {{lc(status)}} '\
'{{duration(position)}}|{{duration(mpris:length)}}'</pre> <h2>SEE ALSO</h2>
<p><cite>MPRIS v2 metadata guidelines, <i>freedesktop.org</i>, <a href="https://freedesktop.org/wiki/Specifications/mpris-spec/metadata/">https://freedesktop.org/wiki/Specifications/mpris-spec/metadata/</a>, September 18, 2013.</cite></p>
<p><a href="https://github.com/altdesktop/playerctl">playerctl homepage</a>, playerctl API documentation, <a href="https://wiki.gnome.org/Projects/GObjectIntrospection/Users">GObject introspection language bindings</a></p> <h2>AUTHORS</h2>
<p>The <code>playerctl</code> utility is maintained by Tony Crisci &lt;<a href="mailto:tony@dubstepdish.com">tony@dubstepdish.com</a>&gt; and is made available under the GNU Lesser General Public License 3.0.</p>
<p>This reference was written by Nick Morrott &lt;<a href="mailto:knowledgejunkie@gmail.com">knowledgejunkie@gmail.com</a>&gt; for the Debian GNU/Linux project. It was later updated and expanded by Stephen Gregoratto &lt;<a href="mailto:dev@sgregoratto.me">dev@sgregoratto.me</a>&gt;.</p>
