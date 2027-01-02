---
title: "wofi(5)"
name: "wofi"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wofi/"
description: "wofi – configuration file and styling"
---

<p>wofi – configuration file and styling</p>
 <h2>DESCRIPTION</h2>
<p>Wofi's configuration format is very simple, consisting of key value pairs in snake case. The majority of the config options are the command line options, there are however a small handful of options only accessible via wofi's config.</p>
<p>Mode specific options for the built-in modes are documented in <b>wofi</b>(7). They are placed in the config file in the format <b>mode-example_opt=val</b>. For example dmenu has an option called <b>parse_action</b> which would be placed in the config as <b>dmenu-parse_action=true</b>.</p>
<p>Anything following a # is considered to be a comment unless the # is prefixed with a \. For this reason in order to put a backslash in the config it must be escaped as well giving \\.</p>
 <h2>CONFIG OPTIONS</h2>
<p>Most of the options here are the command flags as found in <b>wofi</b>(1) in snake case, however some are unique to the config.</p>

<dl> 
<dt><b>style=<i>PATH</i></b></dt> 
<dd>Specifies the CSS file to use as the stylesheet.</dd> 
<dt><b>stylesheet=<i>PATH</i></b></dt> 
<dd>Specifies the CSS file to use as the stylesheet. This option is NOT the same as <b>style</b>. Absolute paths are absolute however relative paths are relative to the wofi config folder location $XDG_CONFIG_HOME/wofi and NOT the current working directory as they are with <b>style</b>. They are also NOT relative to the path as specified by <b>--conf</b>. This option comes from rootbar and is probably more confusing than it's worth. You should probably use <b>style</b> unless you're sure this is what you want.</dd> 
<dt><b>color=<i>PATH</i></b></dt> 
<dd>Specifies the colors file to use.</dd> 
<dt><b>colors=<i>PATH</i></b></dt> 
<dd>Specifies the colors file to use. This option is NOT the same as <b>color</b>. Absolute paths are absolute however relative paths are relative to the wofi config folder location $XDG_CONFIG_HOME/wofi and NOT the current working directory as they are with <b>color</b>. They are also NOT relative to the path as specified by <b>--conf</b>. This option comes from rootbar and is probably more confusing than it's worth. You should probably use <b>color</b> unless you're sure this is what you want.</dd> 
<dt><b>show=<i>MODE</i></b></dt> 
<dd>Specifies the mode to run in. A list of modes can be found in <b>wofi</b>(7).</dd> 
<dt><b>mode=<i>MODE</i></b></dt> 
<dd>Identical to <b>show</b>.</dd> 
<dt><b>width=<i>WIDTH</i></b></dt> 
<dd>Specifies the menu width in pixels or percent of screen size, default is 50%. Pixels are used unless the number ends with a %.</dd> 
<dt><b>height=<i>HEIGHT</i></b></dt> 
<dd>Specifies the menu height in pixels or percent of screen size, default is 40%. Pixels are used unless the number ends with a %.</dd> 
<dt><b>prompt=<i>PROMPT</i></b></dt> 
<dd>Sets the prompt to be display in the search box, default is the name of the mode.</dd> 
<dt><b>xoffset=<i>OFFSET</i></b></dt> 
<dd>Sets the x offset from the location in pixels, default is 0.</dd> 
<dt><b>x=<i>OFFSET</i></b></dt> 
<dd>Identical to <b>xoffset</b>.</dd> 
<dt><b>yoffset=<i>OFFSET</i></b></dt> 
<dd>Sets the y offset from the location in pixels, default is 0.</dd> 
<dt><b>y=<i>OFFSET</i></b></dt> 
<dd>Identical to <b>yoffset</b>.</dd> 
<dt><b>normal_window=<i>BOOL</i></b></dt> 
<dd>If true runs wofi in a normal window instead of using wlr-layer-shell, default is false.</dd> 
<dt><b>allow_images=<i>BOOL</i></b></dt> 
<dd>If true allows image escape sequences to be processed and rendered, default is false.</dd> 
<dt><b>allow_markup=<i>BOOL</i></b></dt> 
<dd>If true allows pango markup to be processed and rendered, default is false.</dd> 
<dt><b>cache_file=<i>PATH</i></b></dt> 
<dd>Specifies the cache file to load/store cache, default is $XDG_CACHE_HOME/wofi-&lt;mode name&gt; where &lt;mode name&gt; is the name of the mode, if $XDG_CACHE_HOME is not specified ~/.cache is used.</dd> 
<dt><b>term=<i>TERM</i></b></dt> 
<dd>Specifies the term to use when running a program in a terminal. This overrides the default terminal run order which is kitty, alacritty, wezterm, foot, termite, gnome-terminal, weston-terminal in that order.</dd> 
<dt><b>password=<i>CHARACTER</i></b></dt> 
<dd>Runs wofi in password mode using the specified character, default is false.</dd> 
<dt><b>exec_search=<i>BOOL</i></b></dt> 
<dd>If true activiating a search with enter will execute the search not the first result, default is false.</dd> 
<dt><b>no_custom_entry=<i>BOOL</i></b></dt> 
<dd>If true only entries will be submitted to modes, never the content of the search box, default is false.</dd> 
<dt><b>hide_scroll=<i>BOOL</i></b></dt> 
<dd>If true hides the scroll bars, default is false.</dd> 
<dt><b>matching=<i>MODE</i></b></dt> 
<dd>Specifies the matching mode, it can be either contains, strict-contains, multi-contains, or fuzzy, default is contains.</dd> 
<dt><b>insensitive=<i>BOOL</i></b></dt> 
<dd>If true enables case insensitive search, default is false.</dd> 
<dt><b>parse_search=<i>BOOL</i></b></dt> 
<dd>If true parses out image escapes and pango preventing them from being used for searching, default is false.</dd> 
<dt><b>location=<i>LOCATION</i></b></dt> 
<dd>Specifies the location. See <b>wofi</b>(7) for more information, default is center.</dd> 
<dt><b>no_actions=<i>BOOL</i></b></dt> 
<dd>If true disables multiple actions for modes that support it, default is false.</dd> 
<dt><b>lines=<i>LINES</i></b></dt> 
<dd>Specifies the height in number of lines instead of pixels.</dd> 
<dt><b>columns=<i>COLUMNS</i></b></dt> 
<dd>Specifies the number of columns to display, default is 1.</dd> 
<dt><b>sort_order=<i>ORDER</i></b></dt> 
<dd>Specifies the default sort order. There are currently two orders, default and alphabetical. See <b>wofi</b>(7) for details.</dd> 
<dt><b>gtk_dark=<i>BOOL</i></b></dt> 
<dd>If true, instructs wofi to use the dark variant of the current GTK theme (if available). Default is false.</dd> 
<dt><b>search=<i>STRING</i></b></dt> 
<dd>Specifies something to search for immediately on opening</dd> 
<dt><b>monitor=<i>STRING</i></b></dt> 
<dd>Sets the monitor to open on</dd> 
<dt><b>pre_display_cmd=<i>COMMAND</i></b></dt> 
<dd>Specifies a printf-like string which is used on the entries prior to displaying them. This command is only used to represent the label widget's string, and won't affect the the output of the selected label.</dd> 
<dt><b>orientation=<i>ORIENTATION</i></b></dt> 
<dd>Specifies the orientation, it can be either horizontal or vertical, default is vertical.</dd> 
<dt><b>halign=<i>ALIGN</i></b></dt> 
<dd>Specifies the horizontal align for the entire scrolled area, it can be any of fill, start, end, or center, default is fill.</dd> 
<dt><b>content_halign=<i>ALIGN</i></b></dt> 
<dd>Specifies the horizontal align for the individual entries, it can be any of fill, start, end, or center, default is fill.</dd> 
<dt><b>valign=<i>ALIGN</i></b></dt> 
<dd>Specifies the vertical align for the entire scrolled area, it can be any of fill, start, end, or center, the default is orientation dependent. If vertical then it defaults to start, if horizontal it defaults to center.</dd> 
<dt><b>filter_rate=<i>RATE</i></b></dt> 
<dd>Specifies the rate at which search results are updated in milliseconds, default is 100.</dd> 
<dt><b>image_size=<i>SIZE</i></b></dt> 
<dd>Specifies the size of images in pixels when images are enabled, default is 32.</dd> 
<dt><b>key_up=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move up. Default is Up(Up arrow). See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_down=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move down. Default is Down(Down arrow). See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_left=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move left. Default is Left(Left arrow). See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_right=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move right. Default is Right(Right arrow). See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_forward=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move forward. Default is Tab. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_backward=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move backward. Default is Shift-ISO_Left_Tab(Shift+Tab). See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_submit=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to submit an action. Default is Return. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_exit=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to exit wofi. Default is Escape. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_pgup=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move one page up. Default is Page_Up. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_pgdn=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to move one page down. Default is Page_Down. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_expand=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to expand/contract multi-action entires. There is no default. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_hide_search=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to hide/show the search bar. There is no default. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_copy=<i>KEY</i></b></dt> 
<dd>Specifies the key to use in order to copy the action text for the current entry. The default is Ctrl-c. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>key_custom_(n)=<i>KEY</i></b></dt> 
<dd>Allows for configuring custom exit codes. For example setting key_custom_0=Ctrl-0 will make it so if you press Ctrl-0 wofi will set its exit status to 10. This will not cause wofi to exit, it will only set its exit code for when it does. 20 of these keys are configurable numbered 0-19. The exit status used is 10+n where n is the number attached to key_custom_n. There are no defaults for these. See <b>wofi-keys</b>(7) for the key codes.</dd> 
<dt><b>line_wrap=<i>MODE</i></b></dt> 
<dd>Specifies the line wrap mode to use. The options are off, word, char, and word_char. Default is off.</dd> 
<dt><b>global_coords=<i>BOOL</i></b></dt> 
<dd>Specifies whether x and y offsets should be calculated using the global compositor space instead of the current monitor. Default is false. This does not play well with locations and using it with them is not advised.</dd> 
<dt><b>hide_search=<i>BOOL</i></b></dt> 
<dd>Specifies whether the search bar should be hidden. Default is false.</dd> 
<dt><b>close_on_focus_loss=<i>BOOL</i></b></dt> 
<dd>Specifies whether to quit wofi when it loses focus. Default is false.</dd> 
<dt><b>dynamic_lines=<i>BOOL</i></b></dt> 
<dd>Specifies whether wofi should be dynamically shrunk to fit the number of visible lines or if it should always stay the same size. Default is false.</dd> 
<dt><b>layer=<i>LAYER</i></b></dt> 
<dd>Specifies the layer to open on. The options are background, bottom, top, and overlay. Default is top</dd> 
<dt><b>copy_exec=<i>PATH</i></b></dt> 
<dd>Specifies the executable to pipe copy data into. $PATH will be scanned, this is not passed to a shell and must be an executable. Default is wl-copy.</dd> 
<dt><b>single_click=<i>BOOL</i></b></dt> 
<dd>Specifies whether or not actions should be executed on a single click or a double click. Default is false.</dd> 
<dt><b>pre_display_exec=<i>BOOL</i></b></dt> 
<dd>This modifies the behavior of pre_display_cmd and causes the command in question to be directly executed via fork/exec rather than through the shell.</dd> 
<dt><b>use_search_box=<i>BOOL</i></b></dt> 
<dd>Specifies whether or not wofi should use a GtkSearchEntry or a regular GtkEntry. The search entry has a little search icon and a clear text button that the regular entry lacks. Default is true  </dd>
</dl> <h2>CSS SELECTORS</h2>
<p>Any GTK widget can be selected by using the name of its CSS node, these however might change with updates and are not guaranteed to stay constant. Wofi also provides certain widgets with names and classes which can be referenced from CSS to give access to the most important widgets easily. <b>wofi</b>(7) contains the current widget layout used by wofi so if you want to get into CSS directly using GTK widget names look there for info.</p>

