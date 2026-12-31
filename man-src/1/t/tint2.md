---

title: "tint2(1)"
name: "tint2"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tint2/"
description: "tint2 – lightweight panel/taskbar"
---

<p>tint2 – lightweight panel/taskbar</p> <h2>DESCRIPTION</h2>
<p>tint2 is a simple panel/taskbar made for modern X window managers. It was specifically made for Openbox but it should also work with other window managers (GNOME, KDE, XFCE etc.).</p>
<p>Features:</p> <ul> <li>Panel with taskbar, system tray, clock and launcher icons;</li> <li>Easy to customize: color/transparency on fonts, icons, borders and backgrounds;</li> <li>Pager like capability: move tasks between workspaces (virtual desktops), switch between workspaces;</li> <li>Multi-monitor capability: create one panel per monitor, showing only the tasks from the current monitor;</li> <li>Customizable mouse events.</li>
</ul> <p>Goals:</p> <ul> <li>Be unintrusive and light (in terms of memory, CPU and aesthetic);</li> <li>Follow the freedesktop.org specifications;</li> <li>Make certain workflows, such as multi-desktop and multi-monitor, easy to use.</li>
</ul> <h2>SYNOPSIS</h2>
<pre><code>tint2 [OPTION...]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-c path_to_config_file</b></dt> 
<dd>Specifies which configuration file to use instead of the default.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Prints version information and exits.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display this help and exits.</dd>
</dl> <h2>CONFIGURATION</h2> <h3>Table of contents</h3> <ul> <li>Introduction ⟨#introduction⟩</li> <li>Backgrounds and borders ⟨#backgrounds-and-borders⟩</li> <li>Gradients ⟨#gradients⟩</li> <li>Panel ⟨#panel⟩</li> <li>Launcher ⟨#launcher⟩</li> <li>Taskbar/Pager ⟨#taskbar-pager⟩</li> <li>Taskbar buttons ⟨#taskbar-buttons⟩</li> <li>Mouse actions for taskbar buttons ⟨#mouse-actions-for-taskbar-buttons⟩</li> <li>System tray ⟨#system-tray⟩</li> <li>Clock ⟨#clock⟩</li> <li>Tooltip ⟨#tooltip⟩</li> <li>Battery ⟨#battery⟩</li> <li>Executor ⟨#executor⟩</li> <li>Button ⟨#button⟩</li> <li>Separator ⟨#separator⟩</li> <li>Example configuration ⟨#example-configuration⟩</li>
</ul> <h3>Introduction</h3>
<p>These are instructions for configuring tint2 directly by editing its config file. You may also use instead the graphical interface <b>tint2conf</b>.</p>
<p>The first time you run tint2, it will create the config file in <b>$HOME/.config/tint2/tint2rc</b> (This applies if you have done a clean install. Running tint2 in the source directory without doing 'make install' will not create the config file.)</p>
<p>You can also specify another file on the command line with the -c option, e.g.: <b>tint2 -c $HOME/tint2.conf</b>. This can be used to run multiple instances of tint2 that use different settings.</p>
<p>If you change the config file while tint2 is running, the command <b>killall -SIGUSR1 tint2</b> will force tint2 to reload it.</p>
<p>All the configuration options supported in the config file are listed below. Try to respect as much as possible the order of the options as given below.</p> <h3>Backgrounds and borders</h3>
<p>The tint2 config file starts with the options defining background elements with borders:</p> <ul> <li><b>rounded = number_of_pixels</b> : the corner radius</li> <li><b>border_width = integer</b> : the border width in pixels</li> <li><b>border_sides = LRTB</b> : the sides to draw the border on (left, right, top, bottom). If not specified, all sides are used. <i>(since 0.12.12)</i></li> <li><b>background_color = color opacity</b></li>
</ul> <ul> <li><b>color</b> is specified in hex RGB, e.g. #ff0000 is red</li> <li><b>opacity</b> varies from (0 to 100), where 0 is fully transparent, 100 is fully opaque. Note that for a transparent panel you need to enable a desktop compositor (such as compton or compiz).</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>border_color = color opacity</b></dd>
</dl> <ul> <li><b>color</b> is specified in hex RGB, e.g. #ff0000 is red</li> <li><b>opacity</b> varies from (0 to 100), where 0 is fully transparent, 100 is fully opaque</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>background_color_hover = color opacity</b> (default: same as <b>background_color</b>) <i>(since 0.12.3)</i></dd>
</dl> <ul> <li><b>color</b> is specified in hex RGB, e.g. #ff0000 is red</li> <li><b>opacity</b> varies from (0 to 100), where 0 is fully transparent, 100 is fully opaque. Note that for a transparent panel you need to enable a desktop compositor (such as compton or compiz)</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>border_color_hover = color opacity</b> (default: same as <b>border_color</b>) <i>(since 0.12.3)</i></dd>
</dl> <ul> <li><b>color</b> is specified in hex RGB, e.g. #ff0000 is red</li> <li><b>opacity</b> varies from (0 to 100), where 0 is fully transparent, 100 is fully opaque</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>background_color_pressed = color opacity</b> (default: same as <b>background_color_hover</b>) <i>(since 0.12.3)</i></dd>
</dl> <ul> <li><b>color</b> is specified in hex RGB, e.g. #ff0000 is red</li> <li><b>opacity</b> varies from (0 to 100), where 0 is fully transparent, 100 is fully opaque. Note that for a transparent panel you need to enable a desktop compositor (such as compton or compiz)</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>border_color_pressed = color opacity</b> (default: same as <b>border_color_hover</b>) <i>(since 0.12.3)</i></dd>
</dl> <ul> <li><b>color</b> is specified in hex RGB, e.g. #ff0000 is red</li> <li><b>opacity</b> varies from (0 to 100), where 0 is fully transparent, 100 is fully opaque</li>
</ul> <ul> <li><b>border_content_tint_weight = integer</b> : Mixes the border color with the content color (for tasks, this is the average color of the window icon). Values must be between 0 (no mixing) and 100 (fully replaces the color). <i>(since 16.0)</i></li> <li><b>background_content_tint_weight = integer</b> : Mixes the background color with the content color (for tasks, this is the average color of the window icon). Values must be between 0 (no mixing) and 100 (fully replaces the color). <i>(since 16.0)</i></li>
</ul> <p>You can define as many backgrounds as you want. For example, the following config defines two backgrounds:</p>
 <pre>rounded = 1
