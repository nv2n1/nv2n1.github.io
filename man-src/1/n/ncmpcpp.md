---

title: "ncmpcpp(1)"
name: "ncmpcpp"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ncmpcpp/"
description: "ncmpcpp – An ncurses Music Player Daemon (MPD) client."
---

<p>ncmpcpp – An ncurses Music Player Daemon (MPD) client.</p> <h2>SYNOPSIS</h2>
<pre><code>ncmpcpp [options]</code></pre><h2>DESCRIPTION</h2>
<p>ncmpcpp is an ncurses client for MPD (Music Player Daemon), inspired by ncmpc.</p>
<p>Read more about MPD at http://www.musicpd.org</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options too.</p>
<dl> 
<dt><b>-h</b>, <b>--host</b>=<i>HOST</i></dt> 
<dd>Connect to server at host [localhost]</dd> 
<dt><b>-p</b>, <b>--port</b>=<i>PORT</i></dt> 
<dd>Connect to server at port [6600]</dd> 
<dt><b>--current-song</b>[=<i>FORMAT</i>]</dt> 
<dd>Print current song using given format and exit</dd> 
<dt><b>-c</b>, <b>--config</b>=<i>FILE</i></dt> 
<dd>Specify configuration file(s)</dd> 
<dt><b>--ignore-config-errors</b></dt> 
<dd>Ignore unknown and invalid options in configuration files</dd> 
<dt><b>-b</b>, <b>--bindings</b>=<i>FILE</i></dt> 
<dd>Specify bindings file(s)</dd> 
<dt><b>-s</b>, <b>--screen &lt;name&gt;</b></dt> 
<dd>Specify the startup screen (&lt;name&gt; may be: help, playlist, browser, search_engine, media_library, playlist_editor, tag_editor, outputs, visualizer, clock)</dd> 
<dt><b>-S</b>, <b>--slave-screen &lt;name&gt;</b></dt> 
<dd>Specify the startup slave screen (&lt;name&gt; may be: help, playlist, browser, search_engine, media_library, playlist_editor, tag_editor, outputs, visualizer, clock)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Suppress logs and excess output</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Display version information.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>When ncmpcpp starts, it tries to read settings from $XDG_CONFIG_HOME/ncmpcpp/config and $HOME/.ncmpcpp/config files. If no configuration is found, ncmpcpp uses its default configuration. An example configuration file containing all default values is provided with ncmpcpp and can be usually found in /usr/share/doc/ncmpcpp (the exact location may depend on your operating system or configure prefix).</p>
<p>Note: Configuration option values can either be enclosed in quotation marks or not. <br/> - If they are enclosed, the leftmost and the rightmost quotation marks are treated as delimiters, therefore it is not necessary to escape quotation marks you use within the value itself. <br/> - If they are not, any whitespace characters between = and the first printable character of the value, as well as whitespace characters after the last printable character of the value are trimmed.</p>
<p>Therefore the rule of thumb is: if you need whitespaces at the beginning or at the end of the value, enclose it in quotation marks. Otherwise, don't.</p>
<p>Note: COLOR has to be the name (not a number) of one of colors 1-8 from SONG FORMAT section.</p>
<p>Supported configuration options:</p>
<dl> 
<dt><b>ncmpcpp_directory = PATH</b></dt> 
<dd>Directory for storing ncmpcpp related files. Changing it is useful if you want to store everything somewhere else and provide command line setting for alternative location to config file which defines that while launching ncmpcpp.</dd> 
<dt><b>lyrics_directory = PATH</b></dt> 
<dd>Directory for storing downloaded lyrics. It defaults to ~/.lyrics since other MPD clients (eg. ncmpc) also use that location.</dd> 
<dt><b>mpd_host = HOST</b></dt> 
<dd>Connect to MPD running on specified host/unix socket. When HOST starts with a '/', it is assumed to be a unix socket. Note: MPD_HOST environment variable overrides this setting.</dd> 
<dt><b>mpd_port = PORT</b></dt> 
<dd>Connect to MPD on the specified port. Note: MPD_PORT environment variable overrides this setting.</dd> 
<dt><b>mpd_music_dir = PATH</b></dt> 
<dd>Search for files in specified directory. This is needed for tag editor to work.</dd> 
<dt><b>mpd_connection_timeout = SECONDS</b></dt> 
<dd>Set connection timeout to MPD to given value.</dd> 
<dt><b>mpd_crossfade_time = SECONDS</b></dt> 
<dd>Default number of seconds to crossfade, if enabled by ncmpcpp.</dd> 
<dt><b>visualizer_data_source = LOCATION</b></dt> 
<dd>Source of data for the visualizer. For MPD it's going to be a fifo output, for Mopidy a udpsink output (see the example configuration file for more details).</dd> 
<dt><b>visualizer_output_name = NAME</b></dt> 
<dd>Name of output that provides data for visualizer. Needed to keep sound and visualization in sync.</dd> 
<dt><b>visualizer_in_stereo = yes/no</b></dt> 
<dd>Should be set to 'yes', if fifo output's format was set to 44100:16:2.</dd> 
<dt><b>visualizer_type = spectrum/wave/wave_filled/ellipse</b></dt> 
<dd>Defines default visualizer type (spectrum is available only if ncmpcpp was compiled with fftw support).</dd> 
<dt><b>visualizer_look = STRING</b></dt> 
<dd>Defines visualizer's look (string has to be exactly 2 characters long: first one is for wave whereas second for frequency spectrum).</dd> 
<dt><b>visualizer_color = COLORS</b></dt> 
<dd>Comma separated list of colors to be used in music visualization.</dd> 
<dt><b>visualizer_fps = FPS</b></dt> 
<dd>The amount of frames per second for the visualizer.</dd> 
<dt><b>visualizer_autoscale = yes/no</b></dt> 
<dd>Automatically scale visualizer size.</dd> 
<dt><b>visualizer_spectrum_smooth_look = yes/no</b></dt> 
<dd>For spectrum visualizer, use unicode block characters for a smoother, more continuous look. This will override the visualizer_look option. With transparent terminals and visualizer_in_stereo set, artifacts may be visible on the bottom half of the visualization.</dd> 
<dt><b>visualizer_spectrum_dft_size = NUMBER</b></dt> 
<dd>For spectrum visualizer, a value between 1 and 5 inclusive. Specifying a larger value makes the visualizer look at a larger slice of time, which results in less jumpy visualizer output.</dd> 
<dt><b>visualizer_spectrum_gain = dB</b></dt> 
<dd>Gain for spectrum visualizer in dB, larger/smaller values shift bars up/down.</dd> 
<dt><b>visualizer_spectrum_hz_min = Hz</b></dt> 
<dd>For spectrum visualizer, left-most frequency of visualizer, must be less than HZ MAX.</dd> 
<dt><b>visualizer_spectrum_hz_max = Hz</b></dt> 
<dd>For spectrum visualizer, right-most frequency of visualizer, must be greater than HZ MIN.</dd> 
<dt><b>system_encoding = ENCODING</b></dt> 
<dd>If you use encoding other than utf8, set it in order to handle utf8 encoded strings properly.</dd> 
<dt><b>playlist_disable_highlight_delay = SECONDS</b></dt> 
<dd>Delay for highlighting playlist since the last key was pressed. If set to 0, highlighting never fades away.</dd> 
<dt><b>message_delay_time = SECONDS</b></dt> 
<dd>Delay for displayed messages to remain visible.</dd> 
<dt><b>song_list_format</b></dt> 
<dd>Song format for lists of songs.</dd> 
<dt><b>song_status_format</b></dt> 
<dd>Song format for statusbar.</dd> 
<dt><b>song_library_format</b></dt> 
<dd>Song format for media library.</dd> 
<dt><b>alternative_header_first_line_format = TEXT</b></dt> 
<dd>Now playing song format for the first line in alternative user interface header window.</dd> 
<dt><b>alternative_header_second_line_format = TEXT</b></dt> 
<dd>Now playing song format for the second line in alternative user interface header window.</dd> 
<dt><b>current_item_prefix = TEXT</b></dt> 
<dd>Prefix for currently selected item.</dd> 
<dt><b>current_item_suffix = TEXT</b></dt> 
<dd>Suffix for currently selected item.</dd> 
<dt><b>current_item_inactive_column_prefix = TEXT</b></dt> 
<dd>Prefix for currently selected item in the inactive column.</dd> 
<dt><b>current_item_inactive_column_suffix = TEXT</b></dt> 
<dd>Suffix for currently selected item in the inactive column.</dd> 
<dt><b>now_playing_prefix = TEXT</b></dt> 
<dd>Prefix for currently playing song.</dd> 
<dt><b>now_playing_suffix = TEXT</b></dt> 
<dd>Suffix for currently playing song.</dd> 
<dt><b>browser_playlist_prefix = TEXT</b></dt> 
<dd>Prefix for playlists in Browser.</dd> 
<dt><b>selected_item_prefix = TEXT</b></dt> 
<dd>Prefix for selected items.</dd> 
<dt><b>selected_item_suffix = TEXT</b></dt> 
<dd>Suffix for selected items.</dd> 
<dt><b>modified_item_prefix = TEXT</b></dt> 
<dd>Prefix for modified item (tag editor).</dd> 
<dt><b>browser_sort_mode</b></dt> 
<dd>Determines sort mode for browser. Possible values are &quot;type&quot;, &quot;name&quot;, &quot;mtime&quot;, &quot;format&quot; and &quot;none&quot;.</dd> 
<dt><b>browser_sort_format</b></dt> 
<dd>Format to use for sorting songs in browser. For this option to be effective, browser_sort_mode must be set to &quot;format&quot;.</dd> 
<dt><b>song_window_title_format</b></dt> 
<dd>Song format for window title.</dd> 
<dt><b>song_columns_list_format</b></dt> 
<dd>Format for songs' list displayed in columns.</dd> 
<dt><b>execute_on_song_change = COMMAND</b></dt> 
<dd>Shell command to execute on song change.</dd> 
<dt><b>execute_on_player_state_change = COMMAND</b></dt> 
<dd>Shell command to execute on player state change. The environment variable <b>MPD_PLAYER_STATE</b> is set to the current state (either unknown, play, pause, or stop) for its duration.</dd> 
<dt><b>playlist_show_mpd_host = yes/no</b></dt> 
<dd>If enabled, current MPD host will be shown in playlist.</dd> 
<dt><b>playlist_show_remaining_time = yes/no</b></dt> 
<dd>If enabled, time remaining to end of playlist will be shown after playlist statistics.</dd> 
<dt><b>playlist_shorten_total_times = yes/no</b></dt> 
<dd>If enabled, total/remaining playlist time displayed in statusbar will be shown using shortened units' names (d:h:m:s instead of days:hours:minutes:seconds).</dd> 
<dt><b>playlist_separate_albums = yes/no</b></dt> 
<dd>If enabled, separators will be placed between albums.</dd> 
<dt><b>playlist_display_mode = classic/columns</b></dt> 
<dd>Default display mode for Playlist.</dd> 
<dt><b>browser_display_mode = classic/columns</b></dt> 
<dd>Default display mode for Browser.</dd> 
<dt><b>search_engine_display_mode = classic/columns</b></dt> 
<dd>Default display mode for Search engine.</dd> 
<dt><b>playlist_editor_display_mode = classic/columns</b></dt> 
<dd>Default display mode for Playlist editor.</dd> 
<dt><b>discard_colors_if_item_is_selected = yes/no</b></dt> 
<dd>Indicates whether custom colors of tags have to be discarded if item is selected or not.</dd> 
<dt><b>show_duplicate_tags = yes/no</b></dt> 
<dd>Indicates whether ncmpcpp should display multiple tags as-is or remove duplicates.</dd> 
<dt><b>incremental_seeking = yes/no</b></dt> 
<dd>If enabled, seek time will increment by one each second of seeking.</dd> 
<dt><b>seek_time = SECONDS</b></dt> 
<dd>Base seek time to begin with.</dd> 
<dt><b>volume_change_step = NUMBER</b></dt> 
<dd>Number of percents volume has to be increased/decreased by in volume_up/volume_down.</dd> 
<dt><b>autocenter_mode = yes/no</b></dt> 
<dd>Default state for autocenter mode at start.</dd> 
<dt><b>centered_cursor = yes/no</b></dt> 
<dd>If enabled, currently highlighted position in the list will be always centered.</dd> 
<dt><b>progressbar_look = TEXT</b></dt> 
<dd>This variable defines the look of progressbar. Note that it has to be exactly two or three characters long.</dd> 
<dt><b>default_place_to_search_in = database/playlist</b></dt> 
<dd>If set to &quot;playlist&quot;, Search engine will perform searching in current MPD playlist rather than in music database.</dd> 
<dt><b>user_interface = classic/alternative</b></dt> 
<dd>Default user interface used by ncmpcpp at start.</dd> 
<dt><b>data_fetching_delay = yes/no</b></dt> 
<dd>If enabled, there will be a 250ms delay between refreshing position in media library or playlist editor and fetching appropriate data from MPD. This limits data fetched from the server and is particularly useful if ncmpcpp is connected to a remote host.</dd> 
<dt><b>media_library_primary_tag = artist/album_artist/date/genre/composer/performer</b></dt> 
<dd>Default tag type for leftmost column in media library.</dd> 
<dt><b>media_library_albums_split_by_date = yes/no</b></dt> 
<dd>Determines whether albums in media library should be split by date.</dd> 
<dt><b>media_library_hide_album_dates = yes/no</b></dt> 
<dd>Determines whether album dates in media library should be hidden.</dd> 
<dt><b>default_find_mode = wrapped/normal</b></dt> 
<dd>If set to &quot;wrapped&quot;, going from last found position to next will take you to the first one (same goes for the first position and going to previous one), otherwise no actions will be performed.</dd> 
<dt><b>default_tag_editor_pattern = TEXT</b></dt> 
<dd>Default pattern used by Tag editor's parser.</dd> 
<dt><b>header_visibility = yes/no</b></dt> 
<dd>If enabled, header window will be displayed, otherwise hidden.</dd> 
<dt><b>statusbar_visibility = yes/no</b></dt> 
<dd>If enabled, statusbar will be displayed, otherwise hidden.</dd> 
<dt><b>connected_message_on_startup = yes/no</b></dt> 
<dd>Show the &quot;Connected to ...&quot; message on startup</dd> 
<dt><b>titles_visibility = yes/no</b></dt> 
<dd>If enabled, column titles will be displayed, otherwise hidden.</dd> 
<dt><b>header_text_scrolling = yes/no</b></dt> 
<dd>If enabled, text in header window will scroll if its length is longer then actual screen width, otherwise it won't.</dd> 
<dt><b>cyclic_scrolling = yes/no</b></dt> 
<dd>If enabled, cyclic scrolling is used (e.g. if you press down arrow being at the end of list, it'll take you to the beginning)</dd> 
<dt><b>lyrics_fetchers = FETCHERS</b></dt> 
<dd>Comma separated list of lyrics fetchers.</dd> 
<dt><b>follow_now_playing_lyrics = yes/no</b></dt> 
<dd>If enabled, lyrics will be switched at song's change to currently playing one's (Note: this works only if you are viewing lyrics of item from Playlist).</dd> 
<dt><b>fetch_lyrics_for_current_song_in_background = yes/no</b></dt> 
<dd>If enabled, each time song changes lyrics fetcher will be automatically run in background in attempt to download lyrics for currently playing song.</dd> 
<dt><b>store_lyrics_in_song_dir = yes/no</b></dt> 
<dd>If enabled, lyrics will be saved in song's directory, otherwise in ~/.lyrics. Note that it needs properly set mpd_music_dir.</dd> 
<dt><b>generate_win32_compatible_filenames = yes/no</b></dt> 
<dd>If set to yes, filenames generated by ncmpcpp (with tag editor, for lyrics, artists etc.) will not contain the following characters: \?*:|</dd> 
<dt><b>allow_for_physical_item_deletion = yes/no</b></dt> 
<dd>If set to yes, it will be possible to physically delete files and directories from the disk in the browser.</dd> 
<dt><b>lastfm_preferred_language = ISO 639 alpha-2 language code</b></dt> 
<dd>If set, ncmpcpp will try to get info from last.fm in language you set and if it fails, it will fall back to English. Otherwise it will use English the first time.</dd> 
<dt><b>space_add_mode = add_remove/always_add</b></dt> 
<dd>If set to add_remove, attempting to add files that are already in playlist will remove them. Otherwise they can be added multiple times.</dd> 
<dt><b>show_hidden_files_in_local_browser = yes/no</b></dt> 
<dd>Trigger for displaying in local browser files and directories that begin with '.'</dd> 
<dt><b>screen_switcher_mode = SWITCHER_MODE</b></dt> 
<dd>If set to &quot;previous&quot;, key_screen_switcher will switch between current and last used screen. If set to &quot;screen1,...screenN&quot; (a list of screens) it will switch between them in a sequence. Syntax clarification can be found in example config file.</dd> 
<dt><b>startup_screen = SCREEN_NAME</b></dt> 
<dd>Screen that has to be displayed at start (playlist by default).</dd> 
<dt><b>startup_slave_screen = SCREEN_NAME</b></dt> 
<dd>Slave screen that has to be displayed at start (nothing by default).</dd> 
<dt><b>startup_slave_screen_focus = yes/no</b></dt> 
<dd>If set to yes, slave screen will be the active one after startup. Otherwise master screen will be.</dd> 
<dt><b>locked_screen_width_part = 20-80</b></dt> 
<dd>If you want to lock a screen, ncmpcpp asks for % of locked screen's width to be reserved before that and provides a default value, which is the one you can set here.</dd> 
<dt><b>ask_for_locked_screen_width_part = yes/no</b></dt> 
<dd>If enabled, ncmpcpp will ask for % of locked screen's width each time you want to lock a screen. If you disable that, it'll silently attempt to use default value.</dd> 
<dt><b>jump_to_now_playing_song_at_start = yes/no</b></dt> 
<dd>If enabled, ncmpcpp will jump at start to now playing song if mpd is playing or paused.</dd> 
<dt><b>ask_before_clearing_playlists = yes/no</b></dt> 
<dd>If enabled, user will be asked if he really wants to clear the playlist after pressing key responsible for that.</dd> 
<dt><b>clock_display_seconds = yes/no</b></dt> 
<dd>If enabled, clock will display time in format hh:mm:ss, otherwise hh:mm.</dd> 
<dt><b>display_volume_level = yes/no</b></dt> 
<dd>If enabled, volume level will be displayed in statusbar, otherwise not.</dd> 
<dt><b>display_bitrate = yes/no</b></dt> 
<dd>If enabled, bitrate of currently playing song will be displayed in statusbar.</dd> 
<dt><b>display_remaining_time = yes/no</b></dt> 
<dd>If enabled, remaining time of currently playing song will be be displayed in statusbar instead of elapsed time.</dd> 
<dt><b>regular_expressions = none/basic/extended/perl</b></dt> 
<dd>Type of currently used regular expressions.</dd> 
<dt><b>ignore_leading_the = yes/no</b></dt> 
<dd>If enabled, word &quot;the&quot; at the beginning of tags/filenames/sort format will be ignored while sorting items.</dd> 
<dt><b>ignore_diacritics = yes/no</b></dt> 
<dd>If enabled, diacritics in strings will be ignored while searching and filtering lists.</dd> 
<dt><b>block_search_constraints_change_if_items_found = yes/no</b></dt> 
<dd>If enabled, fields in Search engine above &quot;Reset&quot; button will be blocked after successful searching, otherwise they won't.</dd> 
<dt><b>mouse_support = yes/no</b></dt> 
<dd>If set to yes, mouse support will be enabled.</dd> 
<dt><b>mouse_list_scroll_whole_page = yes/no</b></dt> 
<dd>If enabled, mouse wheel will scroll the whole page of item list at a time, otherwise the number of lines specified by lines_scrolled variable.</dd> 
<dt><b>lines_scrolled = NUMBER</b></dt> 
<dd>Number of lines that are scrolled with mouse wheel.</dd> 
<dt><b>empty_tag_marker = TEXT</b></dt> 
<dd>Text that will be displayed, if requested tag is not set.</dd> 
<dt><b>tags_separator = TEXT</b></dt> 
<dd>Separator that is placed between tags. Also interpreted by tag editor which splits input string into separate tags using it.</dd> 
<dt><b>tag_editor_extended_numeration = yes/no</b></dt> 
<dd>If enabled, tag editor will number tracks using format xx/yy (where xx is the current track and yy is total amount of all numbered tracks), not plain xx.</dd> 
<dt><b>media_library_sort_by_mtime = yes/no</b></dt> 
<dd>If enabled, media library will be sorted by modification time. Otherwise lexicographic sorting is used.</dd> 
<dt><b>enable_window_title = yes/no</b></dt> 
<dd>If enabled, ncmpcpp will override current window title with its own one.</dd> 
<dt><b>search_engine_default_search_mode = MODE_NUMBER</b></dt> 
<dd>Number of default mode used in search engine.</dd> 
<dt><b>external_editor = PATH</b></dt> 
<dd>Path to external editor used to edit lyrics.</dd> 
<dt><b>use_console_editor = yes/no</b></dt> 
<dd>If your external editor is console application, you need to enable it.</dd> 
<dt><b>colors_enabled = yes/no</b></dt> 
<dd>No need to describe it, huh?</dd> 
<dt><b>empty_tag_color = COLOR</b></dt> 
<dd>Color of empty tag marker.</dd> 
<dt><b>header_window_color = COLOR</b></dt> 
<dd>Color of header window.</dd> 
<dt><b>volume_color = COLOR</b></dt> 
<dd>Color of volume state.</dd> 
<dt><b>state_line_color = COLOR</b></dt> 
<dd>Color of lines separating header and statusbar from main window.</dd> 
<dt><b>state_flags_color = COLOR</b></dt> 
<dd>Color of MPD status flags.</dd> 
<dt><b>main_window_color = COLOR</b></dt> 
<dd>Color of main window.</dd> 
<dt><b>color1 = COLOR</b></dt> 
<dd>One of colors used in Song info, Tiny tag editor and Search engine.</dd> 
<dt><b>color2 = COLOR</b></dt> 
<dd>One of colors used in Song info, Tiny tag editor and Search engine.</dd> 
<dt><b>progressbar_color = COLOR</b></dt> 
<dd>Color of progressbar.</dd> 
<dt><b>progressbar_elapsed_color = COLOR</b></dt> 
<dd>Color of part of progressbar that represents elapsed time.</dd> 
<dt><b>statusbar_color = COLOR</b></dt> 
<dd>Color of statusbar.</dd> 
<dt><b>statusbar_time_color = COLOR</b></dt> 
<dd>Color of current track time shown in statusbar.</dd> 
<dt><b>player_state_color = COLOR</b></dt> 
<dd>Color of player state shown in statusbar.</dd> 
<dt><b>alternative_ui_separator_color = COLOR</b></dt> 
<dd>Color of separators used in alternative user interface.</dd> 
<dt><b>window_border_color = BORDER</b></dt> 
<dd>Border color of pop-up windows. If set to 'none', no border will be shown.</dd> 
<dt><b>active_window_border = COLOR</b></dt> 
<dd>Color of active window's border.</dd>
</dl> <h2>BINDINGS</h2>
<p>When ncmpcpp starts, it tries to read bindings from $XDG_CONFIG_HOME/ncmpcpp/bindings and ~/.ncmpcpp/bindings files. If no bindings file is found, ncmpcpp uses the defaults. An example bindings file with default values can be found usually in /usr/share/doc/ncmpcpp (the exact location may depend on your operating system or configure prefix).</p>
<p>You can view current keybindings by pressing F1.</p> <h2>SONG FORMAT</h2>
<p>For song format you can use:</p>
<p> <br/> %l - length <br/> %f - filename <br/> %D - directory <br/> %a - artist <br/> %A - album artist <br/> %t - title <br/> %b - album <br/> %y - date <br/> %n - track number (01/12 -&gt; 01) <br/> %N - full track info (01/12 -&gt; 01/12) <br/> %g - genre <br/> %c - composer <br/> %p - performer <br/> %d - disc <br/> %C - comment <br/> %P - priority <br/> $R - begin right alignment</p>
<p>You can also put them in { } and then they will be displayed only if all requested values are available and/or define alternate value with { }|{ } e.g. {%a - %t}|{%f} will check if artist and title tags are available and if they are, display them. Otherwise it'll display filename.</p>
<p><b>Note</b>: If you want to set limit on maximal length of a tag, just put the appropriate number between % and character that defines tag type, e.g. to make album take max. 20 terminal cells, use '%20b'.</p>
<p><b>Note</b>: Format that is similar to &quot;%a - %t&quot; (i.e. without any additional braces) is equal to &quot;{%a - %t}&quot;, so if one of the tags is missing, you'll get nothing.</p>
<p>Text can have different color than the main window, e.g. if you want length to be green, write $3%l$9.</p>
<p>Available values for colors:</p>
<p> <br/> - 0 - default window color (discards all other colors) <br/> - 1 - black <br/> - 2 - red <br/> - 3 - green <br/> - 4 - yellow <br/> - 5 - blue <br/> - 6 - magenta <br/> - 7 - cyan <br/> - 8 - white <br/> - 9 - end of current color</p>
<p><b>Note</b>: colors can be nested, so if you write $2some$5text$9, it'll disable only usage of blue color and make red the current one.</p>
 <h2>BUGS</h2>
<p>Report bugs on https://github.com/arybczak/ncmpcpp/issues</p> <h2>NOTE</h2>
<p>Since MPD uses UTF-8, ncmpcpp needs to convert characters to the charset used by the local system. If you get character conversion errors while you are running ncmpcpp, you probably need to set up your locale. This is done by setting LANG and LC_ALL/LC_CTYPE environment variables (LC_CTYPE only affects character handling).</p> <h2>HOMEPAGE</h2>
<p>-&gt; http://rybczak.net/ncmpcpp</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mpc/">mpc</a>(1), <a href="/docs/linux/man/1-mpd/">mpd</a>(1)</p>