<dl> 
<dt><b>#window</b></dt> 
<dd>The name of the window itself.</dd> 
<dt><b>#outer-box</b></dt> 
<dd>The name of the box that contains everything.</dd> 
<dt><b>#input</b></dt> 
<dd>The name of the search bar.</dd> 
<dt><b>#scroll</b></dt> 
<dd>The name of the scrolled window containing all of the entries.</dd> 
<dt><b>#inner-box</b></dt> 
<dd>The name of the box containing all of the entries.</dd> 
<dt><b>#img</b></dt> 
<dd>The name of all images in entries displayed in image mode.</dd> 
<dt><b>#text</b></dt> 
<dd>The name of all the text in entries.</dd> 
<dt><b>#unselected</b></dt> 
<dd>The name of all entries currently unselected. A better way of doing this is to do #entry and combine that with #entry:selected</dd> 
<dt><b>#selected</b></dt> 
<dd>The name of all entries currently selected. A better way of doing this is to do #entry:selected</dd> 
<dt><b>.entry</b></dt> 
<dd>The class attached to all entries. This is attached to the inside property box and is old, you probably want #entry instead</dd> 
<dt><b>#entry</b></dt> 
<dd>The name of all entries.</dd> 
<dt><b>#expander-box</b></dt> 
<dd>The name of all boxes shown when expanding entries with multiple actions  </dd>
</dl> <h2>COLORS</h2>
<p>The colors file should be formatted as new line separated hex values. These values should be in the standard HTML format and begin with a hash. These colors will be loaded however wofi doesn't know what color should be used for what so you must reference them from your CSS.</p>
<p>You can reference these from your CSS by doing --wofi-color&lt;n&gt; where &lt;n&gt; is the line number - 1. For example to reference the color on line 1 you would do <b>--wofi-color0</b>.</p>
<p>The colors can also be referenced by doing --wofi-rgb-color&lt;n&gt; where &lt;n&gt; is the line number - 1. The difference between these is the format used to replace the macro.</p>
<p>--wofi-color&lt;n&gt; is replaced with an HTML color code in the format #FFFFFF. --wofi-rgb-color&lt;n&gt; is replaced with comma separated rgb values in the format 255, 255, 255. The correct usage of --wofi-rgb-color&lt;n&gt; is to wrap it in rgb() or rgba(). Note that it does not return an alpha value so combining it with rgba() should be done like so <b>rgba(--wofi-rgb-color0, 0.8)</b>. This would set the color to line 1 with an opacity of 80%.</p>
