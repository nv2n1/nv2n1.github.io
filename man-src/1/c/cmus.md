---
title: "cmus(1)"
name: "cmus"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cmus/"
description: "cmus – C* Music Player"
---

<p>cmus – C* Music Player</p> <h2>SYNOPSIS</h2>
<pre><code>cmus [options]</code></pre><h2>DESCRIPTION</h2>
<p>cmus is a lightweight ncurses music player. It supports various output methods by using dynamically-loaded output plugins. cmus has configurable keybindings and can be controlled externally using <b>cmus-remote</b>(1).</p> <h2>OPTIONS</h2>
<p>--listen ADDR</p>
<p>Listen on ADDR (UNIX socket) instead of <i>$CMUS_SOCKET</i> or <i>$XDG_RUNTIME_DIR/cmus-socket</i>. ADDR must be a UNIX socket or host[:port].</p>

<p><b>WARNING</b>: Using host[:port] is insecure even with a password! It may be on a LAN if you want multiple users to be able to control cmus. Never expose cmus to the internet.</p>

<p>NOTE: Don't use this option to run multiple instances as the same user. Doing so would corrupt the track metadata cache.</p>
<p>--plugins</p>
<p>List available plugins and exit.</p>
<p>--show-cursor</p>
<p>Always display the cursor. This is useful for screen readers.</p>
<p>--help</p>
<p>Display usage information and exit.</p>
<p>--version</p>
<p>Display version information and exit.</p> <h2>VIEWS</h2>
<p>There are 7 views in cmus. Press keys 1-7 to change active view.</p>
<p>Library view (1)</p>
<p>Displays all tracks in the <b>library</b>. Tracks are sorted and displayed in a tree grouped by artist/album. Artist sorting is done alphabetically. Albums are sorted by year.</p>
<p>Sorted library view (2)</p>
<p>Displays the same content as view 1, but as a simple list automatically sorted by user criteria.</p>
<p>Playlist view (3)</p>
<p>Displays editable playlists with optional sorting.</p>
<p>Play Queue view (4)</p>
<p>Displays upcoming tracks. These tracks are played before anything else (i.e. the playlist or library). Once the queue is empty, playback will resume from the last position in the library.</p>
<p>Browser (5)</p>
<p>Displays the directory browser. In this view, music from the filesystem can be added to the library, active playlist, or queue.</p>
<p>Filters view (6)</p>
<p>Lists user-defined filters.</p>
<p>Settings view (7)</p>
<p>Lists keybindings, unbound commands and options. Remove bindings with <b>D</b> or <b>del</b>, change bindings and variables with <b>enter</b>, and toggle variables with <b>space</b>.</p> <h2>COMMAND LINE</h2>
<p>Everything in cmus is implemented as commands which can be typed at the command line or bound to a key. To enter command mode type <b>:</b>. To execute a command, press <b>ENTER</b>, and to cancel, press <b>ESC</b> or <b>CTRL-C</b>. Use up/down arrows to browse the command history. Use <b>TAB</b> to complete commands and parameters. You don't need to type the full command name if it is unambiguous (no other commands starting with the same characters).</p>
<p>Examples:</p>
 <pre># add files, short for ':add ~/music'
:a ~/music
# change output plugin
:set output_plugin=oss
# start playing
# you could just press 'x' which is the default
# binding for this command
:player-play
# clear current view (library, playlist or play queue)
:clear</pre> <h2>SEARCHING</h2>
<p>Search mode works like the command mode. To enter search mode, press <b>/</b> and type the query then press <b>ENTER</b>. Press <b>n</b> to move to the next result or <b>N</b> for the previous one. Type <b>?</b> to search backwards.</p>
<p>In views 1-4 the query is matched against the artist, album and title tags. Type <b>//WORDS</b> or <b>??WORDS</b> to search only artists/albums in view 1 and only titles in views 2-4. If the file doesn't have tags, words are compared to the filename excluding the path.</p>
<p>Searching also works in views 5-7.</p> <h2>PLAYLIST EDITING</h2> <h3>Selecting Tracks</h3>
<p>Editing commands affect the currently marked tracks. If there are no marked tracks, the currently selected track (or selected artist/album in view 1) is used.</p>
<p>To mark the selected track, press <b>SPACE</b>. Marked tracks appear with a gray background. You can only mark tracks in the list views (2-4).</p> <h3>Copying Tracks Between Views</h3>
<p>You can copy marked or selected tracks in views 1-5.</p>
<dl> 
<dt><b>a</b></dt> 
<dd>copy tracks to the library (1-2)</dd> 
<dt><b>y</b></dt> 
<dd>copy tracks to the marked playlist (3)</dd> 
<dt><b>e</b></dt> 
<dd>append tracks to the play queue (4)</dd> 
<dt><b>E</b></dt> 
<dd>prepend tracks to the play queue (4)</dd>
</dl> <h3>Moving Tracks</h3>
<p>In views 2-4, tracks can be moved within the list. Note that moving is disabled if the view is auto-sorted (see <b>lib_sort</b> and <b>pl_sort</b> options).</p>
<p>Pressing <b>p</b> moves marked tracks to the position immediately after the selected track. <b>P</b> moves them to the position immediately before the selected track. If there are no marked tracks, the selected track is moved down (<b>p</b>) or up (<b>P</b>).</p>
<p>Note that changing active filters in view 2 reloads it, losing any changes made to the track order.</p> <h3>Removing Tracks</h3>
<p>Press <b>D</b> or <b>delete</b> to remove the marked or selected tracks in the current view (1-4). The tracks will be removed immediately from the view without asking for confirmation. In the browser and filters views, the same keys are used to remove a file or filter after asking for confirmation.</p> <h2>STATUS LINE</h2>
<p>The right hand side of the status line (second row from the bottom, black text on a grey background) consists of the following fields:</p>

