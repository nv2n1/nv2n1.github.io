---

title: "conky(1)"
name: "conky"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conky/"
description: "conky – A system monitor for X"
---

<p>conky – A system monitor for X</p> <h2>SYNOPSIS</h2>
<pre><code>conky [ options ]</code></pre><h2>DESCRIPTION</h2>
<p>Conky is a system monitor for X originally based on torsmo. Since its inception, Conky has changed significantly from its predecessor, while maintaining simplicity and configurability. Conky can display just about anything, either on your root desktop or in its own window. Not only does Conky have many built-in objects, it can also display just about any piece of information by using scripts and other external programs.</p>
<p>Conky has more than 250 built in objects, including support for a plethora of OS stats (uname, uptime, CPU usage, mem usage, disk usage, &quot;top&quot; like process stats, and network monitoring, just to name a few), built in IMAP and POP3 support, built in support for many popular music players (MPD, XMMS2, Audacious), and much much more. Conky can display this info either as text, or using simple progress bars and graph widgets, with different fonts and colours.</p>
<p>We are always looking for help, whether its reporting bugs, writing patches, or writing docs. Please use the facilities on GitHub to make bug reports, feature requests, and submit patches.</p>
<p>Thanks for your interest in Conky.</p> <h2>COMPILING</h2>
<p>For users compiling from source on a binary distro, make sure you have the X development libraries installed (Unless you configure your build without X11). This should be a package along the lines of &quot;libx11-dev&quot; or &quot;xorg-x11-dev&quot; for X11 libs, and similar &quot;-dev&quot; format for the other libs required (depending on your build options). You should be able to see which extra packages you need to install by reading errors that you get from running `cmake'. The easiest way to view the available build options is to run `ccmake' or `cmake-gui' from the source tree, but be careful when disabling certain features as you may lose desired functionality. E.g., with BUILD_MATH disabled you won't get errors but logarithmic graphs will be normal graphs and gauges will miss their line.</p>
<p>Conky has (for some time) been available in the repositories of most popular distributions. Here are some installation instructions for a few:</p>
<p>Gentoo users -- Conky is in Gentoo's Portage... simply use &quot;emerge app-admin/conky&quot; for installation.</p>
<p>Debian, etc. users -- Conky should be in your repositories, and can be installed by doing &quot;aptitude install conky&quot;.</p>
<p>Example to compile and run Conky with default components (note that some build options may differ for your system):</p>
<dl> 
<dt><b>cmake</b> <b>-D CMAKE_INSTALL_PREFIX:string=/usr .</b></dt> 
 
<dt><b>make</b></dt> 
 
<dt><b>make install</b> <b># Optional</b></dt> 
 
<dt><b>src/conky</b></dt> 

</dl>
<p>Conky has been tested to be compatible with C99 C and C++0x C++, however it has not been tested with anything other than gcc, and is not guaranteed to work with other compilers.</p>
<p>TIP: Try configuring Conky with `ccmake' or `cmake-gui' instead of just `cmake'.</p> <h2>YOU SHOULD KNOW</h2>
<p>Conky is generally very good on resources. That said, the more you try to make Conky do, the more resources it is going to consume.</p>
<p>An easy way to force Conky to reload your <i>~/.config/conky/conky.conf</i>: &quot;killall -SIGUSR1 conky&quot;. Saves you the trouble of having to kill and then restart.</p> <h2>OPTIONS</h2>
<p>Command line options override configurations defined in configuration file.</p>
<dl> 
<dt><b>-a | --alignment=</b> <b>ALIGNMENT</b></dt> 
<dd>Text alignment on screen, {top,bottom,middle}_{left,right,middle} or none. Can also be abbreviated with first chars of position, ie. tr for top_right. Only available with build flag BUILD_X11 enabled.</dd> 
<dt><b>-b | --double-buffer</b></dt> 
<dd>Use double buffering (eliminates &quot;flicker&quot;). Only available with build flag BUILD_X11 enabled.</dd> 
<dt><b>-c | --config=</b> <b>FILE</b></dt> 
<dd>Config file to load instead of <i>~/.config/conky/conky.conf</i>.</dd> 
<dt><b>-C | --print-config</b></dt> 
<dd>Print builtin default config to stdout. See also the section EXAMPLES for more information. Only available with build flag BUILD_BUILTIN_CONFIG enabled.</dd> 
<dt><b>-d | --daemonize</b></dt> 
<dd>Daemonize Conky, aka fork to background.</dd> 
<dt><b>-D | --debug</b></dt> 
<dd>Increase debugging output, ie. -DD for more debugging.</dd> 
<dt><b>-f | --font=</b> <b>FONT</b></dt> 
<dd>Font to use. Only available with build flag BUILD_X11 enabled.</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Prints command line help and exits.</dd> 
<dt><b>-i</b> <b>COUNT</b></dt> 
<dd>Number of times to update Conky (and quit).</dd> 
<dt><b>-o | --own-window</b></dt> 
<dd>Create own window to draw. Only available with build flag BUILD_X11 enabled.</dd> 
<dt><b>-p | --pause=</b> <b>SECONDS</b></dt> 
<dd>Time to pause/wait before actually starting Conky.</dd> 
<dt><b>-q | --quiet</b></dt> 
<dd>Run Conky in 'quiet mode' (ie. no output).</dd> 
<dt><b>-t | --text=</b> <b>TEXT</b></dt> 
<dd>Text to render, remember single quotes, like -t ' $uptime '.</dd> 
<dt><b>-u | --interval=</b> <b>SECONDS</b></dt> 
<dd>Update interval.</dd> 
<dt><b>-U | --unique</b></dt> 
<dd>Conky won’t start if another Conky process is already running. Implemented only for Linux, FreeBSD, NetBSD, OpenBSD and Haiku.</dd> 
<dt><b>-v | -V | --version</b></dt> 
<dd>Prints version, build information and general info. Exits after printing.</dd> 
<dt><b>-w | --window-id=</b> <b>WIN_ID</b></dt> 
<dd>Window id to draw. Only available with build flag BUILD_X11 enabled.</dd> 
<dt><b>-x</b> <b>X_COORDINATE</b></dt> 
<dd>X position.</dd> 
<dt><b>-X | --display=</b> <b>DISPLAY</b></dt> 
<dd>X11 display to use. Only available with build flag BUILD_X11 enabled.</dd> 
<dt><b>-y</b> <b>Y_COORDINATE</b></dt> 
<dd>Y position.</dd>
</dl> <h2>CONFIGURATION SETTINGS</h2>
<p>This is a listing of global configuration options for Conky. These are placed in the conky.config section of your configuration file, before conky.text.</p>
<p>The default configuration file location is ~/.config/conky/conky.conf or ${sysconfdir}/conky/conky.conf. On most systems, $sysconfdir is /etc, and you can find the sample config file there in /etc/conky/conky.conf.</p>
<p>You might want to copy the default config to ~/.config/conky/conky.conf and then start modifying it. User configs can be found at https://github.com/brndnmtthws/conky/wiki/Configs.</p>
<p>Optional arguments are generally denoted with paretheses (i.e., (optional)).</p>
<dl> 
<dt><b>alignment</b></dt> 
<dd>Aligned position on screen, may be none or one of:</dd>
</dl> 
<table> <tr> <td>top_left (or tl)</td> <td style="text-align: center;">top_middle (or tm)</td> <td style="text-align: right;">top_right (or tr)</td> </tr> <tr> <td>middle_left (or ml)</td> <td style="text-align: center;">middle_middle (or mm)</td> <td style="text-align: right;">middle_right (or mr)</td> </tr> <tr> <td>bottom_left (or bl)</td> <td style="text-align: center;">bottom_middle (or bm)</td> <td style="text-align: right;">bottom_right (or br)</td> </tr>
</table>
<p>In case of panel and dock windows, it might make more sense to use one of the following aliases:</p>

