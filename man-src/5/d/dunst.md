---
title: "dunst(5)"
name: "dunst"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dunst/"
description: "dunstrc – dunst configuration file"
---

<p>dunstrc – dunst configuration file</p> <h2>DESCRIPTION</h2>
<p>The configuration is divided into sections in an ini-like format. Every section starts with the section's name in square brackets. After that is a list of key-value pairs that specify the settings. Whitespace is purely cosmetic and doesn't change the result.</p>
<p>The &quot;global&quot; section contains the general settings applying to all of dunst. The rest of the settings can be specified via rules and can be located in any section. These rules can change a notification based on its properties. There are filtering rules and modifying rules. Filtering rules specify what notifications the rule applies to. Modifying rules specify changes to the matching notifications. Some special sections have implied filters that cannot be changed. For example, the &quot;global&quot; section has no filters: it applies to all notifications.</p>
<p>See RULES for more details.</p>
<p>The &quot;experimental&quot; section contains experimental and unstable settings. These options can change in breaking ways between releases. If you find a problem with these new features, make sure to report it.</p> <h3>Global section</h3>
<dl> 
<dt><b>default_pause_level</b> (values: [0-100], default: 0)</dt> 
<dd>Specify a pause level to be set on dunst startup. Notifications are only shown if their urgency level is higher than the pause level. See <b>override_pause_level</b> for more information.</dd> 
<dt><b>monitor</b> (default: 0)</dt> 
<dd>Specifies on which monitor the notifications should be displayed in, either by name or by number, starting from 0. See the <b>follow</b> setting.</dd> 
<dt><b>follow</b> (values: [none/mouse/keyboard], default: none)</dt> 
<dd>Defines where the notifications should be placed in a multi-monitor setup. All values except <i>none</i> override the <b>monitor</b> setting. <p>On Wayland there is no difference between mouse and keyboard focus. When either of them is used, the compositor will choose an output. This will generally be the output last interacted with.</p> </dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>The notifications will be placed on the monitor specified by the <b>monitor</b> setting.</dd> 
<dt><b>mouse</b></dt> 
<dd>The notifications will be placed on the monitor that the mouse is currently in.</dd> 
<dt><b>keyboard</b></dt> 
<dd>The notifications will be placed on the monitor that contains the window with keyboard focus.</dd>
</dl> 
<dl> 
<dt><b>enable_posix_regex</b> (default: false)</dt> 
<dd>When set to true (recommended), you can use POSIX regular expressions for filtering rules. It uses the POSIX Extended Regular Expression syntax: https://en.m.wikibooks.org/wiki/Regular_Expressions/POSIX-Extended_Regular_Expressions. <p>If this is set to false (not recommended), dunst will use <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) for matching strings. Dunst doesn't pass any flags to fnmatch, so you cannot make use of extended patterns.</p> <p>The POSIX syntax is more powerful and will eventually become the default. The main differences between POSIX and <b><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></b>(3) is that POSIX uses &quot;.*&quot; for wildcards instead of &quot;*&quot; and POSIX allows for partial matches without needing wildcards. This means that the pattern &quot;abc&quot; will match all strings that contain &quot;abc&quot;, like &quot;abcdef&quot;.</p> </dd> 
<dt><b>geometry</b> DEPRECATED</dt> 
<dd>This setting is deprecated and removed. It's split up into <b>width</b>, <b>height</b>, <b>origin</b>, <b>notification_limit</b> and <b>offset</b>. For quickly transitioning to the new syntax, you can take the numbers from your old geometry config as follows: <br/> geometry = &lt;width&gt;x&lt;height&gt;+&lt;offset&gt; <p>In the new config you can then set the following variables (make sure to remove any negative signs)</p>  <pre>    width = &lt;width&gt;
    height = &lt;height&gt;
    offset = &lt;offset&gt;
    origin = top-right # or top-left, or any other direction you prefer
    </pre> </dd> 
<dt><b>width</b></dt> 
<dd>The width of the notification window in pixels. This can be a single number to specify a constant width or two numbers for the minimum and maximum width. The notification will expand from the minimum width as neccesary. <p>Examples:</p>  <pre>    width = 300      # constant width of 300
    width = (0, 300) # width between 0 and 300
    </pre> <p>When setting a width bigger than the screen, dunst will clamp the width to the screen width. So if you want the notifcation to stretch the entire screen dynamically, you may set the width to a high enough number, which none of your screens exceed (e.g. 10000).</p> </dd> 
<dt><b>height</b></dt> 
<dd>The height of each notification in pixels. This can be a single number to specify a constant height or two numbers for the minimum and maximum width. The notification will expand from the minimum height as neccesary. <p>Examples:</p>  <pre>    height = 300      # constant height of 300
    height = (0, 300) # height between 0 and 300
    </pre> <p>Note that unlike width, different notifications can have diffrent height values.</p> <p>Dunst v1.11 and older do not support a dynamic height and <b>height</b> accepts a single value whose behaviour is equivalent to (0, value).</p> </dd> 
<dt><b>notification_limit</b> (default: 20)</dt> 
<dd>The number of notifications that can appear at one time. When this limit is reached any additional notifications will be queued and displayed when the currently displayed ones either time out or are manually dismissed. The value 0 means no limit. If <b>indicate_hidden</b> is true, then the specified limit is reduced by 1 and the last notification is a message informing how many hidden notifications are waiting to be displayed. See the <b>indicate_hidden</b> entry for more information.</dd> 
<dt><b>origin</b> (default: top-right)</dt> 
<dd>The origin of the notification window on the screen. It can then be moved with offset. Origin can be one of:  <pre>    top-left
    top-center
    top-right
    bottom-left
    bottom-center
    bottom-right
    left-center
    center
    right-center
    </pre> </dd> 