border_width = 0
background_color = #282828 100
border_color = #000000 0
rounded = 1
border_width = 0
background_color = #f6b655 90
border_color = #cccccc 40</pre> <p>tint2 automatically identifies each background with a number starting from 1 (1, 2, ...). Afterwards, you can apply a background to objects (panel, taskbar, task, clock, systray) using the background id, for example:</p>
 <pre>panel_background_id = 1
taskbar_background_id = 0
task_background_id = 0
task_active_background_id = 2
systray_background_id = 0
clock_background_id = 0</pre> <p>Identifier 0 refers to a special background which is fully transparent, identifier 1 applies the first background defined in the config file etc.</p> <h3>Gradients</h3>
<p>(Available since 0.13.0)</p>
<p>Backgrounds also allow specifying gradient layers that are drawn on top of the solid color background.</p>
<p>First the user must define one or more gradients in the config file, each starting with <b>gradient = TYPE</b>. These must be added before backgrounds.</p>
<p>Then gradients can be added by index to backgrounds, using the <b>gradient_id = INDEX</b>, <b>gradient_id_hover = INDEX</b> and <b>gradient_id_pressed = INDEX</b>, where <b>INDEX</b> is the gradient index, starting from 1.</p> <h3>Gradient types</h3>
<p>Gradients vary the color between fixed control points: * vertical gradients: top-to-bottom; * horizontal gradients: left-to-right; * radial gradients: center-to-corners.</p>
<p>The user must specify the start and end colors, and can optionally add extra color stops in between using the <b>color_stop</b> option, as explained below.</p> <h3>Vertical gradient, with color varying from the top edge to the bottom edge, two colors</h3> <pre>gradient = vertical
start_color = #rrggbb opacity
end_color = #rrggbb opacity</pre> <h3>Horizontal gradient, with color varying from the left edge to the right edge, two colors</h3> <pre>gradient = horizontal
start_color = #rrggbb opacity
end_color = #rrggbb opacity</pre> <h3>Radial gradient, with color varying from the center to the corner, two colors:</h3> <pre>gradient = radial
start_color = #rrggbb opacity
end_color = #rrggbb opacity</pre> <h3>Adding extra color stops (0% and 100% remain fixed, more colors at x% between the start and end control points)</h3> <pre>color_stop = percentage #rrggbb opacity</pre> <h3>Gradient examples</h3> <pre># Gradient 1: thin film effect
gradient = horizontal
start_color = #111122 30
end_color = #112211 30
color_stop = 60 #221111 30
# Gradient 2: radial glow
gradient = radial
start_color = #ffffff 20
end_color = #ffffff 0
# Gradient 3: elegant black
gradient = vertical
start_color = #444444 100
end_color = #222222 100
# Gradient 4: elegant black
gradient = horizontal
start_color = #111111 100
end_color = #222222 100
# Background 1: Active desktop name
rounded = 2
border_width = 1
border_sides = TBLR
background_color = #555555 10
border_color = #ffffff 60
background_color_hover = #555555 10
border_color_hover = #ffffff 60
background_color_pressed = #555555 10
border_color_pressed = #ffffff 60
gradient_id = 3
gradient_id_hover = 4
gradient_id_pressed = 2
[...]</pre> <h3>Panel</h3> <dl> 
<dt>•</dt> 
<dd><b>panel_items = LTSBC</b> defines the items tint2 will show and the order of those items. Each letter refers to an item, defined as:</dd>
</dl> <ul> <li><b>L</b> shows the Launcher</li> <li><b>T</b> shows the Taskbar</li> <li><b>S</b> shows the Systray (also called notification area)</li> <li><b>B</b> shows the Battery status</li> <li><b>C</b> shows the Clock</li> <li><b>F</b> adds an extensible spacer (freespace). You can specify more than one. Has no effect if <b>T</b> is also present. <i>(since 0.12)</i></li> <li><b>E</b> adds an executor plugin. You can specify more than one. <i>(since 0.12.4)</i></li> <li><b>P</b> adds a push button. You can specify more than one. <i>(since 0.14)</i></li> <li><b>:</b> adds a separator. You can specify more than one. <i>(since 0.13.0)</i></li>
</ul> <p>For example, <b>panel_items = STC</b> will show the systray, the taskbar and the clock (from left to right).</p>
<dl> 
<dt>•</dt> 
<dd><b>panel_monitor = monitor (all or primary or 1 or 2 or ...)</b> : Which monitor tint2 draws the panel on</dd>
</dl> <ul> <li>The first monitor is <b>1</b></li> <li>Use <b>panel_monitor = all</b> to get a separate panel per monitor</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>primary_monitor_first = boolean (0 or 1)</b> : Place the primary monitor before all the other monitors in the list. <i>(since 0.12.4; removed in 1.0, use </i><b>primary</b> instead)<b></b></dd>
</dl> <p>[](images/panel_padding.jpg)</p> <dl> 
<dt>•</dt> 
<dd><b>panel_position = vertical_position horizontal_position orientation</b></dd>
</dl> <ul> <li><b>vertical_position</b> is one of: <b>bottom</b>, <b>top</b>, <b>center</b></li> <li><b>horizontal_position</b> is one of: <b>left</b>, <b>right</b>, <b>center</b></li> <li><b>orientation</b> is one of: <b>horizontal</b>, <b>vertical</b></li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>panel_size = width height</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>width</b> and <b>height</b> can be specified without units (e.g. <b>123</b>) as pixels, or followed by <b>%</b> as percentages of the monitor size (e.g. <b>50%</b>). Use <b>100%</b> for full monitor width/height. Example:</dd>
</dl> <ul> <li><b>scale_relative_to_dpi = integer</b> : If set to a non-zero value, HiDPI scaling is enabled. Each panel is visible on a different monitor. Thus each panel has a specific scaling factor. The scaling factor is computed as the ratio between the monitor DPI (obtained from the dimensions in pixels and millimeters from RandR) and a configured reference DPI - this is the DPI for which exising user configs looked normal, for backward compatibility.</li> <li><b>scale_relative_to_screen_height = integer</b> : Similar to <b>scale_relative_to_dpi</b>, except the scaling factor is computed as the ratio between the monitor height and <b>scale_relative_to_screen_height</b>. The effect is cumulative with <b>scale_relative_to_dpi</b>, i.e. if both options are present, the factors are multiplied.</li>
</ul>  <pre># The panel's width is 94% the size of the monitor, the height is 30 pixels:
panel_size = 94% 30</pre> <ul> <li><b>panel_shrink = boolean (0 or 1)</b> : If set to 1, the panel will shrink to a compact size dynamically. <i>(since 0.13)</i></li> <li><b>panel_margin = horizontal_margin vertical_margin</b> : The margins define the distance between the panel and the horizontal/vertical monitor edge. Use <b>0</b> to obtain a panel with the same size as the edge of the monitor (no margin).</li>
</ul> <p>[](images/panel<i>size</i>margin.jpg)</p> <dl> 
<dt>•</dt> 
<dd><b>panel_padding = horizontal_padding vertical_padding spacing</b> : Please refer to the image below.</dd>
</dl> <p>[](images/panel_padding.jpg)</p> <ul> <li><b>font_shadow = boolean (0 or 1)</b></li> <li><b>panel_background_id = integer</b> : Which background to use for the panel.</li> <li><b>wm_menu = boolean (0 or 1)</b> : Defines if tint2 forwards unhandled mouse events to your window manager. Useful for window managers such as openbox, which display the start menu if you right click on the desktop.</li> <li><b>panel_dock = boolean (0 or 1)</b> : Defines if tint2 is placed into the window manager's dock. For the openbox window manager it is advised to also use a modifier for the moveButton option, otherwise the mouse click is not forwarded to tint2 (in ~/.config/openbox/rc.xml).</li> <li><b>panel_pivot_struts = boolean (0 or 1)</b> : Defines if tint2 lies to the window manager about its orientation (horizontal vs vertical) when requesting reserved space with STRUTs (see <b>strut_policy</b> below). On some window managers, this allows placing a panel in the middle of the virtual screen, e.g. on the bottom edge of the top monitor in a vertical dual-monitor setup.</li> <li><b>panel_layer = bottom/normal/top</b> : Places tint2 into the bottom/normal/top layer. This is helpful for specifying if the panel can be covered by other windows or not. The default is the bottom layer, but with real transparency normal or top layer may be a nice alternative.</li> <li><b>strut_policy = follow_size/minimum/none</b> : STRUTs are used by the window manager to decide the size of maximized windows. Note: on multi-monitor (Xinerama) setups, the panel generally must be placed at the edge (not in the middle) of the virtual screen for this to work correctly (though on some window managers, setting <b>panel_pivot_struts</b> may work around this limitation).</li>
</ul> <ul> <li><b>follow_size</b> means that the maximized windows always resize to have a common edge with tint2.</li> <li><b>minimum</b> means that the maximized windows always expand to have a common edge with the hidden panel. This is useful if the <b>autohide</b> option is enabled.</li> <li><b>none</b> means that the maximized windows use the full screen size.</li>
</ul> <ul> <li><b>panel_window_name = string</b> : Defines the name of the panel's window. Default: 'tint2'. <i>(since 0.12)</i></li> <li><b>disable_transparency = boolean (0 or 1)</b> : Whether to disable transparency instead of detecting if it is supported. Useful on broken graphics stacks. <i>(since 0.12)</i></li> <li><b>mouse_effects = boolean (0 or 1)</b> : Whether to enable mouse hover effects for clickable items. <i>(since 0.12.3)</i></li> <li><b>mouse_hover_icon_asb = alpha (0 to 100) saturation (-100 to 100) brightness (-100 to 100)</b> : Adjusts the icon color and transparency on mouse hover (works only when mouse_effects = 1).` <i>(since 0.12.3)</i></li> <li><b>mouse_pressed_icon_asb = alpha (0 to 100) saturation (-100 to 100) brightness (-100 to 100)</b> : Adjusts the icon color and transparency on mouse press (works only when mouse_effects = 1).` <i>(since 0.12.3)</i></li> <li><b>autohide = boolean (0 or 1)</b> : Whether to enable panel hiding when the mouse cursor exists the panel.</li> <li><b>autohide_show_timeout = float</b> : Show timeout in seconds after the mouse cursor enters the panel. Use '.' as decimal separator.</li> <li><b>autohide_hide_timeout = float</b> : Hide timeout in seconds after the mouse cursor exits the panel. Use '.' as decimal separator.</li> <li><b>autohide_height = integer</b> : panel height (width for vertical panels) in hidden mode.</li>
</ul> <h3>Launcher</h3> <ul> <li><b>launcher_item_app = path_to_application</b> : Each <b>launcher_item_app</b> must be a file path to a .desktop file following the freedesktop.org specification ⟨http://standards.freedesktop.org/desktop-entry-spec/desktop-entry-spec-latest.html⟩. The paths may begin with <b>~</b>, which is expanded to the path of the user's home directory. If only a file name is specified, the file is search in the standard application directories (<b>$XDG_DATA_HOME/applications</b>, <b>~/.local/share/applications</b>, <b>$XDG_DATA_DIRS/applications</b>, <b>/usr/local/share/applications</b>, <b>/usr/share/applications</b>, <b>/opt/share/applications</b>).</li> <li><b>launcher_apps_dir = path_to_directory</b> : Specifies a path to a directory from which the launcher is loading all .desktop files (all subdirectories are explored recursively). Can be used multiple times. The path may begin with <b>~</b>, which is expanded to the path of the user's home directory. <i>(since 0.12)</i></li> <li><b>launcher_background_id = integer</b> : Defines which background to use.</li> <li><b>launcher_icon_background_id = integer</b> : Defines which background to use for icons.</li> <li><b>launcher_padding = horizontal_padding vertical_padding spacing</b></li> <li><b>launcher_icon_size = integer</b> : The launcher icon size, in pixels.</li> <li><b>launcher_icon_theme = name_of_theme</b> : (Optional) Uses the specified icon theme to display shortcut icons. Note that tint2 will detect and use the icon theme of your desktop if you have an XSETTINGS manager running (which you probably do), unless <b>launcher_icon_theme_override = 1</b>.</li> <li><b>launcher_icon_theme_override = boolean (0 or 1)</b> : Whether <b>launcher_icon_theme</b> overrides the value obtained from the XSETTINGS manager. <i>(since 0.12)</i></li> <li><b>launcher_icon_asb = alpha (0 to 100) saturation (-100 to 100) brightness (-100 to 100)</b> : Adjusts the icon color and transparency.</li> <li><b>launcher_tooltip = boolean (0 or 1)</b> : Whether to show tooltips for the launcher icons.</li> <li><b>startup_notifications = boolean (0 or 1)</b> : Whether to show startup notifications when starting applications from the launcher. <i>(since 0.12)</i></li>
</ul> <h3>Taskbar / Pager</h3> <dl> 
<dt>•</dt> 
<dd><b>taskbar_mode = single_desktop/multi_desktop</b></dd>
</dl> <ul> <li><b>single_desktop</b> : Shows a normal taskbar listing the tasks running on the current virtual desktop (also known as 'workspace');</li> <li><b>multi_desktop</b> : Pager like capability. Shows multiple taskbars, one per virtual desktop, with which:</li>
</ul> <ul> <li>You can drag-and-drop tasks between virtual desktops;</li> <li>You can switch between virtual desktops.</li>
</ul> <ul> <li><b>taskbar_hide_if_empty = boolean (0 or 1)</b> : If enabled, in multi-desktop mode the taskbars corresponding to empty desktops different from the current desktop are hidden. <i>(since 0.13)</i></li> <li><b>taskbar_distribute_size = boolean (0 or 1)</b> : If enabled, in multi-desktop mode distributes between taskbars the available size proportionally to the number of tasks. Default: disabled. <i>(since 0.12)</i></li> <li><b>taskbar_padding = horizontal_padding vertical_padding spacing</b></li>
</ul> <p>[](images/taskbar_padding.jpg)</p> <ul> <li><b>taskbar_background_id = integer</b> : Which background to use</li> <li><b>taskbar_active_background_id = integer</b> : Which background to use for the taskbar of the current virtual desktop.</li> <li><b>taskbar_hide_inactive_tasks = boolean (0 or 1)</b> : If enabled, the taskbar shows only the active task. <i>(since 0.12)</i></li> <li><b>taskbar_hide_different_monitor = boolean (0 or 1)</b> : If enabled, the taskbar shows only the tasks from the current monitor. Useful when running different tint2 instances on different monitors, each one having its own config. <i>(since 0.12)</i></li> <li><b>taskbar_hide_different_desktop = boolean (0 or 1)</b> : If enabled, the taskbar shows only the tasks from the current desktop. Useful to make multi-desktop taskbars more compact, but still allow desktop switching with mouse click. <i>(since 1.0)</i></li> <li><b>taskbar_always_show_all_desktop_tasks = boolean (0 or 1)</b> : Has effect only if <b>taskbar_mode = multi_desktop</b>. If enabled, tasks that appear on all desktops are shown on all taskbars. Otherwise, they are shown only on the taskbar of the current desktop. <i>(since 0.12.4)</i></li> <li><b>taskbar_sort_order = none/title/center</b> : Specifies the sort order of the tasks on the taskbar. <i>(since 0.12)</i></li>
</ul> <ul> <li><b>none</b> : No sorting. New tasks are simply appended at the end of the taskbar when they appear.</li> <li><b>title</b> : Sorts the tasks by title.</li> <li><b>application</b> : Sorts the tasks by application name. <i>(since 16.3)</i></li> <li><b>center</b> : Sorts the tasks by their window centers.</li> <li><b>mru</b> : Shows the most recently used tasks first. <i>(since 0.12.4)</i></li> <li><b>lru</b> : Shows the most recently used tasks last. <i>(since 0.12.4)</i></li>
</ul> <ul> <li><b>task_align = left/center/right</b> : Specifies the alignment of the tasks on the taskbar. Default: left.</li> <li><b>taskbar_name = boolean (0 or 1)</b> : Whether to show the virtual desktop name in the taskbar.</li> <li><b>taskbar_name_padding = padding</b> : Padding for the virtual desktop name.</li> <li><b>taskbar_name_background_id = integer</b> : Which background to use for the desktop name.</li> <li><b>taskbar_name_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b> : Font configuration for the desktop name.</li> <li><b>taskbar_name_font_color = color opacity (0 to 100)</b> : Font color for the desktop name.</li> <li><b>taskbar_name_active_background_id = integer</b> : Which background to use for the name of the current desktop.</li> <li><b>taskbar_name_active_font_color = color opacity (0 to 100)</b> : Font color for the name of the current desktop.</li>
</ul> <h2>Taskbar buttons</h2>
<p>The following options configure the task buttons in the taskbar:</p> <ul> <li><b>task_icon = boolean (0 or 1)</b> : Whether to display the task icon. There is no explicit option to control the task icon size; it depends on the vertical padding set with <b>task_padding</b>.</li> <li><b>task_text = boolean (0 or 1)</b> : Whether to display the task text.</li> <li><b>task_centered = boolean (0 or 1)</b> : Whether the task text is centered.</li> <li><b>task_tooltip = boolean (0 or 1)</b> : Whether to show tooltips for tasks.</li> <li><b>task_thumbnail = boolean (0 or 1)</b> : Whether to show thumbnail tooltips for tasks. <i>(since 16.0)</i></li> <li><b>task_thumbnail_size = width</b> : Thumbnail size. <i>(since 16.0)</i></li> <li><b>task_maximum_size = width height</b></li>
</ul> <ul> <li><b>width</b> is used with horizontal panels to limit the size of the tasks. Use <b>width = 0</b> to get full taskbar width.</li> <li><b>height</b> is used with vertical panels.</li>
</ul> <ul> <li><b>task_padding = horizontal_padding vertical_padding spacing</b></li> <li><b>urgent_nb_of_blink = integer</b> : Number of blinks on 'get attention' events.</li>
</ul> <p>[](images/task_padding.jpg)</p> <ul> <li><b>task_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b></li> <li><b>task_font_color = color opacity (0 to 100)</b></li> <li><b>task_icon_asb = alpha (0 to 100) saturation (-100 to 100) brightness (-100 to 100)</b> : Adjust the task icon's color and transparency.</li> <li><b>task_background_id = integer</b> : Which background to use for non selected tasks</li>
</ul> <dl> 
<dt>For the next 3 options STATUS can be <b>active</b> / <b>iconified</b> / <b>urgent</b>:</dt> 
<dd>* <b>task_STATUS_font_color = color opacity (0 to 100)</b></dd>
</dl> <ul> <li><b>task_STATUS_icon_asb = alpha (0 to 100) saturation (-100 to 100) brightness (-100 to 100)</b> : Adjusts the task icon's color and transparency.</li> <li><b>task_STATUS_background_id = integer</b> : Which background to use for the task.</li>
</ul> <h3>Mouse actions for taskbar buttons</h3>
<p>The possible mouse events are: <b>left, middle, right, scroll_up, scroll_down</b>.</p>
<p>The possible mouse actions are: <b>none, close, toggle, iconify, shade, toggle_iconify, maximize_restore, desktop_left, desktop_right, next_task, prev_task</b>.</p>
<p>Use <b>mouse_event = action</b> to customize mouse actions. Example: <b></b> <br/> <b> mouse_middle = none</b> <br/> <b> mouse_right = close</b> <br/> <b> mouse_scroll_up = toggle</b> <br/> <b> mouse_scroll_down = iconify</b> <b></b></p>
<dl> 
<dt>The action semantics:</dt> 
<dd>* <b>none</b> : If <b>wm_menu = 1</b> is set, the mouse event is forwarded to the window manager. Otherwise it is ignored. * <b>close</b> : close the task * <b>toggle</b> : toggle the task * <b>iconify</b> : iconify (minimize) the task * <b>toggle_iconify</b> : toggle or iconify the task * <b>maximize_restore</b> : maximized or minimized the task * <b>shade</b> : shades (collapses) the task * <b>desktop_left</b> : send the task to the desktop on the left * <b>desktop_right</b> : send the task to the desktop on the right * <b>next_task</b> : send the focus to next task * <b>prev_task</b> : send the focus to previous task</dd>
</dl> <h3>System Tray</h3> <ul> <li><b>systray_padding = horizontal_padding vertical_padding spacing</b></li> <li><b>systray_background_id = integer</b> : Which background to use.</li> <li><b>systray_sort = ascending/descending/left2right/right2left</b> : Specifies the sorting order for the icons in the systray: in ascending/descending alphabetical order of the icon title, or always add icons to the right/left (note that with <b>left2right</b> or <b>right2left</b> the order can be different on panel restart).</li> <li><b>systray_icon_size = max_icon_size</b> : Set the maximum system tray icon size to <b>number</b>. Set to <b>0</b> for automatic icon sizing.</li> <li><b>systray_icon_asb = alpha (0 to 100) saturation (-100 to 100) brightness (-100 to 100)</b> : Adjust the systray icons color and transparency.</li> <li><b>systray_monitor = integer (1, 2, ...) or primary</b> : On which monitor to draw the systray. The first monitor is <b>1</b>. <i>(since 0.12)</i></li> <li><b>systray_name_filter = string</b> : Regular expression to identify icon names to be hidden. For example, <b>^audacious$</b> will hide icons with the exact name <b>audacious</b>, while <b>aud</b> will hide any icons having <b>aud</b> in the name. <i>(since 0.13.1)</i></li>
</ul> <h3>Clock</h3> <dl> 
<dt>•</dt> 
<dd><b>time1_format = %H:%M</b> : The format used by the first line of the clock.</dd>
</dl> <ul> <li><b>time1_format</b>, <b>time2_format</b> and <b>clock_tooltip</b> use the 'strftime' syntax. More info can be found here: ⟨http://www.manpagez.com/man/3/strftime/⟩</li> <li>To hide the clock, comment <b>time1_format</b> and <b>time2_format</b>.</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>time1_timezone = :US/Hawaii</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>time1_timezone</b>, <b>time2_timezone</b> and <b>clock_tooltip_timezone</b> can be used to specify a timezone. If you do not specify a value the system-wide timezone is used. The timezones can usually be found in <b>/usr/share/zoneinfo</b>. If your timezones are in a different directory, you need to specify the absolute path, e.g. <b>time1_timezone = :/different/zoneinfo/dir/US/Hawaii</b> Always prepend the timezone with a ':'</dd>
</dl> <ul> <li><b>time1_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b></li> <li><b>time2_format = %A %d %B</b></li> <li><b>time2_timezone = :Europe/Berlin</b></li> <li><b>time2_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b></li> <li><b>clock_font_color = color opacity (0 to 100)</b></li> <li><b>clock_padding = horizontal_padding vertical_padding</b></li> <li><b>clock_background_id = integer</b> : Which background to use</li> <li><b>clock_tooltip = %a, %d. %b %Y</b> : Format for the clock's tooltip.</li> <li><b>clock_tooltip_timezone = :UTC</b></li> <li><b>clock_lclick_command = text</b> : Command to execute on left click.</li> <li><b>clock_rclick_command = text</b> : Command to execute on right click.</li> <li><b>clock_mclick_command = text</b> : Command to execute on middle click. <i>(since 0.12.1)</i></li> <li><b>clock_uwheel_command = text</b> : Command to execute on wheel scroll up. <i>(since 0.12.1)</i></li> <li><b>clock_dwheel_command = text</b> : Command to execute on wheel scroll down. <i>(since 0.12.1)</i></li>
</ul> <h3>Tooltip</h3> <ul> <li><b>tooltip_padding = horizontal_padding vertical_padding</b></li> <li><b>tooltip_show_timeout = float</b> : Delay to show the tooltip in seconds. Use <b>.</b> as decimal separator.</li> <li><b>tooltip_hide_timeout = float</b> : Delay to hide the tooltip in seconds. Use <b>.</b> as decimal separator.</li> <li><b>tooltip_background_id = integer</b> : Which background to use for tooltips. Note that with fake transparency the alpha channel and corner radius options are not respected.</li> <li><b>tooltip_font_color = color opacity (0 to 100)</b></li> <li><b>tooltip_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b></li>
</ul> <h3>Battery</h3> <ul> <li><b>battery_hide = never/integer (0 to 100)</b> : At what battery percentage the battery item is hidden.</li> <li><b>battery_low_status = integer</b>: At what battery percentage the low command is executed.</li> <li><b>battery_low_cmd = xmessage 'tint2: Battery low!'</b> : Command to execute when the battery is low.</li> <li><b>battery_full_cmd = notify-send &quot;battery full&quot;</b> : Command to execute when the battery is full.</li> <li><b>bat1_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b></li> <li><b>bat2_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b></li> <li><b>battery_font_color = color opacity (0 to 100)</b></li> <li><b>bat1_format = FORMAT_STRING</b> : Format for battery line 1. Default: %p. <i>(since 1.0)</i> Format specification:</li>
</ul> <ul> <li>%s: State (charging, discharging, full, unknown).</li> <li>%m: Minutes left until completely charged/discharged (estimated).</li> <li>%h: Hours left until completely charged/discharged (estimated).</li> <li>%t: Time left. Shows &quot;hrs:mins&quot; when charging/discharging, or &quot;Ful\&quot; when full.</li> <li>%p: Percentage. Includes the % sign.</li> <li>%P: Percentage. Without the % sign.</li>
</ul> <ul> <li><b>bat2_format = FORMAT_STRING</b> : Format for battery line 2. Default: %t. <i>(since 1.0)</i></li> <li><b>battery_padding = horizontal_padding vertical_padding</b></li> <li><b>battery_background_id = integer</b> : Which background to use for the battery.</li> <li><b>battery_tooltip_enabled = boolean (0 or 1)</b> : Enable/disable battery tooltips. <i>(since 0.12.3)</i></li> <li><b>battery_lclick_command = text</b> : Command to execute on left click. <i>(since 0.12.1)</i></li> <li><b>battery_rclick_command = text</b> : Command to execute on right click. <i>(since 0.12.1)</i></li> <li><b>battery_mclick_command = text</b> : Command to execute on middle click. <i>(since 0.12.1)</i></li> <li><b>battery_uwheel_command = text</b> : Command to execute on wheel scroll up. <i>(since 0.12.1)</i></li> <li><b>battery_dwheel_command = text</b> : Command to execute on wheel scroll down. <i>(since 0.12.1)</i></li> <li><b>ac_connected_cmd = text</b> : Command to execute when the power adapter is plugged in. <i>(since 0.12.3)</i></li> <li><b>ac_disconnected_cmd = text</b> : Command to execute when the power adapter is unplugged. <i>(since 0.12.3)</i></li>
</ul> <h3>Executor</h3> <ul> <li><b>execp = new</b> : Begins the configuration of a new executor plugin. Multiple such plugins are supported; just use multiple <b>E</b>s in <b>panel_items</b>. <i>(since 0.12.4)</i></li> <li><b>execp_command = text</b> : Command to execute. <i>(since 0.12.4)</i></li> <li><b>execp_interval = integer</b> : The command is executed again after <b>execp_interval</b> seconds from the moment it exits. If zero, the command is executed only once. <i>(since 0.12.4)</i></li> <li><b>execp_continuous = integer</b> : If non-zero, the last <b>execp_continuous</b> lines from the output of the command are displayed, every <b>execp_continuous</b> lines; this is useful for showing the output of commands that run indefinitely, such as <b>ping 127.0.0.1</b>. If zero, the output of the command is displayed after it finishes executing. <i>(since 0.12.4)</i></li> <li><b>execp_has_icon = boolean (0 or 1)</b> : If <b>execp_has_icon = 1</b>, the first line printed by the command is interpreted as a path to an image file. <i>(since 0.12.4)</i></li> <li><b>execp_cache_icon = boolean (0 or 1)</b> : If <b>execp_cache_icon = 0</b>, the image is reloaded each time the command is executed (useful if the image file is changed on disk by the program executed by <b>execp_command</b>). <i>(since 0.12.4)</i></li> <li><b>execp_icon_w = integer</b> : You can use <b>execp_icon_w</b> and <b>execp_icon_h</b> to resize the image. If one of them is zero/missing, the image is rescaled proportionally. If both of them are zero/missing, the image is not rescaled. <i>(since 0.12.4)</i></li> <li><b>execp_icon_h = integer</b> : See <b>execp_icon_w</b>. <i>(since 0.12.4)</i></li> <li><b>execp_tooltip = text</b> : The tooltip. If left empty, no tooltip is displayed. If missing, the standard error of the command is shown as a tooltip (an ANSI clear screen sequence can reset the contents, bash: <b>printf '\e[2J'</b>, C: <b>printf(&quot;\x1b[2J&quot;);</b>). If the standard error is empty, the tooltip will show information about the time when the command was last executed. <i>(since 0.12.4)</i></li> <li><b>execp_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b> : The font used to draw the text. <i>(since 0.12.4)</i></li> <li><b>execp_font_color = color opacity</b> : The font color. <i>(since 0.12.4)</i></li> <li><b>execp_markup = boolean (0 or 1)</b> : If non-zero, the output of the command is treated as Pango markup, which allows rich text formatting. The format is documented here ⟨https://developer.gnome.org/pygtk/stable/pango-markup-language.html⟩. Note that using this with commands that print data downloaded from the Internet is a possible security risk. <i>(since 0.12.4)</i></li> <li><b>execp_background_id = integer</b> : Which background to use. <i>(since 0.12.4)</i></li> <li><b>execp_centered = boolean (0 or 1)</b> : Whether to center the text. <i>(since 0.12.4)</i></li> <li><b>execp_padding = horizontal_padding vertical_padding spacing_between_icon_and_text</b> <i>(since 0.12.4)</i></li> <li><b>execp_monitor = integer (1, 2, ...), primary or all</b> : On which monitor to draw the executor. The first monitor is <b>1</b>. <i>(since 17.0)</i></li> <li><b>execp_lclick_command = text</b> : Command to execute on left click. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.12.4)</i></li> <li><b>execp_mclick_command = text</b> : Command to execute on right click. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.12.4)</i></li> <li><b>execp_rclick_command = text</b> : Command to execute on middle click. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.12.4)</i></li> <li><b>execp_uwheel_command = text</b> : Command to execute on wheel scroll up. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.12.4)</i></li> <li><b>execp_dwheel_command = text</b> : Command to execute on wheel scroll down. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.12.4)</i></li>
</ul> <h3>Executor samples</h3> <h3>Print the hostname</h3> <pre>execp = new
execp_command = hostname
execp_interval = 0</pre> <h3>Print disk usage for the root partition every 10 seconds</h3> <pre>execp = new
execp_command = df -h | awk '/\/$/ { print $6 &quot;: &quot; $2 &quot; &quot; $5}'
execp_interval = 10</pre> <h3>Button with icon and rich text, executes command when clicked</h3> <pre>execp = new
execp_command = echo /usr/share/icons/elementary-xfce/emblems/24/emblem-colors-blue.png; echo '&lt;span foreground=&quot;#7f7&quot;&gt;Click&lt;/span&gt; &lt;span foreground=&quot;#77f&quot;&gt;me&lt;/span&gt; &lt;span foreground=&quot;#f77&quot;&gt;pls&lt;/span&gt;'
execp_has_icon = 1
execp_interval = 0
execp_centered = 1
execp_font = sans 9
execp_markup = 1
execp_font_color = #aaffaa 100
execp_padding = 2 0
execp_tooltip = I will tell you a secret...
execp_lclick_command = zenity --info &quot;--text=$(uname -sr)&quot;
execp_background_id = 2</pre> <h3>Desktop pager with text</h3> <pre>execp = new
execp_command = xprop -root -spy | awk '/^_NET_CURRENT_DESKTOP/ { print &quot;Workspace &quot; ($3 + 1) ; fflush(); }'
execp_interval = 1
execp_continuous = 1</pre> <h3>Desktop pager with icon</h3> <pre>execp_command = xprop -root -spy | awk -v home=&quot;$HOME&quot; '/^_NET_CURRENT_DESKTOP/ { print home &quot;/.config/myPager/&quot; ($3 + 1) &quot;.png\n&quot; ; fflush(); }'
execp_interval = 1
execp_has_icon = 1
execp_cache_icon = 1
execp_continuous = 2</pre> <h3>Round-trip time to the gateway, refreshed every second</h3> <pre>execp = new
execp_command = ping -i 1 -c 1 -W 1 -O -D -n $(ip route | grep default | grep via | grep -o '[0-9]*\.[0-9]*\.[0-9]*\.[0-9]*') | awk '/no/ { print &quot;&lt;span foreground=\&quot;#faa\&quot;&gt;timeout&lt;/span&gt;&quot;; fflush(); }; /time=/ { gsub(/time=/, &quot;&quot;, $8); printf &quot;&lt;span foreground=\&quot;#7af\&quot;&gt;%3.0f %s&lt;/span&gt;\n&quot;, $8, $9; fflush(); } '
execp_continuous = 0
execp_interval = 1
execp_markup = 1</pre> <h3>Memory usage</h3> <pre># Note the use of &quot;stdbuf -oL&quot; to force the program to flush the output line by line.
execp = new
execp_command = free -b -s1 | stdbuf -oL awk '/^Mem:/ { printf &quot;Mem: %s %.0f%%\n&quot;, $2, 100 * ($2 - $7) / $2 }' | stdbuf -oL numfmt --to=iec-i --field=2 -d' '
execp_interval = 1
execp_continuous = 1</pre> <h3>Network load</h3> <pre>execp = new
execp_command = stdbuf -oL bwm-ng -o csv -t 1000 | stdbuf -oL awk -F ';' '/total/ { printf &quot;Net: %.0f Mb/s\n&quot;, ($5*8/1.0e6) }'
execp_continuous = 1
execp_interval = 1</pre> <h3>Button</h3> <ul> <li><b>button = new</b> : Begins the configuration of a new button. Multiple such plugins are supported; just use multiple <b>P</b>s in <b>panel_items</b>. <i>(since 0.14)</i></li> <li><b>button_icon = text</b> : Name or path of icon (or empty). <i>(since 0.14)</i></li> <li><b>button_text = text</b> : Text to display (or empty). <i>(since 0.14)</i></li> <li><b>button_tooltip = text</b> : The tooltip (or empty). <i>(since 0.14)</i></li> <li><b>button_font = [FAMILY-LIST] [STYLE-OPTIONS] [SIZE]</b> : The font used to draw the text. <i>(since 0.14)</i></li> <li><b>button_font_color = color opacity</b> : The font color. <i>(since 0.14)</i></li> <li><b>button_background_id = integer</b> : Which background to use. <i>(since 0.14)</i></li> <li><b>button_centered = boolean (0 or 1)</b> : Whether to center the text. <i>(since 0.14)</i></li> <li><b>button_padding = horizontal_padding vertical_padding spacing_between_icon_and_text</b> <i>(since 0.14)</i></li> <li><b>button_max_icon_size = integer</b> : Sets a limit to the icon size. Otherwise, the icon will expand to the edges. <i>(since 0.14)</i></li> <li><b>button_lclick_command = text</b> : Command to execute on left click. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.14)</i></li> <li><b>button_mclick_command = text</b> : Command to execute on right click. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.14)</i></li> <li><b>button_rclick_command = text</b> : Command to execute on middle click. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.14)</i></li> <li><b>button_uwheel_command = text</b> : Command to execute on wheel scroll up. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.14)</i></li> <li><b>button_dwheel_command = text</b> : Command to execute on wheel scroll down. If not defined, <b>execp_command</b> is executed immediately, unless it is currently running. <i>(since 0.14)</i></li>
</ul> <h3>Separator</h3> <ul> <li><b>separator = new</b> : Begins the configuration of a new separator. Multiple such plugins are supported; just use multiple <b>:</b>s in <b>panel_items</b>. <i>(since 0.13.0)</i></li> <li><b>separator_background_id = integer</b> : Which background to use. <i>(since 0.13.0)</i></li> <li><b>separator_color = color opacity</b> : The foreground color. <i>(since 0.13.0)</i></li> <li><b>separator_style = [empty | line | dots]</b> : The separator style. <i>(since 0.13.0)</i></li> <li><b>separator_size = integer</b> : The thickness of the separator. Does not include the border and padding. For example, if the style is <b>line</b>, this is the line thickness; if the style is <b>dots</b>, this is the dot's diameter. <i>(since 0.13.0)</i></li> <li><b>separator_padding = side_padding cap_padding</b> : The padding to add to the sides of the separator, in pixels. <i>(since 0.13.0)</i></li>
</ul> <h3>Example configuration</h3>
<p>See /etc/xdg/tint2/tint2rc.</p> <h2>AUTHOR</h2>
<p>tint2 was written by Thierry Lorthiois ⟨lorthiois@bbsoft.fr⟩. It is based on ttm, originally written by Pål Staurland ⟨staura@gmail.com⟩.</p>
<p>This manual page was originally written by Daniel Moerner ⟨dmoerner@gmail.com⟩, for the Debian project (but may be used by others). It was adopted from the tint2 docs.</p> <h2>SEE ALSO</h2>
<p>The main website ⟨https://gitlab.com/o9000/tint2⟩ and the wiki page at ⟨https://gitlab.com/o9000/tint2/wikis/home⟩.</p>
<p>This documentation is also provided in HTML and Markdown format in the system's default location for documentation files, usually <b>/usr/share/doc/tint2</b> or <b>/usr/local/share/doc/tint2</b>. . .</p>
