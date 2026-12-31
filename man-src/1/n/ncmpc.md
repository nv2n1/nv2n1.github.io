---

title: "ncmpc(1)"
name: "ncmpc"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncmpc/"
description: "ncmpc – curses Music Player Daemon (MPD) client."
---

<p>ncmpc – ncmpc Documentation</p> <h2>DESCRIPTION</h2>
<p>ncmpc is a command-line client for the Music Player Daemon &lt;http://www.musicpd.org/&gt; (MPD).</p>
<p>By default, ncmpc connects to the local MPD instance. A different MPD instance can be selected using the command line options <b>--host</b> and <b>--port</b>, or by setting the environment variables <b>MPD_HOST</b> and <b>MPD_PORT</b>:</p> 
<pre>ncmpc --host=musicserver --port=44000
</pre>
<p>You can connect to a &quot;local&quot; socket by setting the host to a file path (e.g. &quot;<b>/run/mpd/socket</b>&quot;). Abstract sockets can be used with a &quot;<b>@</b>&quot; prefix (e.g. &quot;<b>@mpd</b>&quot;).</p>
<p>To use a password with MPD, set <b>MPD_HOST</b> to <b>password@host</b> or use the command line option <b>--password</b>. Values from the command line override values from the environment.</p> <h2>SYNOPSIS</h2>
<pre><code>ncmpc [options]</code></pre><h2>OPTIONS</h2> <dl> 
<dt><b>-?, --help</b></dt> 
<dd>Display help.</dd>
</dl><dl> 
<dt><b>-V, --version</b></dt> 
<dd>Display version information and build-time configuration.</dd>
</dl><dl> 
<dt><b>-c, --colors</b></dt> 
<dd>Enable colors.</dd>
</dl><dl> 
<dt><b>-C, --no-colors</b></dt> 
<dd>Disable colors.</dd>
</dl><dl> 
<dt><b>-m, --mouse</b></dt> 
<dd>Enable mouse.</dd>
</dl><dl> 
<dt><b>--host=HOST</b></dt> 
<dd>The MPD host to connect to.</dd>
</dl><dl> 
<dt><b>--port=PORT, -p PORT</b></dt> 
<dd>The port to connect to.</dd>
</dl><dl> 
<dt><b>-P, --password=PASSWORD</b></dt> 
<dd>Use password when connecting.</dd>
</dl><dl> 
<dt><b>-f, --config=FILE</b></dt> 
<dd>Read configuration from file.</dd>
</dl><dl> 
<dt><b>-k, --key-file=FILE</b></dt> 
<dd>Read key bindings from file.</dd>
</dl><h2>CONFIGURATION</h2>
<p>When ncmpc starts it tries to read the user's configuration file, <b>$XDG_CONFIG_HOME/ncmpc/config</b> (usually <b>~/.config/ncmpc/config</b>). If no user configuration file is found then ncmpc tries to load the global settings from <b>$SYSCONFDIR/ncmpc/config</b> (the actual path is displayed in the output of the <b>--version</b> option). An example configuration file (<b>config.sample</b>) is shipped with ncmpc.</p> <h3>Connection</h3>
<p><b>host = HOST</b> - The MPD host to connect to.</p>
<p><b>port = PORT</b> - The port to connect to.</p>
<p><b>password = PASSWORD</b> - Use password when connecting.</p>
<p><b>timeout = TIMEOUT</b> - Attempt to reconnect to mpd if a response to a command is not received within TIMEOUT seconds. Specifying a value in the configuration file overrides the &quot;<b>MPD_TIMEOUT</b>&quot; environment variable. If no timeout is specified in the configuration file or in the environment, the default is 5 seconds.</p> <h3>Interface</h3>
<p><b>show-title-bar = yes|no</b> - &quot;no&quot; allows hiding the title bar.</p>
<p><b>show-server-address = yes|no</b> - &quot;yes&quot; shows the server address in the title bar. This is disabled by default because most people use only one MPD instance.</p>
<p><b>enable-mouse = yes|no</b> - Enable mouse support (if enabled at compile time).</p>
<p><b>screen-list = SCREEN1 SCREEN2...</b> - A list of screens to cycle through when using the commands <b>screen-next</b> (bound to &quot;Tab&quot; by default) and <b>screen-prev</b> (&quot;Shift+Tab&quot;). Valid choices, if enabled at compile time, are:</p> <p><b>help</b>, <b>playlist</b>, <b>browse</b>, <b>library</b>, <b>search</b>, <b>lyrics</b>, <b>outputs</b>, <b>chat</b>, <b>song</b>, <b>keydef</b></p><p>The default is <b>playlist browser</b>, i.e. the &quot;Tab&quot; key cycles only between those two pages.</p>
<p><b>library-page-tags = TAG1 TAG2 ...</b> - A list of tags to group the library page. The default is <b>artist album</b>.</p>
<p><b>search-mode = MODE</b> - Default search mode for the search screen. MODE must be one of title, artist, album, filename, and artist+title, or an integer index (0 for title, 1 for artist etc.).</p>
<p><b>auto-center = yes|no</b> - Enable/disable auto center mode. When auto center mode is enabled ncmpc centers the current track in the playlist window.</p>
<p><b>scroll-offset = NUM</b> - Keep at least NUM lines above and below the cursor on list windows, if possible.</p>
<p><b>find-show-last = yes|no</b> - Show the most recent query instead of a blank line for a find.</p>
<p><b>find-wrap = yes|no</b> - Wrapped find mode.</p>
<p><b>wrap-around = yes|no</b> - Wrapped cursor movement.</p>
<p><b>bell-on-wrap = yes|no</b> - Ring bell when find wraps around.</p>
<p><b>audible-bell = yes|no</b> - Sound audible bell on alerts.</p>
<p><b>visible-bell = yes|no</b> - Visible bell on alerts.</p>
<p><b>crossfade-time = CROSSFADE TIME</b> - Default crossfade time in seconds.</p>
<p><b>seek-time = NUM</b> - Seek forward/backward by NUM seconds.</p>
<p><b>lyrics-timeout = NUM</b> - Quits downloading lyrics of a song after the timeout of NUM seconds is reached, if NUM is greater than zero.</p>
<p><b>jump-prefix-only = yes|no</b> - When using the jump command, search for the prefix of an entry. That means typing &quot;m&quot; will start to the first entry which begins with &quot;m&quot;.</p>
<p><b>lyrics-autosave = yes|no</b> - Automatically save lyrics after receiving them.</p>
<p><b>lyrics-show-plugin = yes|no</b> - Show the name of the plugin used to receive lyrics on the lyrics screen.</p>
<p><b>text-editor = EDITOR</b> - The text editor used for editing lyrics.</p>
<p><b>chat-prefix = PREFIX</b> - Prefix messages send with the chat screen with PREFIX. By default they are prefixed with the current user name enclosed by <b>&lt;</b> and <b>&gt;</b> and a space (i.e. &quot;&lt;name&gt; &quot;).</p>
<p><b>second-column = yes|no</b> - Display song length in a second column.</p> <h3>Display</h3>
<p><b>welcome-screen-list = yes|no</b> - Show a list of the screens in the top line.</p>
<p><b>wide-cursor = yes|no</b> - Make the cursor as wide as the screen.</p>
<p><b>hardware-cursor = yes|no</b> - Use the terminal's hardware cursor instead of inverse colors.</p>
<p><b>hide-cursor = NUM</b> - Hide the playlist cursor after NUM seconds of inactivity.</p>
<p><b>scroll = yes|no</b> - Scroll the title if it is too long for the screen.</p>
<p><b>scroll-sep = STRING</b> - the separator to show at the end of the scrolling title.</p>
<p><b>list-format = SONG FORMAT</b> - The format used to display songs in the main window.</p>
<p><b>search-format = SONG FORMAT</b> - The format used to display songs in the search window. Default is to use list-format.</p>
<p><b>status-format = SONG FORMAT</b> - The format used to display songs on the status line.</p>
<p><b>status-message-time = TIME</b> - The time, in seconds, for which status messages will be displayed.</p>
<p><b>display-time = yes|no</b> - Display the time in the status bar when idle.</p>
<p><b>timedisplay-type = elapsed|remaining|none</b> - Sets whether to display remaining or elapsed time in the status window. Default is elapsed. <b>none</b> doesn't show the time at all.</p>
<p><b>visible-bitrate = yes|no</b> - Show the bitrate in the status bar when playing a stream.</p>
<p><b>set-xterm-title = yes|no</b> - Change the XTerm title (ncmpc will not restore the title).</p>
<p><b>xterm-title-format = SONG FORMAT</b> - The format used to for the xterm title when ncmpc is playing.</p> <h3>Colors</h3>
<p><b>enable-colors = yes|no</b> - Enable/disable colors. Defaults to <b>yes</b>.</p>
<p>The colors used by <i>ncmpc</i> can be customized. The <b>color</b> directive can be used to change how a certain style looks. It can contain a text color and attributes. The following standard colors can be specified by name (official reference &lt;https://invisible-island.net/ncurses/man/curs_color.3x.html&gt;):</p> <p><b>black</b>, <b>red</b>, <b>green</b>, <b>yellow</b>, <b>blue</b>, <b>magenta</b>, <b>cyan</b>, <b>white</b></p><p>Example:</p> 
<pre>color list = cyan
</pre>
<p>Modern terminals support up to 256 colors, but they are not standardized. You can select them by specifying the number. Example:</p> 
<pre>color title = 42
</pre>
<p>The background color can be specified after the text color separated by a slash. You can omit the text color if you want to change only the background color:</p> 
<pre>color title = white/blue
color title = /blue
</pre>
<p>The color <b>none</b> uses the terminal's default color.</p>
<p>Attributes can be used to modify the font appearance. The following attributes can be specified (official reference &lt;https://invisible-island.net/ncurses/man/curs_attr.3x.html&gt;), though many of them are not supported by prevalent terminals:</p> <p><b>standout</b>, <b>underline</b>, <b>reverse</b>, <b>blink</b>, <b>dim</b>, <b>bold</b></p><p>Example:</p> 
<pre>color alert = red blink
</pre>
<p><b>color background = COLOR</b> - Set the default background color.</p>
<p><b>color title = COLOR[,ATTRIBUTE]...</b> - Set the text color and attributes for the title row, which displays the page names.</p>
<p><b>color title-bold = COLOR[,ATTRIBUTE]...</b> - Like <b>title</b>, but refers to emphasized parts of the title row, i.e. the hot keys for switching to a specific page.</p>
<p><b>color line = COLOR</b> - Set the color of the line on the second row.</p>
<p><b>color line-flags = COLOR[,ATTRIBUTE]...</b> - Set the text color used to indicate mpd flags on the second row.</p>
<p><b>color list = COLOR[,ATTRIBUTE]...</b> - Set the text color in the main area of ncmpc.</p>
<p><b>color list-bold = COLOR[,ATTRIBUTE]...</b> - Set the bold text color in the main area of ncmpc.</p>
<p><b>color browser-directory = COLOR[,ATTRIBUTE]...</b> - Set the text color used to display directories in the browser window.</p>
<p><b>color browser-playlist = COLOR[,ATTRIBUTE]...</b> - Set the text color used to display playlists in the browser window.</p>
<p><b>color progressbar = COLOR[,ATTRIBUTE]...</b> - Set the color of the progress indicator.</p>
<p><b>color progressbar-background = COLOR[,ATTRIBUTE]...</b> - Set the color of the progress indicator background.</p>
<p><b>color status-state = COLOR[,ATTRIBUTE]...</b> - Set the text color used to display mpd status in the status window.</p>
<p><b>color status-song = COLOR[,ATTRIBUTE]...</b> - Set the text color used to display song names in the status window.</p>
<p><b>color status-time = COLOR[,ATTRIBUTE]...</b> - Set the text color used to display time the status window.</p>
<p><b>color alert = COLOR[,ATTRIBUTE]...</b> - Set the text color used to display alerts in the status window.</p>
<p><b>color input = COLOR[,ATTRIBUTE]...</b> - Set the text color of text input controls.</p>
<p><b>colordef COLOR = R, G, B</b> - Redefine any of the base colors. The RGB values must be integer values between 0 and 1000. <i>Note</i>: Only some terminals allow redefinitions of colors!</p> <h2>KEYS</h2>
<p>When ncmpc starts it tries to read user-defined key bindings from the <b>$XDG_CONFIG_HOME/ncmpc/keys</b> (usually <b>~/.config/ncmpc/keys</b>) file. If no user-defined key bindings are found then ncmpc tries to load the global key bindings from <b>$SYSCONFDIR/ncmpc/keys</b> (the actual path is displayed on the help screen).</p>
<p>You can view ncmpc's key bindings by pressing '1' (help) when ncmpc is running. To edit key bindings press 'K' and use the key editor in ncmpc.</p> <h2>SONG FORMAT</h2>
<p>Format of song display for status and the list window. The metadata delimiters are: <b>%artist%</b>, <b>%albumartist%</b>, <b>%composer%</b>, <b>%performer%</b>, <b>%title%</b>, <b>%album%</b>, <b>%shortalbum%</b>, <b>%track%</b>, <b>%disc</b>, <b>%genre%</b>, <b>%name%</b>, <b>%time%</b>, <b>%date%</b>, <b>%file%</b>, <b>%shortfile%</b>.</p>
<p>The <b>[]</b> operators are used to group output such that if none of the metadata delimiters between <b>[</b> and <b>]</b> are matched, then none of the characters between <b>[</b> and <b>]</b> are output; literal text is always output. <b>&amp;</b> and <b>|</b> are logical operators for <i>and</i> and <i>or</i>. <b>#</b> is used to escape characters.</p>
<p>Some useful examples for format are:</p> 
<pre>&quot;%file%&quot;
</pre>
<p>and:</p> 
<pre>&quot;[[%artist% - ]%title%]|%file%&quot;
</pre>
<p>Another one is:</p> 
<pre>&quot;[%artist%|(artist n/a)] - [%title%|(title n/a)]&quot;
</pre>
<h2>TABLES</h2>
<p>As an experimental feature, the queue can be displayed as a table. Beware, this feature is really experimental, and future versions may do incompatible changes.</p>
<p>To configure this, add columns to the configuration file, e.g.:</p> 
<pre>song-table-column = &quot;Artist&quot; &quot;%artist%|%name%|%file%&quot; min=20 fraction=2
song-table-column = &quot;Title&quot; &quot;%title%&quot; min=20 fraction=2
song-table-column = &quot;Album&quot; &quot;%album%&quot; min=10 fraction=1
song-table-column = &quot;Time&quot; &quot;%time%&quot; min=8 fraction=0
</pre>
<p>Each column has a caption, a format string specifying what is being displayed, a minimum width (in terminal cells) and a fraction specifying how much of excess width will be assigned to this column.</p>
<p>In the above example, the &quot;Time&quot; column will have a fixed width of 8 because <b>fraction=0</b>.</p> <h2>CHAT PROTOCOL</h2>
<p>If ncmpc has been compiled with &quot;chat&quot; support, it uses the client-to-client protocol available in MPD 0.17 or higher to communicate with other clients. In order to receive messages it subscribes to the channel with the name &quot;chat&quot;, and displays any message sent there as-is. When the user enters a message, it is first with the prefix specified by the <b>chat-prefix</b> option (or the default prefix), and then sent to the &quot;chat&quot; channel for others to read.</p> <h2>BUGS</h2>
<p>Report bugs on &lt;https://github.com/MusicPlayerDaemon/ncmpc/issues&gt;</p>
<p>Note ---</p>
<p>Since MPD uses UTF-8, ncmpc needs to convert characters to the charset used by the local system. If you get character conversion errors when your running ncmpc you probably need to set up your locale. This is done by setting any of the <b>LC_CTYPE</b>, <b>LANG</b> or <b>LC_ALL</b> environment variables (<b>LC_CTYPE</b> only affects character handling).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mpd/">mpd</a>(1)</b>, <b><a href="/docs/linux/man/1-mpc/">mpc</a>(1)</b>, <b><a href="/docs/linux/man/5-locale/">locale</a>(5)</b>, <b><a href="/docs/linux/man/7-locale/">locale</a>(7)</b></p> <h2>Author</h2>
<p>Max Kellermann</p> <h2>Copyright</h2>
<p>Copyright 2004-2021 The Music Player Daemon Project</p>