<dt><b>offset</b> (format: (horizontal, vertical), default: (10, 50))</dt> 
<dd>Respectively the horizontal and vertical offset in pixels from the corner of the screen specified by <b>origin</b>. A negative offset will lead to the notification being off screen. <p>Examples:</p>  <pre>    origin = top-right
    offset = (10, 300) # a margin of 10 pixels from the right and 300 pixels from the top
    </pre> <p>Dunst v1.11 and older use the syntax NxN instead (X offset x Y offset). For backwards compatibility this syntax is also accepted.</p>  <pre>    offset = 10x300
    </pre> </dd> 
<dt><b>scale</b> (default: 0) (X11 only)</dt> 
<dd>Specifies a scale factor for dimensions to adapt notifications to HiDPI screens. This scales the notification geometry and it's contents. It is not recommended to use a fractional scaling factor, as this may result in things being one pixel off. Try to use a whole number scaling factor and adjust the font size and other sizes as needed. If 0 is specified, the scale factor is auto-detected.</dd> 
<dt><b>progress_bar</b> (values: [true/false], default: true)</dt> 
<dd>When an integer value is passed to dunst as a hint (see NOTIFY-SEND), a progress bar will be drawn at the bottom of the notification. This behavior can be turned off by setting this setting to false.</dd> 
<dt><b>progress_bar_horizontal_alignment</b> (values: [left/center/right], default: center)</dt> 
<dd>Horizontal alignment of the progress bar. The progress bar will always keep a distance of <b>horizontal_padding</b> from the edge of the notification.</dd> 
<dt><b>progress_bar_height</b> (default: 10)</dt> 
<dd>The height of the progress bar in pixel. This includes the frame. Make sure this value is bigger than twice the frame width.</dd> 
<dt><b>progress_bar_min_width</b> (default: 150)</dt> 
<dd>The minimum width of the progress bar in pixels. The notification is rescaled to fit the bar.</dd> 
<dt><b>progress_bar_max_width</b> (default: 300)</dt> 
<dd>The maximum width of the progress bar in pixels. The notification is resized to fit the progress bar.</dd> 
<dt><b>progress_bar_frame_width</b> (default: 1)</dt> 
<dd>The frame width of the progress bar in pixels. This value should be smaller than half of the progress bar height.</dd> 
<dt><b>progress_bar_corner_radius</b> (default: 0)</dt> 
<dd>The corner radius of the progress bar in pixels. Gives the progress bar rounded corners. Set to 0 to disable. <p>This setting will be ignored if <b>progress_bar_corners</b> is set to none.</p> </dd> 
<dt><b>progress_bar_corners</b> (default: all)</dt> 
<dd>Define which corners to round when drawing the progress bar. If progress_bar_corner_radius is set to 0 this option will be ignored. <p>See the <b>corners</b> setting for the value format.</p> </dd> 
<dt><b>icon_corner_radius</b> (default: 0)</dt> 
<dd>The corner radius of the icon image in pixels. Gives the icon rounded corners. Set to 0 to disable. <p>This setting will be ignored if <b>icon_corners</b> is set to none.</p> </dd> 
<dt><b>icon_corners</b> (default: all)</dt> 
<dd>Define which corners to round when drawing the icon image. If icon_corner_radius is set to 0 this option will be ignored. <p>See the <b>corners</b> setting for the value format.</p> </dd> 
<dt><b>indicate_hidden</b> (values: [true/false], default: true)</dt> 
<dd>If this is set to true, a notification indicating how many notifications are not being displayed due to the notification limit (see <b>notification_limit</b>) will be shown <b>in place of the last notification slot</b>. <p>Meaning that if this is enabled the number of visible notifications will be 1 less than what is specified by <b>notification_limit</b>, the last slot will be taken by the hidden count.</p> </dd> 
<dt><b>transparency</b> (default: 0) (X11 only)</dt> 
<dd>A 0-100 range on how transparent the notification window should be, with 0 being fully opaque and 100 invisible. <p>This will affect the whole window. To make only parts of a window transparent set the alpha channel in a color, see COLORS.</p> <p>To make windows transparent on wayland, set the transparent part of a color, see COLORS.</p> <p>This setting will only work if a compositor is running.</p> </dd> 
<dt><b>separator_height</b> (default: 2)</dt> 
<dd>The height in pixels of the separator between notifications, if set to 0 there will be no separating line between notifications. This setting will be ignored if <b>gap_size</b> is greater than 0.</dd> 
<dt><b>padding</b> (default: 8)</dt> 
<dd>The distance in pixels from the content to the separator/border of the window in the vertical axis.</dd> 
<dt><b>horizontal_padding</b> (default: 8)</dt> 
<dd>The distance in pixels from the content to the border of the window in the horizontal axis.</dd> 
<dt><b>text_icon_padding</b> (default: 0)</dt> 
<dd>The distance in pixels from the text to the icon (or vice versa) in the horizontal axis. <p>Setting this to a non-zero value overwrites any padding that horizontal_padding was adding between the notification text and icon.</p> <p>So for example setting</p>  <pre>    text_icon_padding=10
    horizontal_padding=10
    </pre> <p>is equivalent to</p>  <pre>    text_icon_padding=0
    horizontal_padding=10
    </pre> </dd> 