<table> <tr style="border-bottom-style: solid;"> <td style="text-align: center;">Alias</td> <td style="text-align: center;">Value</td> </tr> <tr> <td style="text-align: center;">top</td> <td style="text-align: center;">top_middle</td> </tr> <tr> <td style="text-align: center;">left</td> <td style="text-align: center;">middle_left</td> </tr> <tr> <td style="text-align: center;">right</td> <td style="text-align: center;">middle_right</td> </tr> <tr> <td style="text-align: center;">bottom</td> <td style="text-align: center;">bottom_middle</td> </tr> <tr> <td style="text-align: center;">center</td> <td style="text-align: center;">middle_middle</td> </tr>
</table>
<p>See also gap_x and gap_y settings.</p> <dl> 
<dt><b>append_file</b></dt> 
<dd>Append the file given as argument.</dd> 
<dt><b>background</b></dt> 
<dd>Boolean value, if true, Conky will be forked to background when started.</dd> 
<dt><b>border_inner_margin</b></dt> 
<dd>Inner border margin in pixels (the margin between the border and text).</dd> 
<dt><b>border_outer_margin</b></dt> 
<dd>Outer border margin in pixels (the margin between the border and the edge of the window).</dd> 
<dt><b>border_width</b></dt> 
<dd>Border width in pixels.</dd> 
<dt><b>colorN</b></dt> 
<dd>Predefine a color for use inside conky.text segments. Substitute N by a digit between 0 and 9, inclusively. When specifying the color value in hex, omit the leading hash (#).</dd> 
<dt><b>console_bar_fill</b></dt> 
<dd>A character to fill the console bars.</dd>
</dl> <p>Default: #</p> <dl> 
<dt><b>console_bar_unfill</b></dt> 
<dd>A character to unfill the console bars.</dd>
</dl> <p>Default: .</p> <dl> 
<dt><b>console_graph_ticks</b></dt> 
<dd>A comma-separated list of strings to use as the bars of a graph output to console/shell. The first list item is used for the minimum bar height and the last item is used for the maximum, e.g. &quot; ,_,=,#&quot;.</dd> 
<dt><b>cpu_avg_samples</b></dt> 
<dd>The number of samples to average for CPU monitoring.</dd> 
<dt><b>default_bar_height</b></dt> 
<dd>Specify a default height for bars.</dd>
</dl> <p>Default: 6</p> <dl> 
<dt><b>default_bar_width</b></dt> 
<dd>Specify a default width for bars. If not specified, the default value is 0, which causes the bar to expand to fit the width of your Conky window. If you set out_to_console = true, the default value will be 10 for the text version of the bar.</dd> 
<dt><b>default_color</b></dt> 
<dd>Default color and border color.</dd> 
<dt><b>default_gauge_height</b></dt> 
<dd>Specify a default height for gauges.</dd>
</dl> <p>Default: 25</p> <dl> 
<dt><b>default_gauge_width</b></dt> 
<dd>Specify a default width for gauges.</dd>
</dl> <p>Default: 40</p> <dl> 
<dt><b>default_graph_height</b></dt> 
<dd>Specify a default height for graphs.</dd>
</dl> <p>Default: 25</p> <dl> 
<dt><b>default_graph_width</b></dt> 
<dd>Specify a default width for graphs. If not specified, the default value is 0, which causes the graph to expand to fit the width of your Conky window. If you set out_to_console = true, the text version of the graph will actually have no width and you will need to set a sensible default or set the height and width of each graph individually.</dd> 
<dt><b>default_outline_color</b></dt> 
<dd>Default outline color.</dd> 
<dt><b>default_shade_color</b></dt> 
<dd>Default shading color and border’s shading color.</dd> 
<dt><b>detect_battery</b></dt> 
<dd>One or more batteries to check in order to use update_interval_on_battery (comma separated).</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>disable_auto_reload</b></dt> 
<dd>Enable to disable the inotify-based auto config reload feature.</dd> 
<dt><b>diskio_avg_samples</b></dt> 
<dd>The number of samples to average for disk I/O monitoring.</dd> 
<dt><b>display</b></dt> 
<dd>Specify an X display to connect to.</dd> 
<dt><b>double_buffer</b></dt> 
<dd>Use the Xdbe extension? (eliminates flicker) It is highly recommended to use own window with this one so double buffer won’t be so big.</dd> 
<dt><b>draw_blended</b></dt> 
<dd>Boolean, blend when rendering drawn image? Some images blend incorrectly breaking alpha with ARBG visuals. This provides a possible work around by disabling blending.</dd>
</dl> <p>Default: True</p> <dl> 
<dt><b>draw_borders</b></dt> 
<dd>Draw borders around text.</dd> 
<dt><b>draw_graph_borders</b></dt> 
<dd>Draw borders around graphs.</dd> 
<dt><b>draw_outline</b></dt> 
<dd>Draw outlines.</dd> 
<dt><b>draw_shades</b></dt> 
<dd>Draw shades.</dd> 
<dt><b>extra_newline</b></dt> 
<dd>Put an extra newline at the end when writing to stdout, useful for writing to awesome’s wiboxes.</dd> 
<dt><b>font</b></dt> 
<dd>Font name in X, xfontsel can be used to get a nice font.</dd> 
<dt><b>fontN</b></dt> 
<dd>Predefine a font to be used in conky.text segments. Substitute N by a number between 0 and 9 inclusive. Use the same format as a font variable.</dd> 
<dt><b>forced_redraw</b></dt> 
<dd>Boolean value, if true, Conky will redraw everything when you switch the workspace. This may cause delays/flickering on some WMs.</dd> 
<dt><b>format_human_readable</b></dt> 
<dd>If enabled, values which are in bytes will be printed in human readable format (i.e., KiB, MiB, etc). If disabled, the number of bytes is printed instead.</dd> 
<dt><b>gap_x</b></dt> 
<dd>Gap, in pixels, between right or left border of screen, same as passing -x at command line, e.g. gap_x 10. For other position related stuff, see alignment.</dd> 
<dt><b>gap_y</b></dt> 
<dd>Gap, in pixels, between top or bottom border of screen, same as passing -y at command line, e.g. gap_y 10. For other position related stuff, see alignment.</dd> 
<dt><b>github_token</b></dt> 
<dd>Specify API token for GitHub notifications.</dd>
</dl> <p>Create an API token at https://github.com/settings/tokens/new?scopes=notifications&amp;description=conky.</p> <dl> 
<dt><b>graph_gradient_mode</b> <b>(rgb|hcl|hsv)</b></dt> 
<dd>Changes the color space used for interpolation. Arguments are hcl, hsv, and rgb (default).</dd>
</dl> <p>Default: rgb</p> <dl> 
<dt><b>hddtemp_host</b></dt> 
<dd>Hostname to connect to for hddtemp objects.</dd>
</dl> <p>Default: 127.0.0.1</p> <dl> 
<dt><b>hddtemp_port</b></dt> 
<dd>Port to use for hddtemp connections.</dd>
</dl> <p>Default: 7634</p> <dl> 
<dt><b>http_port</b></dt> 
<dd>Port to listen to for HTTP connections. Default value is 10080, but is blocked by Firefox and Chrome, so you really want to change it.</dd>
</dl> <p>Default: 10080</p> <dl> 
<dt><b>http_refresh</b></dt> 
<dd>When this is set the page generated with out_to_http will automatically refresh each interval.</dd> 
<dt><b>if_up_strictness</b></dt> 
<dd>How strict should if_up be when testing an interface for being up? The value is one of up (default), link or address, to check for the interface being solely up, being up and having link or being up, having link and an assigned IP address.</dd>
</dl> <p>Default: up</p> <dl> 
<dt><b>imap</b> <b>host user pass [`-i interval (in seconds)'] [“-f `folder'”] [`-p port'] [“-e `command'”] [`-r retries']</b></dt> 
<dd>Default global IMAP server. Default port is 143, default folder is `INBOX', default interval is 5 minutes, and default number of retries before giving up is 5. If the password is supplied as ’*’, you will be prompted to enter the password when Conky starts.</dd> 
<dt><b>imlib_cache_flush_interval</b></dt> 
<dd>Interval (in seconds) to flush Imlib2 cache.</dd> 
<dt><b>imlib_cache_size</b></dt> 
<dd>Imlib2 image cache size, in bytes. Increase this value if you use $image lots. Set to 0 to disable the image cache.</dd>
</dl> <p>Default: 4194304</p> <dl> 
<dt><b>lowercase</b></dt> 
<dd>Boolean value, if true, text is rendered in lower case.</dd> 
<dt><b>lua_draw_hook_post</b> <b>function_name [`function arguments']</b></dt> 
<dd>This function, if defined, will be called by Conky through each iteration after drawing to the window. Requires X support. Takes any number of optional arguments. Use this hook for drawing things on top of what Conky draws. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>lua_draw_hook_pre</b> <b>function_name [`function arguments']</b></dt> 
<dd>This function, if defined, will be called by Conky through each iteration before drawing to the window. Requires X support. Takes any number of optional arguments. Use this hook for drawing things on top of what Conky draws. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>lua_load</b></dt> 
<dd>List of Lua script paths to load at startup in order to provide Lua functions for other hooks. Listed files are loaded (executed) before `lua_startup_hook' and can (but shouldn’t) run code in global scope.</dd>
</dl> <p>Paths are `;' (semicolon) separated, and can be relative to the config file path, or absolute.</p>
<p>The paths were previously ’ ’ (space) separated, this functionality is still supported if `;' isn’t found, but is deprecated and will be removed in future versions. Empty paths are skipped so `./example file.lua;' is valid.</p> <dl> 
<dt><b>lua_mouse_hook</b> <b>function_name</b></dt> 
<dd>This function, if defined, will be called by Conky upon receiving mouse events from X or Wayland. A table containing event information will be passed to this function as the first argument. Use this hook for detecting mouse input and acting on it. Conky requires that the function declaration has a `conky_' prefix to prevent accidental calls to the wrong function.</dd> 
<dt><b>lua_shutdown_hook</b> <b>function_name [`function arguments']</b></dt> 
<dd>This function, if defined, will be called by Conky at shutdown or when the configuration is reloaded. Use this hook to clean up after yourself, such as freeing memory which has been allocated by external libraries via Lua. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>lua_startup_hook</b> <b>function_name [`function arguments']</b></dt> 
<dd>This function, if defined, will be called by Conky at startup or when the configuration is reloaded. Use this hook to initialize values, or for any run-once applications. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>mail_spool</b></dt> 
<dd>Mail spool for mail checking.</dd> 
<dt><b>max_port_monitor_connections</b></dt> 
<dd>Allow each port monitor to track at most this many connections.</dd>
</dl> <p>Default: 256</p> <dl> 
<dt><b>max_text_width</b> <b>integer_number</b></dt> 
<dd>When a line in the output contains `width' chars and the end isn’t reached, the next char will start on a new line. If you want to make sure that lines don’t get broken, set `width' to 0.</dd> 
<dt><b>max_user_text</b> <b>integer_number</b></dt> 
<dd>Maximum size of user text buffer in bytes, i.e. text inside conky.text section in config file.</dd>
</dl> <p>Default: 16384</p> <dl> 
<dt><b>maximum_width</b> <b>integer_number</b></dt> 
<dd>Maximum width of window.</dd> 
<dt><b>minimum_height</b> <b>integer_number</b></dt> 
<dd>Minimum height of the window.</dd> 
<dt><b>minimum_width</b> <b>integer_number</b></dt> 
<dd>Minimum width of window.</dd> 
<dt><b>mpd_host</b></dt> 
<dd>Host of MPD server.</dd> 
<dt><b>mpd_password</b></dt> 
<dd>MPD server password.</dd> 
<dt><b>mpd_port</b></dt> 
<dd>Port of MPD server.</dd> 
<dt><b>music_player_interval</b></dt> 
<dd>Music player thread update interval.</dd>
</dl> <p>Default: update interval</p> <dl> 
<dt><b>mysql_db</b></dt> 
<dd>MySQL database to use.</dd>
</dl> <p>Default: mysql</p> <dl> 
<dt><b>mysql_host</b></dt> 
<dd>Host of MySQL server</dd>
</dl> <p>Default: localhost</p> <dl> 
<dt><b>mysql_password</b></dt> 
<dd>Password of the MySQL user. Place it between &quot;-chars. When this is not set there is no password used.</dd> 
<dt><b>mysql_port</b></dt> 
<dd>Port of MySQL server.</dd> 
<dt><b>mysql_user</b></dt> 
<dd>MySQL user name to use when connecting to the server. Defaults to your username.</dd> 
<dt><b>net_avg_samples</b></dt> 
<dd>The number of samples to average for net data.</dd> 
<dt><b>no_buffers</b></dt> 
<dd>Subtract (file system) buffers from used memory.</dd> 
<dt><b>nvidia_display</b></dt> 
<dd>The display that the nvidia variable will used.</dd>
</dl> <p>Default: $DISPLAY</p> <dl> 
<dt><b>out_to_console</b></dt> 
<dd>Print text to stdout.</dd> 
<dt><b>out_to_http</b></dt> 
<dd>Let conky act as a small http-server serving its text.</dd> 
<dt><b>out_to_ncurses</b></dt> 
<dd>Print text in the console, but use ncurses so that conky can print the text of a new update over the old text. (In the future this will provide more useful things).</dd> 
<dt><b>out_to_stderr</b></dt> 
<dd>Print text to stderr.</dd> 
<dt><b>out_to_wayland</b></dt> 
<dd>Open a Wayland window to display output.</dd> 
<dt><b>out_to_x</b></dt> 
<dd>When set to no, there will be no output in X (useful when you also use things like out_to_console). If you set it to no, make sure that it’s placed before all other X-related setting (take the first line of your configfile to be sure).</dd>
</dl> <p>Default: True</p> <dl> 
<dt><b>override_utf8_locale</b></dt> 
<dd>Force UTF8. Requires XFT.</dd> 
<dt><b>overwrite_file</b></dt> 
<dd>Overwrite the file given as argument.</dd> 
<dt><b>own_window</b></dt> 
<dd>Boolean, draw conky in own window instead of drawing on root window.</dd> 
<dt><b>own_window_argb_value</b> <b>integer_number</b></dt> 
<dd>When ARGB visuals are enabled, this use this to modify the alpha value used. Valid range is 0-255, where 0 is 0% opacity, and 255 is 100% opacity.</dd>
</dl> <p>Default: 255</p> <dl> 
<dt><b>own_window_argb_visual</b></dt> 
<dd>Boolean, use ARGB visual? ARGB can be used for real transparency, note that a composite manager is required on X11. This option will not work as desired (in most cases) in conjunction with `own_window_type override'.</dd> 
<dt><b>own_window_class</b></dt> 
<dd>Manually set the WM_CLASS name.</dd>
</dl> <p>Default: Conky</p> <dl> 
<dt><b>own_window_colour</b> <b>color</b></dt> 
<dd>If own_window_transparent no, set a specified background colour. Takes either a hex value (e.g. `#ffffff'), a shorthand hex value (e.g. `#fff'), or a valid RGB name (see /usr/lib/X11/rgb.txt).</dd>
</dl> <p>Default: black</p> <dl> 
<dt><b>own_window_hints</b> <b>hint(,hint)</b>*</dt> 
<dd>If own_window is set, on X11 you may specify comma separated window manager hints to affect the way Conky displays.</dd>
</dl> <p>Following hints are some of the standard WM specification ones: - above indicates that conky should be on top of most windows. - below indicates that conky should be below most windows. - skip_pager indicates that conky should not be included on a Pager. <b>Implied if</b> own_window_type is `dock' or `panel'. - skip_taskbar indicates that conky should not be included on a taskbar. <b>Implied if</b> own_window_type is `dock' or `panel'. - sticky indicates that the Window Manager SHOULD keep conky’s position fixed on the screen, even when the virtual desktop scrolls. - undecorated indicates that conky shouldn’t have any window decorations (e.g. title bar). <b>Implied if</b> own_window_type is `dock' or `panel'.</p>
<p>Notes: - Use own_window_type='desktop' setting as another way to implement many of these hints implicitly. - If you use own_window_type='override', window manager hints have no meaning and are ignored.</p> <dl> 
<dt><b>own_window_title</b></dt> 
<dd>Allows overriding conky window name.</dd>
</dl> <p>Default: conky ()</p> <dl> 
<dt><b>own_window_transparent</b></dt> 
<dd>Make conky window transparent. If own_window_argb_visual is enabled, sets background opacity to 0%.</dd>
</dl> <p>Default: false</p> <dl> 
<dt><b>own_window_type</b> <b>(normal|desktop|dock|panel|utility|override)</b></dt> 
<dd>If own_window is set, under X11 you can specify type of window conky displayed as:</dd>
</dl> <ul> <li>normal mode makes conky show as normal window. This mode can be configured with use of own_window_hints setting.</li> <li>desktop windows are special windows that have no window decorations, are always visible on the desktop, do not appear in pager or taskbar, and are sticky across all workspaces. Many DEs include desktop windows for background, icons and desktop menu, in those cases it might be better to use normal or one of the below options, as those will cover conky when they’re clicked on.</li> <li>dock windows are placed on screen edges. They’re the same as desktop in most respects, but render on top of desktop windows and below normal ones. Conky doesn’t define struts for this window type, but some WMs might still implicitly avoid placing windows on top of it.</li> <li>panel windows are similar to dock windows, but they also reserve space <i>along a workarea edge</i> (like taskbars), preventing maximized windows from overlapping them. The edge is chosen based on final conky position and size, and workarea dimensions, to ensure normal windows have most free space available. For WMs that “cut out” entirely covered screens from reserved area, the edge will be chosen based on alignment setting.</li> <li>utility windows are persistent utility windows (e.g. a palette or toolbox). They appear on top of other windows (in the same group), but otherwise behave much like normal windows.</li> <li>override windows are drawn directly on root window (desktop background) and are not under the control of the window manager. These will not work with DEs which draw desktop icons via custom panels/windows as those will cover conky. own_window_hints are ignored for override windows.</li>
</ul>
<p>To make conky mount on root window, set own_window to false.</p>
<p>Default: normal</p> <dl> 
<dt><b>pad_percents</b></dt> 
<dd>Pad percentages to this many decimals (0 = no padding).</dd> 
<dt><b>pop3</b> <b>host user pass [`-i interval (in seconds)'] [`-p port'] [“-e `command'”] [`-r retries']</b></dt> 
<dd>Default global POP3 server. Arguments are: host user pass [-i interval (in seconds)] [-p port] [-e 'command'] [-r retries]. Default port is 110, default interval is 5 minutes, and default number of retries before giving up is 5. If the password is supplied as ’*’, you will be prompted to enter the password when Conky starts.</dd> 
<dt><b>short_units</b></dt> 
<dd>Shortens units to a single character (kiB-&gt;k, GiB-&gt;G, etc.).</dd> 
<dt><b>show_graph_range</b></dt> 
<dd>Shows the time range covered by a graph.</dd> 
<dt><b>show_graph_scale</b></dt> 
<dd>Shows the maximum value in scaled graphs.</dd> 
<dt><b>stippled_borders</b></dt> 
<dd>Border stippling (dashing) in pixels.</dd> 
<dt><b>store_graph_data_explicitly</b></dt> 
<dd>Enable storing graph data explicitly by ID. This avoids resets while using conditional colors. This option should be disabled while using graphs indirectly e.g. via execpi or lua_parse. Otherwise the graph stays emtpy.</dd>
</dl> <p>Default: true</p> <dl> 
<dt><b>temperature_unit</b></dt> 
<dd>Desired output unit of all objects displaying a temperature. Parameters are either fahrenheit or celsius.</dd>
</dl> <p>Default: celsius</p> <dl> 
<dt><b>templateN</b></dt> 
<dd>Define a template for later use inside conky.text segments. Substitute N by a digit between 0 and 9, inclusively. The value of the variable is being inserted into the stuff inside conky.text at the corresponding position, but before some substitutions are applied:</dd>
</dl> <ul> <li>\\n -&gt; newline</li> <li>\\ -&gt; backslash</li> <li>\\ -&gt; space</li> <li>\\N -&gt; template argument N (starting from 1)</li>
</ul> <dl> 
<dt><b>text_buffer_size</b> <b>integer_number</b></dt> 
<dd>Size of the standard text buffer in bytes. This buffer is used for intermediary text, such as individual lines, output from $exec vars, and various other variables. Increasing the size of this buffer can drastically reduce Conky’s performance, but will allow for more text display per variable. The size of this buffer cannot be smaller than the default value of 256 bytes.</dd>
</dl> <p>Default: 256</p> <dl> 
<dt><b>times_in_seconds</b></dt> 
<dd>If true, variables that output times output a number that represents seconds. This doesn’t affect $time, $tztime and $utime.</dd> 
<dt><b>top_cpu_separate</b></dt> 
<dd>If true, cpu in top will show usage of one processor’s power. If false, cpu in top will show the usage of all processors’ power combined.</dd> 
<dt><b>top_name_verbose</b></dt> 
<dd>If true, top name shows the full command line of each process, including arguments (whenever possible). Otherwise, only the basename is displayed.</dd>
</dl> <p>Default: false</p> <dl> 
<dt><b>top_name_width</b></dt> 
<dd>Width for $top name value in characters.</dd>
</dl> <p>Default: 15</p> <dl> 
<dt><b>total_run_times</b></dt> 
<dd>Total number of times for Conky to update before quitting. Zero makes Conky run forever.</dd> 
<dt><b>units_spacer</b></dt> 
<dd>String to place between values and units.</dd>
</dl> <p>Default: ’’ (empty string)</p> <dl> 
<dt><b>update_interval</b> <b>seconds</b></dt> 
<dd>Update interval.</dd> 
<dt><b>update_interval_on_battery</b> <b>seconds</b></dt> 
<dd>Update interval when running on battery power.</dd> 
<dt><b>uppercase</b></dt> 
<dd>Boolean value, if true, text is rendered in upper case.</dd> 
<dt><b>use_spacer</b></dt> 
<dd>Adds spaces around certain objects to stop them from moving other things around. May be none (default) or left or right. The old true/false values are deprecated and default to right/none respectively. Note that this only helps if you are using a mono font, such as Bitstream Vera Sans Mono.</dd>
</dl> <p>Default: none</p> <dl> 
<dt><b>use_xft</b></dt> 
<dd>Use Xft (anti-aliased font and stuff).</dd> 
<dt><b>xftalpha</b></dt> 
<dd>Alpha of Xft font. Must be a value at or between 1 and 0.</dd> 
<dt><b>xinerama_head</b></dt> 
<dd>Specify a Xinerama head.</dd>
</dl> <h2>OBJECTS/VARIABLES</h2>
<p>To configure what Conky displays, you must supply some variables in the conky.text section of your configuration. In this secton you’ll find a listing of the available variables. Some of them may require build options to be enabled at compile time for them to work.</p>
<p>Colours are parsed using XParseColor(), there might be a list of them: /usr/share/X11/rgb.txt. Colour can be also in #rrggbb format (hex).</p>
<p>Some objects may create threads, and sometimes these threads will not be destroyed until Conky terminates. There is no way to destroy or clean up threads while Conky is running. For example, if you use an MPD variable, the MPD thread will keep running until Conky dies. Some threaded objects will use one of the parameters as a key, so that you only have 1 relevant thread running (for example, the $curl, and $rss objects launch one thread per URI).</p>
<p>Optional arguments are generally denoted with paretheses (i.e., (optional)).</p>
<dl> 
<dt><b>acpiacadapter</b> <b>(adapter)</b></dt> 
<dd>ACPI AC adapter state. On linux, the adapter option specifies the subfolder of /sys/class/power_supply containing the state information (tries AC and ADP1 if there is no argument given). Non-linux systems ignore it.</dd> 
<dt><b>acpifan</b></dt> 
<dd>ACPI fan state.</dd> 
<dt><b>acpitemp</b></dt> 
<dd>ACPI temperature in C.</dd> 
<dt><b>addr</b> <b>(interface)</b></dt> 
<dd>IP address for an interface, or “No Address” if no address is assigned.</dd> 
<dt><b>addrs</b> <b>(interface)</b></dt> 
<dd>IP addresses for an interface (if one - works like addr). Linux only.</dd> 
<dt><b>adt746xcpu</b></dt> 
<dd>CPU temperature from therm_adt746x.</dd> 
<dt><b>adt746xfan</b></dt> 
<dd>Fan speed from therm_adt746x.</dd> 
<dt><b>alignc</b> <b>(num)</b></dt> 
<dd>Align text to centre.</dd> 
<dt><b>alignr</b> <b>(num)</b></dt> 
<dd>Right-justify text, with space of N.</dd> 
<dt><b>apcupsd</b> <b>host port</b></dt> 
<dd>Sets up the connection to apcupsd daemon. Prints nothing.</dd>
</dl> <p>Default: localhost:3551</p> <dl> 
<dt><b>apcupsd_cable</b></dt> 
<dd>Prints the UPS connection type.</dd> 
<dt><b>apcupsd_charge</b></dt> 
<dd>Current battery capacity in percent.</dd> 
<dt><b>apcupsd_lastxfer</b></dt> 
<dd>Reason for last transfer from line to battery.</dd> 
<dt><b>apcupsd_linev</b></dt> 
<dd>Nominal input voltage.</dd> 
<dt><b>apcupsd_load</b></dt> 
<dd>Current load in percent.</dd> 
<dt><b>apcupsd_loadbar</b></dt> 
<dd>Bar showing current load.</dd> 
<dt><b>apcupsd_loadgauge</b> <b>(height),(width)</b></dt> 
<dd>Gauge that shows current load.</dd> 
<dt><b>apcupsd_loadgraph</b> <b>(height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>History graph of current load.</dd> 
<dt><b>apcupsd_model</b></dt> 
<dd>Prints the model of the UPS.</dd> 
<dt><b>apcupsd_name</b></dt> 
<dd>Prints the UPS user-defined name.</dd> 
<dt><b>apcupsd_status</b></dt> 
<dd>Prints current status (on-line, on-battery).</dd> 
<dt><b>apcupsd_temp</b></dt> 
<dd>Current internal temperature.</dd> 
<dt><b>apcupsd_timeleft</b></dt> 
<dd>Time left to run on battery.</dd> 
<dt><b>apcupsd_upsmode</b></dt> 
<dd>Prints the UPS mode (e.g. standalone).</dd> 
<dt><b>apm_adapter</b></dt> 
<dd>Display APM AC adapter status. FreeBSD, OpenBSD only.</dd> 
<dt><b>apm_battery_life</b></dt> 
<dd>Display APM battery life in percent. FreeBSD, OpenBSD only.</dd> 
<dt><b>apm_battery_time</b></dt> 
<dd>Display remaining APM battery life in hh:mm:ss or “unknown” if AC adapterstatus is on-line or charging. FreeBSD, OpenBSD only.</dd> 
<dt><b>audacious_bar</b> <b>(height),(width)</b></dt> 
<dd>Progress bar.</dd> 
<dt><b>audacious_bitrate</b></dt> 
<dd>Bitrate of current tune.</dd> 
<dt><b>audacious_channels</b></dt> 
<dd>Number of audio channels of current tune.</dd> 
<dt><b>audacious_filename</b></dt> 
<dd>Full path and filename of current tune.</dd> 
<dt><b>audacious_frequency</b></dt> 
<dd>Sampling frequency of current tune.</dd> 
<dt><b>audacious_length</b></dt> 
<dd>Total length of current tune as MM:SS.</dd> 
<dt><b>audacious_length_seconds</b></dt> 
<dd>Total length of current tune in seconds.</dd> 
<dt><b>audacious_main_volume</b></dt> 
<dd>The current volume fetched from Audacious.</dd> 
<dt><b>audacious_playlist_length</b></dt> 
<dd>Number of tunes in playlist.</dd> 
<dt><b>audacious_playlist_position</b></dt> 
<dd>Playlist position of current tune.</dd> 
<dt><b>audacious_position</b></dt> 
<dd>Position of current tune (MM:SS).</dd> 
<dt><b>audacious_position_seconds</b></dt> 
<dd>Position of current tune in seconds.</dd> 
<dt><b>audacious_status</b></dt> 
<dd>Player status (Playing/Paused/Stopped/Not running).</dd> 
<dt><b>audacious_title</b> <b>(max length)</b></dt> 
<dd>Title of current tune with optional maximum length specifier.</dd> 
<dt><b>battery</b> <b>(num)</b></dt> 
<dd>Battery status and remaining percentage capacity of ACPI or APM battery. ACPI battery number can be given as argument.</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>battery_bar</b> <b>(height),(width) (num)</b></dt> 
<dd>Battery percentage remaining of ACPI battery in a bar. ACPI battery number can be given as argument (use all to get the mean percentage remaining for all batteries).</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>battery_percent</b> <b>(num)</b></dt> 
<dd>Battery percentage remaining for ACPI battery. ACPI battery number can be given as argument (use all to get the mean percentage remaining for all batteries).</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>battery_power_draw</b> <b>(num)</b></dt> 
<dd>Battery power draw in watts</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>battery_short</b> <b>(num)</b></dt> 
<dd>Battery status and remaining percentage capacity of ACPI or APM battery. ACPI battery number can be given as argument. This mode display a short status, which means that C is displayed instead of charging, D for discharging, F for full, N for not present, E for empty and U for unknown.</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>battery_status</b> <b>(num)</b></dt> 
<dd>Battery status for ACPI battery. ACPI battery number can be given as arguments.</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>battery_time</b> <b>(num)</b></dt> 
<dd>Battery charge/discharge time remaining of ACPI battery. ACPI battery number can be given as argument.</dd>
</dl> <p>Default: BAT0</p> <dl> 
<dt><b>blink</b> <b>text_and_other_conky_vars</b></dt> 
<dd>Let `text_and_other_conky_vars' blink on and off.</dd> 
<dt><b>buffers</b></dt> 
<dd>Amount of memory buffered.</dd> 
<dt><b>cached</b></dt> 
<dd>Amount of memory cached.</dd> 
<dt><b>cat</b> <b>file</b></dt> 
<dd>Reads a file and displays the contents in conky. This is useful if you have an independent process generating output that you want to include in conky.</dd> 
<dt><b>catp</b> <b>file</b></dt> 
<dd>Reads a file and displays the contents in conky. This is useful if you have an independent process generating output that you want to include in conky. This differs from $cat in that it parses the contents of the file, so you can insert things like `${color red}hi!${color}` in your file and have it correctly parsed by Conky.</dd> 
<dt><b>cmdline_to_pid</b> <b>string</b></dt> 
<dd>PID of the first process that has string in its commandline.</dd> 
<dt><b>cmus_aaa</b></dt> 
<dd>Print aaa status of cmus (all/artist/album).</dd> 
<dt><b>cmus_album</b></dt> 
<dd>Prints the album of the current cmus song.</dd> 
<dt><b>cmus_artist</b></dt> 
<dd>Prints the artist of the current cmus song.</dd> 
<dt><b>cmus_curtime</b></dt> 
<dd>Current time of the current cmus song.</dd> 
<dt><b>cmus_date</b></dt> 
<dd>Print the date of the current cmus song.</dd> 
<dt><b>cmus_file</b></dt> 
<dd>Print the file name of the current cmus song.</dd> 
<dt><b>cmus_genre</b></dt> 
<dd>Print the genre name of the current cmus song.</dd> 
<dt><b>cmus_percent</b></dt> 
<dd>Percent of song’s progress.</dd> 
<dt><b>cmus_progress</b> <b>(height),(width)</b></dt> 
<dd>cmus’ progress bar.</dd> 
<dt><b>cmus_random</b></dt> 
<dd>Random status of cmus (on/off).</dd> 
<dt><b>cmus_repeat</b></dt> 
<dd>Repeat status of cmus (song/all/off).</dd> 
<dt><b>cmus_state</b></dt> 
<dd>Current state of cmus (playing, paused, stopped etc).</dd> 
<dt><b>cmus_timeleft</b></dt> 
<dd>Time left of the current cmus song.</dd> 
<dt><b>cmus_title</b></dt> 
<dd>Prints the title of the current cmus song.</dd> 
<dt><b>cmus_totaltime</b></dt> 
<dd>Total length of the current cmus song.</dd> 
<dt><b>cmus_track</b></dt> 
<dd>Print track number of current cmus song.</dd> 
<dt><b>color</b> <b>(color)</b></dt> 
<dd>Change drawing color to <i>color</i> which is a name of a color or a hexcode preceded with #, e.g. #0A1B2C. If you use ncurses only the following colors are supported: red, green, yellow, blue, magenta, cyan, black, and white.</dd> 
<dt><b>colorN</b></dt> 
<dd>Change drawing color to colorN configuration option, where N is a digit between 0 and 9, inclusively.</dd> 
<dt><b>combine</b> <b>var1 var2</b></dt> 
<dd>Places the lines of var2 to the right of the lines of var1 separated by the chars that are put between var1 and var2. For example: ${combine ${head /proc/cpuinfo 2} - ${head /proc/meminfo 1}} gives as output cpuinfo_line1 - meminfo_line1 on line 1 and cpuinfo_line2 - on line 2. $combine vars can also be nested to place more vars next to each other.</dd> 
<dt><b>conky_build_arch</b></dt> 
<dd>CPU architecture Conky was built for.</dd> 
<dt><b>conky_version</b></dt> 
<dd>Conky version.</dd> 
<dt><b>cpu</b> <b>(cpuN)</b></dt> 
<dd>CPU usage in percents. For SMP machines, the CPU number can be provided as an argument. ${cpu cpu0} is the total usage, and ${cpu cpuX} (X &gt;= 1) are individual CPUs.</dd> 
<dt><b>cpubar</b> <b>(cpuN) (height),(width)</b></dt> 
<dd>Bar that shows CPU usage, height is bar’s height in pixels. See $cpu for more info on SMP.</dd> 
<dt><b>cpugauge</b> <b>(cpuN) (height),(width)</b></dt> 
<dd>Elliptical gauge that shows CPU usage, height and width are gauge’s vertical and horizontal axis respectively. See $cpu for more info on SMP.</dd> 
<dt><b>cpugovernor</b> <b>(cpuN)</b></dt> 
<dd>The active CPU scaling governor, defaulting to the first core. See $cpu for more info on SMP. Linux only.</dd> 
<dt><b>cpugraph</b> <b>(cpuN) (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>CPU usage graph, with optional colours in hex, minus the #. See $cpu for more info on SMP. Uses a logarithmic scale (to see small numbers) when you use the -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>curl</b> <b>url (interval_in_minutes)</b></dt> 
<dd>Download data from URI using Curl at the specified interval. The interval may be a positive floating point value (0 is allowed), otherwise defaults to 15 minutes. Most useful when used in conjunction with Lua and the Lua API. This object is threaded, and once a thread is created it can’t be explicitly destroyed. One thread will run for each URI specified. You can use any protocol that Curl supports.</dd> 
<dt><b>desktop</b></dt> 
<dd>Number of the desktop on which conky is running or the message “Not running in X” if this is the case.</dd> 
<dt><b>desktop_name</b></dt> 
<dd>Name of the desktop on which conky is running or the message “Not running in X” if this is the case.</dd> 
<dt><b>desktop_number</b></dt> 
<dd>Number of desktops or the message “Not running in X” if this is the case.</dd> 
<dt><b>disk_protect</b> <b>device</b></dt> 
<dd>Disk protection status, if supported (needs kernel-patch). Prints either “frozen” or “free” (note the padding).</dd> 
<dt><b>diskio</b> <b>(device)</b></dt> 
<dd>Displays current disk IO. Device is optional, and takes the form of sda for /dev/sda. A block device label can be specified with label:foo and a block device partuuid can be specified with partuuid:40000000-01.</dd> 
<dt><b>diskio_read</b> <b>(device)</b></dt> 
<dd>Displays current disk IO for reads. Device as in diskio.</dd> 
<dt><b>diskio_write</b> <b>(device)</b></dt> 
<dd>Displays current disk IO for writes. Device as in diskio.</dd> 
<dt><b>diskiograph</b> <b>(device) (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Disk IO graph, colours defined in hex, minus the #. If scale is non-zero, it becomes the scale for the graph. Uses a logarithmic scale (to see small numbers) when you use -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>diskiograph_read</b> <b>(device) (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Disk IO graph for reads, colours defined in hex, minus the #. If scale is non-zero, it becomes the scale for the graph. Device as in diskio. Uses a logarithmic scale (to see small numbers) when you use -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>diskiograph_write</b> <b>(device) (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Disk IO graph for writes, colours defined in hex, minus the #. If scale is non-zero, it becomes the scale for the graph. Device as in diskio. Uses a logarithmic scale (to see small numbers) when you use -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>distribution</b></dt> 
<dd>Name of the Linux distribution. NAME is read from the /etc/os-release file with fallback on /proc/version content. Create an issue if reported information is wrong.</dd> 
<dt><b>downspeed</b> <b>(net)</b></dt> 
<dd>Download speed in suitable IEC units.</dd> 
<dt><b>downspeedf</b> <b>(net)</b></dt> 
<dd>Download speed in KiB with one decimal.</dd> 
<dt><b>downspeedgraph</b> <b>(netdev) (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m)</b></dt> 
<dd>Download speed graph, colours defined in hex, minus the #. If scale is non-zero, it defines the maximum value of the graph (in bytes per second). Uses a logarithmic scale (to see small numbers) when you use -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>draft_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails marked as draft in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>else</b></dt> 
<dd>Text to show if any of the above are not true.</dd> 
<dt><b>endif</b></dt> 
<dd>Ends an $if block.</dd> 
<dt><b>entropy_avail</b></dt> 
<dd>Current entropy available for crypto freaks.</dd> 
<dt><b>entropy_bar</b> <b>(height),(width)</b></dt> 
<dd>Normalized bar of available entropy for crypto freaks.</dd> 
<dt><b>entropy_perc</b></dt> 
<dd>Percentage of entropy available in comparison to the poolsize.</dd> 
<dt><b>entropy_poolsize</b></dt> 
<dd>Total size of system entropy pool for crypto freaks.</dd> 
<dt><b>eval</b> <b>string</b></dt> 
<dd>Evaluates given string according to the rules of conky.text interpretation, i.e. parsing any contained text object specifications into their output, any occurring `$′<i>i</i><i>n</i><i>t</i><i>o</i><i>a</i><i>s</i><i>i</i><i>n</i><i>g</i><i>l</i><i>e</i>^′^' and so on. The output is then being parsed again.</dd> 
<dt><b>exec</b> <b>command</b></dt> 
<dd>Executes a shell command and displays the output in conky. Warning: this takes a lot more resources than other variables. I’d recommend coding wanted behaviour in C/C++ and posting a patch.</dd> 
<dt><b>execbar</b> <b>(height),(width) command</b></dt> 
<dd>Same as exec, except if the first value returned is a value between 0-100, it will use that number to draw a horizontal bar. The height and width parameters are optional, and default to the default_bar_height and default_bar_width config settings, respectively.</dd> 
<dt><b>execgauge</b> <b>(height),(width) command</b></dt> 
<dd>Same as exec, except if the first value returned is a value between 0-100, it will use that number to draw a round gauge (much like a vehicle speedometer). The height and width parameters are optional, and default to the default_gauge_height and default_gauge_width config settings, respectively.</dd> 
<dt><b>execgraph</b> <b>command (height),(width) (gradient color 1) (gradient color 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Draws a horizontally scrolling graph with values from 0-100 plotted on the vertical axis. All parameters following the command are optional. Gradient colors can be specified as hexadecimal values with no 0x or # prefix. Use the -t switch to enable a temperature gradient, so that small values are “cold” with color 1 and large values are “hot” with color 2. Without the -t switch, the colors produce a horizontal gradient spanning the width of the graph. The scale parameter defines the maximum value of the graph. Use the -l switch to enable a logarithmic scale, which helps to see small values. The default size for graphs can be controlled via the default_graph_height and default_graph_width config settings. The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd>
</dl> <p>If you need to execute a command with spaces, you have a couple options:</p>
<dl> 
<dt>1.</dt> 
<dd>wrap your command in double-quotes, or</dd> 
<dt>2.</dt> 
<dd>put your command into a separate file, such as ~/bin/myscript.sh, and use that as your execgraph command.</dd>
</dl>
<p>Remember to make your script executable!</p>
<p>In the following example, we set up execgraph to display seconds (0-59) on a graph that is 50px high and 200px wide, using a temperature gradient with colors ranging from red for small values (FF0000) to yellow for large values (FFFF00). We set the scale to 60.</p>
<dl> 
 
<dd> <pre>${execgraph ~/seconds.sh 50,200 FF0000 FFFF00 60 -t}
    </pre> </dd>
</dl> <dl> 
<dt><b>execi</b> <b>interval command</b></dt> 
<dd>Same as exec, but with a specific interval in seconds. The interval can’t be less than the update_interval in your configuration. See also $texeci.</dd> 
<dt><b>execibar</b> <b>interval (height),(width) command</b></dt> 
<dd>Same as execbar, but with an interval.</dd> 
<dt><b>execigauge</b> <b>interval (height),(width) command</b></dt> 
<dd>Same as execgauge, but with an interval.</dd> 
<dt><b>execigraph</b> <b>interval command (height),(width) (gradient color 1) (gradient color 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Same as execgraph, but with an interval.</dd> 
<dt><b>execp</b> <b>command</b></dt> 
<dd>Executes a shell command and displays the output in conky. Warning: this takes a lot more resources than other variables. I’d recommend coding wanted behaviour in C/C++ and posting a patch. This differs from $exec in that it parses the output of the command, so you can insert things like `${color red}hi!${color}` in your script and have it correctly parsed by Conky. Caveats: Conky parses and evaluates the output of $execp every time Conky loops, and then destroys all the objects. If you try to use anything like $execi within an <i>e</i><i>x</i><i>e</i><i>c</i><i>p</i><i>s</i><i>t</i><i>a</i><i>t</i><i>e</i><i>m</i><i>e</i><i>n</i><i>t</i>, <i>i</i><i>t</i><i>w</i><i>i</i><i>l</i><i>l</i><i>f</i><i>u</i><i>n</i><i>c</i><i>t</i><i>i</i><i>o</i><i>n</i><i>a</i><i>l</i><i>l</i><i>y</i><i>r</i><i>u</i><i>n</i><i>a</i><i>t</i><i>t</i><i>h</i><i>e</i><i>s</i><i>a</i><i>m</i><i>e</i><i>i</i><i>n</i><i>t</i><i>e</i><i>r</i><i>v</i><i>a</i><i>l</i><i>t</i><i>h</i><i>a</i><i>t</i><i>t</i><i>h</i><i>e</i>execp statement runs, as it is created and destroyed at every interval.</dd> 
<dt><b>execpi</b> <b>interval command</b></dt> 
<dd>Same as execp, but with an interval. Note that the output from the $execpi command is still parsed and evaluated at every interval.</dd> 
<dt><b>flagged_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails marked as flagged in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>font</b> <b>(font)</b></dt> 
<dd>Specify a different font. This new font will apply to the current line and everything following. You can use a $font with no arguments to change back to the default font (much like with $color).</dd> 
<dt><b>fontN</b></dt> 
<dd>Change font to fontN configuration option, where N is a digit between 0 and 9, inclusively.</dd> 
<dt><b>format_time</b> <b>seconds format</b></dt> 
<dd>Format time given in seconds. This var only works when the times_in_seconds configuration setting is on. Format is a string that should start and end with a double quote &quot; character. The quote characters are not part of the output, ,,,(,) and \ are replaced by weeks,days,hours,minutes,seconds,(,) and . If you leave out a unit, it’s value will be expressed in the highest unit lower than the one left out. Text between ()-chars will not be visible if a replaced unit in this text is 0. If seconds is a decimal number then you can see the numbers behind the point by using followed by a number that specifies the amount of digits behind the point that you want to see (maximum 9). You can also place a `x' behind so you have all digits behind the point and no trailing zero’s. (also maximum 9).</dd> 
<dt><b>forwarded_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails marked as forwarded in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>free_bufcache</b></dt> 
<dd>Amount of memory cached or buffered, as reported by free. Linux only.</dd> 
<dt><b>free_cached</b></dt> 
<dd>Amount of memory cached, as reported by free. Linux only.</dd> 
<dt><b>freq</b> <b>(n)</b></dt> 
<dd>Returns CPU #n’s frequency in MHz. CPUs are counted from 1.</dd>
</dl> <p>Default: 1</p> <dl> 
<dt><b>freq2</b> <b>(n)</b></dt> 
<dd>Returns CPU #n’s clock speed from assembly in MHz. CPUs are counted from 1.</dd>
</dl> <p>Default: 1</p> <dl> 
<dt><b>freq_g</b> <b>(n)</b></dt> 
<dd>Returns CPU #n’s frequency in GHz. CPUs are counted from 1.</dd>
</dl> <p>Default: 1</p> <dl> 
<dt><b>fs_bar</b> <b>(height),(width) fs</b></dt> 
<dd>Bar that shows how much space is used on a file system. height is the height in pixels. fs is any file on that file system.</dd> 
<dt><b>fs_bar_free</b> <b>(height),(width) fs</b></dt> 
<dd>Bar that shows how much space is free on a file system. height is the height in pixels. fs is any file on that file system.</dd> 
<dt><b>fs_free</b> <b>(fs)</b></dt> 
<dd>Free space on a file system available for users.</dd> 
<dt><b>fs_free_perc</b> <b>(fs)</b></dt> 
<dd>Free percentage of space on a file system available for users.</dd> 
<dt><b>fs_size</b> <b>(fs)</b></dt> 
<dd>File system size.</dd> 
<dt><b>fs_type</b> <b>(fs)</b></dt> 
<dd>File system type.</dd> 
<dt><b>fs_used</b> <b>(fs)</b></dt> 
<dd>File system used space.</dd> 
<dt><b>fs_used_perc</b> <b>(fs)</b></dt> 
<dd>Percent of file system used space.</dd> 
<dt><b>gid_name</b> <b>gid</b></dt> 
<dd>Name of group with this gid.</dd> 
<dt><b>github_notifications</b></dt> 
<dd>Number of GitHub notifications.</dd> 
<dt><b>goto</b> <b>x</b></dt> 
<dd>The next element will be printed at position `x'.</dd> 
<dt><b>gw_iface</b></dt> 
<dd>Displays the default route’s interface or “multiple”/“none” accordingly.</dd> 
<dt><b>gw_ip</b></dt> 
<dd>Displays the default gateway’s IP or “multiple”/“none” accordingly.</dd> 
<dt><b>hddtemp</b> <b>(dev)</b></dt> 
<dd>Displays temperature of a selected hard disk drive as reported by the hddtemp daemon. Use hddtemp_host and hddtemp_port to specify a host and port for all hddtemp objects. If no dev parameter is given, the first disk returned by the hddtemp daemon is used.</dd> 
<dt><b>head</b> <b>logfile lines (next_check)</b></dt> 
<dd>Displays first N lines of supplied text file. The file is checked every `next_check' update. If next_check is not supplied, Conky defaults to 2. Max of 30 lines can be displayed, or until the text buffer is filled.</dd> 
<dt><b>hr</b> <b>(height)</b></dt> 
<dd>Horizontal line, height is the height in pixels.</dd> 
<dt><b>hwmon</b> <b>(dev) type n (factor offset)</b></dt> 
<dd>Hwmon sensor from sysfs (Linux 2.6). Parameter dev can be: 1. Number. e.g 1 means hwmon1. 2. Module name. e.g. k10temp means the first hwmon device whose module name is k10temp. 3. Omitted. Then the first hwmon device (hwmon0) will be used.</dd>
</dl> <p>Parameter type is either in or vol meaning voltage; fan meaning fan; temp meaning temperature. Parameter n is number of the sensor. See /sys/class/hwmon/ on your local computer. The optional arguments factor and offset allow precalculation of the raw input, which is being modified as follows: input = input * factor + offset. Note that they have to be given as decimal values (i.e. contain at least one decimal place).</p> <dl> 
<dt><b>i2c</b> <b>(dev) type n (factor offset)</b></dt> 
<dd>I2C sensor from sysfs (Linux 2.6). Parameter dev may be omitted if you have only one I2C device. Parameter type is either in or vol meaning voltage; fan meaning fan; temp meaning temperature. Parameter n is number of the sensor. See /sys/bus/i2c/devices/ on your local computer. The optional arguments factor and offset allow precalculation of the raw input, which is being modified as follows: input = input * factor + offset. Note that they have to be given as decimal values (i.e. contain at least one decimal place).</dd> 
<dt><b>i8k_ac_status</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays whether ac power is on, as listed in /proc/i8k (translated to human-readable). Beware that this is by default not enabled by i8k itself.</dd> 
<dt><b>i8k_bios</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the bios version as listed in /proc/i8k.</dd> 
<dt><b>i8k_buttons_status</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the volume buttons status as listed in /proc/i8k.</dd> 
<dt><b>i8k_cpu_temp</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the cpu temperature in Celsius, as reported by /proc/i8k.</dd> 
<dt><b>i8k_left_fan_rpm</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the left fan’s rate of rotation, in revolutions per minute as listed in /proc/i8k. Beware, some laptops i8k reports these fans in reverse order.</dd> 
<dt><b>i8k_left_fan_status</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the left fan status as listed in /proc/i8k (translated to human-readable). Beware, some laptops i8k reports these fans in reverse order.</dd> 
<dt><b>i8k_right_fan_rpm</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the right fan’s rate of rotation, in revolutions per minute as listed in /proc/i8k. Beware, some laptops i8k reports these fans in reverse order.</dd> 
<dt><b>i8k_right_fan_status</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the right fan status as listed in /proc/i8k (translated to human-readable). Beware, some laptops i8k reports these fans in reverse order.</dd> 
<dt><b>i8k_serial</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays your laptop serial number as listed in /proc/i8k.</dd> 
<dt><b>i8k_version</b></dt> 
<dd>If running the i8k kernel driver for Inspiron laptops, displays the version formatting of /proc/i8k.</dd> 
<dt><b>ibm_brightness</b></dt> 
<dd>If running the IBM ACPI, displays the brigtness of the laptops’s LCD (0-7).</dd> 
<dt><b>ibm_fan</b></dt> 
<dd>If running the IBM ACPI, displays the fan speed.</dd> 
<dt><b>ibm_temps</b> <b>N</b></dt> 
<dd>If running the IBM ACPI, displays the temperatures from the IBM temperature sensors (N=0..7) Sensor 0 is on the CPU, 3 is on the GPU.</dd> 
<dt><b>ibm_thinklight</b></dt> 
<dd>If running the IBM ACPI, displays the status of your ThinkLight™. Value is either `on', `off' or `unknown'.</dd> 
<dt><b>ibm_volume</b></dt> 
<dd>If running the IBM ACPI, displays the “master” volume, controlled by the volume keys (0-14).</dd> 
<dt><b>ical</b> <b>number file</b></dt> 
<dd>Shows title of event number `number' in the ical (RFC 5545) file `file'. The events are first ordered by starting time, events that started in the past are ignored. The events that are shown are the VEVENTS, the title that is shown is the SUMMARY and the starting time used for sorting is DTSTART.</dd> 
<dt><b>iconv_start</b> <b>codeset_from codeset_to</b></dt> 
<dd>Convert text from one codeset to another using GNU iconv. Needs to be stopped with iconv_stop.</dd> 
<dt><b>iconv_stop</b></dt> 
<dd>Stop iconv codeset conversion.</dd> 
<dt><b>if_empty</b> <b>(var)</b></dt> 
<dd>if conky variable VAR is empty, display everything between $if_empty and the matching $endif.</dd> 
<dt><b>if_existing</b> <b>file (string)</b></dt> 
<dd>if FILE exists, display everything between if_existing and the matching <i>e</i><i>n</i><i>d</i><i>i</i><i>f</i>.<i>T</i><i>h</i><i>e</i><i>o</i><i>p</i><i>t</i><i>i</i><i>o</i><i>n</i><i>a</i><i>l</i><i>s</i><i>e</i><i>c</i><i>o</i><i>n</i><i>d</i><i>p</i><i>a</i><i>r</i><i>a</i><i>m</i><i>e</i><i>t</i><i>e</i><i>r</i><i>c</i><i>h</i><i>e</i><i>c</i><i>k</i><i>s</i><i>f</i><i>o</i><i>r</i><i>F</i><i>I</i><i>L</i><i>E</i><i>c</i><i>o</i><i>n</i><i>t</i><i>a</i><i>i</i><i>n</i><i>i</i><i>n</i><i>g</i><i>t</i><i>h</i><i>e</i><i>s</i><i>p</i><i>e</i><i>c</i><i>i</i><i>f</i><i>i</i><i>e</i><i>d</i><i>s</i><i>t</i><i>r</i><i>i</i><i>n</i><i>g</i><i>a</i><i>n</i><i>d</i><i>p</i><i>r</i><i>i</i><i>n</i><i>t</i><i>s</i><i>e</i><i>v</i><i>e</i><i>r</i><i>y</i><i>t</i><i>h</i><i>i</i><i>n</i><i>g</i><i>b</i><i>e</i><i>t</i><i>w</i><i>e</i><i>e</i><i>n</i>if_existing and the matching $endif.</dd> 
<dt><b>if_gw</b></dt> 
<dd>if there is at least one default gateway, display everything between $if_gw and the matching $endif.</dd> 
<dt><b>if_match</b> <b>expression</b></dt> 
<dd>Evaluates the given boolean expression, printing everything between $if_match and the matching $endif depending on whether the evaluation returns true or not. Valid expressions consist of a left side, an operator and a right side. Left and right sides are being parsed for contained text objects before evaluation.</dd>
</dl> <p>Recognised left and right side types are:</p>
<ul> <li><b>double</b>: Argument consists of only digits and a single dot.</li> <li><b>long</b>: Argument consists of only digits.</li> <li><b>string</b>: Argument is enclosed in quotation marks (&quot;).</li>
</ul>
<p>Valid operands are:</p>
<ul> <li>&lt; or &gt;</li> <li>&lt;= or &gt;=</li> <li>== or !=</li>
</ul> <dl> 
<dt><b>if_mixer_mute</b> <b>(mixer)</b></dt> 
<dd>If mixer exists, display everything between $if_mixer_mute and the matching $endif. If no mixer is specified, “Vol” is used.</dd> 
<dt><b>if_mounted</b> <b>(mountpoint)</b></dt> 
<dd>if MOUNTPOINT is mounted, display everything between $if_mounted and the matching $endif.</dd> 
<dt><b>if_mpd_playing</b></dt> 
<dd>if mpd is playing or paused, display everything between $if_mpd_playing and the matching $endif.</dd> 
<dt><b>if_pa_sink_muted</b></dt> 
<dd>If Pulseaudio’s default sink is muted, display everything between $if_pa_sink_muted and the corresponding $else or $endif.</dd> 
<dt><b>if_pa_source_muted</b></dt> 
<dd>If Pulseaudio’s default source (e.g. your microphone) is muted, display everything between $if_pa_source_muted and the corresponding $else or $endif.</dd> 
<dt><b>if_pa_source_running</b></dt> 
<dd>If Pulseaudio’s default source is running (e.g. a program is accessing your microphone), display everything between $if_pa_source_running and the corresponding $else or $endif.</dd> 
<dt><b>if_running</b> <b>(process)</b></dt> 
<dd>If PROCESS is running, display everything between $if_running and the corresponding $else or $endif. Note that PROCESS may be either a full command line with arguments (without the directory prefix), or simply the name of an executable. For example, either of the following will be true if there is a running process with the command line /usr/bin/conky -u 5: * ${if_running conky -u 5} or * ${if_running conky}</dd>
</dl> <p>It is important not to include trailing spaces. For example, ${if_running conky } will be false.</p> <dl> 
<dt><b>if_smapi_bat_installed</b> <b>(INDEX)</b></dt> 
<dd>when using smapi, if the battery with index INDEX is installed, display everything between $if_smapi_bat_installed and the matching $endif.</dd> 
<dt><b>if_up</b> <b>(interface)</b></dt> 
<dd>if INTERFACE exists and is up, display everything between $if_up and the matching $endif.</dd> 
<dt><b>if_updatenr</b> <b>(updatenr)</b></dt> 
<dd>If it’s the UPDATENR-th time that conky updates, display everything between $if_updatenr and the matching $endif. The counter resets when the highest UPDATENR is reached.</dd>
</dl> <p>Example: {$if_updatenr 1}foo$endif{$if_updatenr 2}bar$endif{$if_updatenr 4}$endif shows foo 25% of the time followed by bar 25% of the time followed by nothing the other half of the time.</p> <dl> 
<dt><b>if_xmms2_connected</b></dt> 
<dd>Display everything between $if_xmms2_connected and the matching $endif if xmms2 is running.</dd> 
<dt><b>iface</b> <b>(number)</b></dt> 
<dd>Display interface names starting from 1, eg ${iface 1}.</dd> 
<dt><b>image</b> <b> (-p x,y) (-s WxH) (-n) (-f interval)</b></dt> 
<dd>Renders an image from the path specified using Imlib2. Takes 4 optional arguments: a position, a size, a no-cache switch, and a cache flush interval. Changing the x,y position will move the position of the image, and changing the WxH will scale the image. If you specify the no-cache flag (-n), the image will not be cached. Alternately, you can specify the -f int switch to specify a cache flush interval for a particular image. Example: ${image /home/brenden/cheeseburger.jpg -p 20,20 -s 200x200} will render `cheeseburger.jpg' at (20,20) scaled to 200x200 pixels. Conky does not make any attempt to adjust the position (or any other formatting) of images, they are just rendered as per the arguments passed. The only reason $image is part of the conky.text section, is to allow for runtime modifications, through $execp $lua_parse, or some other method.</dd> 
<dt><b>imap_messages</b> <b>(args)</b></dt> 
<dd>Displays the number of messages in your global IMAP inbox by default. You can define individual IMAP inboxes separately by passing arguments to this object. Arguments are: “host user pass [-i interval (in seconds)] [-f `folder'] [-p port] [-e `command'] [-r retries]”. Default port is 143, default folder is `INBOX', default interval is 5 minutes, and default number of retries before giving up is 5. If the password is supplied as ’*’, you will be prompted to enter the password when Conky starts.</dd> 
<dt><b>imap_unseen</b> <b>(args)</b></dt> 
<dd>Displays the number of unseen messages in your global IMAP inbox by default. You can define individual IMAP inboxes separately by passing arguments to this object. Arguments are: “host user pass [-i interval (in seconds)] [-f `folder'] [-p port] [-e `command'] [-r retries]”. Default port is 143, default folder is `INBOX', default interval is 5 minutes, and default number of retries before giving up is 5. If the password is supplied as ’*’, you will be prompted to enter the password when Conky starts.</dd> 
<dt><b>intel_backlight</b></dt> 
<dd>Display the brightness of your Intel backlight in percent.</dd> 
<dt><b>ioscheduler</b> <b>disk</b></dt> 
<dd>Prints the current ioscheduler used for the given disk name (i.e. e.g. “hda” or “sdb”).</dd> 
<dt><b>irc</b> <b>server(:port) #channel (max_msg_lines)</b></dt> 
<dd>Shows everything that’s being told in #channel on IRCserver `server'. TCP-port 6667 is used for the connection unless `port' is specified. Shows everything since the last time or the last `max_msg_lines' entries if specified.</dd> 
<dt><b>journal</b> <b>lines (type)</b></dt> 
<dd>Displays last N lines of the systemd journal. The optional type can be `user' or `system' which will show only the user or system journal respectively. By default, all journal lines visible to the user are shown. A maximum of 200 lines can be displayed, or until the text buffer is filled.</dd> 
<dt><b>kernel</b></dt> 
<dd>Kernel version.</dd> 
<dt><b>key_caps_lock</b></dt> 
<dd>An indicator for Capital Lock key.</dd> 
<dt><b>key_num_lock</b></dt> 
<dd>An indicator for Number Lock key.</dd> 
<dt><b>key_scroll_lock</b></dt> 
<dd>An indicator for Scrolling Lock key.</dd> 
<dt><b>keyboard_layout</b></dt> 
<dd>Display keyboard layout.</dd> 
<dt><b>laptop_mode</b></dt> 
<dd>The value of /proc/sys/vm/laptop_mode.</dd> 
<dt><b>legacymem</b></dt> 
<dd>Amount of memory used, calculated the same way as in the free program.</dd> 
<dt><b>lines</b> <b>textfile</b></dt> 
<dd>Displays the number of lines in the given file.</dd> 
<dt><b>loadavg</b> <b>(1|2|3)</b></dt> 
<dd>System load average, 1 is for past 1 minute, 2 for past 5 minutes and 3 for past 15 minutes. Without argument, prints all three values separated by whitespace.</dd> 
<dt><b>loadgraph</b> <b>(height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Load1 average graph, similar to xload, with optional colours in hex, minus the #. Uses a logarithmic scale (to see small numbers) when you use the -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>lowercase</b> <b>text</b></dt> 
<dd>Converts all letters into lowercase.</dd> 
<dt><b>lua</b> <b>function_name (function parameters)</b></dt> 
<dd>Executes a Lua function with given parameters, then prints the returned string. See also `lua_load' on how to load scripts. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>lua_bar</b> <b>(height,width) function_name (function parameters)</b></dt> 
<dd>Executes a Lua function with given parameters and draws a bar. Expects result value to be an integer between 0 and 100. See also `lua_load' on how to load scripts. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>lua_gauge</b> <b>(height,width) function_name (function parameters)</b></dt> 
<dd>Executes a Lua function with given parameters and draws a gauge. Expects result value to be an integer between 0 and 100. See also `lua_load' on how to load scripts. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>lua_graph</b> <b>function_name (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Executes a Lua function with and draws a graph. Expects result value to be any number, and by default will scale to show the full range. See also `lua_load' on how to load scripts. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you put you place `conky_' in front of it yourself. The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>lua_parse</b> <b>function_name (function parameters)</b></dt> 
<dd>Executes a Lua function with given parameters as per $lua, then parses and prints the result value as per the syntax for the conky.text section. See also `lua_load' on how to load scripts. Conky puts `conky_' in front of function_name to prevent accidental calls to the wrong function unless you place `conky_' in front of it yourself.</dd> 
<dt><b>machine</b></dt> 
<dd>Machine, e.g. i686, x86_64.</dd> 
<dt><b>mails</b> <b>(mailbox) (interval)</b></dt> 
<dd>Mail count in the specified mailbox or your mail spool if not. Both mbox and maildir type mailboxes are supported. You can use a program like fetchmail to get mails from some server using your favourite protocol. See also new_mails.</dd> 
<dt><b>mboxscan</b> <b>(-n number of messages to print) (-fw from width) (-sw subject width) mbox</b></dt> 
<dd>Print a summary of recent messages in an mbox format mailbox. mbox parameter is the filename of the mailbox (can be encapsulated using ’“’, ie. ${mboxscan -n 10”/home/brenden/some box”}</dd> 
<dt><b>mem</b></dt> 
<dd>Amount of memory in use.</dd> 
<dt><b>memactive</b></dt> 
<dd>Amount of active memory. FreeBSD only.</dd> 
<dt><b>memavail</b></dt> 
<dd>Amount of available memory as recorded in /proc/meminfo. Linux 3.14+ only.</dd> 
<dt><b>membar</b> <b>(height),(width)</b></dt> 
<dd>Bar that shows amount of memory in use.</dd> 
<dt><b>memdirty</b></dt> 
<dd>Amount of “dirty” memory. Linux only.</dd> 
<dt><b>memeasyfree</b></dt> 
<dd>Amount of free memory including the memory that is very easily freed (buffers/cache).</dd> 
<dt><b>memfree</b></dt> 
<dd>Amount of free memory.</dd> 
<dt><b>memgauge</b> <b>(height),(width)</b></dt> 
<dd>Gauge that shows amount of memory in use (see cpugauge).</dd> 
<dt><b>memgraph</b> <b>(height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Memory usage graph. Uses a logarithmic scale (to see small numbers) when you use the -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>meminactive</b></dt> 
<dd>Amount of inactive memory. FreeBSD only.</dd> 
<dt><b>memlaundry</b></dt> 
<dd>Amount of memory in the laundry queue. FreeBSD only.</dd> 
<dt><b>memmax</b></dt> 
<dd>Total amount of memory.</dd> 
<dt><b>memperc</b></dt> 
<dd>Percentage of memory in use.</dd> 
<dt><b>memwired</b></dt> 
<dd>Amount of wired memory. FreeBSD only.</dd> 
<dt><b>memwithbuffers</b></dt> 
<dd>Amount of memory in use, including that used by system buffers and caches.</dd> 
<dt><b>memwithbuffersbar</b> <b>(height),(width)</b></dt> 
<dd>Bar that shows amount of memory in use (including memory used by system buffers and caches).</dd> 
<dt><b>memwithbuffersgraph</b> <b>(height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m value)</b></dt> 
<dd>Memory usage graph including memory used by system buffers and cache. Uses a logarithmic scale (to see small numbers) when you use the -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>mixer</b> <b>(device)</b></dt> 
<dd>Prints the mixer value as reported by the OS. On Linux, this variable uses the OSS emulation, so you need the proper kernel module loaded. Default mixer is “Vol”, but you can specify one of the available OSS controls: “Vol”, “Bass”, “Trebl”, “Synth”, “Pcm”, “Spkr”, “Line”, “Mic”, “CD”, “Mix”, “Pcm2”, “Rec”, “IGain”, “OGain”, “Line1”, “Line2”, “Line3”, “Digital1”, “Digital2”, “Digital3”, “PhoneIn”, “PhoneOut”, “Video”, “Radio” and “Monitor”.</dd>
</dl> <p>Default: Vol</p> <dl> 
<dt><b>mixerbar</b> <b>(device)</b></dt> 
<dd>Displays mixer value in a bar as reported by the OS. See docs for $mixer for details on arguments.</dd> 
<dt><b>mixerl</b> <b>(device)</b></dt> 
<dd>Prints the left channel mixer value as reported by the OS. See docs for $mixer for details on arguments.</dd> 
<dt><b>mixerlbar</b> <b>(device)</b></dt> 
<dd>Displays the left channel mixer value in a bar as reported by the OS. See docs for $mixer for details on arguments.</dd> 
<dt><b>mixerr</b> <b>(device)</b></dt> 
<dd>Prints the right channel mixer value as reported by the OS. See docs for $mixer for details on arguments.</dd> 
<dt><b>mixerrbar</b> <b>(device)</b></dt> 
<dd>Displays the right channel mixer value in a bar as reported by the OS. See docs for $mixer for details on arguments.</dd> 
<dt><b>moc_album</b></dt> 
<dd>Album of the current MOC song.</dd> 
<dt><b>moc_artist</b></dt> 
<dd>Artist of the current MOC song.</dd> 
<dt><b>moc_bar</b> <b>(height),(width)</b></dt> 
<dd>Bar of the current MOC song’s progress.</dd> 
<dt><b>moc_bitrate</b></dt> 
<dd>Bitrate in the current MOC song.</dd> 
<dt><b>moc_avgbitrate</b></dt> 
<dd>Average bitrate in the current MOC song.</dd> 
<dt><b>moc_curtime</b></dt> 
<dd>Current time of the current MOC song.</dd> 
<dt><b>moc_cursec</b></dt> 
<dd>Current time of the current MOC song in seconds.</dd> 
<dt><b>moc_file</b></dt> 
<dd>File name of the current MOC song.</dd> 
<dt><b>moc_percent</b></dt> 
<dd>Percent of current MOC song’s progress.</dd> 
<dt><b>moc_rate</b></dt> 
<dd>Rate of the current MOC song.</dd> 
<dt><b>moc_song</b></dt> 
<dd>The current song name being played in MOC.</dd> 
<dt><b>moc_state</b></dt> 
<dd>Current state of MOC; playing, stopped etc.</dd> 
<dt><b>moc_timeleft</b></dt> 
<dd>Time left in the current MOC song.</dd> 
<dt><b>moc_title</b></dt> 
<dd>Title of the current MOC song.</dd> 
<dt><b>moc_totaltime</b></dt> 
<dd>Total length of the current MOC song.</dd> 
<dt><b>moc_totalsec</b></dt> 
<dd>Total length of the current MOC song in seconds.</dd> 
<dt><b>monitor</b></dt> 
<dd>Number of the monitor on which conky is running or the message “Not running in X” if this is the case.</dd> 
<dt><b>monitor_number</b></dt> 
<dd>Number of monitors or the message “Not running in X” if this is the case.</dd> 
<dt><b>mouse_speed</b></dt> 
<dd>Display mouse speed.</dd> 
<dt><b>mpd_album</b></dt> 
<dd>Album in current MPD song.</dd> 
<dt><b>mpd_albumartist</b></dt> 
<dd>Artist of the album of the current MPD song.</dd> 
<dt><b>mpd_artist</b></dt> 
<dd>Artist in current MPD song must be enabled at compile.</dd> 
<dt><b>mpd_bar</b> <b>(height),(width)</b></dt> 
<dd>Bar of mpd’s progress.</dd> 
<dt><b>mpd_bitrate</b></dt> 
<dd>Bitrate of current song.</dd> 
<dt><b>mpd_comment</b> <b>(max-length)</b></dt> 
<dd>Comment of current MPD song.</dd> 
<dt><b>mpd_date</b></dt> 
<dd>Date of current song.</dd> 
<dt><b>mpd_elapsed</b></dt> 
<dd>Song’s elapsed time.</dd> 
<dt><b>mpd_file</b></dt> 
<dd>Prints the file name of the current MPD song.</dd> 
<dt><b>mpd_length</b></dt> 
<dd>Song’s length.</dd> 
<dt><b>mpd_name</b></dt> 
<dd>Prints the MPD name field.</dd> 
<dt><b>mpd_percent</b></dt> 
<dd>Percent of song’s progress.</dd> 
<dt><b>mpd_random</b></dt> 
<dd>Random status (On/Off).</dd> 
<dt><b>mpd_repeat</b></dt> 
<dd>Repeat status (On/Off).</dd> 
<dt><b>mpd_smart</b> <b>(max length)</b></dt> 
<dd>Prints the song name in either the form “artist - title” or file name, depending on whats available.</dd> 
<dt><b>mpd_status</b></dt> 
<dd>Playing, stopped, et cetera.</dd> 
<dt><b>mpd_title</b> <b>(max length)</b></dt> 
<dd>Title of current MPD song.</dd> 
<dt><b>mpd_track</b></dt> 
<dd>Prints the MPD track field.</dd> 
<dt><b>mpd_vol</b></dt> 
<dd>MPD’s volume.</dd> 
<dt><b>mysql</b> <b>query</b></dt> 
<dd>Shows the first field of the first row of the result of the query.</dd> 
<dt><b>nameserver</b> <b>(index)</b></dt> 
<dd>Print a nameserver from /etc/resolv.conf.</dd> 
<dt><b>new_mails</b> <b>(mailbox) (interval)</b></dt> 
<dd>Unread mail count in the specified mailbox or mail spool if not. Both mbox and maildir type mailboxes are supported.</dd> 
<dt><b>no_update</b> <b>text</b></dt> 
<dd>Shows text and parses the vars in it, but doesn’t update them. Use this for things that do not change while conky is running, like $machine, $conky_version,... By not updating this you can save some resources.</dd> 
<dt><b>nodename</b></dt> 
<dd>Hostname.</dd> 
<dt><b>nodename_short</b></dt> 
<dd>Short hostname (same as `hostname -s' shell command).</dd> 
<dt><b>nvidia</b> <b>argument (GPU_ID)</b></dt> 
<dd>Nvidia graphics card information via the XNVCtrl library.</dd>
</dl> <p>Temperatures are printed as float, all other values as integers.</p>
<p><b>GPU_ID:</b> Optional parameter to choose the GPU to be used as 0,1,2,3,.. Default parameter is 0</p>
<p><b>Possible arguments:</b></p>

<table> <tr style="border-bottom-style: solid;"> <td>Argument</td> <td>Alias</td> <td>Description</td> </tr> <tr> <td>gputemp</td> <td>temp</td> <td>GPU temperature</td> </tr> <tr> <td>gputempthreshold</td> <td>threshold</td> <td>Temperature threshold where the GPU will reduce its clock speed</td> </tr> <tr> <td>ambienttemp</td> <td>ambient</td> <td>Ambient temperature outside the graphics card</td> </tr> <tr> <td>gpufreqcur</td> <td>gpufreq</td> <td>Current GPU clock speed</td> </tr> <tr> <td>gpufreqmin</td> <td></td> <td>Minimum GPU clock speed</td> </tr> <tr> <td>gpufreqmax</td> <td></td> <td>Maximum GPU clock speed</td> </tr> <tr> <td>memfreqcur</td> <td>memfreq</td> <td>Current memory clock speed</td> </tr> <tr> <td>memfreqmin</td> <td></td> <td>Minimum memory clock speed</td> </tr> <tr> <td>memfreqmax</td> <td></td> <td>Maximum memory clock speed</td> </tr> <tr> <td>mtrfreqcur</td> <td>mtrfreq</td> <td>Current memory transfer rate clock speed</td> </tr> <tr> <td>mtrfreqmin</td> <td></td> <td>Minimum memory transfer rate clock speed</td> </tr> <tr> <td>mtrfreqmax</td> <td></td> <td>Maximum memory transfer rate clock speed</td> </tr> <tr> <td>perflevelcur</td> <td>perflevel</td> <td>Current performance level</td> </tr> <tr> <td>perflevelmin</td> <td></td> <td>Lowest performance level</td> </tr> <tr> <td>perflevelmax</td> <td></td> <td>Highest performance level</td> </tr> <tr> <td>perfmode</td> <td></td> <td>Performance mode</td> </tr> <tr> <td>gpuutil</td> <td></td> <td>GPU utilization %</td> </tr> <tr> <td>membwutil</td> <td></td> <td>Memory bandwidth utilization %</td> </tr> <tr> <td>videoutil</td> <td></td> <td>Video engine utilization %</td> </tr> <tr> <td>pcieutil</td> <td></td> <td>PCIe bandwidth utilization %</td> </tr> <tr> <td>memused</td> <td>mem</td> <td>Amount of used memory</td> </tr> <tr> <td>memfree</td> <td>memavail</td> <td>Amount of free memory</td> </tr> <tr> <td>memmax</td> <td>memtotal</td> <td>Total amount of memory</td> </tr> <tr> <td>memutil</td> <td>memperc</td> <td>Memory utilization %</td> </tr> <tr> <td>fanspeed</td> <td></td> <td>Fan speed</td> </tr> <tr> <td>fanlevel</td> <td></td> <td>Fan level %</td> </tr> <tr> <td>imagequality</td> <td></td> <td>Image quality</td> </tr> <tr> <td>modelname</td> <td></td> <td>Model name of the GPU card</td> </tr> <tr> <td>driverversion</td> <td></td> <td>Driver version</td> </tr>
</table> <dl> 
<dt><b>nvidiabar</b> <b>(height),(width) argument (GPU_ID)</b></dt> 
<dd>Same as nvidia, except it draws its output in a horizontal bar. The height and width parameters are optional, and default to the default_bar_height and default_bar_width config settings, respectively.</dd>
</dl> <p><b>GPU_ID:</b> Optional parameter to choose the GPU to be used as 0,1,2,3,.. Default parameter is 0</p>
<p><b>Note the following arguments are</b> incompatible:</p>
<ul> <li>gputempthreshold (threshold)</li> <li>gpufreqmin</li> <li>gpufreqmax</li> <li>memfreqmin</li> <li>memfreqmax</li> <li>mtrfreqmin</li> <li>mtrfreqmax</li> <li>perflevelmin</li> <li>perflevelmax</li> <li>perfmode</li> <li>memtotal (memmax)</li> <li>fanspeed</li>
</ul> <dl> 
<dt><b>nvidiagauge</b> <b>(height),(width) argument (GPU_ID)</b></dt> 
<dd>Same as nvidiabar, except a round gauge (much like a vehicle speedometer). The height and width parameters are optional, and default to the default_gauge_height and default_gauge_width config settings, respectively.</dd>
</dl> <p><b>GPU_ID:</b> Optional parameter to choose the GPU to be used as 0,1,2,3,.. Default parameter is 0</p>
<p>For possible arguments see nvidia and nvidiabar.</p> <dl> 
<dt><b>nvidiagraph</b> <b>argument (height),(width) (gradient color 1) (gradient color 2) (scale) (-t) (-l) (-x) (-y) (-m) GPU_ID</b></dt> 
<dd>Same as nvidiabar, except a horizontally scrolling graph with values from 0-100 plotted on the vertical axis. The height and width parameters are optional, and default to the default_graph_height and default_graph_width config settings, respectively.</dd>
</dl> <p><b>GPU_ID:</b> NOT optional. This parameter allows to choose the GPU to be used as 0,1,2,3,..</p>
<p>For possible arguments see nvidia and nvidiabar. To learn more about the -t -l -x -y and gradient color options, see execgraph.</p> <dl> 
<dt><b>offset</b> <b>(pixels)</b></dt> 
<dd>Move text over by N pixels. See also $voffset.</dd> 
<dt><b>outlinecolor</b> <b>(color)</b></dt> 
<dd>Change outline color.</dd> 
<dt><b>pa_card_active_profile</b></dt> 
<dd>Pulseaudio’s default card active profile.</dd> 
<dt><b>pa_card_name</b></dt> 
<dd>Pulseaudio’s default card name.</dd> 
<dt><b>pa_sink_active_port_description</b></dt> 
<dd>Pulseaudio’s default sink active port description.</dd> 
<dt><b>pa_sink_active_port_name</b></dt> 
<dd>Pulseaudio’s default sink active port name.</dd> 
<dt><b>pa_sink_description</b></dt> 
<dd>Pulseaudio’s default sink description.</dd> 
<dt><b>pa_sink_volume</b></dt> 
<dd>Pulseaudio’s default sink volume percentage.</dd> 
<dt><b>pa_sink_volumebar</b></dt> 
<dd>Pulseaudio’s default sink volume bar.</dd> 
<dt><b>password</b> <b>(length)</b></dt> 
<dd>Generate random passwords.</dd> 
<dt><b>pb_battery</b> <b>item</b></dt> 
<dd>If running on Apple powerbook/ibook, display information on battery status. The item parameter specifies, what information to display. Exactly one item must be specified. Valid items are:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Item</td> <td>Description</td> </tr> <tr> <td>status</td> <td>Display if battery is fully charged, charging, discharging or absent (running on AC)</td> </tr> <tr> <td>percent</td> <td>Display charge of battery in percent, if charging or discharging. Nothing will be displayed, if battery is fully charged or absent.</td> </tr> <tr> <td>time</td> <td>Display the time remaining until the battery will be fully charged or discharged at current rate. Nothing is displayed, if battery is absent or if it’s present but fully charged and not discharging.</td> </tr>
</table> <dl> 
<dt><b>pid_chroot</b> <b>pid</b></dt> 
<dd>Directory used as rootdirectory by the process (this will be “/” unless the process did a chroot syscall).</dd> 
<dt><b>pid_cmdline</b> <b>pid</b></dt> 
<dd>Command line this process was invoked with.</dd> 
<dt><b>pid_cwd</b> <b>pid</b></dt> 
<dd>Current working directory of the process.</dd> 
<dt><b>pid_egid</b> <b>pid</b></dt> 
<dd>The effective gid of the process.</dd> 
<dt><b>pid_environ</b> <b>pid varname</b></dt> 
<dd>Contents of a environment-var of the process.</dd> 
<dt><b>pid_environ_list</b> <b>pid</b></dt> 
<dd>List of environment-vars that the process can see.</dd> 
<dt><b>pid_euid</b> <b>pid</b></dt> 
<dd>The effective uid of the process.</dd> 
<dt><b>pid_exe</b> <b>pid</b></dt> 
<dd>Path to executed command that started the process.</dd> 
<dt><b>pid_fsgid</b> <b>pid</b></dt> 
<dd>The file system gid of the process.</dd> 
<dt><b>pid_fsuid</b> <b>pid</b></dt> 
<dd>The file system uid of the process.</dd> 
<dt><b>pid_gid</b> <b>pid</b></dt> 
<dd>The real gid of the process.</dd> 
<dt><b>pid_nice</b> <b>pid</b></dt> 
<dd>The nice value of the process.</dd> 
<dt><b>pid_openfiles</b> <b>pid</b></dt> 
<dd>List of files that the process has open.</dd> 
<dt><b>pid_parent</b> <b>pid</b></dt> 
<dd>The pid of the parent of the process.</dd> 
<dt><b>pid_priority</b> <b>pid</b></dt> 
<dd>The priority of the process (see `priority' in “man 5 proc”).</dd> 
<dt><b>pid_read</b> <b>pid</b></dt> 
<dd>Total number of bytes read by the process.</dd> 
<dt><b>pid_sgid</b> <b>pid</b></dt> 
<dd>The saved set gid of the process.</dd> 
<dt><b>pid_state</b> <b>pid</b></dt> 
<dd>State of the process.</dd> 
<dt><b>pid_state_short</b> <b>pid</b></dt> 
<dd>One of the chars in “RSDZTW” representing the state of the process where R is running, S is sleeping in an interruptible wait, D is waiting in uninterruptible disk sleep, Z is zombie, T is traced or stopped (on a signal), and W is paging.</dd> 
<dt><b>pid_stderr</b> <b>pid</b></dt> 
<dd>Filedescriptor binded to the STDERR of the process.</dd> 
<dt><b>pid_stdin</b> <b>pid</b></dt> 
<dd>Filedescriptor binded to the STDIN of the process.</dd> 
<dt><b>pid_stdout</b> <b>pid</b></dt> 
<dd>Filedescriptor binded to the STDOUT of the process.</dd> 
<dt><b>pid_suid</b> <b>pid</b></dt> 
<dd>The saved set uid of the process.</dd> 
<dt><b>pid_thread_list</b> <b>pid</b></dt> 
<dd>List with pid’s from threads from this process.</dd> 
<dt><b>pid_threads</b> <b>pid</b></dt> 
<dd>Number of threads in process containing this thread.</dd> 
<dt><b>pid_time</b> <b>pid</b></dt> 
<dd>Sum of $pid_time_kernelmode and $pid_time_usermode.</dd> 
<dt><b>pid_time_kernelmode</b> <b>pid</b></dt> 
<dd>Amount of time that the process has been scheduled in kernel mode in seconds.</dd> 
<dt><b>pid_time_usermode</b> <b>pid</b></dt> 
<dd>Amount of time that the process has been scheduled in user mode in seconds.</dd> 
<dt><b>pid_uid</b> <b>pid</b></dt> 
<dd>The real uid of the process.</dd> 
<dt><b>pid_vmdata</b> <b>pid</b></dt> 
<dd>Data segment size of the process.</dd> 
<dt><b>pid_vmexe</b> <b>pid</b></dt> 
<dd>Text segment size of the process.</dd> 
<dt><b>pid_vmhwm</b> <b>pid</b></dt> 
<dd>Peak resident set size (“high water mark”) of the process.</dd> 
<dt><b>pid_vmlck</b> <b>pid</b></dt> 
<dd>Locked memory size of the process.</dd> 
<dt><b>pid_vmlib</b> <b>pid</b></dt> 
<dd>Shared library code size of the process.</dd> 
<dt><b>pid_vmpeak</b> <b>pid</b></dt> 
<dd>Peak virtual memory size of the process.</dd> 
<dt><b>pid_vmpte</b> <b>pid</b></dt> 
<dd>Page table entries size of the process.</dd> 
<dt><b>pid_vmrss</b> <b>pid</b></dt> 
<dd>Resident set size of the process.</dd> 
<dt><b>pid_vmsize</b> <b>pid</b></dt> 
<dd>Virtual memory size of the process.</dd> 
<dt><b>pid_vmstk</b> <b>pid</b></dt> 
<dd>Stack segment size of the process.</dd> 
<dt><b>pid_write</b> <b>pid</b></dt> 
<dd>Total number of bytes written by the process.</dd> 
<dt><b>platform</b> <b>(dev) type n (factor offset)</b></dt> 
<dd>Platform sensor from sysfs (Linux 2.6). Parameter dev may be omitted if you have only one platform device. Platform type is either in or vol meaning voltage; fan meaning fan; temp meaning temperature. Parameter n is number of the sensor. See /sys/bus/platform/devices/ on your local computer. The optional arguments factor and offset allow precalculation of the raw input, which is being modified as follows: input = input * factor + offset. Note that they have to be given as decimal values (i.e. contain at least one decimal place).</dd> 
<dt><b>pop3_unseen</b> <b>(args)</b></dt> 
<dd>Displays the number of unseen messages in your global POP3 inbox by default. You can define individual POP3 inboxes separately by passing arguments to this object. Arguments are: “host user pass [-i interval (in seconds)] [-p port] [-e `command'] [-r retries]”. Default port is 110, default interval is 5 minutes, and default number of retries before giving up is 5. If the password is supplied as ’*’, you will be prompted to enter the password when Conky starts.</dd> 
<dt><b>pop3_used</b> <b>(args)</b></dt> 
<dd>Displays the amount of space (in MiB, 2^20) used in your global POP3 inbox by default. You can define individual POP3 inboxes separately by passing arguments to this object. Arguments are: “host user pass [-i interval (in seconds)] [-p port] [-e `command'] [-r retries]”. Default port is 110, default interval is 5 minutes, and default number of retries before giving up is 5. If the password is supplied as ’*’, you will be prompted to enter the password when Conky starts.</dd> 
<dt><b>processes</b></dt> 
<dd>Total processes (sleeping and running).</dd> 
<dt><b>read_tcp</b> <b>(host) port</b></dt> 
<dd>Connects to a tcp port on a host (default is localhost), reads every char available at the moment and shows them.</dd> 
<dt><b>read_udp</b> <b>(host) port</b></dt> 
<dd>Connects to a udp port on a host (default is localhost), reads every char available at the moment and shows them.</dd> 
<dt><b>replied_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails marked as replied in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>rss</b> <b>uri interval_in_seconds action (num_par (spaces_in_front))</b></dt> 
<dd>Download and parse RSS feeds. The interval may be a (floating point) value greater than 0. Action may be one of the following: feed_title, item_title (with num par), item_desc (with num par) and item_titles (when using this action and spaces_in_front is given conky places that many spaces in front of each item). This object is threaded, and once a thread is created it can’t be explicitly destroyed. One thread will run for each URI specified. You can use any protocol that Curl supports.</dd> 
<dt><b>rstrip</b> <b>text</b></dt> 
<dd>Strips all trailing whitespace from input.</dd> 
<dt><b>running_processes</b></dt> 
<dd>Running processes (not sleeping). Requires Linux 2.6.</dd> 
<dt><b>running_threads</b></dt> 
<dd>Number of running (runnable) threads. Linux only.</dd> 
<dt><b>scroll</b> <b>(direction) length (step) (interval) text</b></dt> 
<dd>Scroll `text' by `step' characters to the left or right (set `direction' to `left' or `right' or `wait') showing `length' number of characters at the same time. The text may also contain variables. `step' is optional and defaults to 1 if not set. `direction' is optional and defaults to left if not set. When direction is `wait' then text will scroll left and wait for `interval' itertations at the beginning and end of the text. If a var creates output on multiple lines then the lines are placed behind each other separated with a `|'-sign. If you change the textcolor inside $scroll it will automatically have it’s old value back at the end of $scroll. The end and the start of text will be separated by `length' number of spaces unless direction is `wait'.</dd> 
<dt><b>seen_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails marked as seen in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>shadecolor</b> <b>(color)</b></dt> 
<dd>Change shading color.</dd> 
<dt><b>shmem</b></dt> 
<dd>Amount of shared memory. Linux only.</dd> 
<dt><b>sip_status</b> <b>(switch)</b></dt> 
<dd>Prints info regarding System Integrity Protection (SIP) on macOS. If no switch is provided, prints SIP status (enabled / disabled), else, status of the specific SIP feature corresponding to the switch provided.</dd>
</dl> <p>Below are shown the available switches:</p>

<table> <tr style="border-bottom-style: solid;"> <td>SWITCH</td> <td>RESULT</td> <td>STATUS</td> </tr> <tr> <td>0</td> <td>apple internal</td> <td>YES/NO</td> </tr> <tr> <td>1</td> <td>forbid untrusted kexts</td> <td>YES/NO</td> </tr> <tr> <td>2</td> <td>forbid task-for-pid</td> <td>YES/NO</td> </tr> <tr> <td>3</td> <td>restrict filesystem</td> <td>YES/NO</td> </tr> <tr> <td>4</td> <td>forbid kernel-debugger</td> <td>YES/NO</td> </tr> <tr> <td>5</td> <td>restrict dtrace</td> <td>YES/NO</td> </tr> <tr> <td>6</td> <td>restrict nvram</td> <td>YES/NO</td> </tr> <tr> <td>7</td> <td>forbid device-configuration</td> <td>YES/NO</td> </tr> <tr> <td>8</td> <td>forbid any-recovery-os</td> <td>YES/NO</td> </tr> <tr> <td>9</td> <td>forbid user-approved-kexts</td> <td>YES/NO</td> </tr>
</table>
<p>uses unsupported configuration?: If yes, prints “unsupported configuration, beware!” Else, prints “configuration is ok”.</p>
<p>USAGE:</p>
<dl> 
 
<dd> <pre>$ conky -t '${sip_status}'
# print SIP status
$ conky -t '${sip_status 0}'
# print allows apple-internal? Yes or No?
    </pre> </dd>
</dl>
<p>NOTES:</p>
<ul> <li>Available for all macOS versions (even the ones prior El Capitan where SIP was first introduced)</li> <li>If run on versions prior El Capitan SIP is unavailable, so all you will get is “unsupported”.</li>
</ul> <dl> 
<dt><b>smapi</b> <b>(ARGS)</b></dt> 
<dd>When using smapi, display contents of the /sys/devices/platform/smapi directory. ARGS are either (FILENAME) or bat (INDEX) (FILENAME) to display the corresponding files’ content. This is a very raw method of accessing the smapi values. When available, better use one of the smapi_* variables instead.</dd> 
<dt><b>smapi_bat_bar</b> <b>(INDEX),(height),(width)</b></dt> 
<dd>when using smapi, display the remaining capacity of the battery with index INDEX as a bar.</dd> 
<dt><b>smapi_bat_perc</b> <b>(INDEX)</b></dt> 
<dd>when using smapi, display the remaining capacity in percent of the battery with index INDEX. This is a separate variable because it supports the `use_spacer' configuration option.</dd> 
<dt><b>smapi_bat_power</b> <b>INDEX</b></dt> 
<dd>when using smapi, display the current power of the battery with index INDEX in watt. This is a separate variable because the original read out value is being converted from mW. The sign of the output reflects charging (positive) or discharging (negative) state.</dd> 
<dt><b>smapi_bat_temp</b> <b>INDEX</b></dt> 
<dd>when using smapi, display the current temperature of the battery with index INDEX in degree Celsius. This is a separate variable because the original read out value is being converted from milli degree Celsius.</dd> 
<dt><b>sony_fanspeed</b></dt> 
<dd>Displays the Sony VAIO fanspeed information if sony-laptop kernel support is enabled. Linux only.</dd> 
<dt><b>startcase</b> <b>text</b></dt> 
<dd>Capitalises the start of each word.</dd> 
<dt><b>stippled_hr</b> <b>(space)</b></dt> 
<dd>Stippled (dashed) horizontal line.</dd> 
<dt><b>stock</b> <b>symbol data</b></dt> 
<dd>Displays the data of a stock symbol. The following data is supported:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Name</td> <td>Description</td> </tr> <tr> <td>1ytp</td> <td>1 yr Target Price</td> </tr> <tr> <td>200ma</td> <td>200-day Moving Average</td> </tr> <tr> <td>50ma</td> <td>50-day Moving Average</td> </tr> <tr> <td>52weekhigh</td> <td></td> </tr> <tr> <td>52weeklow</td> <td></td> </tr> <tr> <td>52weekrange</td> <td></td> </tr> <tr> <td>adv</td> <td>Average Daily Volume</td> </tr> <tr> <td>ag</td> <td>Annualized Gain</td> </tr> <tr> <td>ahcrt</td> <td>After Hours Change realtime</td> </tr> <tr> <td>ask</td> <td></td> </tr> <tr> <td>askrt</td> <td>ask realtime</td> </tr> <tr> <td>asksize</td> <td></td> </tr> <tr> <td>bid</td> <td></td> </tr> <tr> <td>bidrt</td> <td>bid realtime</td> </tr> <tr> <td>bidsize</td> <td></td> </tr> <tr> <td>bookvalue</td> <td></td> </tr> <tr> <td>c200ma</td> <td>Change From 200-day Moving Average</td> </tr> <tr> <td>c50ma</td> <td>Change From 50-day Moving Average</td> </tr> <tr> <td>c52whigh</td> <td>Change from 52-week high</td> </tr> <tr> <td>c52wlow</td> <td>Change From 52-week Low</td> </tr> <tr> <td>change</td> <td></td> </tr> <tr> <td>changert</td> <td>change realtime</td> </tr> <tr> <td>cip</td> <td>change in percent</td> </tr> <tr> <td>commission</td> <td></td> </tr> <tr> <td>cprt</td> <td>change percent realtime</td> </tr> <tr> <td>dayshigh</td> <td></td> </tr> <tr> <td>dayslow</td> <td></td> </tr> <tr> <td>dpd</td> <td>Dividend Pay Date</td> </tr> <tr> <td>dr</td> <td>day’s range</td> </tr> <tr> <td>drrt</td> <td>day’s range realtime</td> </tr> <tr> <td>ds</td> <td>dividend/share</td> </tr> <tr> <td>dvc</td> <td>Day’s Value Change</td> </tr> <tr> <td>dvcrt</td> <td>Day’s Value Change realtime</td> </tr> <tr> <td>dy</td> <td>Dividend Yield</td> </tr> <tr> <td>ebitda</td> <td></td> </tr> <tr> <td>edv</td> <td>Ex-Dividend Date</td> </tr> <tr> <td>ei</td> <td>error indication</td> </tr> <tr> <td>epsecy</td> <td>EPS Estimate Current Year</td> </tr> <tr> <td>epsenq</td> <td>EPS Estimate Next Quarter</td> </tr> <tr> <td>epseny</td> <td>EPS Estimate Next Year</td> </tr> <tr> <td>es</td> <td>earnings/share</td> </tr> <tr> <td>floatshares</td> <td></td> </tr> <tr> <td>hg</td> <td>Holdings Gain</td> </tr> <tr> <td>hgp</td> <td>Holdings Gain Percent</td> </tr> <tr> <td>hgprt</td> <td>Holdings Gain Percent realtime</td> </tr> <tr> <td>hgrt</td> <td>Holdings Gain realtime</td> </tr> <tr> <td>hl</td> <td>high limit</td> </tr> <tr> <td>hv</td> <td>Holdings Value</td> </tr> <tr> <td>hvrt</td> <td>Holdings Value realtime</td> </tr> <tr> <td>ll</td> <td>low limit</td> </tr> <tr> <td>ltd</td> <td>Last Trade Date</td> </tr> <tr> <td>ltp</td> <td>last trade price</td> </tr> <tr> <td>lts</td> <td>Last Trade Size</td> </tr> <tr> <td>ltt</td> <td>Last Trade Time</td> </tr> <tr> <td>mc</td> <td>Market Capitalization</td> </tr> <tr> <td>mcrt</td> <td>Market Cap realtime</td> </tr> <tr> <td>moreinfo</td> <td></td> </tr> <tr> <td>name</td> <td></td> </tr> <tr> <td>notes</td> <td></td> </tr> <tr> <td>obrt</td> <td>Order Book realtime</td> </tr> <tr> <td>open</td> <td></td> </tr> <tr> <td>pb</td> <td>price/book</td> </tr> <tr> <td>pc</td> <td>previous close</td> </tr> <tr> <td>pc200ma</td> <td>Percent Change From 200-day Moving Average</td> </tr> <tr> <td>pc50ma</td> <td>Percent Change From 50-day Moving Average</td> </tr> <tr> <td>pc52whigh</td> <td>percent change from 52-week high</td> </tr> <tr> <td>pc52wlow</td> <td>Percent Change From 52-week Low</td> </tr> <tr> <td>pegr</td> <td>PEG Ratio</td> </tr> <tr> <td>pepsecy</td> <td>Price/EPS Estimate Current Year</td> </tr> <tr> <td>pepseny</td> <td>Price/EPS Estimate Next Year</td> </tr> <tr> <td>per</td> <td>P/E Ratio</td> </tr> <tr> <td>perrt</td> <td>P/E Ratio realtime</td> </tr> <tr> <td>pricepaid</td> <td></td> </tr> <tr> <td>ps</td> <td>price/sales</td> </tr> <tr> <td>se</td> <td>Stock Exchange</td> </tr> <tr> <td>sharesowned</td> <td></td> </tr> <tr> <td>shortratio</td> <td></td> </tr> <tr> <td>symbol</td> <td></td> </tr> <tr> <td>tradedate</td> <td></td> </tr> <tr> <td>tradelinks</td> <td></td> </tr> <tr> <td>tt</td> <td>Ticker Trend</td> </tr> <tr> <td>volume</td> <td></td> </tr>
</table> <dl> 
<dt><b>swap</b></dt> 
<dd>Amount of swap in use.</dd> 
<dt><b>swapbar</b> <b>(height),(width)</b></dt> 
<dd>Bar that shows amount of swap in use.</dd> 
<dt><b>swapfree</b></dt> 
<dd>Amount of free swap.</dd> 
<dt><b>swapmax</b></dt> 
<dd>Total amount of swap.</dd> 
<dt><b>swapperc</b></dt> 
<dd>Percentage of swap in use.</dd> 
<dt><b>sysctlbyname</b> <b>(name)</b></dt> 
<dd>Print sysctl value by name. FreeBSD only.</dd> 
<dt><b>sysname</b></dt> 
<dd>System name, e.g. Linux.</dd> 
<dt><b>tab</b> <b>(width, (start))</b></dt> 
<dd>Puts a tab of the specified width, starting from column `start'. The unit is pixels for both arguments.</dd> 
<dt><b>tail</b> <b>logfile lines (next_check)</b></dt> 
<dd>Displays last N lines of supplied text file. The file is checked every `next_check' update. If next_check is not supplied, Conky defaults to 2. Max of 30 lines can be displayed, or until the text buffer is filled.</dd> 
<dt><b>tcp_ping</b> <b>host (port)</b></dt> 
<dd>Displays the number of microseconds it takes to get a reply on a ping to to tcp `port' on `host'. `port' is optional and has 80 as default. This works on both open and closed ports, just make sure that the port is not behind a firewall or you will get `down' as answer. It’s best to test a closed port instead of an open port, you will get a quicker response.</dd> 
<dt><b>tcp_portmon</b> <b>port_begin port_end item (index)</b></dt> 
<dd>TCP port (both IPv6 and IPv4) monitor for specified local ports. Port numbers must be in the range 1 to 65535. Valid items are:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Item</td> <td>Description</td> </tr> <tr> <td>count</td> <td>Total number of connections in the range</td> </tr> <tr> <td>rip</td> <td>Remote ip address</td> </tr> <tr> <td>rhost</td> <td>Remote host name</td> </tr> <tr> <td>rport</td> <td>Remote port number</td> </tr> <tr> <td>rservice</td> <td>Remote service name from /etc/services</td> </tr> <tr> <td>lip</td> <td>Local ip address</td> </tr> <tr> <td>lhost</td> <td>Local host name</td> </tr> <tr> <td>lport</td> <td>Local port number</td> </tr> <tr> <td>lservice</td> <td>Local service name from /etc/services</td> </tr>
</table>
<p>The connection index provides you with access to each connection in the port monitor. The monitor will return information for index values from 0 to n-1 connections. Values higher than n-1 are simply ignored. For the count item, the connection index must be omitted. It is required for all other items.</p>
<p>Examples:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Example</td> <td>Description</td> </tr> <tr> <td>${tcp_portmon 6881 6999 count}</td> <td>Displays the number of connections in the bittorrent port range</td> </tr> <tr> <td>${tcp_portmon 22 22 rip 0}</td> <td>Displays the remote host ip of the first sshd connection</td> </tr> <tr> <td>${tcp_portmon 22 22 rip 9}</td> <td>Displays the remote host ip of the tenth sshd connection</td> </tr> <tr> <td>${tcp_portmon 1 1024 rhost 0}</td> <td>Displays the remote host name of the first connection on a privileged port</td> </tr> <tr> <td>${tcp_portmon 1 1024 rport 4}</td> <td>Displays the remote host port of the fifth connection on a privileged port</td> </tr> <tr> <td>${tcp_portmon 1 65535 lservice 14}</td> <td>Displays the local service name of the fifteenth connection in the range of all ports</td> </tr>
</table>
<p>Note that port monitor variables which share the same port range actually refer to the same monitor, so many references to a single port range for different items and different indexes all use the same monitor internally. In other words, the program avoids creating redundant monitors.</p> <dl> 
<dt><b>templateN</b> <b>(arg1) (arg2) (arg3 ...)</b></dt> 
<dd>Evaluate the content of the templateN configuration variable (where N is a value between 0 and 9, inclusively), applying substitutions as described in the documentation of the corresponding configuration variable. The number of arguments is optional, but must match the highest referred index in the template. You can use the same special sequences in each argument as the ones valid for a template definition, e.g. to allow an argument to contain a whitespace. Also simple nesting of templates is possible this way.</dd>
</dl> <p>Here are some examples of template definitions, note they are placed between [[ ... ]] instead of ...:</p>
<dl> 
 
<dd> <pre>template0 = [[$12]]
template1 = [[1: ${fs_used 2} / ${fs_size 2}]]
template2 = [[1 2]]
    </pre> </dd>
</dl>
<p>The following list shows sample usage of the templates defined above, with the equivalent syntax when not using any template at all:</p>

<table> <tr style="border-bottom-style: solid;"> <td>Using template</td> <td>Same without template</td> </tr> <tr> <td>${template0 node name}</td> <td>$nodename</td> </tr> <tr> <td>${template1 root /}</td> <td>root: ${fs_free /} / ${fs_size /}</td> </tr> <tr> <td>${template1 ${template2 disk root} /}</td> <td>disk root: ${fs_free /} / ${fs_size /}</td> </tr> <tr> <td>———————————————</td> <td>——————————————</td> </tr>
</table> <dl> 
<dt><b>texeci</b> <b>interval command</b></dt> 
<dd>Runs a command at an interval inside a thread and displays the output. Same as <i>e</i><i>x</i><i>e</i><i>c</i><i>i</i>, <i>e</i><i>x</i><i>c</i><i>e</i><i>p</i><i>t</i><i>t</i><i>h</i><i>e</i><i>c</i><i>o</i><i>m</i><i>m</i><i>a</i><i>n</i><i>d</i><i>i</i><i>s</i><i>r</i><i>u</i><i>n</i><i>i</i><i>n</i><i>s</i><i>i</i><i>d</i><i>e</i><i>a</i><i>t</i><i>h</i><i>r</i><i>e</i><i>a</i><i>d</i>.<i>U</i><i>s</i><i>e</i><i>t</i><i>h</i><i>i</i><i>s</i><i>i</i><i>f</i><i>y</i><i>o</i><i>u</i><i>h</i><i>a</i><i>v</i><i>e</i><i>a</i><i>s</i><i>l</i><i>o</i><i>w</i><i>s</i><i>c</i><i>r</i><i>i</i><i>p</i><i>t</i><i>t</i><i>o</i><i>k</i><i>e</i><i>e</i><i>p</i><i>C</i><i>o</i><i>n</i><i>k</i><i>y</i><i>u</i><i>p</i><i>d</i><i>a</i><i>t</i><i>i</i><i>n</i><i>g</i>.<i>Y</i><i>o</i><i>u</i><i>s</i><i>h</i><i>o</i><i>u</i><i>l</i><i>d</i><i>m</i><i>a</i><i>k</i><i>e</i><i>t</i><i>h</i><i>e</i><i>i</i><i>n</i><i>t</i><i>e</i><i>r</i><i>v</i><i>a</i><i>l</i><i>s</i><i>l</i><i>i</i><i>g</i><i>h</i><i>t</i><i>l</i><i>y</i><i>l</i><i>o</i><i>n</i><i>g</i><i>e</i><i>r</i><i>t</i><i>h</i><i>a</i><i>n</i><i>t</i><i>h</i><i>e</i><i>t</i><i>i</i><i>m</i><i>e</i><i>i</i><i>t</i><i>t</i><i>a</i><i>k</i><i>e</i><i>s</i><i>y</i><i>o</i><i>u</i><i>r</i><i>s</i><i>c</i><i>r</i><i>i</i><i>p</i><i>t</i><i>t</i><i>o</i><i>e</i><i>x</i><i>e</i><i>c</i><i>u</i><i>t</i><i>e</i>.<i>F</i><i>o</i><i>r</i><i>e</i><i>x</i><i>a</i><i>m</i><i>p</i><i>l</i><i>e</i>, <i>i</i><i>f</i><i>y</i><i>o</i><i>u</i><i>h</i><i>a</i><i>v</i><i>e</i><i>a</i><i>s</i><i>c</i><i>r</i><i>i</i><i>p</i><i>t</i><i>t</i><i>h</i><i>a</i><i>t</i><i>t</i><i>a</i><i>k</i><i>e</i>5<i>s</i><i>e</i><i>c</i><i>o</i><i>n</i><i>d</i><i>s</i><i>t</i><i>o</i><i>e</i><i>x</i><i>e</i><i>c</i><i>u</i><i>t</i><i>e</i>, <i>y</i><i>o</i><i>u</i><i>s</i><i>h</i><i>o</i><i>u</i><i>l</i><i>d</i><i>m</i><i>a</i><i>k</i><i>e</i><i>t</i><i>h</i><i>e</i><i>i</i><i>n</i><i>t</i><i>e</i><i>r</i><i>v</i><i>a</i><i>l</i><i>a</i><i>t</i><i>l</i><i>e</i><i>a</i><i>s</i><i>t</i>6<i>s</i><i>e</i><i>c</i><i>o</i><i>n</i><i>d</i><i>s</i>.<i>S</i><i>e</i><i>e</i><i>a</i><i>l</i><i>s</i><i>o</i>execi. This object will clean up the thread when it is destroyed, so it can safely be used in a nested fashion, though it may not produce the desired behaviour if used this way.</dd> 
<dt><b>texecpi</b> <b>interval command</b></dt> 
<dd>Same as execpi, except the command is run inside a thread.</dd> 
<dt><b>threads</b></dt> 
<dd>Total threads.</dd> 
<dt><b>time</b> <b>(format)</b></dt> 
<dd>Local time, see “man strftime” to get more information about format.</dd> 
<dt><b>to_bytes</b> <b>size</b></dt> 
<dd>If `size' is a number followed by a size-unit (kilobyte,mb,GiB,...) then it converts the size to bytes and shows it without unit, otherwise it just shows `size'.</dd> 
<dt><b>top</b> <b>type num</b></dt> 
<dd>This takes arguments in the form:top (name) (number) Basically, processes are ranked from highest to lowest in terms of cpu usage, which is what (num) represents. The types are: “name”, “pid”, “cpu”, “mem”, “mem_res”, “mem_vsize”, “time”, “uid”, “user”, “io_perc”, “io_read” and “io_write”. There can be a max of 10 processes listed.</dd> 
<dt><b>top_io</b> <b>type num</b></dt> 
<dd>Same as top, except sorted by the amount of I/O the process has done during the update interval.</dd> 
<dt><b>top_mem</b> <b>type num</b></dt> 
<dd>Same as top, except sorted by mem usage instead of cpu.</dd> 
<dt><b>top_time</b> <b>type num</b></dt> 
<dd>Same as top, except sorted by total CPU time instead of current CPU usage.</dd> 
<dt><b>totaldown</b> <b>(net)</b></dt> 
<dd>Total download, overflows at 4 GB on Linux with 32-bit arch and there doesn’t seem to be a way to know how many times it has already done that before conky has started.</dd> 
<dt><b>totalup</b> <b>(net)</b></dt> 
<dd>Total upload, this one too, may overflow.</dd> 
<dt><b>trashed_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails marked as trashed in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>tztime</b> <b>(timezone (format))</b></dt> 
<dd>Local time for specified timezone, see man strftime to get more information about format. The timezone argument is specified in similar fashion as TZ environment variable. For hints, look in /usr/share/zoneinfo. e.g. US/Pacific, Europe/Zurich, etc.</dd> 
<dt><b>uid_name</b> <b>uid</b></dt> 
<dd>Username of user with this uid.</dd> 
<dt><b>unflagged_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails not marked as flagged in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>unforwarded_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails not marked as forwarded in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>unreplied_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of mails not marked as replied in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>unseen_mails</b> <b>(maildir) (interval)</b></dt> 
<dd>Number of new or unseen mails in the specified mailbox or mail spool if not. Only maildir type mailboxes are supported, mbox type will return -1.</dd> 
<dt><b>updates</b> <b>Number of updates</b></dt> 
<dd>for debugging.</dd> 
<dt><b>uppercase</b> <b>text</b></dt> 
<dd>Converts all letters into uppercase.</dd> 
<dt><b>upspeed</b> <b>(net)</b></dt> 
<dd>Upload speed in suitable IEC units.</dd> 
<dt><b>upspeedf</b> <b>(net)</b></dt> 
<dd>Upload speed in KiB with one decimal.</dd> 
<dt><b>upspeedgraph</b> <b>(netdev) (height),(width) (gradient colour 1) (gradient colour 2) (scale) (-t) (-l) (-x) (-y) (-m)</b></dt> 
<dd>Upload speed graph, colours defined in hex, minus the #. If scale is non-zero, it defines the maximum value of the graph (in bytes per second). Uses a logarithmic scale (to see small numbers) when you use the -l switch. Takes the switch `-t' to use a temperature gradient, which makes the gradient values change depending on the amplitude of a particular graph value (try it and see). The flag `-x' inverts the x axis and `-y' inverts the y axis of the graph. The flag `-m' sets a nonzero minimum/lowerbound, ensuring that all values are at least the specified minimum (excluding zero).</dd> 
<dt><b>uptime</b></dt> 
<dd>Uptime.</dd> 
<dt><b>uptime_short</b></dt> 
<dd>Uptime in a shorter format.</dd> 
<dt><b>user_names</b></dt> 
<dd>Lists the names of the users logged in.</dd> 
<dt><b>user_number</b></dt> 
<dd>Number of users logged in.</dd> 
<dt><b>user_terms</b></dt> 
<dd>Lists the consoles in use.</dd> 
<dt><b>user_time</b> <b>console</b></dt> 
<dd>Lists how long the user for the given console has been logged in for.</dd> 
<dt><b>user_times</b></dt> 
<dd>Lists how long users have been logged in for.</dd> 
<dt><b>utime</b> <b>(format)</b></dt> 
<dd>Display time in UTC (universal coordinate time).</dd> 
<dt><b>v6addrs</b> <b>(-n) (-s) (interface)</b></dt> 
<dd>IPv6 addresses for an interface, followed by netmask if -n is specified and scope with -s. Scopes are Global(G), Host-local(H), Link-local(L), Site-local(S), Compat(C) and Unspecified(/). Linux only.</dd> 
<dt><b>version</b></dt> 
<dd>Git version number. DragonFly only.</dd> 
<dt><b>voffset</b> <b>(pixels)</b></dt> 
<dd>Change vertical offset by N pixels. Negative values will cause text to overlap. See also $offset.</dd> 
<dt><b>voltage_mv</b> <b>(n)</b></dt> 
<dd>Returns CPU #n’s voltage in mV. CPUs are counted from 1.</dd>
</dl> <p>Default: 1</p> <dl> 
<dt><b>voltage_v</b> <b>(n)</b></dt> 
<dd>Returns CPU #n’s voltage in V. CPUs are counted from 1.</dd>
</dl> <p>Default: 1</p> <dl> 
<dt><b>wireless_ap</b> <b>(net)</b></dt> 
<dd>Wireless access point MAC address. Linux only.</dd> 
<dt><b>wireless_bitrate</b> <b>(net)</b></dt> 
<dd>Wireless bitrate (ie 11 Mb/s). Linux only.</dd> 
<dt><b>wireless_channel</b> <b>(net)</b></dt> 
<dd>WLAN channel on which device `net' is listening.</dd> 
<dt><b>wireless_essid</b> <b>(net)</b></dt> 
<dd>Wireless access point ESSID. Linux only.</dd> 
<dt><b>wireless_freq</b> <b>(net)</b></dt> 
<dd>Frequency on which device `net' is listening.</dd> 
<dt><b>wireless_link_bar</b> <b>(height),(width) (net)</b></dt> 
<dd>Wireless link quality bar. Linux only.</dd> 
<dt><b>wireless_link_qual</b> <b>(net)</b></dt> 
<dd>Wireless link quality. Linux only.</dd> 
<dt><b>wireless_link_qual_max</b> <b>(net)</b></dt> 
<dd>Wireless link quality maximum value. Linux only.</dd> 
<dt><b>wireless_link_qual_perc</b> <b>(net)</b></dt> 
<dd>Wireless link quality in percents. Linux only.</dd> 
<dt><b>wireless_mode</b> <b>(net)</b></dt> 
<dd>Wireless mode (Managed/Ad-Hoc/Master). Linux only.</dd> 
<dt><b>words</b> <b>textfile</b></dt> 
<dd>Displays the number of words in the given file.</dd> 
<dt><b>xmms2_album</b></dt> 
<dd>Album in current XMMS2 song.</dd> 
<dt><b>xmms2_artist</b></dt> 
<dd>Artist in current XMMS2 song.</dd> 
<dt><b>xmms2_bar</b> <b>(height),(width)</b></dt> 
<dd>Bar of XMMS2’s progress.</dd> 
<dt><b>xmms2_bitrate</b></dt> 
<dd>Bitrate of current song.</dd> 
<dt><b>xmms2_comment</b></dt> 
<dd>Comment in current XMMS2 song.</dd> 
<dt><b>xmms2_date</b></dt> 
<dd>Returns song’s date.</dd> 
<dt><b>xmms2_duration</b></dt> 
<dd>Duration of current song.</dd> 
<dt><b>xmms2_elapsed</b></dt> 
<dd>Song’s elapsed time.</dd> 
<dt><b>xmms2_genre</b></dt> 
<dd>Genre in current XMMS2 song.</dd> 
<dt><b>xmms2_id</b></dt> 
<dd>XMMS2 id of current song.</dd> 
<dt><b>xmms2_percent</b></dt> 
<dd>Percent of song’s progress.</dd> 
<dt><b>xmms2_playlist</b></dt> 
<dd>Returns the XMMS2 playlist.</dd> 
<dt><b>xmms2_size</b></dt> 
<dd>Size of current song.</dd> 
<dt><b>xmms2_smart</b></dt> 
<dd>Prints the song name in either the form “artist - title” or file name, depending on whats available.</dd> 
<dt><b>xmms2_status</b></dt> 
<dd>XMMS2 status (Playing, Paused, Stopped, or Disconnected).</dd> 
<dt><b>xmms2_timesplayed</b></dt> 
<dd>Number of times a song was played (presumably).</dd> 
<dt><b>xmms2_title</b></dt> 
<dd>Title in current XMMS2 song.</dd> 
<dt><b>xmms2_tracknr</b></dt> 
<dd>Track number in current XMMS2 song.</dd> 
<dt><b>xmms2_url</b></dt> 
<dd>Full path to current song.</dd>
</dl> <h2>LUA API</h2>
<p>Conky features a Lua Programming API, and also ships with Lua bindings for some useful libraries. Note that the bindings require tolua++.</p>
<p>To use Lua Conky, you first need to make sure you have a version of Conky with Lua support enabled (conky -v will report this). Conky defines certain global functions and variables which can be accessed from Lua code running in Conky. Scripts must first be loaded using the lua_load configuration option. You then call functions in Lua via Conky’s $lua, $lua_read, and Lua hooks.</p>
<p>Be careful when creating threaded objects through the Lua API. You could wind up with a whole bunch of threads running if a thread is created with each iteration.</p>
<p>NOTE: In order to accommodate certain features in the cairo library’s API, Conky will export a few additional functions for the creation of certain structures. These are documented below.</p>
<dl> 
<dt><b>RsvgDimensionData:create()</b></dt> 
<dd>Call this method to return a new RsvgDimensionData structure. A creation function for this structure is not provided by the Rsvg API.</dd>
</dl> <p>After calling this, you should use tolua.takeownership(rect) on the return value to ensure ownership is passed properly.</p> <dl> 
<dt><b>RsvgDimensionData:destroy()</b></dt> 
<dd>Call this method to free memory allocated by RsvgDimensionData:create.</dd>
</dl> <p>You should call tolua.releaseownership(dd) before calling this function to avoid double-frees, but only if you previously called tolua.takeownership(dd)</p> <dl> 
<dt><b>RsvgDimensionData:get()</b></dt> 
<dd>Gets the values of an existing RsvgDimensionData.</dd> 
<dt><b>RsvgDimensionData:set(x, y, width, height)</b></dt> 
<dd>Sets the values of an existing RsvgDimensionData.</dd> 
<dt><b>RsvgRectangle:create()</b></dt> 
<dd>Call this method to return a new RsvgRectangle structure. A creation function for this structure is not provided by the Rsvg API.</dd>
</dl> <p>After calling this, you should use tolua.takeownership(rect) on the return value to ensure ownership is passed properly.</p> <dl> 
<dt><b>RsvgRectangle:destroy()</b></dt> 
<dd>Call this method to free memory allocated by RsvgRectangle:create.</dd>
</dl> <p>You should call tolua.releaseownership(rect) before calling this function to avoid double-frees, but only if you previously called tolua.takeownership(rect)</p> <dl> 
<dt><b>RsvgRectangle:get()</b></dt> 
<dd>Gets the values of an existing RsvgRectangle.</dd> 
<dt><b>RsvgRectangle:set(x, y, width, height)</b></dt> 
<dd>Sets the values of an existing RsvgRectangle.</dd> 
<dt><b>cairo_font_extents_t:create()</b></dt> 
<dd>Call this function to return a new cairo_font_extents_t structure. A creation function for this structure is not provided by the cairo API.</dd>
</dl> <p>After calling this, you should use tolua.takeownership(cfe) on the return value to ensure ownership is passed properly.</p> <dl> 
<dt><b>cairo_font_extents_t:destroy(structure)</b></dt> 
<dd>Call this function to free memory allocated by cairo_font_extents_t:create.</dd>
</dl> <p>You should call tolua.releaseownership(cfe) before calling this function to avoid double-frees, but only if you previously called tolua.takeownership(cfe)</p> <dl> 
<dt><b>cairo_matrix_t:create()</b></dt> 
<dd>Call this function to return a new cairo_matrix_t structure. A creation function for this structure is not provided by the cairo API.</dd>
</dl> <p>After calling this, you should use tolua.takeownership(cm) on the return value to ensure ownership is passed properly.</p> <dl> 
<dt><b>cairo_matrix_t:destroy(structure)</b></dt> 
<dd>Call this function to free memory allocated by cairo_matrix_t:create.</dd>
</dl> <p>You should call tolua.releaseownership(cm) before calling this function to avoid double-frees, but only if you previously called tolua.takeownership(cm)</p> <dl> 
<dt><b>cairo_place_image(file, cr, x, y, width, height, alpha)</b></dt> 
<dd>Renders an image onto a cairo_t, using imlib2. In some cases using a cairo_t and exact coordinates is more useful.</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Argument</td> <td>Description</td> </tr> <tr> <td>file</td> <td>Path to the image to render.</td> </tr> <tr> <td>cr</td> <td>The cairo_t to render to.</td> </tr> <tr> <td>x,y</td> <td>Position to render the image.</td> </tr> <tr> <td>width, height</td> <td>The width and height to draw the image</td> </tr> <tr> <td>alpha</td> <td>The transparency of the image 1.0 is solid 0.0 is fully translucent.</td> </tr>
</table>
<p>require(`cairo_imlib2_helper') in your lua file.</p> <dl> 
<dt><b>cairo_text_extents_t:create()</b></dt> 
<dd>Call this function to return a new cairo_text_extents_t structure. A creation function for this structure is not provided by the cairo API.</dd>
</dl> <p>After calling this, you should use tolua.takeownership(cte) on the return value to ensure ownership is passed properly.</p> <dl> 
<dt><b>cairo_text_extents_t:destroy(structure)</b></dt> 
<dd>Call this function to free memory allocated by cairo_text_extents_t:create.</dd>
</dl> <p>You should call tolua.releaseownership(cte) before calling this function to avoid double-frees, but only if you previously called tolua.takeownership(cte)</p> <dl> 
<dt><b>conky_build_arch</b></dt> 
<dd>A string containing the build architecture for this particular instance of Conky.</dd> 
<dt><b>conky_build_info</b></dt> 
<dd>A string containing the build info for this particular instance of Conky, including the version, build date, and architecture.</dd> 
<dt><b>conky_config</b></dt> 
<dd>A string containing the path of the current Conky configuration file.</dd> 
<dt><b>conky_info</b></dt> 
<dd>This table contains some information about Conky’s internal data. The following table describes the values contained:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Key</td> <td>Value</td> </tr> <tr> <td>update_interval</td> <td>Conky’s update interval (in seconds).</td> </tr>
</table> <dl> 
<dt><b>conky_parse(string)</b></dt> 
<dd>This function takes a string that is evaluated as per Conky’s TEXT section, and then returns a string with the result.</dd> 
<dt><b>conky_set_update_interval(number)</b></dt> 
<dd>Sets Conky’s update interval (in seconds) to `number'.</dd> 
<dt><b>conky_version</b></dt> 
<dd>A string containing the version of the current instance of Conky.</dd> 
<dt><b>conky_window</b></dt> 
<dd>This table contains some information about Conky’s window. The following table describes the values contained:</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Key</td> <td>Value</td> </tr> <tr> <td>drawable</td> <td>Window’s drawable (Xlib Drawable), requires Lua extras enabled at compile time.</td> </tr> <tr> <td>visual</td> <td>Window’s visual (Xlib Visual), requires Lua extras enabled at compile time.</td> </tr> <tr> <td>display</td> <td>Window’s display (Xlib Display), requires Lua extras enabled at compile time.</td> </tr> <tr> <td>width</td> <td>Window width (in pixels).</td> </tr> <tr> <td>height</td> <td>Window height (in pixels).</td> </tr> <tr> <td>border_inner_margin</td> <td>Window’s inner border margin (in pixels).</td> </tr> <tr> <td>border_outer_margin</td> <td>Window’s outer border margin (in pixels).</td> </tr> <tr> <td>border_width</td> <td>Window’s border width (in pixels).</td> </tr> <tr> <td>text_start_x</td> <td>The x component of the starting coordinate of text drawing.</td> </tr> <tr> <td>text_start_y</td> <td>The y component of the starting coordinate of text drawing.</td> </tr> <tr> <td>text_width</td> <td>The width of the text drawing region.</td> </tr> <tr> <td>text_height</td> <td>The height of the text drawing region.</td> </tr>
</table>
<p>NOTE: This table is only defined when X support is enabled.</p> <dl> 
<dt><b>ret_scale_x,ret_scale_y:cairo_draw_image(file, cs, x, y, scale_x, scale_y)</b></dt> 
<dd>Renders an image onto a cairo_surface_t, using imlib2. Returns the amount the image was scaled by</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Argument</td> <td>Description</td> </tr> <tr> <td>file</td> <td>Path to the image to render.</td> </tr> <tr> <td>cs</td> <td>The cairo_surface_t to render to.</td> </tr> <tr> <td>x,y</td> <td>Position to render the image.</td> </tr> <tr> <td>scale_x, scale_y</td> <td>The amount to scale the image, 1.0 provides no scaling, 2.0 for twice the size and</td> </tr> <tr> <td></td> <td>0.5 for half size etc. Default value: No Scaling (1.0,1.0)</td> </tr>
</table>
<p>require(`cairo_imlib2_helper') in your lua file.</p> <dl> 
<dt><b>cairo_text_hp_show(cr, x, y, text, font, font_size, alignment, language, script, direction)</b></dt> 
<dd>Renders text to a cairo_t using harfbuzz and freetype, this provides significantly better text rendering then using cairo’s inbuilt functions.</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Argument</td> <td>Description</td> </tr> <tr> <td>cr</td> <td>The cairo_t to render to.</td> </tr> <tr> <td>x,y</td> <td>Position to render the text.</td> </tr> <tr> <td>text</td> <td>The text to render.</td> </tr> <tr> <td>font</td> <td>The name of the font to be used, Fontconfig is used to search for the font.</td> </tr> <tr> <td>font_size</td> <td>The font size.</td> </tr> <tr> <td>alignment</td> <td>One of CAIRO_TEXT_ALIGN_LEFT, CAIRO_TEXT_ALIGN_RIGHT, CAIRO_TEXT_ALIGN_CENTER.Default value: CAIRO_TEXT_ALIGN_LEFT</td> </tr> <tr> <td>language</td> <td>A string containing a BCP 47 language tag.Default value: en</td> </tr> <tr> <td>script</td> <td>A string containing a ISO 15924 script tag.Default value: auto-detect from text</td> </tr> <tr> <td>direction</td> <td>A string representing text direction eg LTR, RTL or TTBDefault value: auto-detect from text otherwise LTR</td> </tr>
</table> <dl> 
<dt><b>width,height:cairo_text_hp_text_size(text, font, font_size, language, script, direction)</b></dt> 
<dd>Used to calculate how many pixels will be required to render a string with cairo_text_hp_show returns a pair of int’s with width and height.</dd>
</dl> 
<table> <tr style="border-bottom-style: solid;"> <td>Argument</td> <td>Description</td> </tr> <tr> <td>cr</td> <td>The cairo_t to render to.</td> </tr> <tr> <td>text</td> <td>The text to render.</td> </tr> <tr> <td>font</td> <td>The name of the font to be used, Fontconfig is used to search for the font.</td> </tr> <tr> <td>font_size</td> <td>The font size.</td> </tr> <tr> <td>language</td> <td>A string containing a BCP 47 language tag.Default value: en</td> </tr> <tr> <td>script</td> <td>A string containing a ISO 15924 script tag.Default value: auto-detect from text</td> </tr> <tr> <td>direction</td> <td>A string representing text direction eg LTR, RTL or TTB Default value: auto-detect from text otherwise LTR</td> </tr>
</table> <dl> 
<dt><b>cairo_text_hp_delete_fonts()</b></dt> 
<dd>cairo_text_hp_show and cairo_text_hp_text_size both cache internal font details, this function clears those caches.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>conky -t '${time %D %H:%M}' -o -u 30</b></dt> 
<dd>Start Conky in its own window with date and clock as text and 30 sec update interval.</dd> 
<dt><b>conky -a top_left -x 5 -y 500 -d</b></dt> 
<dd>Start Conky to background at coordinates (5, 500).</dd> 
<dt><b>conky -C &gt; ~/.config/conky/conky.conf</b></dt> 
<dd>Do not start Conky, but have it output the builtin default config file to <i>~/.config/conky/conky.conf</i> for later customising.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>${sysconfdir}/conky/conky.conf</i></dt> 
<dd>Default system-wide configuration file. The value of ${sysconfdir} depends on the compile-time options (most likely /etc).</dd> 
<dt><i>~/.config/conky/conky.conf</i></dt> 
<dd>Default personal configuration file.</dd>
</dl> <h2>BUGS</h2>
<p>Drawing to root or some other desktop window directly doesn't work with all window managers. Especially doesn't work well with Gnome and it has been reported that it doesn't work with KDE either. Nautilus can be disabled from drawing to desktop with program gconf-editor. Uncheck show_desktop in /apps/nautilus/preferences/. There is -w switch in Conky to set some specific window id. You might find xwininfo -tree useful to find the window to draw to. You can also use -o argument which makes Conky to create its own window. If you do try running Conky in its own window, be sure to read up on the own_window_type settings and experiment.</p> <h2>SEE ALSO</h2>
<p><i>https://github.com/brndnmtthws/conky</i></p> <h2>COPYING</h2>
<p>Copyright (c) 2005-2026 Brenden Matthews, Philip Kovacs, et. al. Any original torsmo code is licensed under the BSD license (see LICENSE.BSD for a copy). All code written since the fork of torsmo is licensed under the GPL (see LICENSE.GPL for a copy), except where noted differently (such as in portmon and audacious code which are LGPL, and prss which is an MIT-style license).</p> <h2>AUTHORS</h2>
<p>The Conky dev team (see AUTHORS for a full list of contributors).</p>
