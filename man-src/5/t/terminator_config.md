---
title: "terminator_config(5)"
name: "terminator_config"
section: "5"
letter: "t"
url: "/docs/linux/man/5-terminator_config/"
description: "terminator_config – the config file for Terminator terminal emulator"
---

<p>terminator_config – the config file for Terminator terminal emulator</p> <h2>DESCRIPTION</h2>
<p>This file contains the configuration for <b><a href="/docs/linux/man/1-terminator/">terminator</a></b>(1). Terminator manages its configuration file via the ConfigObj library to combine flexibility with clear, human editable files. <br/> Terminator offers a full GUI preferences editor which automatically saves its config file so you don’t need to write a config file by hand.</p> <h2>FILE LOCATION</h2>
<p>Normally the config file will be <b>~/.config/terminator/config</b>, but it may be overridden with <b>$XDG_CONFIG_HOME</b> (in which case it will be <b>$XDG_CONFIG_HOME/terminator/config</b>).</p> <h2>FILE FORMAT</h2>
<p>This is what a Terminator config file should look like:</p>
 <pre># This is a comment
[global_config]
  focus = system
[keybindings]
  full_screen = &lt;Ctrl&gt;&lt;Shift&gt;F11
[profiles]
  [[default]]
    font = Fixed 10
    background_color = &quot;#000000&quot; # A comment
    foreground_color = &quot;#FFFFFF&quot; # Note that hex colour values must be quoted
    scrollback_lines = '500' #More comment. Single quotes are valid too
    cursor_blink = True
    custom_command = &quot;echo \&quot;foo#bar\&quot;&quot; #Final comment - this will work as expected.
[layouts]
  [[default]]
    [[[window0]]]
      type = Window
      parent = &quot;&quot;
    [[[child1]]]
      type = Terminal
      parent = window0