<dt><b>frame_width</b> (default: 3)</dt> 
<dd>Defines width in pixels of frame around the notification window. Set to 0 to disable.</dd> 
<dt><b>gap_size</b> (default: 0)</dt> 
<dd>Size of gap to display between notifications. <p>If value is greater than 0, <b>separator_height</b> will be ignored and a border of size <b>frame_width</b> will be drawn around each notification instead.</p> <p>This setting requires a compositor and any applications displayed between the gaps are not currently clickable.</p> </dd> 
<dt><b>separator_color</b> (values: [auto/foreground/frame/#RRGGBB], default: frame)</dt> 
<dd>Sets the color of the separator line between two notifications.</dd>
</dl> <dl> 
<dt><b>auto</b></dt> 
<dd>Dunst tries to find a color that fits the rest of the notification color scheme automatically.</dd> 
<dt><b>foreground</b></dt> 
<dd>The color will be set to the same as the foreground color of the topmost notification that's being separated.</dd> 
<dt><b>frame</b></dt> 
<dd>The color will be set to the frame color of the notification with the highest urgency between the 2 notifications that are being separated.</dd> 
<dt><b>anything else</b></dt> 
<dd>Any other value is interpreted as a color, see COLORS.</dd>
</dl> 
<dl> 
<dt><b>sort</b> (values: [true/false/id/urgency_ascending/urgency_descending/update], default: true)</dt> 
<dd>If set to true or urgency_descending, display notifications with higher urgency above the others. critical first, then normal, then low. <p>If set to false or id, sort notifications by id.</p> <p>If set to urgency_ascending, notifications are sorted by urgency, low first, then normal, then critical.</p> <p>If set to update, notifications are sorted by their update_time. So the most recent is always at the top. This means that if you set sort to update, and stack_duplicates to true, the duplicate will always be at the top.</p> <p>When the notification window is at the bottom of the screen, this order is automatically reversed.</p> </dd> 
<dt><b>idle_threshold</b> (default: 0)</dt> 
<dd>Don't timeout notifications if user is idle longer than this time. See TIME FORMAT for valid times. <p>Set to 0 to disable.</p> <p>A client can mark a notification as transient to bypass this setting and timeout anyway. Use a rule with 'set_transient = no' to disable this behavior.</p> <p>Note: this doesn't work on xwayland.</p> </dd> 
<dt><b>layer</b> (values: [bottom/top/overlay], default: overlay) (Wayland only)</dt> 
<dd>Place dunst notifications on the selected layer. Using overlay will cause notifications to be displayed above fullscreen windows, though this may also occur at top depending on your compositor. <p>The bottom layer is below all windows and above the background.</p> </dd> 
<dt><b>force_xwayland</b> (values: [true/false], default: false) (Wayland only)</dt> 
<dd>Force the use of X11 output, even on a wayland compositor. This setting has no effect when not using a Wayland compositor. <p>This setting will be ignored if dunst was compiled without X11 support.</p> </dd> 
<dt><b>font</b> (default: &quot;Monospace 8&quot;)</dt> 
<dd>Defines the font or font set used. Optionally set the size as a decimal number after the font name and space. Multiple font options can be separated with commas. <p>This options is parsed as a Pango font description. More information on the string format can be found here https://docs.gtk.org/Pango/type_func.FontDescription.from_string.html.</p> </dd> 
<dt><b>line_height</b> (default: 0)</dt> 
<dd>The amount of extra spacing between text lines in pixels. Set to 0 to disable.</dd> 
<dt><b>format</b> (default: &quot;&lt;b&gt;%s&lt;/b&gt;\n%b&quot;)</dt> 
<dd>Specifies how the various attributes of the notification should be formatted on the notification window. <p>Regardless of the status of the <b>markup</b> setting, any markup tags that are present in the format will be parsed. Note that because of that, if a literal ampersand (&amp;) is needed it needs to be escaped as '&amp;amp;'.</p> <p>If '\n' or '\t' is present anywhere in the format, it will be replaced with a literal newline or tab respectively.</p> <p>If any of the following strings are present, they will be replaced with the equivalent notification attribute.</p> <p>For a complete markup reference, see &lt;https://docs.gtk.org/Pango/pango_markup.html&gt;.</p> </dd>
</dl> <dl> 
<dt><b>%a</b><b></b> appname</dt> 
 
<dt><b>%s</b><b></b> summary</dt> 
 
<dt><b>%b</b><b></b> body</dt> 
 
<dt><b>%c</b><b></b> category</dt> 
 
<dt><b>%S</b><b></b> stack_tag</dt> 
 
<dt><b>%i</b><b></b> iconname (including its path)</dt> 
 
<dt><b>%I</b><b></b> iconname (without its path)</dt> 
 
<dt><b>%p</b><b></b> progress value ([ 0%] to [100%])</dt> 
 
<dt><b>%n</b><b></b> progress value without any extra characters</dt> 
 
<dt><b>%%</b> literal %</dt> 

</dl> <p>If any of these exists in the format but hasn't been specified in the notification (e.g. no icon has been set), the placeholders will simply be removed from the format.</p> <dl> 
<dt><b>vertical_alignment</b> (values: [top/center/bottom], default: center)</dt> 
<dd>Defines how the text and icon should be aligned vertically within the notification.</dd> 
<dt><b>show_age_threshold</b> (default: 60)</dt> 
<dd>Show age of message if message is older than this time. See TIME FORMAT for valid times. <p>Set to -1 to disable.</p> </dd> 
<dt><b>ignore_newline</b> (values: [true/false], default: false)</dt> 
<dd>If set to true, replace newline characters in notifications with whitespace.</dd> 
<dt><b>stack_duplicates</b> (values: [true/false], default: true)</dt> 
<dd>If set to true, duplicate notifications will be stacked together instead of being displayed separately. <p>Two notifications are considered duplicate if the name of the program that sent it, summary, body, icon and urgency are all identical.</p> </dd> 
<dt><b>hide_duplicate_count</b> (values: [true/false], default: false)</dt> 
<dd>Hide the count of stacked duplicate notifications.</dd> 
<dt><b>show_indicators</b> (values: [true/false], default: true)</dt> 
<dd>Show an indicator if a notification contains actions and/or open-able URLs. See ACTIONS below for further details.</dd> 
<dt><b>icon_path</b> (default: &quot;/usr/share/icons/gnome/16x16/status/:/usr/share/icons/gnome/16x16/devices/&quot;)</dt> 
<dd>Can be set to a colon-separated list of paths to search for icons to use with notifications. <p>Dunst doens't search outside of these direcories. For a recursive icon lookup system, see <b>enable_recursive_icon_lookup</b>. This new system will eventually replace icon_path search.</p> </dd> 
<dt><b>icon_theme</b> (default: &quot;Adwaita&quot;, example: &quot;Adwaita, breeze&quot;)</dt> 
<dd>Comma-separated list of names of the themes to use for looking up icons. This has to be the name of the directory in which the theme is located, not the human-friendly name of the theme. So for example, the theme <b>Breeze Dark</b> is located in <i>/usr/share/icons/breeze-dark</i>. In this case you have to set the theme to <b>breeze-dark</b>. <p>The first theme in the list is the most important. Only if the icon cannot be found in that theme, the next theme will be tried.</p> <p>Dunst will look for the themes in <b>XDG_DATA_HOME/icons</b> and <b>$XDG_DATA_DIRS</b><b>/icons</b> as specified in the icon theme specification: https://specifications.freedesktop.org/icon-theme-spec/icon-theme-spec-latest.html.</p> <p>If the theme inherits from other themes, they will be used as a backup.</p> <p>This setting is not enabled by default. See <b>enable_recursive_icon_lookup</b> for how to enable it.</p> </dd> 
<dt><b>enable_recursive_icon_lookup</b> (default: false)</dt> 
<dd>This setting enables the new icon lookup method. This new system will eventually be the old icon lookup. <p>Currently icons are looked up in the <b>icon_path</b>. Since the <b>icon_path</b> wasn't recursive, one had to add a ton of paths to this list. This has been drastically simplified by the new lookup method. Now you only have to set <b>icon_theme</b> to the name of the theme you want. To enable this new behaviour, set <b>enable_recursive_icon_lookup</b> to true in the <i>[global]</i> section. See the respective settings for more details.</p> </dd> 
<dt><b>sticky_history</b> (values: [true/false], default: true)</dt> 
<dd>If set to true, notifications that have been recalled from history will not time out automatically.</dd> 
<dt><b>history_length</b> (default: 20)</dt> 
<dd>Maximum number of notifications that will be kept in history. After that limit is reached, older notifications will be deleted once a new one arrives. See HISTORY.</dd> 
<dt><b>dmenu</b> (default: &quot;/usr/bin/dmenu -p dunst&quot;)</dt> 
<dd>The command that will be run when opening the context menu. Should be either a dmenu command or a dmenu-compatible menu.</dd> 
<dt><b>browser</b> (default: &quot;/usr/bin/xdg-open&quot;)</dt> 
<dd>The command that will be run when opening a URL. The URL to be opened will be appended to the end of the value of this setting.</dd> 
<dt><b>always_run_script</b> (values: [true/false] default: true]</dt> 
<dd>Always run rule-defined scripts, even if the notification is suppressed with &quot;format = &quot;&quot;&quot;. See SCRIPTING.</dd> 
<dt><b>title</b> (default: &quot;Dunst&quot;) (X11 only)</dt> 
<dd>Defines the title (<i>_NET_WM_NAME</i> property) of notification windows spawned by dunst. <p>There should be no need to modify this setting for regular use.</p> </dd> 
<dt><b>class</b> (default: &quot;Dunst&quot;) (X11 only)</dt> 
<dd>Defines the class (<i>WM_CLASS</i> first part) of notification windows spawned by dunst. <p>There should be no need to modify this setting for regular use.</p> </dd> 
<dt><b>force_xinerama</b> (values: [true/false], default: false) (X11 only)</dt> 
<dd>Use the Xinerama extension instead of RandR for multi-monitor support. This setting is <i>provided for compatibility</i> with older nVidia drivers that do not support RandR and using it on systems that support RandR is <i>highly discouraged</i>. <p>By enabling this setting dunst will not be able to detect when a monitor is connected or disconnected which might break follow mode if the screen layout changes.</p> </dd> 
<dt><b>corner_radius</b> (default: 0)</dt> 
<dd>Define the corner radius in pixels. A corner radius of 0 will result in rectangular shaped notifications. <p>By enabling this setting the outer border and the frame will be shaped. If you have multiple notifications, the whole window is shaped, not every single notification, unless if gaps are enabled (see <b>gaps_size</b>).</p> <p>To avoid the corners clipping the icon or text the corner radius will be automatically lowered to half of the notification height if it exceeds it.</p> <p>This setting will be ignored if <b>corners</b> is set to none.</p> </dd> 
<dt><b>corners</b> (values: [none/all/bottom-right/bottom-left/top-right/top-left/top/bottom/left/right], default: all)</dt> 
<dd>Comma-separated list of the corners to round when drawing the window. <p>If the corner radius is set to 0 this option will be ignored.</p> </dd> 
<dt><b>mouse_[left/middle/right]_click</b> (values: [none/do_action/close_current/close_all/context/context_all])</dt> 
<dd>Defines action of mouse click. A touch input in Wayland acts as a mouse left click. A list of values, separated by commas, can be specified for multiple actions to be executed in sequence. <p><b>Defaults:</b></p> </dd>
</dl> <ul> <li>&quot;mouse_left_click=close_current&quot;</li> <li>&quot;mouse_middle_click=do_action, remove_current&quot;</li> <li>&quot;mouse_right_click=close_all&quot;</li>
</ul> <dl> 
<dt><b>none</b></dt> 
<dd>Don't do anything.</dd> 
<dt><b>do_action</b></dt> 
<dd>Invoke the action determined by the action_name rule. If there is no such action, open the context menu.</dd> 
<dt><b>open_url</b></dt> 
<dd>If the notification has exactly one url, open it. If there are multiple ones, open the context menu.</dd> 
<dt><b>close_current</b></dt> 
<dd>Close current notification.</dd> 
<dt><b>close_all</b></dt> 
<dd>Close all notifications.</dd> 
<dt><b>context</b></dt> 
<dd>Open context menu for the notification.</dd> 
<dt><b>context_all</b></dt> 
<dd>Open context menu for all notifications.</dd>
</dl> 
<dl> 
<dt><b>ignore_dbusclose</b> (default: false)</dt> 
<dd>Ignore the dbus <i>CloseNotification</i> message. This is useful to enforce the timeout set by dunst configuration. Without this parameter, an application may close the notification sent before the user defined timeout.</dd> 
<dt><b>override_pause_level</b> (values: [0-100], default: 0)</dt> 
<dd>A notification will appear whenever notification's <i>override_pause_level</i> is greater than the paused level. Setting this to values other than 0 allows you to create partial pause modes, where more urgent notifications get through, but less urgent stay paused. <p>For example, when you can set a low battery notification's override_pause_level to 60 and then set dunst's pause level to 60. This will cause dunst to only show battery level notification (and other notifications with override_pause_level &gt;= 60), while suspending others.</p> </dd>
</dl> <h3>Keyboard shortcuts (X11 only)</h3>
<p>Keyboard shortcuts are defined in the following format: &quot;Modifier+key&quot; where the modifier is one of ctrl,mod1,mod2,mod3,mod4 and key is any keyboard key.</p>
<p>Note that the keyboard shortcuts have been moved to the <b>global</b> section of the config for consistency with other settings.</p>
<p>Alternatively you can also define shortcuts inside your window manager and bind them to <b>dunstctl</b>(1) commands.</p>
<p>Wayland does not allow applications to listen to global keyboard events, so this feature can be implemented only for X.</p>
<dl> 
<dt><b>close</b></dt> 
<dd>Specifies the keyboard shortcut for closing a notification.</dd> 
<dt><b>close_all</b></dt> 
<dd>Specifies the keyboard shortcut for closing all currently displayed notifications.</dd> 
<dt><b>history</b></dt> 
<dd>Specifies the keyboard shortcut for recalling a single notification from history.</dd> 
<dt><b>context</b></dt> 
<dd>Specifies the keyboard shortcut that opens the context menu.</dd>
</dl> <h3>Urgency sections</h3>
<p>The urgency sections work in a similar way to rules and can be used to specify attributes for the different urgency levels of notifications (low, normal, critical). Currently only the background, foreground, hightlight, timeout, frame_color and icon attributes can be modified.</p>
<p>The urgency sections are urgency_low, urgency_normal, urgency_critical for low, normal and critical urgency respectively.</p>
<p>See the example configuration file for examples.</p>
<p>Old version of dunst allowed changing the colors of different urgencies through command line options. This has been long removed in favour of RULES, see issue #328.</p> <h3>Experimental section</h3>
<dl> 
<dt><b>per_monitor_dpi</b> (default: false)</dt> 
<dd>Use different DPI for each monitor. This setting is currently implemented only for X11.</dd> 
<dt><b>pause_on_mouse_over</b> (default: false)</dt> 
<dd>Pause notification timeout when hovering with the mouse pointer. This setting is currently implemented only for Wayland.</dd> 
<dt><b>enable_pcre_regex</b> (default: false)</dt> 
<dd>Use PCRE regular expressions for filtering rules. For more information see https://en.wikipedia.org/wiki/Perl_Compatible_Regular_Expressions. This setting overrides <b>enable_posix_regex</b>.</dd>
</dl> <h2>DUNSTCTL</h2>
<p>Dunst now contains a command line control command that can be used to interact with it. It supports all functions previously done only via keyboard shortcuts but also has a lot of extra functionality. For more information, see <b>dunstctl</b>(1).</p> <h2>HISTORY</h2>
<p>Dunst saves a number of notifications (specified by <b>history_length</b>) in memory. These notifications can be recalled (i.e. redisplayed) by calling <b>dunstctl history</b> (see <b>dunstctl</b>(1)). Whether these notifications will time out like if they have been just send depends on the value of the <b>sticky_history</b> setting. Actions are invalidated once the notification is closed, so you cannot execute that action when you bring back a notification from history.</p>
<p>Past notifications are redisplayed in a first-in-last-out order, meaning that pressing the history key once will bring up the most recent notification that had been closed/timed out.</p> <h2>WAYLAND</h2>
<p>Dunst has Wayland support since version 1.6.0. Because the Wayland protocol is more focused on security, some things that are possible in X11 are not possible in Wayland. Those differences are reflected in the configuration. The main things that change are that dunst on Wayland cannot use global hotkeys, use dunstctl instead.</p>
<p>Some dunst features on Wayland might need your compositor to support a certain protocol. Dunst will warn you if an optional feature isn't supported and will disable the corresponding functionality.</p>
<p>Fullscreen detection works on wayland with some limitations (see <b>fullscreen</b>). If you want notifications to appear over fullscreen windows, set <b>layer = overlay</b> in the global options.</p>
<p>Note that the same limitations exist when using XWayland.</p>
<p>If something doesn't quite work in Wayland, please file a bug report. In the mean time, you can try if the X11 output does work on wayland. Use <b>force_xwayland = true</b> for that.</p>
<p>If you have your dunst notifications on the same side of your display as your status bar, you might notice that your notifications appear a bit higher or lower than on X11. This is because the notification cannot be placed on top of your status bar. The notifications are placed relative to your status bar, making them appear higher or lower by the height of your status bar. We cannot do anything about that behavior.</p>
<p>Note that dunst creates a &quot;desktop layer&quot; using the layer shell protocol and not a regular Wayland window. This has some limitations like stated above. For example you can't set a window title/class.</p> <h2>RULES</h2>
<p>Rules allow the conditional modification of notifications. They can be located in a section with any name, even the special sections. The special sections do not allow filters to be added, since they have implied filters by default.</p>
<dl> 
<dt>'global'</dt> 
<dd>No filters, matches all notifications.</dd> 
<dt>'urgency_low', 'urgency_normal' and 'urgency_critical'</dt> 
<dd>Matches low, normal or critical urgency respectively.</dd>
</dl>
<p>There are 2 parts in configuring a rule: Defining the filters that controls when a rule should apply and then the actions that should be taken when the rule is matched. It's also possible to not specify any filters, in which case the rule will match all notifications.</p>
<p>Rules are applied in order of appearance. Beware: if a notification is changed by a rule, it may affect if it's being matched by a later rule.</p>
<dl> 
<dt><b>filtering</b></dt> 
<dd>With filtering rules you can match notifications to apply rules to only a subset of notifications. <p>For filtering rules that filter based on strings you can use regular expressions. It's recommended to set <b>enable_posix_regex</b> to true. You can then use the POSIX Extended Regular Expression syntax: https://en.m.wikibooks.org/wiki/Regular_Expressions/POSIX-Extended_Regular_Expressions. Eventually <b>enable_posix_regex</b> will be enabled by default.</p> <p>A matching rule is made by assigning a filter attribute to the value you want to match. Shell-like globbing is supported when matching values.</p> <p>If multiple filter expressions are present, all of them have to match for the rule to be applied (logical AND).</p> <p>An example of rule that only operates on messages sent by notify-send is:</p>  <pre>    appname=&quot;notify-send&quot;
    </pre> <p>The allowed attributes are listed below.</p> </dd>
</dl> <dl> 
<dt>&quot;appname&quot; (see also desktop_entry)</dt> 
<dd>The name of the application as reported by the client. Be aware that the name can often differ depending on the locale used. <p>It's recommended to use the &quot;desktop_entry&quot; filter instead.</p> </dd> 
<dt>&quot;body&quot;</dt> 
<dd>The body of the notification</dd> 
<dt>&quot;category&quot;</dt> 
<dd>The category of the notification as defined by the notification spec. See https://specifications.freedesktop.org/notification-spec/latest/categories.html.</dd> 
<dt>&quot;desktop_entry&quot;</dt> 
<dd>GLib based applications export their desktop-entry name. In comparison to the appname, the desktop-entry won't get localized.</dd> 
<dt>&quot;icon&quot;</dt> 
<dd>The icon of the notification in the form of a file path. Can be empty if no icon is available or a raw icon is used instead. This setting is not to be confused with the icon setting in the urgency section.</dd> 
<dt>&quot;match_transient&quot;</dt> 
<dd>Match if the notification has been declared as transient by the client or by some other rule. <p>See &quot;set_transient&quot; for more details about this attribute.</p> </dd> 
<dt>&quot;match_dbus_timeout&quot;</dt> 
<dd>Matches the dbus timeout of the notification as set by the client or by some other rule. <p>See &quot;override_dbus_timeout&quot; for more details about this attribute.</p> </dd> 
<dt>&quot;msg_urgency&quot;</dt> 
<dd>Matches the urgency of the notification as set by the client or by some other rule. <p>It is named so to not conflict with trying to modify the urgency.</p> </dd> 
<dt>&quot;stack_tag&quot;</dt> 
<dd>Matches the stack tag of the notification as set by the client or by some other rule. <p>See set_stack_tag for more information about stack tags.</p> </dd> 
<dt>&quot;summary&quot;</dt> 
<dd>Matches the summary, 'title', of the notification.</dd>
</dl> 
<dl> 
<dt><b>modifying</b></dt> 
<dd>A modifying rule, similarly to a filtering one, is made by assigning a value to a notification attribute in the rule definition. <p>The following attributes can be overridden:</p> </dd>
</dl> <dl> 
<dt>&quot;background&quot;</dt> 
<dd>The background color of the notification. See COLORS for possible values.</dd> 
<dt>&quot;foreground&quot;</dt> 
<dd>The foreground color of the notification. See COLORS for possible values.</dd> 
<dt>&quot;highlight&quot;</dt> 
<dd>The highlight color of the notification. This color is used for coloring the progress bar. See COLORS for possible values. <p>You can also set additional color values (as a comma-separated list) to define a linear gradient spanning all the length of the progress bar.</p> </dd> 
<dt>&quot;format&quot;</dt> 
<dd>Equivalent to the &quot;format&quot; setting.</dd> 
<dt>&quot;frame_color&quot;</dt> 
<dd>The frame color color of the notification. See COLORS for possible values.</dd> 
<dt>&quot;fullscreen&quot; (values: [delay/show/pushback/suppress], default: show)</dt> 
<dd>This attribute specifies how notifications are handled if a fullscreen window is focused. By default it's set to <i>show</i> so notifications are being shown. <p>Other possible values are <i>delay</i>: already shown notifications are continued to be displayed until they are dismissed or time out but new notifications will be held back and displayed when the focus to the fullscreen window is lost.</p> <p>Or <i>pushback</i> which is equivalent to delay with the difference that already existing notifications are paused and hidden until the focus to the fullscreen window is lost.</p> <p>There is additionally the <i>suppress</i> value. Existing notifications will be closed when entering fullscreen and new notifications will go straight to history. This is similar to pushback without redisplaying after leaving fullscreen mode.</p> <p>On Wayland, if <b>follow</b> is set to mouse or keyboard, the output where the notification is located cannot be determined. So dunst will delay or pushback if any of the outputs is fullscreen. Since the fullscreen protocol is fairly new, you will need a recent version of a compositor that supports it. At the time of writing, you will need the git version of sway. See also <b>layer</b> to change if notifications appear above fullscreen windows in Wayland.</p> </dd> 
<dt>&quot;min_icon_size&quot; (default: 32)</dt> 
<dd>Defines the minimum size in pixels for the icons. If the icon is larger than or equal to the specified value it won't be affected. If it's smaller then it will be scaled up so that the smaller axis is equivalent to the specified size. <p>When using recursive icon lookup (see <b>enable_recursive_icon_lookup</b>), all icons from a theme will be this size.</p> <p>If <b>icon_position</b> is set to off, this setting is ignored.</p> </dd> 
<dt>&quot;max_icon_size&quot; (default: 128)</dt> 
<dd>Defines the maximum size in pixels for the icons. If the icon is smaller than or equal to the specified value it won't be affected. If it's larger then it will be scaled down so that the larger axis is equivalent to the specified size. <p>Set to 0 to disable icon downscaling.</p> <p>If both <b>min_icon_size</b> and <b>max_icon_size</b> are enabled, the latter gets the last say.</p> <p>If <b>icon_position</b> is set to off, this setting is ignored.</p> </dd> 
<dt>&quot;new_icon&quot;</dt> 
<dd>Updates the icon of the notification, it should be a path or a name for a valid image. This overrides the icon that was sent with dunstify or another notification tool. Expansion of the argument is carried out using <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3) with command substitution disabled.</dd> 
<dt>&quot;icon_position&quot; (values: [left/right/top/off], default: left)</dt> 
<dd>Defines the position of the icon in the notification window. Setting it to off disables icons.</dd> 
<dt>&quot;default_icon&quot;</dt> 
<dd>Sets the default icon of the notification, it should be a path or a name for a valid image. This does <b>not</b> override the icon that was sent with dunstify or another notification tool. Expansion of the argument is carried out using <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3) with command substitution disabled.</dd> 
<dt>&quot;set_stack_tag&quot;</dt> 
<dd>Sets the stack tag for the notification, notifications with the same (non-empty) stack tag and the same appid will replace each-other so only the newest one is visible. This can be useful for example in volume or brightness notifications where you only want one of the same type visible. <p>The stack tag can be set by the client with the 'synchronous', 'private-synchronous' 'x-canonical-private-synchronous' or the 'x-dunst-stack-tag' hints.</p> </dd> 
<dt>&quot;set_transient&quot;</dt> 
<dd>Sets whether the notification is considered transient. Transient notifications will bypass the idle_threshold setting. <p>By default notifications are _not_ considered transient but clients can set the value of this by specifying the 'transient' hint when sending notifications.</p> </dd> 
<dt>&quot;set_category&quot;</dt> 
<dd>Sets the category of the notification. For a list of standard categories see https://specifications.freedesktop.org/notification-spec/latest/categories.html.</dd> 
<dt>&quot;timeout&quot;</dt> 
<dd>Equivalent to the &quot;timeout&quot; setting in the urgency sections.</dd> 
<dt>&quot;override_dbus_timeout&quot;</dt> 
<dd>Overrides the timeout specified in dbus. This takes precedence over &quot;timeout&quot;.</dd> 
<dt>&quot;urgency&quot;</dt> 
<dd>This sets the notification urgency. <p><b>IMPORTANT NOTE</b>: This currently DOES NOT re-apply the attributes from the urgency_* sections. The changed urgency will only be visible in rules defined later. Use &quot;msg_urgency&quot; to match it.</p> </dd> 
<dt>&quot;override_pause_level&quot;</dt> 
<dd>See <b>override_pause_level</b>.</dd> 
<dt>&quot;skip_display&quot;</dt> 
<dd>Setting this to true will prevent the notification from being displayed initially but will be saved in history for later viewing.</dd> 
<dt>&quot;history_ignore&quot;</dt> 
<dd>Setting this to true will display the notification initially, but stop it from being recalled via the history.</dd> 
<dt>&quot;action_name&quot; (default: &quot;default&quot;)</dt> 
<dd>Sets the name of the action to be invoked on do_action. If not specified, the action set as default action or the only available action will be invoked.</dd> 
<dt>&quot;word_wrap&quot; (values: [true/false], default: true)</dt> 
<dd>Specifies whether to wrap the text if the lines get longer than the maximum notification width. If it's set to true, long lines will be broken into multiple lines expanding the notification window height as necessary for them to fit. If the text doesn't fit in the window, it will be ellipsize according to ellipsize.</dd> 
<dt>&quot;ellipsize&quot; (values: [start/middle/end], default: middle)</dt> 
<dd>Specifies where truncated lines should be ellipsized.</dd> 
<dt>&quot;alignment&quot; (values: [left/center/right], default: left)</dt> 
<dd>Defines how the text should be aligned within the notification.</dd> 
<dt>&quot;hide_text&quot; (values: [true/false], default: false)</dt> 
<dd>Setting this to true will skip displaying any text related to the notification. The notification icon and progress bar will still be displayed. This option may be useful for notifications where an icon or progress bar may be sufficient information for the notification, such as audio volume or brightness level.</dd> 
<dt>&quot;markup&quot; (values: [full/strip/no], default: no)</dt> 
<dd>Defines how markup in notifications is handled. <p>It's important to note that markup in the format option will be parsed regardless of what this is set to.</p> <p>Possible values:</p> </dd>
</dl> <dl> 
<dt><b>full</b></dt> 
<dd>Allow a small subset of html markup in notifications  <pre>    &lt;b&gt;bold&lt;/b&gt;
    &lt;i&gt;italic&lt;/i&gt;
    &lt;s&gt;strikethrough&lt;/s&gt;
    &lt;u&gt;underline&lt;/u&gt;
    </pre> <p>For a complete reference see https://docs.gtk.org/Pango/pango_markup.html.</p> </dd> 
