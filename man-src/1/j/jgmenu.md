---
title: "jgmenu(1)"
name: "jgmenu"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jgmenu/"
description: "jgmenu – A simple X11 menu"
---

<p>jgmenu – A simple X11 menu</p> <h2>SYNOPSIS</h2>
<p>jgmenu [--no-spawn] [--checkout=&lt;tag&gt;] [--config-file=&lt;file&gt;]</p><p>[--icon-size=&lt;size&gt;] [--at-pointer] [--hide-on-startup]</p><p>[--simple] [--vsimple] [--csv-file=&lt;file&gt;]</p><p>[--csv-cmd=&lt;command&gt;] [--die-when-loaded]</p><p>[--center] [--persistent]</p><p>Use these commands to get started</p><dl> 
<dt>jgmenu_run</dt> 
<dd>Launch menu</dd> 
<dt>jgmenu_run init</dt> 
<dd>Create config file ~/.config/jgmenu/jgmenurc</dd> 
<dt>jgmenu_run init -i</dt> 
<dd>Interactive setup</dd> 
<dt>man jgmenututorial</dt> 
<dd>Step-by-step tutorial</dd>
</dl><h2>DESCRIPTION</h2>
<p>jgmenu is a simple menu for Linux/BSD. It reads CSV menu data from a file and generates a graphical menu on an X11 window.</p> <h3>Fields</h3>
<p>Each line of CSV menu data is parsed into the following fields using comma as a field separator:</p>
<dl> 
<dt>(1)</dt> 
<dd>description</dd>
</dl>

<dl> 
<dt>(2)</dt> 
<dd>command</dd>
</dl>

<dl> 
<dt>(3)</dt> 
<dd>icon</dd>
</dl>

<dl> 
<dt>(4)</dt> 
<dd>working directory</dd>
</dl>

<dl> 
<dt>(5)</dt> 
<dd>metadata</dd>
</dl>
<p>For example:</p>
<dl> 
 
<dd> <pre>printf &quot;Terminal,xterm\\nWeb Browser,firefox&quot; | jgmenu --vsimple
    </pre> </dd>