[plugins]</pre> <h2>GLOBAL_CONFIG</h2>
<p>These are the options Terminator currently supports in the <b>global_config</b> section.</p> <h3>Window Behavior &amp; Appearance</h3>
<p><b>window_state</b> = <i>string</i></p>
<p>Control how the Terminator window opens. 'normal' to open normally. 'maximise' to open in a maximised state. 'fullscreen' to open in a fullscreen state. 'hidden' to stay hidden.
<br/>
Default value: <b>normal</b></p>
<p><b>always_on_top</b> = <i>boolean</i></p>
<p>If set to True, the window will always stay on top of other windows.
<br/>
Default value: <b>False</b></p>
<p><b>sticky</b> = <i>boolean</i></p>
<p>If set to True, the window will be visible on all workspaces.
<br/>
Default value: <b>False</b></p>
<p><b>hide_on_lose_focus</b> = <i>boolean</i></p>
<p>If set to True, the window will be hidden when focus is lost.
<br/>
Default value: <b>False</b></p>
<p><b>hide_from_taskbar</b> = <i>boolean</i></p>
<p>If set to True, the window will be hidden from the taskbar.
<br/>
Default value: <b>False</b></p>
<p><b>geometry_hinting</b> = <i>boolean</i></p>
<p>If set to True, the window will resize in step with font sizes.
<br/>
Default value: <b>False</b></p>
<p><b>ask_before_closing</b> = <i>string</i></p>
<p>Specify when to ask for confirmation before closing a window or a tab. Can be any of: 'always', 'multiple_terminals', 'never'. Default value: <b>multiple_terminals</b></p>
<p><b>borderless</b> = <i>boolean</i></p>
<p>If set to True, the window will be started without window borders.
<br/>
Default value: <b>False</b></p> <h3>Tab Behavior &amp; Appearance</h3>
<p><b>tab_position</b> = <i>string</i></p>
<p>Specify where tabs are placed. Can be any of: 'top', 'left', 'right', 'bottom', 'hidden'. If set to 'hidden', the tab bar will not be shown. Hiding the tab is not recommended, as it can be very confusing.
<br/>
Default value: <b>top</b></p>
<p><b>close_button_on_tab</b> = <i>boolean</i></p>
<p>If set to True, tabs will have a close button on them.
<br/>
Default value: <b>True</b></p>
<p><b>scroll_tabbar</b> = <i>boolean</i></p>
<p>If set to True, the tab bar will not fill the width of the window. The titlebars of the tabs will only take as much space as is necessary for the text they contain. Except, that is, if the tabs no longer fit the width of the window - in that case scroll buttons will appear to move through the tabs.
<br/>
Default value: <b>False</b></p> <h3>Terminal Behavior &amp; Appearance</h3>
<p><b>focus</b> = <i>string</i></p>
<p>Specify how focus is given to terminals. 'click' means the focus only moves to a terminal after you click in it. 'sloppy' means the focus will follow the mouse pointer. 'system' means the focus will match that used by a GNOME window manager.
<br/>
Default value: <b>click</b></p>
<p><b>always_split_with_profile</b> = <i>boolean</i></p>
<p>Specify whether splits/tabs will continue to use the profile of their peer terminal. If set to False, they will always use the default profile.
<br/>
Default value: <b>False</b></p>
<p><b>link_single_click</b> = <i>boolean</i></p>
<p>If set to True, clicking a link will open it even if <b>Ctrl</b> is not pressed.
<br/>
Default value: <b>False</b></p>
<p><b>putty_paste_style</b> = <i>boolean</i></p>
<p>If set to True, right-click will paste text, while middle-click will popup the context menu. The source for the pasted text depends on the value of <b>putty_paste_style_source_clipboard</b>.
<br/>
Default value: <b>False</b></p>
<p><b>putty_paste_style_source_clipboard</b> = <i>boolean</i></p>
<p>If set to True, the Clipboard will be used as source for pasting in PuTTY style. Otherwise, the Primary Selection will be used.
<br/>
This option is ignored unless <b>putty_paste_style</b> is set to True.
<br/>
Default value: <b>False</b></p>
<p><b>disable_mouse_paste</b> = <i>boolean</i></p>
<p>If set to True, mouse pasting will be disabled.
<br/>
Default value: <b>False</b></p>
<p><b>smart_copy</b> = <i>boolean</i></p>
<p>If set to True, and there is no selection, the shortcut is allowed to pass through. This is useful for overloading Ctrl-C to copy a selection, or send the SIGINT to the current process if there is no selection. If False, the shortcut does not pass through at all, and the SIGINT does not get sent.
<br/>
Default value: <b>True</b></p>
<p><b>clear_select_on_copy</b> = <i>boolean</i></p>
<p>If set to True, text selection will be cleared after copying using the <b>copy</b> keybinding.
<br/>
Default value: <b>False</b></p>
<p><b>handle_size</b> = <i>integer</i></p>
<p>Specify the width of the separator between terminals. Anything outside the range 0-20 (inclusive) will be ignored and the default theme value will be used instead.
<br/>
Default value: <b>1</b></p>
<p><b>inactive_color_offset</b> = <i>float</i></p>
<p>Specify how much to reduce the color values of fonts in terminals that do not have focus.
<br/>
Default value: <b>0.8</b></p>
<p><b>inactive_bg_color_offset</b> = <i>float</i></p>
<p>Specify how much to reduce the color values of the background in terminals that do not have focus.
<br/>
Default value: <b>1.0</b></p>
<p><b>cell_width</b> = <i>float</i></p>
<p>Specify the horizontal scale of character cells in the terminal.
<br/>
Default value: <b>1.0</b></p>
<p><b>cell_height</b> = <i>float</i></p>
<p>Specify the vertical scale of character cells in the terminal.
<br/>
Default value: <b>1.0</b></p>
<p><b>title_at_bottom</b> = <i>boolean</i></p>
<p>If set to True, the terminal’s titlebar will be drawn at the bottom instead of the top.
<br/>
Default value: <b>False</b></p> <h3>Miscellaneous</h3>
<p><b>dbus</b> = <i>boolean</i></p>
<p>Specify whether Terminator will load its DBus server. When this server is loaded, running Terminator multiple times will cause the first Terminator process to open additional windows. If this configuration item is set to False, or the python dbus module is unavailable, running Terminator multiple times will run a separate Terminator process for each invocation.
<br/>
Default value: <b>True</b></p>
<p><b>extra_styling</b> = <i>boolean</i></p>
<p>If set to True, Terminator may load an additional CSS styling file, depending on the theme.
<br/>
Default value: <b>True</b></p>
<p><b>broadcast_default</b> = <i>string</i></p>
<p>Specify the default broadcast behavior. Can be any of: 'all', 'group', 'off'.
<br/>
Default value: <b>group</b></p>
<p><b>use_custom_url_handler</b> = <i>boolean</i></p>
<p>If set to True, URL handling will be given over entirely to the program specified by 'custom_url_handler'.
<br/>
Default value: <b>False</b></p>
<p><b>custom_url_handler</b> = <i>string</i></p>
<p>Specify the path to a program which accepts a URI as an argument and does something relevant with it. This option is ignored unless <b>use_custom_url_handler</b> is set to True.</p>
<p><b>case_sensitive</b> = <i>boolean</i></p>
<p>If set to True, uppercase and lowercase characters will be considered different when searching text in the terminal.
<br/>
Default value: <b>True</b></p>
<p><b>invert_search</b> = <i>boolean</i></p>
<p>If set to True, the search direction will be inverted (bottom to top) when searching text in the terminal.
<br/>
Default value: <b>False</b></p>
<p><b>enabled_plugins</b> = <i>list of strings</i></p>
<p>Specify which plugins will be loaded by default. All other plugin classes will be ignored.
<br/>
Default value: <b>['LaunchpadBugURLHandler', 'LaunchpadCodeURLHandler', 'APTURLHandler']</b></p> <h2>KEYBINDINGS</h2>
<p>These are the options Terminator currently supports in the <b>keybindings</b> section.</p> <h3>Creation &amp; Destruction</h3>
<p><b>split_horiz</b></p>
<p>Split the current terminal horizontally.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;O</b></p>
<p><b>split_vert</b></p>
<p>Split the current terminal vertically.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;E</b></p>
<p><b>split_auto</b></p>
<p>Split the current terminal automatically, along the longer side.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;A</b></p>
<p><b>new_tab</b></p>
<p>Open a new tab.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;T</b></p>
<p><b>new_window</b></p>
<p>Open a new window as part of the existing process.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;I</b></p>
<p><b>new_terminator</b></p>
<p>Spawn a new Terminator process.
<br/>
Default value: <b>&lt;Super&gt;I</b></p>
<p><b>layout_launcher</b></p>
<p>Open the layout launcher.
<br/>
Default value: <b>&lt;Alt&gt;L</b></p>
<p><b>close_term</b></p>
<p>Close the current terminal.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;W</b></p>
<p><b>close_window</b></p>
<p>Close the current window.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Q</b></p> <h3>Navigation</h3>
<p><b>cycle_next</b></p>
<p>Focus the next terminal. This is an alias for <b>go_next</b>.
<br/>
Default value: <b>&lt;Ctrl&gt;Tab</b></p>
<p><b>cycle_prev</b></p>
<p>Focus the previous terminal. This is an alias for <b>go_prev</b>.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Tab</b></p>
<p><b>go_next</b></p>
<p>Focus the next terminal.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;N</b></p>
<p><b>go_prev</b></p>
<p>Focus the previous terminal.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;P</b></p>
<p><b>go_up</b></p>
<p>Focus the terminal above the current one.
<br/>
Default value: <b>&lt;Alt&gt;Up</b></p>
<p><b>go_down</b></p>
<p>Focus the terminal below the current one.
<br/>
Default value: <b>&lt;Alt&gt;Down</b></p>
<p><b>go_left</b></p>
<p>Focus the terminal to the left of the current one.
<br/>
Default value: <b>&lt;Alt&gt;Left</b></p>
<p><b>go_right</b></p>
<p>Focus the terminal to the right of the current one.
<br/>
Default value: <b>&lt;Alt&gt;Right</b></p>
<p><b>page_up</b></p>
<p>Scroll the terminal up one page.</p>
<p><b>page_down</b></p>
<p>Scroll the terminal down one page.</p>
<p><b>page_up_half</b></p>
<p>Scroll the terminal up half a page.</p>
<p><b>page_down_half</b></p>
<p>Scroll the terminal down half a page.</p>
<p><b>line_up</b></p>
<p>Scroll the terminal up one line.</p>
<p><b>line_down</b></p>
<p>Scroll the terminal down one line.</p>
<p><b>next_tab</b></p>
<p>Move to the next tab.
<br/>
Default value: <b>&lt;Ctrl&gt;Page_Down</b></p>
<p><b>prev_tab</b></p>
<p>Move to the previous tab.
<br/>
Default value: <b>&lt;Ctrl&gt;Page_Up</b></p>
<p><b>switch_to_tab_1</b>, <b>switch_to_tab_2</b>, ... <b>switch_to_tab_10</b></p>
<p>Move to the <b>N</b>th tab. Note that <b>&lt;Alt&gt;&lt;Shift&gt;1</b> may be provided as <b>&lt;Alt&gt;!</b> or similar, depending on the keyboard layout.</p> <h3>Organisation</h3>
<p><b>resize_up</b></p>
<p>Move the parent dragbar up.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Up</b></p>
<p><b>resize_down</b></p>
<p>Move the parent dragbar down.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Down</b></p>
<p><b>resize_left</b></p>
<p>Move the parent dragbar left.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Left</b></p>
<p><b>resize_right</b></p>
<p>Move the parent dragbar right.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Right</b></p>
<p><b>rotate_cw</b></p>
<p>Rotate terminals clockwise.
<br/>
Default value: <b>&lt;Super&gt;R</b></p>
<p><b>rotate_ccw</b></p>
<p>Rotate terminals counter+clockwise.
<br/>
Default value: <b>&lt;Super&gt;&lt;Shift&gt;R</b></p>
<p><b>move_tab_right</b></p>
<p>Move the current tab to the right by swapping position with the next tab.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Page_Down</b></p>
<p><b>move_tab_left</b></p>
<p>Move the current tab to the left by swapping position with the previous tab.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Page_Up</b></p> <h3>Focus</h3>
<p><b>full_screen</b></p>
<p>Toggle window to fullscreen.
<br/>
Default value: <b>F11</b></p>
<p><b>toggle_zoom</b></p>
<p>Toggle maximisation of the current terminal.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;X</b></p>
<p><b>scaled_zoom</b></p>
<p>Toggle maximisation of the current terminal and scale the font when maximised.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;Z</b></p>
<p><b>hide_window</b></p>
<p>Hide/Show all Terminator windows.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;&lt;Alt&gt;A</b></p> <h3>Grouping &amp; Broadcasting</h3>
<p><b>create_group</b></p>
<p>Create a new group.</p>
<p><b>group_all</b></p>
<p>Group all terminals together.
<br/>
Default value: <b>&lt;Super&gt;G</b></p>
<p><b>ungroup_all</b></p>
<p>Ungroup all terminals.</p>
<p><b>group_all_toggle</b></p>
<p>Toggle grouping of all terminals.</p>
<p><b>group_win</b></p>
<p>Group all terminals in the current window together.</p>
<p><b>ungroup_win</b></p>
<p>Ungroup all terminals in the current window.
<br/>
Default value: <b>&lt;Super&gt;&lt;Shift&gt;W</b></p>
<p><b>group_win_toggle</b></p>
<p>Toggle grouping of all terminals in the current window.</p>
<p><b>group_tab</b></p>
<p>Group all terminals in the current tab together.
<br/>
Default value: <b>&lt;Super&gt;T</b></p>
<p><b>ungroup_tab</b></p>
<p>Ungroup all terminals in the current tab.
<br/>
Default value: <b>&lt;Super&gt;&lt;Shift&gt;T</b></p>
<p><b>group_tab_toggle</b></p>
<p>Toggle grouping of all terminals in the current tab.</p>
<p><b>broadcast_off</b></p>
<p>Turn broadcasting off.</p>
<p><b>broadcast_group</b></p>
<p>Broadcast to all terminals in the same group as the current terminal.</p>
<p><b>broadcast_all</b></p>
<p>Broadcast to all terminals.</p> <h3>Miscellaneous</h3>
<p><b>help</b></p>
<p>Open the full HTML manual in the browser.
<br/>
Default value: <b>F1</b></p>
<p><b>preferences</b></p>
<p>Open the Preferences window.</p>
<p><b>preferences_keybindings</b></p>
<p>Open the Preferences window and show the Keybindings tab.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;K</b></p>
<p><b>copy</b></p>
<p>Copy the selected text to the Clipboard.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;C</b></p>
<p><b>paste</b></p>
<p>Paste the current contents of the Clipboard.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;V</b></p>
<p><b>paste_selection</b></p>
<p>Paste the current contents of the Primary Selection.</p>
<p><b>toggle_scrollbar</b></p>
<p>Toggle the scrollbar.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;S</b></p>
<p><b>search</b></p>
<p>Search for text in the terminal scrollback history.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;F</b></p>
<p><b>reset</b></p>
<p>Reset the terminal state.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;R</b></p>
<p><b>reset_clear</b></p>
<p>Reset the terminal state and clear the terminal window.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Shift&gt;G</b></p>
<p><b>zoom_in</b></p>
<p>Increase the font size by one unit.
<br/>
Default value: <b>&lt;Ctrl&gt;plus</b></p>
<p><b>zoom_out</b></p>
<p>Decrease the font size by one unit.
<br/>
Default value: <b>&lt;Ctrl&gt;minus</b></p>
<p><b>zoom_normal</b></p>
<p>Restore the original font size.
<br/>
Default value: <b>&lt;Ctrl&gt;0</b></p>
<p><b>zoom_in_all</b></p>
<p>Increase the font size by one unit for all terminals.</p>
<p><b>zoom_out_all</b></p>
<p>Decrease the font size by one unit for all terminals.</p>
<p><b>zoom_normal_all</b></p>
<p>Restore the original font size for all terminals.</p>
<p><b>edit_window_title</b></p>
<p>Rename the current window.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Alt&gt;W</b></p>
<p><b>edit_tab_title</b></p>
<p>Rename the current tab.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Alt&gt;A</b></p>
<p><b>edit_terminal_title</b></p>
<p>Rename the current terminal.
<br/>
Default value: <b>&lt;Ctrl&gt;&lt;Alt&gt;X</b></p>
<p><b>insert_number</b></p>
<p>Insert the current terminal’s number, i.e. 1 to 12.
<br/>
Default value: <b>&lt;Super&gt;1</b></p>
<p><b>insert_padded</b></p>
<p>Insert the current terminal’s number, but zero padded, i.e. 01 to 12.
<br/>
Default value: <b>&lt;Super&gt;0</b></p>
<p><b>next_profile</b></p>
<p>Switch to the next profile.</p>
<p><b>previous_profile</b></p>
<p>Switch to the previous profile.</p> <h2>PROFILES</h2>
<p>These are the options Terminator currently supports in the <b>profiles</b> section. Each profile should be its own subsection with a header in the format <b>[[name]]</b>.</p> <h3>General</h3>
<p><b>allow_bold</b> = <i>boolean</i></p>
<p>If set to True, text in the terminal can displayed in bold.
<br/>
Default value: <b>True</b></p>
<p><b>copy_on_selection</b> = <i>boolean</i></p>
<p>If set to True, text selections will be automatically copied to the Clipboard, in addition to being copied to the Primary Selection.
<br/>
Default value: <b>False</b></p>
<p><b>disable_mousewheel_zoom</b> = <i>boolean</i></p>
<p>If set to True, Ctrl+mouse_wheel will not zoom or unzoom the terminal.
<br/>
Default value: <b>False</b></p>
<p><b>word_chars</b> = <i>string</i></p>
<p>Specify the characters that will be considered part of a single word when selecting text by word. Hyphen and alphanumerics do not need to be specified. Ranges can be given, e.g. &quot;A-Z&quot;.
<br/>
For example, if <b>word_chars</b> = &quot;,&quot; then &quot;foo,bar&quot; is considered a single word.
<br/>
Default value: <b>-,./?%&amp;#:_</b></p>
<p><b>mouse_autohide</b> = <i>boolean</i></p>
<p>If set to True, the mouse pointer will be hidden when typing.
<br/>
Default value: <b>True</b></p>
<p><b>term</b> = <i>string</i></p>
<p>Specify the value Terminator will assign to the 'TERM' environment variable.
<br/>
Default value: <b>xterm-256color</b></p>
<p><b>colorterm</b> = <i>string</i></p>
<p>Specify the value Terminator will assign to the 'COLORTERM' environment variable.
<br/>
Default value: <b>truecolor</b></p>
<p><b>split_to_group</b> = <i>boolean</i></p>
<p>If set to True, the terminal created by splitting will be inserted in the current terminal’s group.
<br/>
Default value: <b>False</b></p>
<p><b>autoclean_groups</b> = <i>boolean</i></p>
<p>If set to True, empty groups will be removed.
<br/>
Default value: <b>True</b></p>
<p><b>use_system_font</b> = <i>boolean</i></p>
<p>If set to True, the system default font will be used for text in the terminal. Otherwise, the value of <b>font</b> will be used.
<br/>
Default value: <b>True</b></p>
<p><b>font</b> = <i>string</i></p>
<p>Specify which font to use for text in the terminal. This option is ignored unless <b>use_system_font</b> is set to False.
<br/>
Default value: <b>Mono 10</b></p>
<p><b>cursor_blink</b> = <i>boolean</i></p>
<p>If set to True, the cursor will blink when not typing.
<br/>
Default value: <b>True</b></p>
<p><b>cursor_shape</b> = <i>string</i></p>
<p>Specify the shape of the cursor. Can be any of: 'block', 'underline', 'ibeam'.
<br/>
Default value: <b>block</b></p>
<p><b>cursor_color_default</b> = <i>boolean</i></p>
<p>If set to True, the background and foreground colors of the terminal will be used as foreground and background colors for the cursor, respectively.
<br/>
Default value: <b>True</b></p>
<p><b>cursor_fg_color</b> = <i>color string</i></p>
<p>Specify the foreground color to use for the cursor. This option is ignored unless <b>cursor_color_default</b> is set to False.</p>
<p><b>cursor_bg_color</b> = <i>color string</i></p>
<p>Specify the background color to use for the cursor. This option is ignored unless <b>cursor_color_default</b> is set to False.</p>
<p><b>audible_bell</b> = <i>boolean</i></p>
<p>If set to True, a sound will be played when an application writes the escape sequence for the terminal bell.
<br/>
Default value: <b>False</b></p>
<p><b>visible_bell</b> = <i>boolean</i></p>
<p>If set to True, the terminal will flash when an application writes the escape sequence for the terminal bell.
<br/>
Default value: <b>False</b></p>
<p><b>urgent_bell</b> = <i>boolean</i></p>
<p>If set to True, the window’s urgency hint will be set when an application writes the escape sequence for the terminal bell.
<br/>
Default value: <b>False</b></p>
<p><b>icon_bell</b> = <i>boolean</i></p>
<p>If set to True, a small icon will be shown on the terminal titlebar when an application writes the escape sequence for the terminal bell.
<br/>
Default value: <b>True</b></p>
<p><b>force_no_bell</b> = <i>boolean</i></p>
<p>If set to True, the terminal bell will be completely disabled.
<br/>
Default value: <b>False</b></p> <h3>Command</h3>
<p><b>login_shell</b> = <i>boolean</i></p>
<p>If set to True, the terminal will run the default shell (or the command specified by <b>custom_command</b>) as a login shell. This means the first argument passed to the shell/command will be '-l'.
<br/>
Default value: <b>False</b></p>
<p><b>use_custom_command</b> = <i>boolean</i></p>
<p>If set to True, the value of <b>custom_command</b> will be used instead of the default shell.
<br/>
Default value: <b>False</b></p>
<p><b>custom_command</b> = <i>string</i></p>
<p>Specify the command to execute instead of the default shell. This option is ignored unless <b>use_custom_command</b> is set to True.</p>
<p><b>exit_action</b> = <i>string</i></p>
<p>Specify the action to perform when the terminal is closed. 'close' to remove the terminal. 'restart' to restart the shell (or the command specified by <b>custom_command</b>). 'hold' to keep the terminal open, even if the process in it has terminated.
<br/>
Default value: <b>close</b></p> <h3>Colors</h3>
<p><b>use_theme_colors</b> = <i>boolean</i></p>
<p>If set to True, the theme’s foreground and background colors will be used for the terminal. Otherwise, the values of <b>foreground_color</b> and <b>background_color</b> will be used.
<br/>
Default value: <b>False</b></p>
<p><b>foreground_color</b> = <i>color string</i></p>
<p>Specify the foreground color to use for the terminal. This option is ignored unless <b>use_theme_colors</b> is set to False.
<br/>
Default value: <b>#AAAAAA</b></p>
<p><b>background_color</b> = <i>color string</i></p>
<p>Specify the background color to use for the terminal. This option is ignored unless <b>use_theme_colors</b> is set to False.
<br/>
Default value: <b>#000000</b></p>
<p><b>palette</b> = <i>string list of colors</i></p>
<p>Specify the 16-color palette to use for the terminal. The value must be a string containing a colon-separated list of colors in hex format.
<br/>
For example, &quot;#000000:#cd0000:#00cd00: ... &quot;.</p>
<p><b>bold_is_bright</b> = <i>boolean</i></p>
<p>If set to True, bold text will have brighter colors.
<br/>
Default value: <b>False</b></p> <h3>Background</h3>
<p><b>background_darkness</b> = <i>float</i></p>
<p>Specify the transparency of the background color. The value must be between 0.0 and 1.0. This option is ignored unless <b>background_type</b> is set to 'transparent' or 'image'.
<br/>
Default value: <b>0.5</b></p>
<p><b>background_type</b> = <i>string</i></p>
<p>Specify what type of background the terminal will have. 'solid' for a solid (opaque) background. 'transparent' for a transparent background. 'image' for a background image.
<br/>
If this is set to 'transparent', the transparency of the background will be the value of <b>background_darkness</b>. If this is set to 'image', the image specified by <b>background_image</b> will be the background; the background color will then be drawn on top of it, with a transparency specified by <b>background_darkness</b>.
<br/>
Default value: <b>solid</b></p>
<p><b>background_image</b> = <i>path string</i></p>
<p>Specify the path to an image that will be used as background. This option is ignored unless <b>background_type</b> is set to 'image'.</p>
<p><b>background_image_mode</b> = <i>string</i></p>
<p>Specify how the background image will be drawn. 'stretch_and_fill' to fill the terminal entirely, without necessarily maintaining aspect ratio. 'scale_and_fit' to fit the image inside the terminal, eventually leaving blank bars, while maintaining aspect ratio. 'scale_and_crop' to fill the terminal entirely, eventually cropping the image, while maintaining aspect ratio. 'tiling' to repeat the image as to fill the terminal. This option is ignored unless <b>background_type</b> is set to 'image'.
<br/>
Default value: <b>stretch_and_fill</b></p>
<p><b>background_image_align_horiz</b> = <i>string</i></p>
<p>Specify the horizontal alignment of the background image. Can be any of: 'left', 'center', 'right'. This option is ignored unless <b>background_type</b> is set to 'image'.
<br/>
Default value: <b>center</b></p>
<p><b>background_image_align_vert</b> = <i>string</i></p>
<p>Specify the vertical alignment of the background image. Can be any of: 'top', 'middle', 'bottom'. This option is ignored unless <b>background_type</b> is set to 'image'.
<br/>
Default value: <b>middle</b></p> <h3>Scrolling</h3>
<p><b>scrollbar_position</b> = <i>string</i></p>
<p>Specify where the terminal scrollbar is put. Can be any of: 'left', 'right', 'hidden'.
<br/>
Default value: <b>right</b></p>
<p><b>scroll_on_output</b> = <i>boolean</i></p>
<p>If set to True, the terminall will scroll to the bottom when an application writes text to it.
<br/>
Default value: <b>False</b></p>
<p><b>scroll_on_keystroke</b> = <i>boolean</i></p>
<p>If set to True, the terminal will scroll to the bottom when typing.
<br/>
Default value: <b>True</b></p>
<p><b>scrollback_infinite</b> = <i>boolean</i></p>
<p>If set to True, the terminal will keep the entire scrollback history.
<br/>
Default value: <b>False</b></p>
<p><b>scrollback_lines</b> = <i>integer</i></p>
<p>Specify how many lines of scrollback history will be kept by the terminal. Lines that don’t fit in the scrollback history will be discarted. Note that setting large values can slow down rewrapping and resizing. This option is ignored unless <b>scrollback_infinite</b> is set to False.
<br/>
Default value: <b>500</b></p> <h3>Compatibility</h3>
<p><b>backspace_binding</b> = <i>string</i></p>
<p>Specify what code will be generated by the backspace key. The value can be: 'ascii-del' for the ASCII DEL character; 'control-h' for the ASCII BS character (Ctrl+H); 'escape-sequence' for the escape sequence typically bound to backspace or delete; 'automatic' for letting the terminal automatically decide the character sequence to use.
<br/>
Default value: <b>ascii-del</b></p>
<p><b>delete_binding</b> = <i>string</i></p>
<p>Specify what code will be generated by the delete key. The value can be: 'ascii-del' for the ASCII DEL character; 'control-h' for the ASCII BS character (Ctrl+H); 'escape-sequence' for the escape sequence typically bound to backspace or delete; 'automatic' for letting the terminal automatically decide the character sequence to use.
<br/>
Default value: <b>escape-sequence</b></p> <h3>Titlebar</h3>
<p><b>show_titlebar</b> = <i>boolean</i></p>
<p>If set to True, the terminal will have a titlebar showing the current title of that terminal.
<br/>
Default value: <b>True</b></p>
<p><b>title_hide_sizetext</b> = <i>boolean</i></p>
<p>If set to True, the size of the terminal will not be written on its titlebar.
<br/>
Default value: <b>False</b></p>
<p><b>title_use_system_font</b> = <i>boolean</i></p>
<p>If set to True, the system default font will be used for text in the terminal’s titlebar. Otherwise, the value of <b>title_font</b> will be used.
<br/>
Default value: <b>True</b></p>
<p><b>title_font</b> = <i>string</i></p>
<p>Specify which font to use for text in the terminal’s titlebar. This option is ignored unless <b>title_use_system_font</b> is set to False.
<br/>
Default value: <b>Sans 9</b></p>
<p><b>title_transmit_fg_color</b> = <i>color string</i></p>
<p>Specify the foreground color to use for the terminal’s titlebar in case the terminal is focused.
<br/>
Default value: <b>#ffffff</b></p>
<p><b>title_transmit_bg_color</b> = <i>color string</i></p>
<p>Specify the background color to use for the terminal’s titlebar in case the terminal is focused.
<br/>
Default value: <b>#c80003</b></p>
<p><b>title_inactive_fg_color</b> = <i>color string</i></p>
<p>Specify the foreground color to use for the terminal’s titlebar in case the terminal is unfocused.
<br/>
Default value: <b>#000000</b></p>
<p><b>title_inactive_bg_color</b> = <i>color string</i></p>
<p>Specify the background color to use for the terminal’s titlebar in case the terminal is unfocused.
<br/>
Default value: <b>#c0bebf</b></p>
<p><b>title_receive_fg_color</b> = <i>color string</i></p>
<p>Specify the foreground color to use for the terminal’s titlebar in case the terminal is in a group and is receiving input while unfocused.
<br/>
Default value: <b>#ffffff</b></p>
<p><b>title_receive_bg_color</b> = <i>color string</i></p>
<p>Specify the background color to use for the terminal’s titlebar in case the terminal is in a group and is receiving input while unfocused.
<br/>
Default value: <b>#0076c9</b></p> <h2>LAYOUTS</h2>
<p>The <b>layouts</b> section contains all the saved layouts. Each layout should be its own subsection with a header in the format <b>[[name]]</b>.</p>
<p>Each object in a layout is a named sub-sub-section with various properties.</p>
<p><b>type</b> = <i>string</i></p>
<p>Can be any of: 'Window', 'Notebook', 'HPaned', 'VPaned', 'Terminal'.</p>
<p><b>parent</b> = <i>string</i></p>
<p>Specify which object is the parent of the component being defined. All objects, except those of type Window, must specify a parent.</p>
<p>This is an example of a <b>layouts</b> section containing only the layout named &quot;default&quot;.</p>
 <pre>[layouts]
  [[default]]
    [[[window0]]]
      type = Window
      parent = &quot;&quot;
    [[[child1]]]
      type = Terminal
      parent = window0</pre> <h2>PLUGINS</h2>
<p>Terminator plugins can add their own configuration to the config file, and it will appear as a subsection. Please refer to the documentation of individual plugins for more information.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-terminator/">terminator</a></b>(1), <i></i> &lt;https://configobj.readthedocs.io/&gt;</p>