<dt><b>strip</b></dt> 
<dd>This setting is provided for compatibility with some broken clients that send markup even though it's not enabled on the server. <p>Dunst will try to strip the markup but the parsing is simplistic so using this option outside of matching rules for specific applications <b>IS GREATLY</b> <b>DISCOURAGED</b>.</p> <p>See RULES for matching specific broken clients.</p> </dd> 
<dt><b>no</b></dt> 
<dd>Disable markup parsing, incoming notifications will be treated as plain text. Dunst will not advertise that it can parse markup if this is set as a global setting.</dd>
</dl>   <h3>SCRIPTING</h3>
<p>Within rules you can specify a script to be run every time the rule is matched by assigning the 'script' option to the name of the script to be run.</p>
<p>When the script is called details of the notification that triggered it will be passed via environment variables. The following variables are available: <b>DUNST_APP_NAME</b>, <b>DUNST_SUMMARY</b>, <b>DUNST_BODY</b>, <b>DUNST_ICON_PATH</b>, <b>DUNST_URGENCY</b>, <b>DUNST_ID</b>, <b>DUNST_PROGRESS</b>, <b>DUNST_CATEGORY</b>, <b>DUNST_STACK_TAG</b>, <b>DUNST_URLS</b>, <b>DUNST_TIMEOUT</b>, <b>DUNST_TIMESTAMP</b>, and <b>DUNST_DESKTOP_ENTRY</b>.</p>
<p>Another, less recommended way to get notifcations details from a script is via command line parameters. These are passed to the script in the following order: <b>appname</b>, <b>summary</b>, <b>body</b>, <b>icon_path</b>, <b>urgency</b>.</p>
<p>Where <b>DUNST_ICON_PATH</b> or <b>icon_path</b> is the absolute path to the icon file if there is one. <b>DUNST_URGENCY</b> or <b>urgency</b> is one of &quot;LOW&quot;, &quot;NORMAL&quot; or &quot;CRITICAL&quot;. <b>DUNST_URLS</b> is a newline-separated list of urls associated with the notification.</p>
<p>Note that some variables may be empty.</p>
<p>If the notification is suppressed, the script will not be run unless <b>always_run_script</b> is set to true.</p>
<p>The script parameter is expanded according to <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3) with command substitution disabled. If the expanded value is not an absolute path, the directories in the PATH variable will be searched for an executable of the same name.</p> <h2>COLORS</h2>
<p>Colors are values with the format #RGB or #RRGGBB.</p>
<p>You may also specify a transparency component by using the format #RGBA or #RRGGBBAA.</p>
<p><b>NOTE</b>: '#' is interpreted as a comment, to use it the entire value needs to be quoted. For example:</p>