</dl> <h3>Special Characters at beginning of line</h3>
<dl> 
<dt>#</dt> 
<dd>Ignore line</dd> 
<dt>.</dt> 
<dd>A line beginning with a dot followed by a space, will source the file specified by the string following the dot</dd> 
<dt>@</dt> 
<dd>Treat as widget</dd>
</dl> <h3>Special Characters in fields</h3>
<dl> 
<dt>,</dt> 
<dd>As commas are used as field separators, individual fields can only contain commas if they are triple quoted. For example:</dd>
</dl> <p>foo,“““^pipe(find . -printf `%f,display %p,%p\n')”“”</p> <dl> 
<dt>&lt; &gt; &amp;</dt> 
<dd>The description field is parsed as pango markup, so &lt;, &gt;, and &amp; need to be escaped as &amp;lt;, &amp;gt;, and &amp;amp; respectively.</dd> 
<dt>&quot;</dt> 
<dd>Unlike most CSV implementations, a single instance of a double quote (&quot;) is not considered a special character. The reason for this is to let users write commands with double quotes without having to escape them.</dd> 
<dt>&quot;&quot;&quot;</dt> 
<dd>Use three quotes &quot;&quot;&quot; to begin and to end a fully quoted value. The primary use case for this is when a comma is needed within a value.</dd>
</dl> <h3>Markup</h3>
<p>The syntax ^foo(bar) is used to carry out action foo with argument bar. We refer to bar as the inner value.</p>
<p>The following markup is supported in the description field</p>
<dl> 
<dt>sep()</dt> 
<dd>Define a separator. If an inner value is provided, the separator will appear as a title. If no inner value is provided, the separator will simply be a horizontal line</dd>
</dl>
<p>The following markup is supported in the command field</p>
<dl> 
<dt>^tag()</dt> 
<dd>Define the beginning of a new menu structure node.</dd>
</dl> <p>The lines following ^tag(whatever) will not show in the top level menu, but can be opened by using ^checkout() or ^root().</p>
<dl> 
 
<dd> <pre>item0.0
item0.1
submenu1,^checkout(1)
submenu2,^root(2)
^tag(1)
item1.0
item1.1
^tag(2)
item2.0
item2.1
    </pre> </dd>
</dl> <dl> 
<dt>^checkout()</dt> 
<dd>Open the tag specified by the inner value as a submenu in a new window</dd> 
<dt>^root()</dt> 
<dd>Open the tag specified by the inner value in the root window, replacing the current menu</dd> 
<dt>^sub()</dt> 
<dd>Draw a submenu arrow. This can be useful for creating submenus with stay_alive=0. For example:</dd>
<dd> <pre>item0.0
item0.1
submenu1,^sub(echo &quot;item1.0&quot; | jgmenu --simple)
    </pre> </dd></dl> <dl> 
<dt>^back()</dt> 
<dd>Check-out parent menu</dd> 
<dt>^term()</dt> 
<dd>Run program in terminal</dd> 
<dt>^pipe()</dt> 
<dd>Execute sub-process and checkout a menu based on its stdout.</dd> 
<dt>^filter()</dt> 
<dd>Invoke search</dd> 
<dt>^quit()</dt> 
<dd>Quit</dd>
</dl> <h3>Icons</h3>
<p>Icons will be displayed if the third field is populated, for example:</p>
<dl> 
 
<dd> <pre>Terminal,xterm,utilities-terminal
Firefox,firefox,firefox
    </pre> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--no-spawn</dt> 
<dd>Redirect command to stdout rather than execute it.</dd> 
<dt>--checkout=&lt;tag&gt;</dt> 
<dd>Checkout submenu on startup.</dd> 
<dt>--config-file=&lt;file&gt;</dt> 
<dd>Read config file.</dd> 
<dt>--icon-size=&lt;size&gt;</dt> 
<dd>Specify icon size (22 by default). If set to 0, icons will not be loaded.</dd> 
<dt>--at-pointer</dt> 
<dd>Launch menu at mouse pointer.</dd> 
<dt>--hide-on-startup</dt> 
<dd>Start menu is hidden state.</dd> 
<dt>--simple</dt> 
<dd>Ignore tint2 settings; Run in short-lived mode (i.e. exit after mouse click or enter/escape); read menu items from stdin.</dd> 
<dt>--vsimple</dt> 
<dd>Same as --simple, but also disables icons and ignores jgmenurc.</dd> 
<dt>--csv-file=&lt;file&gt;</dt> 
<dd>Specify menu file (in jgmenu flavoured CSV format). If file cannot be opened, input is reverted to stdin.</dd> 
<dt>--csv-cmd=&lt;command&gt;</dt> 
<dd>Specify command to produce menu data, for example jgmenu_run pmenu</dd> 
<dt>--die-when-loaded</dt> 
<dd>Open menu and then exit(0). Useful for debugging and testing.</dd> 
<dt>--center</dt> 
<dd>Center align menu horizontally and vertically.</dd> 
<dt>--persistent</dt> 
<dd>Same as the persistent config option. See config option section below for details.</dd>
</dl> <h2>USER INTERFACE</h2>
<dl> 
<dt>Up, Down</dt> 
<dd>Select previous/next item</dd> 
<dt>Left. Right</dt> 
<dd>Move to parent/sub menu</dd> 
<dt>PgUp, PgDn</dt> 
<dd>Scroll up/down</dd> 
<dt>Home, End</dt> 
<dd>Select first/last item</dd> 
<dt>Enter</dt> 
<dd>Select an item or open a submenu</dd> 
<dt>F5</dt> 
<dd>Restart</dd> 
<dt>F8</dt> 
<dd>Print node tree to stderr</dd> 
<dt>F9</dt> 
<dd><a href="/docs/linux/man/1-exit/">exit</a>(1)</dd> 
<dt>F10</dt> 
<dd>exit(0)</dd> 
<dt>Backspace</dt> 
<dd>Return to parent menu</dd>
</dl>
<p>Type any string to invoke a search. Words separated by space will be searched for using OR logic (i.e. the match of either word is sufficient to display an item).</p> <h2>WIDGETS</h2>
<p>Lines beginning with `@' in jgmenu flavoured CSV files are parsed in accordance with the following syntax:</p>
<dl> 
 
<dd> <pre>@type,action,x,y,w,h,r,halign,valign,fgcol,bgcol,content
    </pre> </dd>
</dl>
<dl> 
<dt>type</dt> 
<dd>The widget type, which can be one of the following:</dd>
</dl> <dl> 
<dt>rect</dt> 
<dd>Rectangle with a 1px thick border drawn using fgcol</dd> 
<dt>search</dt> 
<dd>Search box showing the current filter (what the user has typed) or the specified text if no filter has been invoked.</dd> 
<dt>icon</dt> 
<dd>Icon</dd>
</dl> <dl> 
<dt>action</dt> 
<dd>The action to take when selected. This can either be a shell command or a menu action such ^root().</dd> 
<dt>x, y</dt> 
<dd>Horizontal and vertical margin of widget</dd> 
<dt>w, h</dt> 
<dd>Width and height of widget</dd> 
<dt>r</dt> 
<dd>Corner radius</dd> 
<dt>fgcol, bgcol</dt> 
<dd>Foreground and background colours using syntax rrggbb #aa fgcol accepts auto to use the jgmenurc’s color_norm_fg</dd> 
<dt>content</dt> 
<dd>icon_path for icon widgets text for all other widget types</dd> 
<dt>halign, valign</dt> 
<dd>Horizontal and vertical alignment of widget. This has not yet been implemented, but defaults to top and left</dd>
</dl> <h2>CONFIGURATION FILE</h2>
<p>If no file is specified using the –config-file= option, the XDG Base Directory Specification is adhered to. I.e:</p>
<dl> 
<dt>•</dt> 
<dd>Global config in ${XDG_CONFIG_DIRS:-/etc/xdg}</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>User config override in ${XDG_CONFIG_HOME:-$HOME/.config}</dd>
</dl>
<p>For most users ~/.config/jgmenu/jgmenurc is appropriate.</p>
<p>Global config variables are set in the following order (i.e. bottom of list has higher precedence):</p>
<dl> 
<dt>•</dt> 
<dd>built-in defaults (config.c)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>tint2rc config file (can be specified by TINT2_CONFIG environment variable)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>jgmenurc config file (can be specified by –config-file=)</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>command line arguments</dd>
</dl> <h3>Syntax</h3>
<p>Lines beginning with # are ignored.</p>
<p>All other lines are recognised as setting variables in the format</p>
<dl> 
 
<dd> <pre>key = value
    </pre> </dd>
</dl>
<p>White spaces are mostly ignored.</p> <h3>Values</h3>
<p>Unless otherwise specified, values as treated as simple strings.</p>
<p>Here follow some specific types:</p>
<dl> 
<dt>boolean</dt> 
<dd>When a variable takes a boolean value, only 0 and 1 are accepted. 0 means false; 1 means true.</dd> 
<dt>integer</dt> 
<dd>When a variable takes an integer value, only numerical values are accepted. The only valid characters are digits (0-9) and minus-sign. All integer variables relating to geometry and position are interpreted as pixel values unless otherwise specified.</dd> 
<dt>color</dt> 
<dd>When a variable takes a color value, only the syntax #rrggbb aaa is recognised, where rr, gg and bb represent hexadecimal values (00-ff) for the colours red, green and blue respectively; and aaa stands for the alpha channel value expressed as a percentage (0-100) (i.e. 100 means no transparency and 0 means fully transparent.) For example #ff0000 100 represents red with no transparency, whereas #000088 50 means dark blue with 50% transparency.</dd> 
<dt>pathname</dt> 
<dd>When a variable takes a pathname value, it is evaluated as a string. If the first character is tilde (~), it will be replaced by the the environment variable $HOME just as a shell would expand it.</dd>
</dl> <h3>Variables</h3>
<dl> 
<dt>verbosity = <b>integer</b> (default 0)</dt> 
<dd>General verbosity: (0) warnings only; (1) basic info; (2) more info; (3) max info</dd>
</dl> <p>Additional specific topics: (4) IPC</p>
<p>Note: Some IPC messages need environment variable JGMENU_VERBOSITY=4 too</p> <dl> 
<dt>stay_alive = <b>boolean</b> (default 1)</dt> 
<dd>If set to 1, the menu will “hide” rather than “exit” when the following events occur: clicking on menu item; clicking outside the menu; pressing escape. When in the hidden mode, a USR1 signal will “un-hide” the menu.</dd> 
<dt>persistent = <b>boolean</b> (default 0)</dt> 
<dd>If set to 1, the menu will not exit nor hide when the following events occur: clicking on menu item; clicking outside the menu; pressing escape. Use in conjunction with the ^quit() markup.</dd> 
<dt>hide_on_startup = <b>boolean</b> (default 0)</dt> 
<dd>If set to 1, jgmenu start in “hidden” mode. This is useful for starting jgmenu during the boot process and then sending a killall -SIGUSR1 jgmenu to show the menu.</dd> 
<dt>csv_cmd = <b>string</b> (default apps)</dt> 
<dd>Defines the command to produce the jgmenu flavoured CSV for jgmenu. Accpetable keyword include apps, pmenu, lx, and ob. If a value is given other than these keywords, it will be executed in a shell (so be careful!). If left blank, jgmenu will read from stdin. Examples:</dd>
<dd> <pre>csv_cmd = lx
csv_cmd = jgmenu_run lx --no-dirs
csv_cmd = cat ~/mymenu.csv
    </pre> </dd></dl> <dl> 
<dt>tint2_look = <b>boolean</b> (default 0)</dt> 
<dd>Read tint2rc and parse config options for colours, dimensions and alignment.</dd> 
<dt>position_mode = (fixed | ipc | pointer | center) (default fixed)</dt> 
<dd>Define menu positioning mode.</dd>
</dl> <dl> 
<dt>fixed</dt> 
<dd>Align to margin_{x,y} and respect _NET_WORKAREA.</dd> 
<dt>ipc</dt> 
<dd>Use IPC to read environment variables set by panel. See Inter-Process Communication for further info.</dd> 
<dt>pointer</dt> 
<dd>Launch at pointer whilst respecting both _NET_WORKAREA and edge_snap_x.</dd> 
<dt>center</dt> 
<dd>Launch at center of screen and ignore _NET_WORKAREA. Take precedence over menu_{v,h}align.</dd>
</dl> <dl> 
<dt>edge_snap_x = <b>integer</b> (default 30)</dt> 
<dd>Specify the distance (in pixels) from the left hand edge, within which the menu will snap to the edge. Note that this only applies in at_pointer mode.</dd> 
<dt>terminal_exec = <b>string</b> (default x-terminal-emulator)</dt> 
<dd>Define terminal to use for commands with ^term() markup</dd> 
<dt>terminal_args = <b>string</b> (default -e)</dt> 
<dd>The values of these two variables are used to build a string to launch programs requiring a terminal to run. With the default values, the string would become: x-terminal-emulator -e 'some_command with arguments'. terminal_args must finish with -e or equivalent, where -e refers to the meaning of -e in xterm -e.</dd> 
<dt>monitor = <b>integer</b> (default 0)</dt> 
<dd>Specify a particular monitor as an index starting from 1. If 0, the menu will be launched on the monitor where the mouse is.</dd> 
<dt>hover_delay = <b>integer</b> (default 100)</dt> 
<dd>Time (in milliseconds) from hovering over an item until a submenu is opened.</dd> 
<dt>hide_back_items = <b>boolean</b> (default 1)</dt> 
<dd>If enabled, all ^back() items will be suppressed. As a general rule, it should be set to 1 for a multi-window menu, and 0 when in single-window mode.</dd> 
<dt>columns = <b>integer</b> (default 1)</dt> 
<dd>Number of columns in which to show menu items</dd> 
<dt>tabs = <b>integer</b> (default 120)</dt> 
<dd>Specify the position is pixels of the first tab</dd> 
<dt>menu_margin_x = <b>integer</b> (default 0)</dt> 
<dd>Distance between the menu (=X11 window) and the edge of the screen. See note on _NET_WORKAREA under menu_{v,h}align variables.</dd> 
<dt>menu_margin_y = <b>integer</b> (default 0)</dt> 
<dd>Vertical equilvalent of menu_margin_x</dd> 
<dt>menu_width = <b>integer</b> (default 200)</dt> 
<dd>Minimum menu width of the menu. The menu width will adjust to the longest item in the current (sub)menu. If a filter is applied (e.g. by the user typing) the menu width will not adjust.</dd> 
<dt>menu_height_min = <b>integer</b> (default 0)</dt> 
<dd>Set the minimum height of the root menu. If menu_height_min and menu_height_max these are set to the same value, the menu height will be fixed at that value. If set to zero, they will be ignored.</dd> 
<dt>menu_height_max = <b>integer</b> (default 0)</dt> 
<dd>Minimum height of the root menu. See menu_height_min</dd> 
<dt>menu_height_mode = (static | dynamic) (default static)</dt> 
<dd>Mode of menu height</dd>
</dl> <dl> 
<dt>static</dt> 
<dd>Height of the initial root menu will be used for any subsequent ^root() action</dd> 
<dt>dynamic</dt> 
<dd>Root menu height will be re-calculated every time a new tag is opened using ^root().</dd>
</dl> <dl> 
<dt>menu_padding_top = <b>integer</b> (default 5)</dt> 
<dd>Distance between top border and item/widget</dd> 
<dt>menu_padding_right = <b>integer</b> (default 5)</dt> 
<dd>Distance between right border and item/widget</dd> 
<dt>menu_padding_bottom = <b>integer</b> (default 5)</dt> 
<dd>Distance between bottom border and item/widget</dd> 
<dt>menu_padding_left = <b>integer</b> (default 5)</dt> 
<dd>Distance between left border and item/widget</dd> 
<dt>menu_radius = <b>integer</b> (default 1)</dt> 
<dd>Radius of rounded corners of menu</dd> 
<dt>menu_border = <b>integer</b> (default 0)</dt> 
<dd>Thickness of menu border</dd> 
<dt>menu_halign = (left | right | center) (default left)</dt> 
<dd>Horizontal alignment of menu. If not set, jgmenu will try to guess the alignment reading _NET_WORKAREA, which is a freedesktop EWMH root window property. Not all Window Managers and Panels respect _NET_WORKAREA. The following do: openbox, xfwm4, tint2 and polybar. The following do NOT: awesome, i3, bspwm and plank</dd> 
<dt>menu_valign = (top | bottom | center) (default bottom)</dt> 
<dd>Vertical alignment of menu. See menu_halign.</dd> 
<dt>menu_gradient_pos = (none | top | right | bottom | left | top_left | top_right | bottom_left | bottom_right ) (default none)</dt> 
<dd>Start position of menu window gradient. The end position is at the opposite side or corner. Colors color_menu_bg and color_menu_bg_to specify the start (from) and finish (to).</dd> 
<dt>sub_spacing = <b>integer</b> (default 1)</dt> 
<dd>Horizontal space between windows. A negative value results in each submenu window overlapping its parent window.</dd> 
<dt>sub_padding_top = <b>integer</b> (default auto)</dt> 
<dd>Same as menu_padding_top but applies to submenu windows only. It understands the keyword auto which means that the smallest of the four menu_padding_* variables will be used.</dd> 
<dt>sub_padding_right = <b>integer</b> (default auto)</dt> 
<dd>See sub_padding_top</dd> 
<dt>sub_padding_bottom = <b>integer</b> (default auto)</dt> 
<dd>See sub_padding_top</dd> 
<dt>sub_padding_left = <b>integer</b> (default auto)</dt> 
<dd>See sub_padding_top</dd> 
<dt>sub_hover_action = <b>integer</b> (default 1)</dt> 
<dd>Open submenu when hovering over item (only works in multi-window mode).</dd> 
<dt>item_margin_x = <b>integer</b> (default 3)</dt> 
<dd>Horizontal distance between items and the edge of the menu.</dd> 
<dt>item_margin_y = <b>integer</b> (default 3)</dt> 
<dd>Vertical distance between items and the edge of the menu.</dd> 
<dt>item_height = <b>integer</b> (default 25)</dt> 
<dd>Height of menu items.</dd> 
<dt>item_padding_x = <b>integer</b> (default 4)</dt> 
<dd>Horizontal distance between item edge and its content (e.g. text or icon)</dd> 
<dt>item_radius = <b>integer</b> (default 1)</dt> 
<dd>Radius of rounded corners of items</dd> 
<dt>item_border = <b>integer</b> (default 0)</dt> 
<dd>Thickness of item border</dd> 
<dt>item_halign = (left | right) (default left)</dt> 
<dd>Horizontal alignment of menu items. If set to right, the option arrow_string should be changed too.</dd> 
<dt>sep_height = <b>integer</b> (default 5)</dt> 
<dd>Height of separator without text (defined by ^sep()). Separators with text use item_height</dd> 
<dt>sep_halign = (left | center | right) (default left)</dt> 
<dd>Horizontal alignment of separator text</dd> 
<dt>sep_markup = <b>string</b> (unset by default)</dt> 
<dd>If specified, &lt;span $sep_markup&gt;foo&lt;/span&gt; will be passed to pango for ^sep(foo).</dd>
</dl> <p>See the following link for pango attributes: <a href="https://docs.gtk.org/Pango/pango_markup.html">https://docs.gtk.org/Pango/pango_markup.html</a></p>
<p>Keywords include (but are not limited to):</p>
<dl> 
<dt>•</dt> 
<dd>font</dd> 
<dt>•</dt> 
<dd>size (x-small, small, medium, large, x-large) - style (normal, oblique, italic)</dd> 
<dt>•</dt> 
<dd>weight (ultralight, light, normal, bold, ultrabold, heavy</dd> 
<dt>•</dt> 
<dd>foreground (using format #rrggbb or a colour name)</dd> 
<dt>•</dt> 
<dd>underline (none, single, double)</dd>
</dl>
<p>Example:</p>
<dl> 
 
<dd> <pre>sep_markup = font=&quot;Sans Italic 12&quot; foreground=&quot;blue&quot;
    </pre> </dd>
</dl> <dl> 
<dt>font = <b>string</b> (unset by default)</dt> 
<dd>Font description for menu items. font accepts a string such as Cantarell 10 or UbuntuCondensed 11. The font description without a specified size unit is interpreted as points. If px is added, it will be read as pixels. Using “points” enables consistency with other applications.</dd> 
<dt>font_fallback = <b>string</b> (default xtg)</dt> 
<dd>Same as icon_theme_fallback, except that the xsettings variable Gtk/FontName is read.</dd> 
<dt>icon_size = <b>integer</b> (default 22)</dt> 
<dd>Size of icons in pixels. If set to 0, icons will be disabled.</dd> 
<dt>icon_text_spacing = <b>integer</b> (default 10)</dt> 
<dd>Distance between icon and text within a menu item</dd> 
<dt>icon_norm_alpha = <b>integer</b> (default 100)</dt> 
<dd>Opacity of menu item icons, expressed as a percentage (0-100).</dd> 
<dt>icon_sel_alpha = <b>integer</b> (default 100)</dt> 
<dd>Opacity of the currently selected menu item’s icon, expressed as a percentage (0-100).</dd> 
<dt>icon_theme = <b>string</b> (unset by default)</dt> 
<dd>Name of icon theme. E.g. Adwaita, breeze, Paper, Papirus and Numix. See ls /usr/share/icons/ (or similar) for available icon themes on your system.</dd> 
<dt>icon_theme_fallback = <b>string</b> (default xtg)</dt> 
<dd>Fallback sources of the icon theme in order of precedence, where the left-most letter designates the source with highest precedence. The following characters are acceptable: x=xsettings Net/IconThemeName; t=tint2; g=gtk3.0. icon_theme takes priority if set. In order to increase consistency with tint2, xsettings variables will only be read if the tint2rc variable launcher_icon_theme_override is 0.</dd> 
<dt>arrow_string = <b>string</b> (default ▸)</dt> 
<dd>String to be used to indicate that an item will open submenu. See jgmenuunicode(7) for examples</dd> 
<dt>arrow_width = <b>integer</b> (default 15)</dt> 
<dd>Width allowed for arrow_string. Set to 0 to hide arrow.</dd> 
<dt>search_empty_string = <b>string</b> (default &lt;empty&gt;)</dt> 
<dd>String to show when no entries match a search.</dd> 
<dt>color_menu_bg = <b>color</b> (default #000000 100)</dt> 
<dd>Background colour of menu window. If gradients are enabled, this will be the `from' color.</dd> 
<dt>color_menu_bg_to = <b>color</b> (default #000000 100)</dt> 
<dd>Background `to' colour of menu window - for use with gradients</dd> 
<dt>color_menu_border = <b>color</b> (default #eeeeee 8)</dt> 
<dd>Border colour of menu window</dd> 
<dt>color_norm_bg = <b>color</b> (default #000000 0)</dt> 
<dd>Background colour of menu items, except the one currently selected.</dd> 
<dt>color_norm_fg = <b>color</b> (default #eeeeee 100)</dt> 
<dd>Font (foreground) colour of menu items, except the one currently selected.</dd> 
<dt>color_sel_bg = <b>color</b> (default #ffffff 20)</dt> 
<dd>Background color of the currently selected menu item.</dd> 
<dt>color_sel_fg = <b>color</b> (default #eeeeee 100)</dt> 
<dd>Font (foreground) color of the currently selected menu item.</dd> 
<dt>color_sel_border = <b>color</b> (default #eeeeee 8)</dt> 
<dd>Border color of the currently selected menu item.</dd> 
<dt>color_sep_fg = <b>color</b> (default #ffffff 20)</dt> 
<dd>Font (foreground) colour of separators without text</dd> 
<dt>color_title_fg = <b>color</b> (default #eeeeee 50)</dt> 
<dd>Font (foreground) colour of separators with text. The font colour can be overridden by sep_markup</dd> 
<dt>color_title_bg = <b>color</b> (default #000000 0)</dt> 
<dd>Background colour of separators with text.</dd> 
<dt>color_title_border = <b>color</b> (default #000000 0)</dt> 
<dd>Border colour of separators with text.</dd> 
<dt>color_scroll_ind = <b>color</b> (default #eeeeee 40)</dt> 
<dd>Colour of scroll indicator lines (which show if there are menu items above or below those which are visible).</dd>
</dl> <h3>CSV generator variables</h3>
<p>The following variables begin with csv_ which denotes that they set environment variables which are used by the CSV generators.</p>
<dl> 
<dt>csv_name_format = <b>string</b> (default %n (%g))</dt> 
<dd>Defines the format of the name field for CSV generators. Supported by apps and lx. It understands the following two fields:</dd>
</dl> <dl> 
<dt>%n</dt> 
<dd>Application name</dd> 
<dt>%g</dt> 
<dd>Application generic name. If a generic name does not exist or is the same as the name, %n will be used without any formatting.</dd>
</dl> <dl> 
<dt>csv_single_window = <b>boolean</b> (default 0)</dt> 
<dd>If set, csv-generators will output ^root() instead of ^checkout(). This results in a single window menu, where submenus appear in the same window. This is supported by apps and pmenu.</dd> 
<dt>csv_no_dirs = <b>boolean</b> (default 0)</dt> 
<dd>If set, csv-generators will output applications without any directory structure. This is supported by apps, pmenu and lx.</dd> 
<dt>csv_i18n = <b>string</b> (no default)</dt> 
<dd>Look for a translation file in the specified file or directory. See `jgmenu-i18n(1) for further details. Supported by apps and ob.</dd> 
<dt>csv_no_duplicates = <b>boolean</b> (default 0)</dt> 
<dd>Restrict applications to appear in one directory only. Supported by apps.</dd>
</dl> <h2>Inter-Process Communication (IPC)</h2>
<p>IPC can be used to align jgmenu to a panel launcher in real-time. This is currently supported by tint2 and xfce-panel. It works as follows:</p>
<p>jgmenu_run reads the environment variables listed below and passes them via a unix socket to the long-running instance of jgmenu.</p>
<p>If position_mode=ipc, jgmenu aligns to these variables every times it is launched.</p>
<p>The following four environment variables define the extremities of the panel: TINT2_BUTTON_PANEL_X1, TINT2_BUTTON_PANEL_X2, TINT2_BUTTON_PANEL_Y1, TINT2_BUTTON_PANEL_Y2.</p>
<dl> 
 
<dd> <pre>(X1,Y1)
╔══════════════════════╗
║ panel                ║
╚══════════════════════╝
                 (X2,Y2)
    </pre> </dd>
</dl>
<p>The following environment variables define the position of the launcher. These are interpreted differently depending on panel alignment.</p>
<p>In the case of a horizontal panel:</p>
<dl> 
<dt>•</dt> 
<dd>TINT2_BUTTON_ALIGNED_X1 and TINT2_BUTTON_ALIGNED_X2 define the launcher button’s horizontal extremities to align to.</dd> 
<dt>•</dt> 
<dd>TINT2_BUTTON_ALIGNED_Y1 and TINT2_BUTTON_ALIGNED_Y2 define the edge of the panel to align to. These shall be the same.</dd>
</dl>
<p>In the case or a vertical panel, the same rules apply with X and Y reversed.</p>
<p>If the above variables are not set, menu_margin_x and menu_margin_y are used.</p> <h2>DIAGRAMS</h2> <h3>General Notes</h3>
<dl> 
<dt>margin</dt> 
<dd>Refers to space outside an object</dd> 
<dt>padding</dt> 
<dd>Refers to space inside an object (between border and content)</dd>
</dl> <h3>Vertical Menu</h3>
<dl> 
 
<dd> <pre>╔════════════════════════╗
║            1           ║
╟────────────────────────╢
║            2           ║
╟────────────────────────╢
║          item          ║
╟────────────────────────╢
║            2           ║
╟────────────────────────╢
║          item          ║
╟────────────────────────╢
║            2           ║
╟────────────────────────╢
║            3           ║
╚════════════════════════╝
1. menu_padding_top
2. item_margin_y
3. menu_padding_bottom
    </pre> </dd>
</dl> <h3>Horizontal Menu</h3>
<dl> 
 
<dd> <pre>╔═╤═╤════════════════╤═╤═╗
║ │ │                │ │ ║
║ │ ├────────────────┤ │ ║
║ │ │icon   text    &gt;│ │ ║
║ │ ├────────────────┤ │ ║
║2│1│                │1│3║
║ │ ├────┬─┬───────┬─┤ │ ║
║ │ │ 4  │5│       │6│ │ ║
║ │ ├────┴─┴───────┴─┤ │ ║
║ │ │                │ │ ║
║ │ │                │ │ ║
╚═╧═╧════════════════╧═╧═╝
1. item_margin_x
2. padding_left
3. padding_right
4. icon_size
5. icon_to_text_spacing
6. arrow_width
    </pre> </dd>
</dl> <h3>External to menu</h3>
<dl> 
 
<dd> <pre>screen
╔════════════════════════╗
║    2                   ║
║ ┌──────┐               ║
║ │ root │ ┌──────┐      ║
║1│ menu │ │ sub  │      ║
║ │      │3│ menu │      ║
║ └──────┘ │      │      ║
║          └──────┘      ║
║                        ║
║                        ║
║                        ║
╚════════════════════════╝
1. menu_margin_x
2. menu_margin_y
3. sub_spacing
    </pre> </dd>
</dl> <h2>HOOKS</h2>
<p>A hook in jgmenu is a rule which optionally triggers a command and then performs a restart if a file or directory has has changed since the last time the instance of jgmenu was mapped (=made visible - normally by running jgmenu_run).</p>
<p>Hooks are specified in the file $HOME/.config/jgmenu/hooks are take the format</p>
<dl> 
 
<dd> <pre>&lt;file&gt;,&lt;command&gt;
    </pre> </dd>
</dl>
<p>For example, to synchronise with the GTK theme, use this hook:</p>
<dl> 
 
<dd> <pre>~/.config/gtk-3.0/settings.ini,jgmenu_run gtktheme
    </pre> </dd>
</dl>
<p>Leave the &lt;command&gt; empty to just restart.</p>
<p>A number of restart-hooks are built-in by default, for example ~/.config/jgmenu/{jgmenurc,append.csv,prepend.csv} and /usr/share/applications.</p>
<p>To list all the built-in hooks, use the keyword print in the hook file (on a line on its own). In order to remove all the built-in hooks, use the keyword clear.</p> <h2>STARTUP SCRIPT</h2>
<p>Unless the --vsimple argument is used, the file ~/.config/jgmenu/startup is executed on initial startup.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>jgmenu_run(1)</dd> 
<dt>•</dt> 
<dd>jgmenututorial(7)</dd> 
<dt>•</dt> 
<dd>jgmenuunicode(7)</dd>
</dl>
<p>The jgmenu source code and documentation can be downloaded from <a href="https://github.com/johanmalm/jgmenu/">https://github.com/johanmalm/jgmenu/</a></p> <h2>AUTHORS</h2>
<p>Johan Malm.</p>
