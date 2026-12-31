---

title: "nyxmms2(1)"
name: "nyxmms2"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nyxmms2/"
description: "xmms2 – The official XMMS2 command line interface"
---

<p>xmms2 – The official XMMS2 command line interface</p> <h2>SYNOPSIS</h2>
<pre><code>xmms2 [command] [arguments]
xmms2 help [command]</code></pre><h2>DESCRIPTION</h2>
<p>XMMS2 is a redesign of the XMMS (http://legacy.xmms2.org) music player. It features a client-server model, allowing multiple (even simultaneous!) user interfaces, both textual and graphical. All common audio formats are supported using plugins. On top of this, there is a flexible media library to organise your music.</p>
<p><b>xmms2</b> is the official CLI XMMS2 client.</p> <h2>INVOCATION</h2> <h3>Inline mode</h3>
<p>If <b>xmms2</b> is passed a command as an argument, that command will be interpreted and <b>xmms2</b> will exit after it is finished.</p> <h3>Interactive mode</h3>
<p><b>xmms2</b> features a powerful shell-like environment via readline that allows the user to enter commands at a prompt and have the usual cool features such as pathname expansion and line editing.</p> <h2>COMMANDS</h2>
<p>All commands accept the option <b>-h</b>/<b>--help</b> which displays the command's help.</p>
<p><i>pattern</i> refers to a collection definition. (See <b>PATTERN</b> below.)</p>
<p><i>position</i> is a pattern to match playlist positions. (See <b>POSITION PATTERN</b> below.)</p> <h3>General Commands</h3>
<p><b>add</b> [ <b>-f</b> [<b>-N</b>] [<b>-P</b>] [<b>-A</b> <i>key=value</i>]... ] [<b>-p</b> <i>playlist</i>] [<b>-n</b> | <b>-a</b> <i>position</i>] [<b>-o</b> <i>prop</i>[,...]] <i>arguments</i>... <br/> <b>add</b> [<b>-p</b> <i>playlist</i>] [<b>-n</b> | <b>-a</b> <i>position</i>] [<b>-o</b> <i>prop</i>[,...]] <i>pattern</i>...</p>

<p>Add media to a playlist. It will attempt to guess whether <i>arguments</i> constitute a <i>pattern</i> or represent file paths. This behaviour can be overridden by forcing the type with <b>-f</b> and <b>-t</b>. If file paths contain * or ? characters, it will attempt to expand them. Failing to find a match the * and ? characters will be attempted to be added as a part of the URL.</p>

<p><b>-f</b>, <b>--file</b></p>
<p>Force treating <i>arguments</i> as file paths.</p>

<p><b>-P</b>, <b>--pls</b></p>
<p>Force treating <i>arguments</i> as playlist files. This option implies <b>-f</b>.</p>

<p><b>-t</b>, <b>--pattern</b></p>
<p>Force treating <i>arguments</i> as a pattern.</p>

<p><b>-N</b>, <b>--non-recursive</b></p>
<p>Do not add directories recursively.</p>

<p><b>-p</b>, <b>--playlist</b> <i>playlist</i></p>
<p>Add media to <i>playlist</i> instead of the active playlist.</p>

<p><b>-n</b>, <b>--next</b></p>
<p>Add media after the current track.</p>

<p><b>-a</b>, <b>--at</b> <i>position</i></p>
<p>Add media at the given position.</p>

<p><b>-A</b>, <b>--attribute</b> <i>key=value</i></p>
<p>Add media with given key=value attribute. May occur multiple times. Only valid when adding new files to the media library.</p>

<p><b>-o</b>, <b>--order</b> <i>prop</i>[,...]</p>
<p>Add media sorted by the given comma-separated list of properties. If a property is prefixed by -, media are sorted in reverse order on that property.</p>
<dl> 
<dt><b>exit</b></dt> 

</dl>

<p>Exit the shell-like interface.</p>
<dl> 
<dt><b>help</b> [<b>-a</b>] <i>command</i></dt> 

</dl>

<p>Show the help on <i>command</i>. This is equivalent to <b>command -h</b>. If <i>command</i> is an alias, show the alias definition. If no command is provided, list all available commands.</p>

<p><b>-a</b>, <b>--alias</b></p>
<p>List available aliases if <i>command</i> is not provided. Otherwise, have no effect.</p>
<dl> 
<dt><b>info</b> [<i>pattern</i> | <i>positions</i>...]</dt> 

</dl>

<p>Display the properties of all media matching <i>pattern</i> or at the given positions. Without argument, display the properties of the current track.</p>
<dl> 
<dt><b>jump</b> [<b>-b</b>] <i>pattern</i>|<i>position</i></dt> 

</dl>

<p>Jump to the first media matching <i>pattern</i> or to the given position.</p>

<p><b>-b</b>, <b>--backward</b></p>
<p>Jump backward to the first media matching the pattern</p>
<dl> 
<dt><b>list</b> [<b>-p</b> <i>name</i>] [<i>pattern</i> | <i>positions</i>...]</dt> 

</dl>

<p>List the contents of a playlist (the active one by default). If <i>pattern</i> is provided, contents are further filtered and only the matching media are displayed.</p>

<p><b>-p</b>, <b>--playlist</b></p>
<p>List <i>playlist</i>, instead of the active playlist.</p>
<dl> 
<dt><b>move</b> [<b>-p</b> <i>playlist</i>] [<b>-n</b> | <b>-a</b> <i>position</i>] <i>pattern</i> | <i>positions</i>...</dt> 

</dl>

<p>Move entries inside a playlist (the active one by default).</p>

<p><b>-p</b>, <b>--playlist</b> <i>playlist</i></p>
<p>The <i>playlist</i> to act on.</p>

<p><b>-n</b>, <b>--next</b></p>
<p>Move the matching tracks after the current track.</p>

<p><b>-a</b>, <b>--at</b> <i>position</i></p>
<p>Move the matching tracks by an offset or to a <i>position</i>.</p>
<dl> 
<dt><b>next</b> [<i>offset</i>]</dt> 

</dl>

<p>Jump to the next song. If <i>offset</i> is provided, act like <b>jump +</b><i>offset</i>.</p>
<dl> 
<dt><b>pause</b></dt> 

</dl>

<p>Pause playback.</p>
<dl> 
<dt><b>play</b></dt> 

</dl>

<p>Start playback.</p>
<dl> 
<dt><b>prev</b> [<i>offset</i>]</dt> 

</dl>

<p>Jump to the previous song. If <i>offset</i> is provided, act like <b>jump -</b><i>offset</i>.</p>
<dl> 
<dt><b>remove</b> [<b>-p</b> <i>playlist</i>] <i>pattern</i> | <i>positions...</i></dt> 

</dl>

<p>Remove the matching media from a playlist (the active one by default).</p>

<p><b>-p</b>, <b>--playlist</b> <i>playlist</i></p>
<p>Remove from <i>playlist</i>, instead of the active playlist.</p>
<dl> 
<dt><b>current</b> [<b>-r</b> <i>seconds</i>] [<b>-f</b> <i>format</i>]</dt> 

</dl>

<p>Display playback status, either continuously or once.</p>

<p><b>-r</b>, <b>--refresh</b> <i>seconds</i></p>
<p>Set the delay, in seconds, between each refresh of the current playback metadata. If 0, the metadata is only printed once (default) and the command exit immediately. When in refresh mode, basic control is provided on the active playlist.</p>

<p><b>-f</b>, <b>--format</b> <i>format</i></p>
<p>Set the format string used to display status information, instead of the one from the configuration file (see <b>FORMAT STRING</b> below).</p>
<dl> 
<dt><b>search</b> [<b>-o</b> <i>prop1</i>[,<i>prop2</i>...]] [<b>-l</b> <i>prop1</i>[,<i>prop2</i>...] ] <i>pattern</i></dt> 

</dl>

<p>Search and print all media matching <i>pattern</i>.</p>

<p><b>-o</b>, <b>--order</b> <i>prop1</i>[,<i>prop2</i>...]</p>
<p>Display search results sorted by the given list of properties. If a property is prefixed by '-', results are sorted in reverse order on that property.</p>

<p><b>-l</b>, <b>--columns</b> <i>prop1</i>[,<i>prop2</i>...]</p>
<p>List of <i>properties</i> to use as columns.</p>
<dl> 
<dt><b>seek</b> <i>time</i> | <i>offset</i></dt> 

</dl>

<p>Seek to a relative or an absolute time in the current track.</p>
<dl> 
<dt><b>stop</b></dt> 

</dl>

<p>Stop playback.</p>
<dl> 
<dt><b>toggle</b></dt> 

</dl>

<p>Toggle playback.</p> <h3>Playlist Commands</h3>

<dl> 
<dt><b>playlist clear</b> [<i>playlist</i>]</dt> 

</dl>

<p>Clear a playlist. By default, clear the active playlist.</p>
<dl> 
<dt><b>playlist config</b> [<b>-t</b> <i>type</i>] [<b>-s</b> <i>history</i>] [<b>-u</b> <i>upcoming</i>] [<b>-i</b> <i>coll</i>] [<b>-j</b> <i>playlist</i>] [<i>playlist</i>]</dt> 

</dl>

<p>Configure a playlist by changing its type, attributes, etc. By default, configure the active playlist.</p>

<p><b>-t</b>, <b>--type</b> <i>type</i></p>
<p>Change the <i>type</i> of the playlist: list, queue, pshuffle.</p>

<p><b>-s</b>, <b>--history</b> <i>size</i></p>
<p>The <i>size</i> of the history of played tracks (for queue, pshuffle).</p>

<p><b>-u</b>, <b>--upcoming</b> <i>upcoming</i></p>
<p>Number of <i>upcoming</i> tracks to maintain (for pshuffle).</p>

<p><b>-i</b>, <b>--input</b> <i>collection</i></p>
<p>Input <i>collection</i> for the playlist (for pshuffle). Default to 'All Media'.</p>

<p><b>-j</b>, <b>--jumplist</b> <i>playlist</i></p>
<p>Jump to another <i>playlist</i> when the end of the playlist is reached.</p>
<dl> 
<dt><b>playlist create</b> [<b>-p</b> <i>playlist</i>] <i>name</i></dt> 

</dl>

<p>Create a new playlist.</p>

<p><b>-p</b>, <b>--playlist</b> <i>playlist</i></p>
<p>Copy the content of the playlist into the new playlist.</p>
<dl> 
<dt><b>playlist list</b> [<b>-a</b>]</dt> 

</dl>

<p>List all playlists.</p>

<p><b>-a</b>, <b>--all</b></p>
<p>Include hidden playlists.</p>
<dl> 
<dt><b>playlist remove</b> <i>playlist</i></dt> 

</dl>

<p>Remove the given playlist.</p>
<dl> 
<dt><b>playlist rename</b> [<b>-f</b>] [<b>-p</b> <i>playlist</i>] <i>newname</i></dt> 

</dl>

<p>Rename a playlist. By default, rename the active playlist.</p>

<p><b>-f</b>, <b>--force</b></p>
<p>Force the rename of the playlist, overwrite an existing playlist if needed.</p>

<p><b>-p</b>, <b>--playlist</b></p>
<p>Rename the given playlist.</p>
<dl> 
<dt><b>playlist shuffle</b> [<i>playlist</i>]</dt> 

</dl>

<p>Shuffle a playlist. By default, shuffle the active playlist.</p>
<dl> 
<dt><b>playlist sort</b> [<b>-p</b> <i>playlist</i>] [<i>prop</i>] ...</dt> 

</dl>

<p>Sort a playlist. By default, sort the active playlist. Prefix properties by '-' for reverse sorting.</p>

<p><b>-p</b>, <b>--playlist</b></p>
<p>Rename the given playlist.</p>
<dl> 
<dt><b>playlist switch</b> <i>playlist</i></dt> 

</dl>

<p>Change the active playlist.</p> <h3>Collection Commands</h3>

<dl> 
<dt><b>collection config</b> <i>collection</i> [<i>attrname</i> [<i>attrvalue</i>]]</dt> 

</dl>

<p>Get or set attributes for the given collection. If no attribute name is provided, list all attributes. If only an attribute name is provided, display the value of the attribute. If both attribute name and value are provided, set the new value of the attribute.</p>
<dl> 
<dt><b>collection create</b> [<b>-f</b>] [<b>-e</b>] [<b>-c</b> <i>collection</i>] <i>name</i> [<i>pattern</i>]</dt> 

</dl>

<p>Create a new collection. If pattern is provided, it is used to define the collection. Otherwise, the new collection contains the whole media library.</p>

<p><b>-f</b>, <b>--force</b></p>
<p>Force creating of the collection, overwrite an existing collection if needed.</p>

<p><b>-c</b>, <b>--collection</b> <i>collection</i></p>
<p>Copy an existing collection to the new one.</p>

<p><b>-e</b>, <b>--empty</b></p>
<p>Initialize an empty collection.</p>
<dl> 
<dt><b>collection list</b></dt> 

</dl>

<p>List all collections.</p>
<dl> 
<dt><b>collection show</b> <i>collection</i></dt> 

</dl>

<p>Display a human-readable description of a collection.</p>
<dl> 
<dt><b>collection remove</b> <i>collection</i></dt> 

</dl>

<p>Remove a collection.</p>
<dl> 
<dt><b>collection rename</b> [<b>-f</b>] <i>oldname</i> <i>newname</i></dt> 

</dl>

<p>Rename a collection.</p>

<p><b>-f</b>, <b>--force</b></p>
<p>Force renaming of the collection, overwrite an existing collection if needed.</p> <h3>Server Commands</h3>

<dl> 
<dt><b>server browse</b> <i>URL</i></dt> 

</dl>

<p>Browse a URL via the xform plugins available in the daemon.</p>
<dl> 
<dt><b>server config</b> [<i>name</i> [<i>value</i>]]</dt> 

</dl>

<p>Get or set configuration values. If no name or value is provided, list all configuration values. If only a name is provided, display the content of the corresponding configuration value. If both name and a value are provided, set the new content of the configuration value.</p>
<dl> 
<dt><b>server import</b> [<b>-N</b>] <i>path</i></dt> 

</dl>

<p>Import new files into the media library. By default, directories are imported recursively.</p>

<p><b>-N</b>, <b>--non-recursive</b></p>
<p>Do not import directories recursively.</p>
<dl> 
<dt><b>server plugins</b></dt> 

</dl>

<p>List the plugins loaded in the server.</p>
<dl> 
<dt><b>server property</b> [<b>-i</b> | <b>-s</b> | <b>-D</b>] [<b>-S</b>] <i>mid</i> [<i>name</i> [<i>value</i>]]</dt> 

</dl>

<p>Get or set properties for a given media. If no name or value is provided, list all properties. If only a name is provided, display the value of the property. If both a name and a value are provided, set the new value of the property.</p><p>By default, set operations use source &quot;client/xmms2-cli&quot;, while list and display operations use source-preference. Use the <b>--source</b> option to override this behaviour.</p>
<p>By default, the value will be used to determine whether it should be saved as a string or an integer. Use the <b>--int</b> or <b>--string</b> flag to override this behaviour.</p> 
<p><b>-i</b>, <b>--int</b></p>
<p>Force the value to be treated as integer.</p>

<p><b>-s</b>, <b>--string</b></p>
<p>Force the value to be treated as a string.</p>

<p><b>-D</b>, <b>--delete</b></p>
<p>Delete the selected property.</p>

<p><b>-S</b>, <b>--source</b></p>
<p>Property source.</p>
<dl> 
<dt><b>server rehash</b> [<i>pattern</i>]</dt> 

</dl>

<p>Rehash the media matched by the pattern, or the whole media library if no pattern is provided</p>
<dl> 
<dt><b>server remove</b> [<i>pattern</i>]</dt> 

</dl>

<p>Remove the matching media from the media library.</p>
<dl> 
<dt><b>server shutdown</b></dt> 

</dl>

<p>Shutdown the server.</p>
<dl> 
<dt><b>server stats</b></dt> 

</dl>

<p>Display statistics about the server: uptime, version, size of the medialib, etc.</p>
<dl> 
<dt><b>server sync</b></dt> 

</dl>

<p>Immediately save collections to disk. (Otherwise only performed on shutdown or 10 seconds after last change to collections.)</p>
<dl> 
<dt><b>server volume</b> [<b>-c</b> <i>name</i>] [<i>value</i>]</dt> 

</dl>

<p>Get or set the audio volume (in a range of 0-100). If a value is provided, set the volume to <i>value</i>. Otherwise, display the current volume. By default, the command applies to all audio channels. Use the <b>--channel</b> flag to override this behaviour. Relative changes to the volume are possible by prefixing <i>value</i> by <b>+</b> or <b>-</b>.</p>

<p><b>-c</b>, <b>--channel</b></p>
<p>Get or set the volume only for the named channel.</p> <h2>PATTERN</h2>
<p>Patterns are used to search for songs in the media library, some of these patterns may require escaping (with '\') depending on what shell is used. The properties can be found in the output of <b>xmms2 info</b>.</p>
<dl> 
<dt>&lt;property&gt;<b>:</b>&lt;string&gt;</dt> 

</dl>

<p>Match songs whose property matches the string. A <i>?</i> in the string indicates a single wildcard character, and a <i>*</i> indicates multiple wildcard characters.</p>

<dl> 
<dt>&lt;property&gt;<b>~</b>&lt;string&gt;</dt> 

</dl>

<p>Match songs whose property fuzzily matches the string. Equal to matching by &lt;property&gt;<b>:</b>*&lt;string&gt;*.</p>

<dl> 
<dt>&lt;property&gt;&lt;operation&gt;&lt;number&gt;</dt> 

</dl>

<p>The operation can be <b>&lt;</b>, <b>&lt;=</b>, <b>&gt;</b> or <b>&gt;=</b>, the pattern will match songs whose property is a numerical value smaller, smaller or equal, bigger, bigger or equal in comparison to the number.</p>

<dl> 
<dt><b>+</b>&lt;property&gt;</dt> 

</dl>

<p>Match songs which has the property.</p>

<dl> 
<dt><b>NOT</b> &lt;pattern&gt;</dt> 

</dl>

<p>Match the complement of the pattern.</p>
<p>&lt;pattern&gt; &lt;pattern&gt; <br/> &lt;pattern&gt; <b>AND</b> &lt;pattern&gt;</p>

<p>Match songs that are matched by both patterns.</p>

<dl> 
<dt>&lt;pattern&gt; <b>OR</b> &lt;pattern&gt;</dt> 

</dl>

<p>Match songs that are matched by at least one of the two pattern.</p>

<dl> 
<dt><b>(</b> &lt;pattern&gt; <b>)</b></dt> 

</dl>

<p>Match songs matched by the pattern, used for grouping AND and OR matches.</p>

<dl> 
<dt>&lt;string&gt;</dt> 

</dl>

<p>Match songs whose artist, title or album match the string.</p>

<dl> 
<dt><b>#</b>&lt;number&gt;</dt> 

</dl>

<p>Match a specific media library id.</p>
 <h2>POSITION PATTERN</h2>
<p>Position patterns are used together with commands that operate on playlist content.</p>
<dl> 
<dt><b>M</b>_<b>N</b></dt> 

</dl>

<p>Select playlist entries ranging from <b>M</b> positions before the current song, to <b>N</b> positions after. Both <b>M</b> and <b>N</b> may be omitted and will then default to 0.</p>

<dl> 
<dt>-<b>N</b></dt> 

</dl>

<p>Select the song <b>N</b> positions before the current song.</p>

<dl> 
<dt>+<b>N</b></dt> 

</dl>

<p>Select the song <b>N</b> positions after the current song.</p>

<dl> 
<dt><b>pos0</b>,<b>pos1</b>,...,<b>posN</b></dt> 

</dl>

<p>Select one to many playlist positions.</p>
 <h2>FORMAT STRING</h2>
<p>Commands that output formatted metadata can be customized with the help of user-defined format strings like the following:</p>

<p>´${artist} - ${title}´</p>
<p>When passed metadata the name of the artist and the title will be inserted into the resulting string. In addition to the metadata supplied from the media library the following list of properties are also available:</p>

<dl> 
<dt><b>position</b></dt> 

</dl>

<p>The current playlist position.</p>

<dl> 
<dt><b>playback_status</b></dt> 

</dl>

<p>The playback status as a string (Stopped, Playing, Paused, Unknown).</p>

<dl> 
<dt><b>playtime</b></dt> 

</dl>

<p>The playtime of the currently playing song.</p>

<dl> 
<dt><b>duration</b></dt> 

</dl>

<p>The duration of the current song, as zero-padded minutes:seconds</p>

<dl> 
<dt><b>minutes</b></dt> 

</dl>

<p>The minutes part, zero-padded, of the current song duration.</p>

<dl> 
<dt><b>seconds</b></dt> 

</dl>

<p>The seconds part, zero-padded, of the current song duration.</p>
 <h2>ALIASES</h2>
<p>A list of command aliases are read from the configuration file in the section [alias] at runtime. The syntax of <b>xmms2</b> aliases are somewhat similar to bash and other shells. An alias is defined by a list of semi-colon separated commands and arguments. Parameter expansion is supported (see <b>Expansion</b> below).</p>
<dl> 
<dt>The default configuration includes the following aliases:</dt> 
 
<dt><b>addpls</b></dt> 

</dl>

<p>add -f -P $@</p>
<dl> 
<dt><b>clear</b></dt> 

</dl>

<p>playlist clear</p>
<dl> 
<dt><b>status</b></dt> 

</dl>

<p>current -f $1</p>
<dl> 
<dt><b>ls</b></dt> 

</dl>

<p>list</p>
<dl> 
<dt><b>mute</b></dt> 

</dl>

<p>server volume 0</p>
<dl> 
<dt><b>quit</b></dt> 

</dl>

<p>server shutdown</p>
<dl> 
<dt><b>repeat</b></dt> 

</dl>

<p>seek 0</p>
<dl> 
<dt><b>scap</b></dt> 

</dl>

<p>stop ; playlist clear ; add $@ ; play</p> <h3>Expansion</h3>
<p><b>Positional Parameters</b></p>
<p>An alias can use positional parameters, for example:</p><p>foo = add -f $1 $3</p>
<p>foo ctkoz.ogg and slre.ogg</p>
<p>Will result in:</p>
<p>add -f ctkoz.ogg slre.ogg</p> <p><b>Special Parameters</b></p>
<p><b>$@</b></p><p>This expands to all parameters passed to the alias.</p> <h2>CONFIGURATION</h2>
<p>All control characters are interpreted as expected, including ANSI escape sequences.</p>
<p>AUTO_UNIQUE_COMPLETE</p>
<p>Boolean, complete an abbreviation of a command and it's arguments. For example: `serv vol 42' will complete to `server volume 42'. (Note: Abbreviations must be non-ambiguous)</p>
<p>CLASSIC_LIST</p>
<p>Boolean, format <b>list</b> output similar to the classic cli.</p>
<p>CLASSIC_LIST_FORMAT</p>
<p>String to format classic <b>list</b> output with.</p>
<p>GUESS_PLS</p>
<p>Boolean, try to guess if the URL is a playlist and add accordingly. (Not reliable)</p>
<p>HISTORY_FILE</p>
<p>File to save command history to.</p>
<p>PLAYLIST_MARKER</p>
<p>String to use to mark the current active entry in the playlist</p>
<p>PROMPT</p>
<p>String to use as a prompt in <b>INTERACTIVE MODE</b></p>
<p>SERVER_AUTOSTART</p>
<p>Boolean, if true xmms2 will attempt to start <b><a href="/docs/linux/man/1-xmms2d/">xmms2d</a></b>(1) if it's not running already.</p>
<p>SHELL_START_MESSAGE</p>
<p>Boolean, if true, <b>xmms2</b> will display a greeting message and basic help when started in <b>INTERACTIVE MODE</b></p>
<p>STATUS_FORMAT</p>
<p>String to format <b>status</b> output with.</p> <h2>FILES</h2>
<p>$XDG_CACHE_HOME/xmms2/nyxmms2_history</p>
<p>Default command history file if HISTORY_FILE is unset.</p>
<p>$XDG_CONFIG_HOME/xmms2/clients/nycli.conf</p>
<p>The configuration file for <b>xmms2</b></p> <h2>ENVIRONMENT</h2>
<p>XMMS_PATH</p>
<p>Override the default connection path.</p><dl> 
<dt>To connect via IPv4</dt> 
<dd>tcp://IPv4-Address:port</dd> 
<dt>To connect via IPv6</dt> 
<dd>tcp://[IPv6-Address]:port</dd> 
<dt>To connect via unix socket</dt> 
<dd>unix:///path/to/socket</dd>
</dl> <h2>BUGS</h2>
<p>Please report all bugs at http://bugs.xmms2.org</p> <h2>AUTHORS</h2>
<p>Igor Assis, Anders Waldenborg, Anthony Garcia, Sebastien Cevey, and Jonne Lehtinen, Daniel Svensson, Raphaël Bois</p>
<p>See the <b>AUTHORS</b> file in the XMMS2 source distribution for more info.</p>
<p>The blame for this man page is on Anthony.</p>
<p>If you contributed and feel you should be listed here please send me a mail.</p>