<pre>    separator_color=&quot;#123456&quot;
</pre> <h2>NOTIFY-SEND HINTS</h2>
<p>Dunst is able to get different colors for a message via notify-send. In order to do that you have to add a hint via the -h option. The progress value can be set with a hint, too.</p>
<p>Note: Dunstify is compatible with notify-send and all of these settings work the same way.</p>
<p>All the accepted hints are listed below.</p>
<p>See RULES for more detailed explanations for some options.</p>
<dl> 
<dt><b>fgcolor</b> (type: string)</dt> 
<dd>Foreground color.</dd> 
<dt><b>bgcolor</b> (type: string)</dt> 
<dd>Background color.</dd> 
<dt><b>frcolor</b> (type: string)</dt> 
<dd>Frame color.</dd> 
<dt><b>hlcolor</b> (type: string or string array)</dt> 
<dd>Highlight color.</dd> 
<dt><b>value</b> (type: int or uint)</dt> 
<dd>Progress value.</dd> 
<dt><b>image-path</b> (type: string)</dt> 
<dd>Icon name. This may be a path or just the icon name. <p>The alias <b>image_path</b> is also supported.</p> </dd> 
<dt><b>image-data</b> (type: variant)</dt> 
<dd>A stream of raw image data. <p>The aliases <b>image_data</b> and <b>icon_data</b> are also supported.</p> </dd> 
<dt><b>category</b> (type: string)</dt> 
<dd>The category.</dd> 
<dt><b>desktop-entry</b> (type: string)</dt> 
<dd>The desktop entry.</dd> 
<dt><b>transient</b> (type: int or boolean)</dt> 
<dd>The transient value.</dd> 
<dt><b>x-dunst-stack-tag</b> (type: string)</dt> 
<dd>The stack tag of the notification. A tagged notification will replace an earlier notification with the same tag.</dd> 
<dt><b>x-canonical-private-synchronous</b> (type: string)</dt> 
<dd>Alias for <b>x-dunst-stack-tag</b>.</dd>
</dl>
<p>Some examples:</p>