<pre>aaa_mode &amp; play_sorted &amp; play_library | volume | continue follow repeat shuffle</pre>
<p>NOTE: <b>aaa_mode</b> and <b>play_sorted</b> will be only displayed if <b>play_library</b> is <b>true</b> because these are meaningless when playing the playlists (view 3).</p>
<p>Pressing <b>m</b>, <b>o</b>, <b>M</b>, <b>C</b>, <b>r</b> and <b>s</b> should make it easier to understand what these fields mean.</p>
<p>See the CONFIGURATION OPTIONS section for more information about these options.</p> <h2>KEYBINDINGS</h2>
<p>Here's list of default keybindings. To change them, see the <b>unbind</b> and <b>bind</b> commands in the COMMANDS section.</p> <h3>Common: Playback</h3>
<pre>b                           player-next
c                           player-pause
x                           player-play
z                           player-prev
v                           player-stop
B                           player-next-album
Z                           player-prev-album
]                           vol +0 +1%
[                           vol +1% +0
+                           vol +10%
=                           vol +10%
}                           vol -0 -1%
{                           vol -1% -0
-                           vol -10%
,                           seek -1m
.                           seek +1m
h                           seek -5
l                           seek +5
left                        seek -5
right                       seek +5
mlb_click_bar               player-pause
mlb_click_bar_right         player-pause
mouse_scroll_up_bar         seek +5
mouse_scroll_down_bar       seek -5
mouse_scroll_up_bar_right   vol +1%
mouse_scroll_down_bar_right vol -1%</pre> <h3>Common: Setting Toggles</h3>
<pre>m                       toggle aaa_mode
C                       toggle continue
M                       toggle play_library
o                       toggle play_sorted
r                       toggle repeat
^R                      toggle repeat_current
t                       toggle show_remaining_time
s                       toggle shuffle
f                       toggle follow</pre> <h3>Common: Commands</h3>
<pre>q                       quit -i
^C                      echo Type :quit&lt;enter&gt; to exit cmus.
I                       echo {}
!                       push shell&lt;space&gt;</pre> <h3>Common: View/Window Navigation</h3>
<pre>1                       view tree
2                       view sorted
3                       view playlist
4                       view queue
5                       view browser
6                       view filters
7                       view settings
mouse_scroll_up_title   left-view
mouse_scroll_down_title right-view
tab                     win-next
^L                      refresh</pre> <h3>Common: Navigation</h3>
<pre>^Y                      win-scroll-up
^E                      win-scroll-down
^B                      win-page-up
^F                      win-page-down
^U                      win-half-page-up
^D                      win-half-page-down
k                       win-up
j                       win-down
g                       win-top
G                       win-bottom
up                      win-up
down                    win-down
home                    win-top
end                     win-bottom
page_up                 win-page-up
page_down               win-page-down
mouse_scroll_up         win-up
mouse_scroll_down       win-down</pre> <h3>Common: Selection</h3>
<pre>i                       win-sel-cur
enter                   win-activate
mlb_click_selected      win-activate
space                   win-toggle
D                       win-remove
delete                  win-remove
p                       win-mv-after
P                       win-mv-before
E                       win-add-Q
a                       win-add-l
y                       win-add-p
e                       win-add-q
u                       update-cache
U                       win-update-cache</pre> <h3>Common: Filters</h3>
<pre>/                       search-start
?                       search-b-start
n                       search-next
N                       search-prev
F                       push filter&lt;space&gt;
L                       push live-filter&lt;space&gt;</pre> <h3>File Browser</h3>
<pre>space                   win-activate
backspace               browser-up
i                       toggle show_hidden
u                       win-update</pre> <h2>LIBRARY VIEW SORTING</h2>
<p>The library view (the tree-like one; not the sorted library view, which is configured with lib_sort - see <i>CONFIGURATION OPTIONS</i>), is sorted automatically using tags from the audio files.</p>
<p>Note: Albums which feature various artists (e.g. samplers or compilations) are treated specially. If an album artist tag or the ID3v2 <b>TPE2</b> frame is set, it will be used instead of the real artist name. Otherwise, cmus determines if the album is a compilation (if <b>albumartist</b> or <b>artist</b> are set to <b>Various Artists</b>, <b>Various</b>, <b>VA</b>, or <b>V/A</b>; or if <b>compilation</b> or <b>partofacompilation</b> are set to a truthy value; or if the ID3v2 <b>TCMP</b> frame is set). If so, the artist is named <b>&lt;Various Artists&gt;</b>.</p>
<p>Note: If the filename is a URL, the artist/album tags are set to <b>&lt;Stream&gt;</b>. If it is a file, cmus sets the artist and/or album tags to <b>&lt;No Name&gt;</b> if they are not already set. These names will be treated the same way as other names for sorting.</p>
<p>In general, three levels of sorting are used in the library view: the artist name, then the album, and finally the track itself.</p>
<p>First, cmus sorts alphanumerically by the value of the artist tag. If a special sorting tag is available, its value will be used instead.</p>
<p>Next, cmus sorts by the album. Tracks are grouped by the album name, and the groups are sorted by the date of the first track, then alphanumerically by the name of the album. If the date header is not set, the album will be placed on top of the list.</p>
<p>Finally, each album is sorted by the track <b>discnumber</b>, <b>tracknumber</b>, then filename (not the track name).</p> <h2>COMMANDS</h2>
<p>This section describes cmus' commands, which can be bound to keys and mouse events, put in configuration files, executed in command mode, or passed to cmus-remote.</p>
<p>Optional parameters are in [brackets], required parameters in &lt;angle brackets&gt; and default key bindings are (parenthesized).</p>
<p>add [-l] [-p] [-q] [-Q] &lt;file|dir|url|playlist&gt;</p>
<p>Adds file/dir/url/playlist to the specified view or the current view.</p><dl> 
<dt>-l</dt> 
<dd>add to library</dd> 
<dt>-p</dt> 
<dd>add to playlist</dd> 
<dt>-q</dt> 
<dd>add play queue</dd> 
<dt>-Q</dt> 
<dd>prepend to play queue</dd>
</dl> 
<p>Supported files are based on the loaded input plugins.</p>

<p>Supported URLs: Shoutcast (<i>http://</i>...), CDDA (<i>cdda://</i>...).</p>

<p>Supported playlist types: plain, .m3u, .pls.</p>
<p>bind [-f] &lt;context&gt; &lt;key&gt; &lt;command&gt;</p>
<p>Adds a key binding.</p><dl> 
<dt>-f</dt> 
<dd>overwrite existing binding</dd>
</dl> 
<p>Valid contexts: common (i.e. all views), library (1-2), playlist (3), queue (4), browser (5), filters (6)</p>

<p>There's one context for each view. Common is a special context on which bound keys work in every view.</p>

<p>You can override specific keys in common context for a view. For example <b>i</b> selects the current track in views 1-3 but in browser it is overridden to toggle showing of hidden files.</p>

<p>When setting custom bindings in <i>$XDG_CONFIG_HOME/cmus/rc</i>, it is recommended to use the -f option, or else bind may fail due to an existing binding in the autosave or system-level config files.</p>

<p>Hint: You can press <b>tab</b> from command mode to expand contexts, keys, and commands.</p>
<p>browser-up (<b>backspace</b>)</p>
<p>Navigates the browser view to the parent directory (5). This command only makes sense to be bound to the <b>browser</b> key context although it's possible to use this even if browser view is not active.</p>
<p>cd [directory]</p>
<p>Changes the current working directory. Also changes the directory displayed in the browser view.</p>
<p>clear [-l] [-p] [-q]</p>
<p>Removes all tracks from a single view.</p><dl> 
<dt>-l</dt> 
<dd>clear library</dd> 
<dt>-p</dt> 
<dd>clear playlist</dd> 
<dt>-q</dt> 
<dd>clear play queue</dd>
</dl> 
<p>If a view is not specified, the current view is used.</p>
<p>colorscheme &lt;name&gt;</p>
<p>Changes the color scheme. Color schemes are found in <i>/usr/share/cmus/</i> or <i>$XDG_CONFIG_HOME/cmus/</i> and have the extension <b>.theme</b>.</p>
<p>echo &lt;arg&gt;...</p>
<p>Displays the arguments on the command line.</p>

<p><b>{}</b> it is replaced with file name of the first selected track.</p>
<p>factivate &lt;user-defined-filter&gt;...</p>
<p>Selects and activates the given user defined filters (displayed in the filters view). Filter names are separated by spaces. This command is mostly useful when bound to a key to change active filters quickly. If no arguments are provided, all filters are deactivated.</p>

<p>Prefix a filter name with <b>!</b> to negate it.</p>
<p>filter &lt;filter-expression&gt;</p>
<p>Temporarily filters a library view. The filter is not saved (use <b>fset</b> and <b>factivate</b> for that).</p>
<p>fset &lt;name&gt;=&lt;filter-expression&gt;</p>
<p>Defines or replaces an existing filter and adds it to the filters view (6).</p>
<p>help</p>
<p>Shows information about help files.</p>
<p>invert</p>
<p>Inverts the marking of tracks in playlist and queue views. See <b>mark</b> and <b>unmark</b>.</p>
<p>live-filter &lt;simple-filter-expression|short-filter-expression&gt;</p>
<p>Like filter, but uses simple filters and shows a preview as you type. It persists even after leaving command mode.</p>
<p>load [-l] &lt;playlist&gt;</p>
<p>Loads a playlist to a view.</p><dl> 
<dt>-l</dt> 
<dd>load to library views</dd>
</dl> 
<p>If a view is not specified, the current view is used, which must be 1-2.</p>
<p>lqueue [NUM]</p>
<p>Queues NUM (default 1) random albums from the library. Also see <b>tqueue</b>.</p>
<p>mark &lt;filter-expression&gt;</p>
<p>Marks tracks in playlist and queue view using a filter expression.</p>
<p>mute</p>
<p>Toggles mute for the sound output.</p>
<p>pl-create &lt;name&gt;</p>
<p>Creates a new playlist.</p>
<p>pl-delete [-a] &lt;name&gt;</p>
<p>Deletes the playlist with the given name.</p>

<p>-a</p><p>Deletes all playlists</p> <p>pl-export &lt;filename&gt;</p>
<p>Exports the currently selected playlist. The file will be overwritten if it exists.</p>
<p>pl-import [filename]</p>
<p>Imports a playlist into the playlist view. The argument can be omitted in the file browser view.</p>
<p>pl-rename &lt;name&gt;</p>
<p>Renames the selected playlist.</p>
<p>player-next (<b>b</b>)</p>
<p>Skips to the next track.</p>
<p>player-next-album (<b>B</b>)</p>
<p>Skips to the next album. If <b>shuffle</b>=<i>tracks</i> or a playlist is active, skips to the next track.</p>
<p>player-pause (<b>c</b>)</p>
<p>Toggles pause.</p>
<p>player-pause-playback</p>
<p>Pauses if currently playing.</p>
<p>player-play [filename] (<b>x</b>)</p>
<p>Plays the given track, or, if none is specified, [re]plays the current track from the beginning.</p>
<p>player-prev (<b>z</b>)</p>
<p>Skips to the previous track.</p>
<p>player-prev-album (<b>Z</b>)</p>
<p>Skips to the previous album. If <b>shuffle</b>=<i>tracks</i> or a playlist is active, skips to the previous track.</p>
<p>player-stop (<b>v</b>)</p>
<p>Stops playback.</p>
<p>prev-view</p>
<p>Goes to the previously used view.</p>
<p>left-view [-n]</p>
<p>Goes to the to view to the left of current one (e.g. view 4 -&gt; view 3)</p><dl> 
<dt>-n</dt> 
<dd>no cycle back to end when reaching the first view</dd>
</dl> <p>right-view [-n]</p>
<p>Goes to view to the right of current one (e.g. view 3 -&gt; view 4).</p><dl> 
<dt>-n</dt> 
<dd>no cycle back to start when reaching the last view</dd>
</dl> <p>push [text]</p>
<p>Enters command mode with the command line pre-set to text. Example:</p>
 <p>bind common w push filter artist=</p> 
<p>Text can contain spaces, which will be used as-is (e.g. trailing spaces will be preserved). If no text is given, it defaults to a blank command line.</p>

<p>This command can only be used from a keybinding.</p>
<p>pwd</p>
<p>Prints the current working directory.</p>
<p>quit [-i] (<b>q</b>, <b>:wq</b>)</p>
<p>Exits cmus.</p><dl> 
<dt>-i</dt> 
<dd>ask before exiting</dd>
</dl> <p>raise-vte</p>
<p>Raises the virtual terminal emulator window. Only works within a X session.</p>
<p>rand</p>
<p>Randomizes (shuffles) the tracks in the library, playlist or queue view.</p>
<p>refresh (<b>^L</b>)</p>
<p>Redraws the terminal window.</p>
<p>reshuffle</p>
<p>Reshuffles the shuffle lists for both library and playlist views.</p>
<p>run &lt;command&gt;</p>
<p>Runs a command for the marked tracks OR the selected one if none marked.</p>

<p>By default file names are appended to the command. If the command contains <b>{}</b> it is replaced with list of filenames.</p>

<p>Note: In view 1 you can run a command for all files in the selected album or artist.</p>
<p>save [-e] [-l] [-L] [-p] [-q] [file] (<b>:w</b>)</p>
<p>Saves the contents of a view to a playlist file. In extended mode (-e), also saves track metadata.</p><dl> 
<dt>-l</dt> 
<dd>save library views</dd> 
<dt>-L</dt> 
<dd>save filtered library views</dd> 
<dt>-p</dt> 
<dd>save playlist view</dd> 
<dt>-q</dt> 
<dd>save queue view</dd>
</dl> 
<p>If no view is specified, the current one is used.</p>

<p>If no filename given the old filename is used. &quot;-&quot; outputs to stdout (works only remotely).</p>
<p>search-b-start</p>
<p>Enters backwards search mode. Cannot be used directly from command mode.</p>

<p>See <b>search-start</b>.</p>
<p>search-next (<b>n</b>)</p>
<p>If there is an active search, goes to the next match in the current view. See <b>SEARCHING</b> above.</p>
<p>search-prev (<b>N</b>)</p>
<p>If there is an active search, goes to the previous match in the current view. See <b>SEARCHING</b> above.</p>
<p>search-start</p>
<p>Enters search mode. Cannot be used directly from command mode.</p>

<p>This is similar to live-filter, except it is temporary and only selects the current match rather than filtering the entire view.</p>
<p>seek [+-](&lt;num&gt;[mh] | [HH:]MM:SS)</p>
<p>Seeks to an absolute or relative position, which can be given in seconds, minutes (m), hours (h) or HH:MM:SS format where HH: is optional.</p>

<p>Seek 1 minute backward</p><p>:seek -1m</p> 
<p>Seek 5 seconds forward</p><p>:seek +5</p> 
<p>Seek to absolute position 1h</p><p>:seek 1h</p> 
<p>Seek 90 seconds forward</p><p>:seek +1:30</p> <p>set &lt;option&gt;=&lt;value&gt;</p>
<p>Sets the value of an option. See <b>OPTIONS</b>.</p>
<p>set &lt;option&gt;</p>
<p>Display option value. Vim compatible <b>set &lt;option&gt;?</b> is also supported.</p>
<p>shell &lt;command&gt;</p>
<p>Executes a command via /bin/sh -c.</p>
<p>showbind &lt;context&gt; &lt;key&gt;</p>
<p>Shows a key binding.</p>
<p>source &lt;filename&gt;</p>
<p>Reads and executes commands from &lt;filename&gt;.</p>
<p>toggle &lt;option&gt;</p>
<p>Toggles the value of a toggle-able option (all booleans and the options <b>shuffle</b>, <b>aaa_mode</b>, and <b>replaygain</b>).</p>
<p>tqueue [NUM]</p>
<p>Queues NUM (default 1) random tracks from the library. See also <b>lqueue</b>.</p>
<p>unbind [-f] &lt;context&gt; &lt;key&gt;</p>
<p>Removes a key binding. Use tab to cycle through bound keys.</p>

<p>-f</p><p>Don't throw an error if the binding is not known</p> <p>unmark</p>
<p>Unmarks all tracks (see <b>mark</b>).</p>
<p>update-cache [-f]</p>
<p>Updates the track metadata cache ($XDG_CONFIG_HOME/cmus/cache). By default, only deletions or files with a changed modification time are updated.</p>

<p>-f</p><p>Update all files. Same as quit, rm -f $XDG_CONFIG_HOME/cmus/cache, start cmus.</p> <p>version</p>
<p>Prints the version information.</p>
<p>view &lt;name or 1-7&gt;</p>
<p>Changes the active view.</p>

<p>Do not use this in <i>$XDG_CONFIG_HOME/cmus/rc</i> to change the starting view. Set the <b>start_view</b> option instead.</p>
<p>vol [+-]NUM[%] [[+-]NUM[%]]</p>
<p>Changes the volume.</p>

<p>If a single argument is provided, both channels are changed. Otherwise, the first/second values are for the left/right channels respectively.</p>

<p>To increase or decrease volume prefix the value with <b>-</b> or <b>+</b>, otherwise value is treated as absolute volume.</p>

<p>Both absolute and relative values can be given as percentage units (suffixed with <b>%</b>) or as internal values (hardware may have volume in range 0-31 for example).</p>
<p>w</p>
<p>See <b>quit</b>. Intended for use while in command mode.</p>
<p>win-activate (<b>enter</b>)</p>
<p>In views, 1-3 plays the selected track. In view 5 starts, the selected file or changes to the selected directory. In view 6, activates the selected filters. In settings view (7), changes a binding or variable.</p>
<p>win-add-l [-n] (<b>a</b>)</p>
<p>Adds the currently marked or selected track(s) (views 3-4), or the currently selected file/directory (view 5), to the library.</p>

<p>Analogous to <b>:add -l</b></p>

<p>-n</p><p>Don't move the selection to the next item.</p> <p>win-add-p [-n] (<b>y</b>)</p>
<p>Adds the currently marked or selected track(s) (views 1-2, 4), or the currently selected file or directory (view 5), to the marked playlist.</p>

<p>Analogous to <b>:add -p</b></p>

<p>-n</p><p>Don't move the selection to the next item.</p> <p>win-add-Q [-n] (<b>E</b>)</p>
<p>Prepends the currently marked or selected track(s) (views 1-3), or the currently selected file or directory (view 5), to the play queue.</p>

<p>Analogous to <b>:add -Q</b></p>

<p>-n</p><p>Don't move the selection to the next item.</p> <p>win-add-q [-n] (<b>e</b>)</p>
<p>Adds the currently marked or selected track(s) (views 1-3), or the currently selected file or directory (view 5), to the play queue.</p>

<p>Analogous to <b>:add -q</b></p>

<p>-n</p><p>Don't move the selection to the next item.</p> <p>win-bottom (<b>G</b>, <b>end</b>)</p>
<p>Goes to bottom of the current window.</p>
<p>win-down [NUM] (<b>j</b>, <b>down</b>)</p>
<p>Goes down NUM (default 1) rows in the current window.</p>
<p>win-half-page-down (<b>^D</b>)</p>
<p>Goes down half a page in the current window.</p>
<p>win-half-page-up (<b>^U</b>)</p>
<p>Goes up half a page in the current window.</p>
<p>win-mv-after (<b>p</b>)</p>
<p>Moves the marked tracks below the selected track. If no tracks are selected, selects the previous track. If no tracks are marked, moves the selected track up by one. This command works in the playlist and queue views.</p>
<p>win-mv-before (<b>P</b>)</p>
<p>Moves the marked tracks above the selected track. If no tracks are selected, selects the previous track. If no tracks are marked, moves the selected track down by one. This command works in the playlist and queue views.</p>
<p>win-next (<b>tab</b>)</p>
<p>Activates the next window (i.e. tree/list). Only relevant in view 1.</p>
<p>win-page-bottom</p>
<p>Goes to the bottom of the visible part of the current window.</p>
<p>win-page-down (<b>^F</b>, <b>page_down</b>)</p>
<p>Goes to down one page in the current window.</p>
<p>win-page-middle</p>
<p>Goes to the middle of the visible part of the current window.</p>
<p>win-page-top</p>
<p>Goes to the top of the visible part of the current window.</p>
<p>win-page-up (<b>^B</b>, <b>page_up</b>)</p>
<p>Goes up one page in the current window.</p>
<p>win-remove (<b>D</b>, <b>delete</b>)</p>
<p>Removes the selected entry. For tracks, no confirmation is required. For playlists (view 3), files (view 5), filters (view 6) and bindings (view 7) user must confirm the action.</p>
<p>win-scroll-down (<b>^E</b>)</p>
<p>Scrolls the current window one row downwards.</p>
<p>win-scroll-up (<b>^Y</b>)</p>
<p>Scrolls the current window one row upwards.</p>
<p>win-sel-cur (<b>i</b>)</p>
<p>Selects the current track (position in library or playlist, not necessarily same as the currently playing track). Works only in views 1-3, does nothing in other views.</p>
<p>win-toggle (<b>space</b>)</p>
<p>Expands albums in library view (1), marks tracks in views 2-4, sets the marked playlist in view 3, toggles selection of a filter in view 6, or toggles a variable's value in view 7.</p>
<p>win-top (<b>g</b>, <b>home</b>)</p>
<p>Goes to top of the current window.</p>
<p>win-up [NUM] (<b>k</b>, <b>up</b>)</p>
<p>Goes up NUM (default 1) rows in the current window.</p>
<p>win-update (<b>u</b>)</p>
<p>Checks the modification time of the files in the library, and updates metadata for changed files. Removes non-existent files from the library.</p>

<p>Reloads contents of directory in the browser view.</p>

<p>Only works in views 1-2 and 5, does nothing in other views.</p>
<p>win-update-cache [-f]</p>
<p>Same as <b>update-cache</b>, but only for marked / selected tracks. Only works in views 1-2, does nothing in other views.</p>
<p>wq</p>
<p>See <b>quit</b>. Intended for use from command mode.</p> <h2>CONFIGURATION OPTIONS</h2>
<p>This section describes configuration options used by cmus.</p>
<p>These options can be changed using the <b>set</b> and <b>toggle</b> commands. Default values are (parenthesized), and the possible values are in [brackets].</p>
<p>auto_expand_albums_follow, auto_expand_albums_search, auto_expand_albums_selcur (true)</p>
<p>Always expand an artist and select the album when following the currently played track or performing actions such as &quot;search&quot; or &quot;go to current track&quot;. This option is tightly coupled to the show_all_tracks option. Any &quot;auto_expand_albums_* = false&quot; implies &quot;show_all_tracks = true&quot;.</p>
<p>auto_hide_playlists_panel (false)</p>
<p>Hide the left panel in playlist view. The panel will show as needed when activated with win-next (<b>tab</b>).</p>
<p>auto_reshuffle (true)</p>
<p>Reshuffle a playlist when the end of a shuffled list is reached.</p>
<p>aaa_mode (all) [all, artist, album]</p>
<p>Defines what tracks should be played in the library view. Not used in the other views.</p>

<p>For example, if set to <b>artist</b>, the player behaves like there were only the files of the currently playing artist in the library.</p>
<p>altformat_current [<i>Format String</i>]</p>
<p>Alternative format string for the line displaying currently playing track.</p>

<p>Note: If empty, <b>format_current</b> is used instead.</p>
<p>altformat_playlist [<i>Format String</i>]</p>
<p>Alternative format string for the list views (2-4).</p>

<p>Note: if empty, <b>format_playlist</b> is used instead.</p>
<p>altformat_title [<i>Format String</i>]</p>
<p>Alternative format string the for terminal title.</p>

<p>Note: not all terminals support changing window title.</p>

<p>Note: if empty, <b>format_title</b> is used instead.</p>
<p>altformat_trackwin [<i>Format String</i>]</p>
<p>Alternative format string for the tree view's (1) track window.</p>

<p>Note: if empty, <b>format_trackwin</b> is used instead.</p>
<p>block_key_paste (true)</p>
<p>Prevent accidental input by only accepting pasted text in the command line. Only works on terminals which support bracketed paste.</p>
<p>buffer_seconds (10) [1-300]</p>
<p>Size of the player buffer in seconds.</p>
<p>color_cmdline_bg (default) [<i>Color</i>]</p>
<p>Command line background color.</p>
<p>color_cmdline_fg (default) [<i>Color</i>]</p>
<p>Command line foreground color.</p>
<p>color_cmdline_attr (default) [<i>Attributes</i>]</p>
<p>Command line attributes.</p>
<p>color_error (lightred) [<i>Color</i>]</p>
<p>Color of error messages displayed on the command line.</p>
<p>color_info (lightyellow) [<i>Color</i>]</p>
<p>Color of informational messages displayed on the command line.</p>
<p>color_separator (blue) [<i>Color</i>]</p>
<p>Color of the separator line between windows in view (1).</p>
<p>color_statusline_bg (gray) [<i>Color</i>]</p>
<p>Status line background color.</p>
<p>color_statusline_fg (black) [<i>Color</i>]</p>
<p>Status line foreground color.</p>
<p>color_statusline_attr (default) [<i>Attributes</i>]</p>
<p>Status line attributes.</p>
<p>color_statusline_progress_bg (blue) [<i>Color</i>]</p>
<p>Status line background color of progress bar, when enabled.</p>
<p>color_statusline_progress_fg (white) [<i>Color</i>]</p>
<p>Status line foreground color of progress bar, when enabled.</p>
<p>color_statusline_progress_attr (default) [<i>Attributes</i>]</p>
<p>Status line attributes of progress bar, when enabled.</p>
<p>color_titleline_bg (blue) [<i>Color</i>]</p>
<p>Background color of the line displaying currently playing track.</p>
<p>color_titleline_fg (white) [<i>Color</i>]</p>
<p>Foreground color of the line displaying currently playing track.</p>
<p>color_titleline_attr (default) [<i>Attributes</i>]</p>
<p>Attributes of the line displaying currently playing track.</p>
<p>color_win_bg (default) [<i>Color</i>]</p>
<p>Window background color.</p>
<p>color_win_cur (lightyellow) [<i>Color</i>]</p>
<p>Color of currently playing track.</p>
<p>color_win_cur_attr (default) [<i>Attributes</i>]</p>
<p>Currently playing track attributes.</p>
<p>color_win_cur_sel_bg (blue) [<i>Color</i>]</p>
<p>Background color of the selected row which is also the currently playing track in active window.</p>
<p>color_win_cur_sel_fg (lightyellow) [<i>Color</i>]</p>
<p>Foreground color of the selected row which is also the currently playing track in active window.</p>
<p>color_win_cur_sel_attr (default) [<i>Attributes</i>]</p>
<p>Attributes of the selected row which is also the currently playing track in active window.</p>
<p>color_win_dir (lightblue) [<i>Color</i>]</p>
<p>Color of directories in browser.</p>
<p>color_win_fg (default) [<i>Color</i>]</p>
<p>Window foreground color.</p>
<p>color_win_attr (default) [<i>Attributes</i>]</p>
<p>Window attributes.</p>
<p>color_win_inactive_cur_sel_bg (gray) [<i>Color</i>]</p>
<p>Background color of the selected row which is also the currently playing track in inactive window.</p>
<p>color_win_inactive_cur_sel_fg (lightyellow) [<i>Color</i>]</p>
<p>Foreground color of the selected row which is also the currently playing track in inactive window.</p>
<p>color_win_inactive_cur_sel_attr (default) [<i>Attributes</i>]</p>
<p>Attributes of the selected row which is also the currently playing track in inactive window.</p>
<p>color_win_inactive_sel_bg (gray) [<i>Color</i>]</p>
<p>Background color of selected row in inactive window.</p>
<p>color_win_inactive_sel_fg (black) [<i>Color</i>]</p>
<p>Foreground color of selected row in inactive window.</p>
<p>color_win_inactive_sel_attr (default) [<i>Attributes</i>]</p>
<p>Attributes of selected row in inactive window.</p>
<p>color_win_sel_bg (blue) [<i>Color</i>]</p>
<p>Background color of selected row in active window.</p>
<p>color_win_sel_fg (white) [<i>Color</i>]</p>
<p>Foreground color of selected row in active window.</p>
<p>color_win_sel_attr (default) [<i>Attributes</i>]</p>
<p>Attributes of selected row in active window.</p>
<p>color_win_title_bg (blue) [<i>Color</i>]</p>
<p>Background color of window titles (topmost line of the screen).</p>
<p>color_win_title_fg (white) [<i>Color</i>]</p>
<p>Foreground color of window titles (topmost line of the screen).</p>
<p>color_win_title_attr (default) [<i>Attributes</i>]</p>
<p>Attributes of window titles (topmost line of the screen).</p>
<p>color_trackwin_album_bg (default) [<i>Color</i>]</p>
<p>Background color of the album row shown in the track window.</p>
<p>color_trackwin_album_fg (default) [<i>Color</i>]</p>
<p>Foreground color of the album row shown in the track window.</p>
<p>color_trackwin_album_attr (bold) [<i>Attributes</i>]</p>
<p>Attributes of the album row shown in the track window.</p>
<p>confirm_run (true)</p>
<p>Ask for confirmation before executing <b>:run</b></p>
<p>continue (true)</p>
<p>Continue playing after current track finishes.</p>
<p>continue_album (true)</p>
<p>Continue playing next album after current album finishes.</p>
<p>device (/dev/cdrom)</p>
<p>CDDA device file.</p>
<p>display_artist_sort_name (false)</p>
<p>If enabled, always displays artist names used for sorting instead of regular ones in tree view (e.g. &quot;Artist, The&quot; instead of &quot;The Artist&quot;), so that artists column looks alphabetically sorted.</p>
<p>follow (false)</p>
<p>If enabled, always select the currently playing track on track change.</p>
<p>format_clipped_text [<i>Plain String</i>]</p>
<p>String used to lead out any text that is cut off by field limits.</p>

<p>Note: <i>Format String</i> rules are not applied. A plain string such as &quot;...&quot; is expected.</p>
<p>format_current [<i>Format String</i>]</p>
<p>Format string for the line displaying currently playing track.</p>
<p>format_heading_album [<i>Format String</i>]</p>
<p>Format string for the track window heading line when an album is selected in the tree.</p>
<p>format_heading_artist [<i>Format String</i>]</p>
<p>Format string for the track window heading line when an artist is selected in the tree.</p>
<p>format_heading_playlist [<i>Format String</i>]</p>
<p>Format string for the heading line in the playlist view (3).</p>
<p>format_playlist [<i>Format String</i>]</p>
<p>Format string for the list views (2-4).</p>
<p>format_playlist_va [<i>Format String</i>]</p>
<p>Format string for the list views (2-4), if a track is assumed to be a part of compilation (see <i>LIBRARY VIEW SORTING</i> for details).</p>

<p>Note: If empty, <b>format_playlist</b> is used instead.</p>
<p>format_statusline [<i>Format String</i>]</p>
<p>Format string for status line.</p>
<p>format_title [<i>Format String</i>]</p>
<p>Format string for terminal title.</p>

<p>Note: Not all terminals support changing window title.</p>
<p>format_trackwin [<i>Format String</i>]</p>
<p>Format string for the tree view's (1) track window.</p>
<p>format_trackwin_album [<i>Format String</i>]</p>
<p>Format string for albums in tree view's (1) track window.</p>
<p>format_trackwin_va [<i>Format String</i>]</p>
<p>Format string for the tree view's (1) track window, if a track is assumed to be a part of compilation (see <i>LIBRARY VIEW SORTING</i> for details).</p>

<p>Note: If empty, <b>format_trackwin</b> is used instead.</p>
<p>format_treewin [<i>Format String</i>]</p>
<p>Format string for the tree view's (1) tree window.</p>
<p>format_treewin_artist [<i>Format String</i>]</p>
<p>Format string for artists in tree view's (1) tree window.</p>
<p>smart_artist_sort (true)</p>
<p>If enabled, makes the tree view sorting ignore &quot;The&quot; in front of artist names, preventing artists starting with &quot;The&quot; from clumping together. Real <i>artistsort</i> tags override this option, if present.</p>
<p>sort_albums_by_name (false)</p>
<p>In tree view (1), albums will be sorted by name rather than date.</p>
<p>id3_default_charset (ISO-8859-1)</p>
<p>Default character set to use for ID3v1 and broken ID3v2 tags.</p>

<p>Note: This is used only if the tag is not valid UTF-8.</p>
<p>icecast_default_charset (ISO-8859-1)</p>
<p>Default character set to use for non-UTF-8 icecast stream metadata.</p>

<p>Note: This is used only if the metadata is not valid UTF-8.</p>
<p>ignore_duplicates (false)</p>
<p>Ignore duplicates when adding tracks to the library. A track is a duplicate if it has a matching artist, album, disc number, track number, and track name.</p>
<p>lib_add_filter [<i>Filter</i>]</p>
<p>Apply filter when adding files to the library. See <b>FILTERS</b>.</p>
<p>lib_sort (artist album discnumber tracknumber title filename) [<i>Sort Keys</i>]</p>
<p>Sort keys for the sorted library view (2).</p>
<p>mouse (false)</p>
<p>Enable mouse support.</p>

<p>Note: Mouse wheel scrolling can lag if cmus is compiled with old version of ncurses.</p>
<p>mpris (true)</p>
<p>Enable MPRIS support. See <b>D-Bus Interface (MPRIS)</b></p>

<p>Note: This flag has no effect if cmus was compiled without MPRIS support.</p>
<p>output_plugin [roar, pulse, alsa, arts, oss, sndio, sun, coreaudio, aaudio]</p>
<p>Name of output plugin.</p>
<p>passwd [<i>password</i>]</p>
<p>Set the password for TCP/IP connections. Required if listening on host[:port]. No effect if listening on a UNIX socket. Used in conjunction with --listen.</p>
<p>pause_on_output_change (false)</p>
<p>Pauses playback when the audio output changes.</p>

<p>Supported output plugins: pulse, aaudio.</p>
<p>pl_env_vars</p>
<p>Comma separated list of environment variables to substitute when saving library/playlist files. The paths must be absolute to take effect. See <i>Library Environment Variables</i>.</p>

<p>Note: This option will not take full effect until cmus has been restarted.</p>
<p>pl_sort () [<i>Sort Keys</i>]</p>
<p>Sort keys for the playlist view (3). Empty value disables sorting and enables manually moving tracks.</p>
<p>play_library (true)</p>
<p>Play tracks from the library instead of playlist.</p>
<p>play_sorted (false)</p>
<p>Play tracks from the library in the sorted view (2) order instead of tree view (1) order. Used only when play_library is true.</p>
<p>progress_bar (line) [disabled, line, shuttle, color, color_shuttle]</p>
<p>Draw a bar in the status line showing current progression through a track.</p>
<p>repeat (false)</p>
<p>Repeat after all tracks played.</p>
<p>repeat_current (false)</p>
<p>Repeat current track forever.</p>
<p>replaygain (disabled) [track, album, track-preferred, album-preferred, smart]</p>
<p>Enable Replay Gain. The smart setting behaves like track-preferred when shuffle is on, or the queue is active, or when playing from a playlist. Otherwise, it behaves like album-preferred.</p>
<p>replaygain_limit (true)</p>
<p>Use replay gain limiting when clipping.</p>
<p>replaygain_preamp (0.0)</p>
<p>Replay gain preamplification in decibels.</p>
<p>resume (false)</p>
<p>Resume playback on startup.</p>
<p>rewind_offset (5) [-1-9999]</p>
<p>If the position of the current track is smaller than rewind_offset, player_prev jumps to the previous track. Otherwise, player_prev jumps to the beginning of the current track. If rewind_offset=-1, player_prev always jumps to the previous track.</p>
<p>scroll_offset (2) [0-9999]</p>
<p>Minimal number of screen lines to keep above and below the cursor.</p>
<p>search_resets_position (true)</p>
<p>Starts searches at the beginning of the current view rather than the current item.</p>
<p>show_all_tracks (true)</p>
<p>Display all tracks of the artist when the artist is selected in the tree view. This option is tightly coupled to the auto_expand_albums_\ options. &quot;show_all_tracks = false&quot; implies &quot;auto_expand_albums_* = true&quot;.</p>
<p>show_hidden (false)</p>
<p>Display hidden files in browser.</p>
<p>show_current_bitrate (false)</p>
<p>Display current bitrate in the status lines.</p>
<p>show_playback_position (true)</p>
<p>Display elapsed (or remaining) time in the status line. Can be disabled to e.g. not trigger tmux's activity monitor.</p>
<p>show_remaining_time (false)</p>
<p>Display remaining time instead of elapsed time.</p>
<p>shuffle (off) [off, tracks, albums]</p> <dl> 
<dt><b>off</b></dt> 
<dd>Play all tracks in order. See also <b>lib_sort</b> and <b>pl_sort</b>.</dd> 
<dt><b>tracks</b></dt> 
<dd>Play all tracks in the library or playlist in a shuffled order.</dd> 
<dt><b>albums</b></dt> 
<dd>Play each library album to completion before shuffling to the first track of another library album. In playlists this option falls back to <b>tracks</b> behaviour.</dd>
</dl> 
<p>Filters and <b>aaa_mode</b> can be used to limit the items available for play. Note that <b>shuffle</b>=<i>albums</i> will have no effect with <b>aaa_mode</b>=<i>album</i>.</p>
<p>skip_track_info (false)</p>
<p>Don't load metadata when adding tracks. Useful when using network file system and having huge amount of files. Tags can be loaded using 'update-cache' or 'win-update-cache' commands.</p>
<p>softvol (false)</p>
<p>Use software volume control.</p>

<p>Note: You should probably set this to false when using <b>ao</b> as <b>output_plugin</b> to output to wav files.</p>
<p>softvol_state (100 100)</p>
<p>Used to save left and right channel values for software volume control. Two integers in range 0..100 separated by a space. This option is not usually changed directly since <b>vol</b> command does same thing if <b>softvol</b> is true.</p>
<p>start_view (tree) [tree, sorted, playlist, queue, browser, filters, settings]</p>
<p>Specify the view that gets shown when cmus starts.</p>
<p>status_display_program () [command]</p>
<p>This command, if set, is run for every status change. It can be used to display currently playing track on desktop background or panel for example. See <i>/usr/share/doc/cmus/examples/cmus-status-display</i>.</p>
<p>stop_after_queue (false)</p>
<p>Stop playback when end of play queue is reached.</p>
<p>time_show_leading_zero (true)</p>
<p>Pad durations of less than 10 minutes with a leading 0.</p>
<p>tree_width_percent (33) [1-100]</p>
<p>Percentage of the window width to use for left pane.</p>
<p>tree_width_max (0) [0-9999]</p>
<p>Restrict the size calculated from tree_width_percent. 0 disables this option.</p>

<p>This affects the tree in the library view and the playlist list in the playlist view.</p>

<p>Note that this value will be further constrained by the window width and/or the minimum tree size.</p>

<p>For example, to set a fixed size of 60 columns:</p>
 <pre>set tree_width_percent=100
set tree_width_max=60</pre> 
<p>Or, to be 33% wide, but at most 60 columns</p>
 <pre>set tree_width_percent=33
set tree_width_max=60</pre> 
<p>Or, to always be 33% wide where possible (the default behavior):</p>
 <pre>set tree_width_percent=33
set tree_width_max=0</pre> <p>wrap_search (true)</p>
<p>Controls whether the search wraps around the end.</p> <h3>Colors</h3>
<p>Color is an integer in range -1..255.</p>
<p>The following color names are recognized:</p>
<p>Terminal's default color, -1</p>
<p>default</p>
<p>Fg &amp; bg, 0..7</p>
<p>black, red, green, yellow, blue, magenta, cyan, gray</p>
<p>Fg, 8..15</p>
<p>darkgray, lightred, lightgreen, lightyellow, lightblue, lightmagenta, lightcyan, white</p> <h3>Attributes</h3>
<p>Attributes is a set of names &quot;standout|bold&quot;:</p>
<p><i>default</i> does nothing, if you put it with other attributes the other attributes will be used.</p>
<p><i>standout</i> makes the text standout.</p>
<p><i>bold</i> makes the text bold.</p>
<p><i>reverse</i> reverses the text colors.</p>
<p><i>underline</i> underlines the text.</p>
<p><i>italic</i> makes the text italic (not supported on all ncurses versions).</p>
<p><i>blink</i> makes the text blink.</p> <h3>Format Strings</h3>
<p>Format strings control display of tracks in library, playlist and play queue views.</p>
<p>Note: <b>altformat_*</b> options are used when there are no tags available.</p>
<p>Special Keys:</p>

<p>%a %{artist}
<br/>
%A %{albumartist}
<br/>
%l %{album}
<br/>
%D %{discnumber}
<br/>
%T %{totaldiscs}
<br/>
%n %{tracknumber}
<br/>
%X %{play_count}
<br/>
%t %{title}
<br/>
%g %{genre}
<br/>
%c %{comment}
<br/>
%y %{date}
<br/>
%d %{duration}
<br/>
%f %{path}
<br/>
%F %{filename}
<br/> %{albumduration}
<br/> %{originaldate}
<br/> %{maxdate}
<br/> %{bpm}
<br/> %{bitrate}
<br/> %{codec}
<br/> %{codec_profile}
<br/> %{rg_track_gain}
<br/> %{rg_track_peak}
<br/> %{rg_album_gain}
<br/> %{rg_album_peak}
<br/> %{arranger}
<br/> %{composer}
<br/> %{conductor}
<br/> %{lyricist}
<br/> %{performer}
<br/> %{remixer}
<br/> %{label}
<br/> %{publisher}
<br/> %{work}
<br/> %{opus}
<br/> %{partnumber}
<br/> %{part}
<br/> %{subtitle}
<br/> %{media}
<br/>
%!</p><p>prior text is of lower importance and may be shortened if needed (use at most once)</p><p>%=</p><p>start align right (use at most once)</p><p>%%</p><p>literal <b>%</b></p><p>%?</p><p>literal <b>?</b></p> <p>You can use printf style formatting (width, alignment, padding). As an extension, the width can have a %-suffix, to specify a percentage of the terminal width. <br/> To see current value of an option type <b>:set option=&lt;TAB&gt;</b>.</p>
<p>Note: With %{bitrate}, you'll have to append the unit yourself, as mentioned in the example below.</p>
<p>You can use conditional operator <b>%{?CONDITION?A[?B]}</b>. CONDITION has the same syntax as <i>filters</i>, except for unsupported short and simple expressions and supported keys comparison (e.g. artist=albumartist). Its keys are:</p>
<p>format strings' special keys
<br/>
configuration options
<br/>
keyword <b>stream</b> [boolean] (returns true if track is a stream)
<br/>
keyword <b>va</b> [boolean] (returns true if track's album is compilation)</p><p>Else part can be skipped. A and B can contain string literals in <b>&quot;</b> or <b>'</b>. A and B can be empty.</p><p>Examples:</p>
 <pre>:set format_trackwin= %02n. %t %{?y?(%y)}%= %d
:set format_current= %n. %-30t %40F (%y)%= %d
:set format_current= %a - %l%! - %02n. %t%= %{bitrate}Kbps %g %y
:set format_playlist= %f%= %6{rg_track_gain} dB  %8{rg_track_peak}
:set format_playlist= %-25%a %-15%l %3n. %t%= %y %d</pre> <h3>Sort Keys</h3>
<p>Sort option (lib_sort, pl_sort) value is space separated list of the following sort keys:</p>

<p>artist, album, title, tracknumber, play_count, discnumber, date, originaldate, genre, comment, albumartist, filename, filemtime, bpm, bitrate, codec, media, codec_profile, rg_track_gain, rg_track_peak, rg_album_gain, rg_album_peak</p>
<p>Note: Adding a '-' in front of the key will reverse the sort order.</p> <h2>PLUGIN OPTIONS</h2>
<p>dsp.alsa.device</p>
<p>PCM device for ALSA plugin, usually &quot;default&quot;.</p>
<p>mixer.alsa.channel</p>
<p>Mixer channel for ALSA Plugin, usually &quot;pcm&quot;, &quot;master&quot; or &quot;headphone&quot;. To see all possible values run &quot;alsamixer&quot; or &quot;amixer&quot;.</p>
<p>mixer.alsa.device</p>
<p>Mixer device for ALSA plugin, usually &quot;default&quot;.</p>
<p>mixer.pulse.restore_volume</p>
<p>Restore the volume at startup using PulseAudio. Otherwise, cmus sets the volume to 100%, which does not mix well with &quot;flat volumes&quot; feature of PA. Defaults to &quot;1&quot;; set to &quot;0&quot; to turn off.</p>
<p>dsp.ao.buffer_size</p>
<p>The audio buffer size; defaults to 16kB, but you may want to try bigger values if you experience buffer under-runs.</p>
<p>dsp.ao.device_interface</p>
<p>Device interface for libao plugin to request a specific playback device/sink/output. This name will be in a format determined by the specific driver backend.</p>
<p>dsp.ao.driver</p>
<p>Output driver for libao plugin. Example values: &quot;alsa09&quot;, &quot;esd&quot;, &quot;irix&quot;, &quot;oss&quot;, &quot;sun&quot;, &quot;aixs&quot;, &quot;wav&quot;.</p>

<p>Note: of the file output drivers only &quot;wav&quot; is supported.</p>
<p>dsp.ao.wav_counter</p>
<p>Counter used for making filename. Used only if <b>dsp.ao.driver</b> is &quot;wav&quot;. For example if this is 1 and <b>dsp.ao.wav_dir</b> is &quot;/home/user&quot; then PCM data is outputted to &quot;/home/user/01.wav&quot;. This counter is incremented every time playback is stopped.</p>

<p>Note: You probably want to set <b>continue</b> to <b>false</b> (press <b>C</b>), otherwise playback is not stopped between tracks and all PCM data is outputted to one wav file (useful if you want to join files).c Also unsetting shuffle and repeat might be good idea.</p>
<p>dsp.ao.wav_dir</p>
<p>Output directory for libao plugin; default to the home directory. Used only if <b>dsp.ao.driver</b> is &quot;wav&quot;.</p>
<p>dsp.coreaudio.device</p>
<p>Device for Core Audio output. Leave empty for default.</p>
<p>dsp.coreaudio.enable_hog_mode</p>
<p>Set hog mode for the device. The default value is false.</p>
<p>dsp.coreaudio.sync_sample_rate</p>
<p>Synchronize the device sample rate with the player, so no interpolation will be applied to the stream.</p>
<p>dsp.jack.server_name</p>
<p>Connect to jackd with this name. Leave empty for default.</p>
<p>dsp.jack.resampling_quality</p>
<p>The re-sampling quality. 0 is low quality but fast, 1 is medium quality, 2 (default) is high quality but more CPU intensive. This option is only available if cmus was compiled with libsamplerate support.</p>
<p>dsp.aaudio.performance_mode (power_saving) [power_saving, none]</p>
<p>Set the requested performance mode. If &quot;power_saving&quot;, battery life is prioritized over low latency. If &quot;none&quot;, battery life is balanced with low latency.</p>

<p>This option requires restarting cmus.</p>
<p>dsp.aaudio.allowed_capture (all) [all, system, none]</p>
<p>Specify whether the audio may or may not be captured by other apps or the system.</p>

<p>This option is only supported on Android 10+ (API 29) and requires restarting cmus.</p>
<p>dsp.aaudio.sharing_mode (shared) [shared, exclusive]</p>
<p>Request a mode for sharing the device. This is done on a best-effort basis, and the requested sharing mode may not be available.</p>

<p>This option requires restarting cmus.</p>
<p>dsp.aaudio.disable_spatialization (false)</p>
<p>If true, disables Android's built-in audio spatializer even if it is enabled for the current audio output. Note that spatialization only applies to audio with at least 4 channels. See https://developer.android.com/media/grow/spatial-audio for more details.</p>

<p>This option is only supported on Android 12L+ (API 32) and requires restarting cmus.</p>
<p>input.cdio.cddb_url</p>
<p>CDDB URL (default: freedb.freedb.org:8880). Uses HTTP if prefixed with &quot;http://&quot; (e.g.: http://freedb.musicbrainz.org:80/~cddb/cddb.cgi). Set to an empty string to disable CDDB lookup completely.</p>
<p>input.*.priority</p>
<p>Sets the priority of the input plugin. If multiple plugins can play a file, the plugin with the higher priority is chosen. If the priority is 0, the plugin is disabled.</p>
<p>dsp.oss.device</p>
<p>PCM device for OSS plugin, usually /dev/dsp.</p>
<p>mixer.oss.channel</p>
<p>Mixer channel for OSS Plugin, &quot;pcm&quot; or &quot;master&quot;.</p>
<p>mixer.oss.device</p>
<p>Mixer device for OSS plugin, usually /dev/mixer.</p>
<p>dsp.roar.server</p>
<p>Address of RoarAudio server. Defaults to internal defaults. Can be UNIX, TCP/IP or DECnet address.</p>
<p>dsp.roar.role [music, background_music, ...]</p>
<p>Role for stream. May be used by the server to apply additional defaults.</p>
<p>dsp.sun.device</p>
<p>PCM device for Sun plugin, usually /dev/audio.</p>
<p>mixer.sun.channel</p>
<p>Mixer channel for Sun Plugin, usually &quot;master&quot;.</p>
<p>mixer.sun.device</p>
<p>Mixer device for Sun plugin, usually /dev/mixer.</p> <h2>PLAYING AUDIO DISCS</h2>
<p>If the <b>cdio</b> input plugin is enabled, CDs and CD images can be played by setting the <b>device</b> option to a device file (e.g. /dev/cdrom) or an image file (e.g. ~/cd.cue). Then, add a new track using the CDDA URL scheme:</p>

<p>:add cdda://2</p>
<p>To add the entire disc, use cdda:// (without track number). This only works for audio discs, not images. Adding track ranges is also possible (cdda://1-3).</p>
<p>To add images without changing the device option, include the image path in the URL:</p>

<p>:add cdda:///path/to/cd.cue/2-5</p>
<p>The metadata will be read from CD-Text, and if not available, looked up from a CDDB server (see <b>input.cdio.cddb_url</b>).</p> <h2>FILTERS</h2>
<p>Filters are used mostly for filtering contents of library views (1 &amp; 2). Filters do not change the actual library content, i.e. the <b>:save</b> command will still save all tracks to playlist file whether they are visible or not.</p> <h3>Types</h3>
<p>There are three types of filter expressions, each offering more expressiveness:</p> <dl> 
<dt><b>simple</b></dt> 
<dd><i>e.g.</i> beatles</dd> 
<dt><b>short</b></dt> 
<dd><i>e.g.</i> ~a beatles (!~y1960-1965 | ~d&gt;600)</dd> 
<dt><b>long</b></dt> 
<dd><i>e.g.</i> artist=&quot;*beatles*&quot;&amp;album=&quot;R*&quot;</dd>
</dl> <p>Simple expressions are only available using <b>live-filter</b>. For other filter commands the type is auto-detected, so both short and long expressions can be used.</p>
<p>Long expressions are lists of built-in filters or user defined filters separated with <b>&amp;</b> (and) or <b>|</b> (or). Parenthesises can be used group subexpressions and <b>!</b> negates result of the expression following it. The same is true for short expressions, but they can only consist of built-in filters. Also, (and)-grouping is done implicitly.</p> <h3>Strings</h3>
<dl> 
<dt>long</dt> 
<dd><b>filename</b>, <b>artist</b>, <b>albumartist</b>, <b>album</b>, <b>title</b>, <b>genre</b>, <b>comment</b>, <b>codec</b>, <b>codec_profile</b>, <b>media</b> <br/> Comparators: <b>=</b> and <b>!=</b> (not equal)</dd> 
<dt>short</dt> 
<dd><b>~f</b>, <b>~a</b>, <b>~A</b>, <b>~l</b>, <b>~t</b>, <b>~g</b>, <b>~c</b> <br/> Comparators: none</dd>
</dl> <h3>Integers</h3>
<dl> 
<dt>long</dt> 
<dd><b>discnumber</b>, <b>tracknumber</b>, <b>date</b> (year), <b>originaldate</b> (year), <b>duration</b> (seconds), <b>bitrate</b> <br/> Comparators: <b>&lt;</b>, <b>&lt;=</b>, <b>=</b>, <b>&gt;=</b>, <b>&gt;</b>, <b>!=</b></dd> 
<dt>short</dt> 
<dd><b>~D</b>, <b>~n</b>, <b>~y</b>, <b>~d</b> <br/> Comparators: <b>&lt;</b>, <b>&gt;</b> <br/> Ranges: <b>a-b</b> (&gt;=a&amp;&lt;=b), <b>-b</b> (&lt;=b), <b>a-</b> (&gt;=a)</dd>
</dl> <h3>Booleans</h3>
<p><b>tag</b> (true if track has tags), <b>stream</b> (true if track is a stream) <br/> For short expressions: <b>~T</b> and <b>~s</b></p> <h3>Defining Filters</h3>
<p>Filters can be defined with the <b>fset</b> command. User defined filters appear in the filters view (6).</p>
<p>Create a new filter which name is <b>ogg</b> and value <b>filename=&quot;*.ogg&quot;</b></p>
<p>:fset ogg=filename=&quot;*.ogg&quot;</p>
<p>Filter ogg and mp3 files from the 90s. Note the use of user defined filter <b>ogg</b>.</p>
<p>:fset 90s-ogg-mp3=date&gt;=1990&amp;date&lt;2000&amp;(ogg|filename=&quot;*.mp3&quot;)</p> <h3>Activating Filters</h3>
<p><b>factivate</b> changes the visible contents of the library (views 1-2).</p>
<p>Activate user defined filters <b>ogg</b> and <b>missing-tags</b></p>
<p>:factivate ogg missing-tags</p>
<p>Like above but negate value of <b>ogg</b> filter.</p>
<p>:factivate !ogg missing-tags</p>
<p>Alternatively, you can filters by pressing <b>space</b> in view 6, then activate them by pressing <b>enter</b>.</p> <h3>Throw-away Filters</h3>
<p>The <b>live-filter</b> and <b>filter</b> commands are useful when you want to use a filter without saving it. It changes the visible contents of the library (views 1-2). <b>filter</b> unactivates all filters in the filters view, while <b>live-filter</b> is applied in addition to all currently activated filters. It persists even after leaving command mode.</p>
<p>Filter all rock (anything with <b>rock</b> in genre tag) music from 80s-</p>
<p>:filter date&gt;=1980&amp;genre=&quot;*rock*&quot;
<br/>
:filter ~y1980-~grock</p>
<p>Filter all artists/albums/titles containing &quot;sleepwalking&quot;</p>
<p>:live-filter sleepwalking</p> <h3>Selecting Tracks Matching a Filter</h3>
<p>Mark (select) all tracks with duration less than 2 minutes</p>
<p>:mark duration&lt;120</p>
<p>Mark (select) all tracks which have been played at least once</p>
<p>:mark play_count&gt;=1</p>
<p>These commands work in views 2-4.</p> <h2>FILES</h2>
<p>cmus reads its configuration from 3 different places in the following order:</p>
<p><i>$XDG_CONFIG_HOME/cmus/autosave</i></p>
<p>This file is automatically created and overwritten by cmus on exit, so it should not be modified by hand.</p>
<p><i>/usr/share/cmus/rc</i></p>
<p>This file contains the default configuration.</p>

<p>If the autosave file did exist, this file is read instead.</p>
<p><i>$XDG_CONFIG_HOME/cmus/rc</i></p>
<p>This file is the static configuration file.</p>

<p>This file is read immediately after the autosave file, and is never modified by cmus. You can override auto-saved settings in this file. This file is not limited to options; it can contain other commands too.</p> <h3>Color Schemes</h3>
<p>Color schemes (*.theme) are located in <i>/usr/share/cmus</i> or <i>$XDG_CONFIG_HOME/cmus</i>. You can switch them using the <b>:colorscheme</b> command with the basename of the theme file.</p>
<p>Note: Colors are not automatically updated when the theme file changes since they are saved in the autosave file.</p> <h3>Examples</h3>
<p>Example status display scripts (see <b>status_display_program</b>) can be found in <i>/usr/share/doc/cmus/examples</i>.</p> <h2>ENVIRONMENT</h2>
<p>CMUS_CHARSET</p>
<p>Override the character set used by cmus (default: `locale charmap`).</p>
<p>CMUS_HOME</p>
<p>Override the config directory (default: $XDG_CONFIG_HOME/cmus).</p>
<p>CMUS_SOCKET</p>
<p>Override the socket path (default: $XDG_RUNTIME_DIR/cmus-socket).</p>
<p>HOME</p>
<p>Full path of the user's home directory.</p>
<p>http_proxy</p>
<p>URI of the proxy to use for HTTP requests.</p>
<p>USER</p>
<p>Name of the user running cmus.</p>
<p>USERNAME</p>
<p>Fallback for <b>USER</b>.</p> <h3>Library Environment Variables</h3>
<p>cmus supports using environment variables to allow the library, cache, and playlists to be relocated or synced. The environment variables to use are specified using the <i>pl_env_vars</i> configuration option, which takes effect when exiting cmus.</p>
<p>A good starting point is <i>:set pl_env_vars=HOME</i>. This will allow the <i>.cmus</i> directory to be shared between devices or users. Additional environment variables can be appended (delimited with commas) to <i>pl_env_vars</i> to redirect specific paths. The environment variables must contain absolute paths to be used. The last matching directory prefix will be used.</p>
<p>If a file does not exist, it will be treated the same way as missing files usually are. If the file is in the cache, it will be preserved, and an error will be displayed upon playback. If the file is not in the cache, it will be removed from playlists and the library. There is one special exception: if a file is missing due to the environment variable being invalid/empty/unset, but it is still in the cache, it will be preserved in the cache as-is, in addition to being preserved in the library like usual.</p>
<p>When using <i>:save</i>/<i>:load</i> and in the on-disk library/cache/playlists, the paths will be stored with the environment variable delimited using the character <i>\x1F</i>, which is the invisible ASCII unit separator.</p>
<p>This feature can also be used to quickly move a library to a different location while preserving all metadata, playlists, and the play counts. To do this, set an environment variable for each base path you want to change, set <i>pl_env_vars</i> to the list of environment variables, restart cmus, change the environment variables, restart cmus, unset <i>pl_env_vars</i>, then restart cmus again.</p>
<p>If a library using <i>pl_env_vars</i> is opened with a version of cmus not supporting it, tracks referenced with environment variables will be forgotten. To restore the on-disk files to be compatible with older cmus versions, just unset <i>pl_env_vars</i>, and restart cmus. This will restore the paths for all defined environment variables to their actual path.</p>
<p>It is safe to change <i>pl_env_vars</i> from outside cmus since this variable is applied when cmus exits.</p> <h2>D-Bus Interface (MPRIS)</h2>
<p>cmus provides a D-Bus interface following the Media Player Remote Interfacing Specification (MPRIS) v2:</p>
<p>https://www.freedesktop.org/wiki/Specifications/mpris-spec/</p>
<p>It exposes the <i>/org/mpris/MediaPlayer2</i> object path with the interfaces <i>org.mpris.MediaPlayer2</i> and <i>org.mpris.MediaPlayer2.Player</i>. The unique bus name is <i>org.mpris.MediaPlayer2.cmus</i>.</p>
<p>Metadata fields follow the naming convention of the specification:</p>
<p>https://www.freedesktop.org/wiki/Specifications/mpris-spec/metadata/</p><p>Additionally, the <i>cmus:stream_title</i> field is exposed if appropriate.</p><h2>BUGS</h2>
<p>The file exists only if you configured cmus with the maximum debug level (<b>./configure DEBUG=2</b>).</p>
<p>After a crash, the last lines of <i>~/cmus-debug.txt</i> may contain useful information.</p>
<p>Feature requests and bug reports should go to the GitHub issue tracker:</p>
<p>https://github.com/cmus/cmus/issues</p> <h2>SEE ALSO</h2>
<p><b>cmus-tutorial</b>(7), <b>cmus-remote</b>(1)</p> <h2>AUTHORS</h2>
<p>cmus was mainly written by Timo Hirvonen &lt;tihirvon@gmail.com&gt;. Other contributors are listed in the <i>AUTHORS</i> file.</p>
<p>This man page was written by Frank Terbeck &lt;ft@bewatermyfriend.org&gt;, Timo Hirvonen &lt;tihirvon@gmail.com&gt;, Clay Barnes &lt;clay.barnes@gmail.com&gt;, and Patrick Gaskin &lt;patrick@pgaskin.net&gt;.</p>