<pre>    notify-send -h string:fgcolor:#ff4444 &quot;hello&quot;
    notify-send -h string:bgcolor:#4444ff -h string:fgcolor:#ff4444 -h string:frcolor:#44ff44 &quot;:)&quot;
    notify-send -h int:value:42 &quot;Working ...&quot;
    notify-send -h string:x-canonical-private-synchronous:volume &quot;Muted&quot;
</pre> <h2>ACTIONS</h2>
<p>Dunst allows notifiers (i.e.: programs that send the notifications) to specify actions. Dunst has support for both displaying indicators for these, and interacting with these actions.</p>
<p>If &quot;show_indicators&quot; is true and a notification has an action, an &quot;(A)&quot; will be prepended to the notification format. Likewise, an &quot;(U)&quot; is prepended to notifications with URLs. It is possible to interact with notifications that have actions regardless of this setting, though it may not be obvious which notifications HAVE actions.</p>
<p>The &quot;context&quot; keybinding is used to interact with these actions, by showing a menu of possible actions. This feature requires &quot;dmenu&quot; or a dmenu drop-in replacement present.</p>
<p>Alternatively, you can invoke an action with a middle click on the notification. If there is exactly one associated action, or one is marked as default, that one is invoked. If there are multiple, the context menu is shown. The same applies to URLs when there are no actions.</p> <h2>TIME FORMAT</h2>
<p>A time can be any decimal integer value suffixed with a time unit. If no unit given, seconds (&quot;s&quot;) is taken as default.</p>
<p>Time units understood by dunst are &quot;ms&quot;, &quot;s&quot;, &quot;m&quot;, &quot;h&quot; and &quot;d&quot;.</p>
<p>Example time: &quot;1000ms&quot;, &quot;10m&quot;.</p> <h2>REPORTING BUGS</h2>
<p>Bugs and suggestions should be reported on GitHub at https://github.com/dunst-project/dunst/issues.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2011-2014 Sascha Kruse</p>
<p>Copyright 2014-2026 Dunst contributors</p>
<p>Dunst is released under the BSD 3-Clause License, see LICENSE for more information.</p>
<p>If you feel that copyrights are violated, please send an email to the maintainers.</p> <h2>SEE ALSO</h2>
<p><b>dunst</b>(1), <b>dunstctl</b>(1), <b><a href="/docs/linux/man/1-dmenu/">dmenu</a></b>(1), <b><a href="/docs/linux/man/1-notify-send/">notify-send</a></b>(1), <b>dunstify</b>(1)</p>
