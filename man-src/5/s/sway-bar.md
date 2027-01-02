---
title: "sway-bar(5)"
name: "sway-bar"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sway-bar/"
description: "sway-bar – bar configuration file and commands"
---

<p>sway-bar – bar configuration file and commands</p> <h2>DESCRIPTION</h2>
<p>Sway allows configuring swaybar in the sway configuration file.</p> <h2>COMMANDS</h2>
<p>The following commands may only be used in the configuration file.</p>
<p><b>id</b> &lt;bar_id&gt;</p>
<p>Sets the ID of the bar.</p>
<p><b>swaybar_command</b> &lt;command&gt;</p>
<p>Executes custom bar command. Default is <i>swaybar</i>.</p>
<p>The following commands may be used either in the configuration file or at runtime.</p>
<p><b>bindcode</b> [--release] &lt;event-code&gt; &lt;command&gt;</p>
<p>Executes <i>command</i> when the mouse button has been pressed (or if <i>released</i> is given, when the button has been released). The buttons can be given as an event code, which can be obtaining from <b>libinput debug-events</b>. To disable the default behavior for a button, use the command <i>nop</i>.</p>
<p><b>bindsym</b> [--release] button[1-9]|&lt;event-name&gt; &lt;command&gt;</p>
<p>Executes <i>command</i> when the mouse button has been pressed (or if <i>released</i> is given, when the button has been released). The buttons can be given as a x11 button number or an event name, which can be obtained from <b>libinput</b> <b>debug-events</b>. To disable the default behavior for a button, use the command <i>nop</i>.</p>
<p><b>binding_mode_indicator</b> yes|no</p>
<p>Enable or disable binding mode indicator. Default is <i>yes</i>.</p>
<p><b>font</b> &lt;font&gt;</p>
<p>Specifies the font to be used in the bar. <i>font</i> should be specified as a pango font description. For more information on pango font descriptions, see https://docs.gtk.org/Pango/type_func.FontDescription.from_string.html#description</p>
<p><b>gaps</b> &lt;all&gt; | &lt;horizontal&gt; &lt;vertical&gt; | &lt;top&gt; &lt;right&gt; &lt;bottom&gt; &lt;left&gt;</p>
<p>Sets the gaps from the edge of the screen for the bar. Gaps can either be set all at once, per direction, or per side. Note that only sides that touch an edge of the screen can have gaps. For the side that does not touch an edge of the screen, per-side outer gaps for workspaces may be of use.</p>
<p><b>height</b> &lt;height&gt;</p>
<p>Sets the height of the bar. Default height (0) will match the font size.</p>
<p><b>hidden_state</b> hide|show [&lt;bar-id&gt;]</p>
<p>Specifies the behaviour of the bar when it is in <i>hide</i> mode. When the hidden state is <i>hide</i>, then it is normally hidden, and only unhidden by pressing the modifier key or in case of urgency hints. When the hidden state is <i>show</i>, then it is permanently visible, drawn on top of the currently visible workspace. Default is <i>hide</i>.</p><p>For compatibility with i3, <i>bar hidden_state hide|show [&lt;bar-id&gt;]</i> is supported along with the sway only <i>bar &lt;bar-id&gt; hidden_state hide|show</i> syntax. When using the i3 syntax, if <i>bar-id</i> is omitted, the hidden_state will be changed for all bars. Attempting to use <i>bar &lt;bar-id1&gt;</i> <i>hidden_state hide|show &lt;bar-id2&gt;</i> will result in an error due to conflicting bar ids.</p> <p><b>mode</b> dock|hide|invisible|overlay [&lt;bar-id&gt;]</p>
<p>Specifies the visibility of the bar. In <i>dock</i> mode, it is permanently visible at one edge of the screen. In <i>hide</i> mode, it is hidden unless the modifier key is pressed, though this behaviour depends on the hidden state. In <i>invisible</i> mode, it is permanently hidden. In <i>overlay</i> mode, it is permanently visible on top of other windows. (In <i>overlay</i> mode the bar is transparent to input events.) Default is <i>dock</i>.</p><p>For compatibility with i3, <i>bar mode &lt;mode&gt; [&lt;bar-id&gt;]</i> syntax is supported along with the sway only <i>bar &lt;bar-id&gt; mode &lt;mode&gt;</i> syntax. When using the i3 syntax, if <i>bar-id</i> is omitted, the mode will be changed for all bars. Attempting to use <i>bar &lt;bar-id1&gt; mode &lt;mode&gt; &lt;bar-id2&gt;</i> will result in an error due to conflicting bar ids.</p> <p><b>modifier</b> &lt;Modifier&gt;|none</p>
<p>Specifies the modifier key that shows a hidden bar. Default is <i>Mod4</i>.</p>
<p><b>output</b> &lt;output&gt;|*</p>
<p>Restrict the bar to a certain output, can be specified multiple times. If the output command is omitted, the bar will be displayed on all outputs. <i>*</i> can be given at any point to reset it back to all outputs.</p>
<p><b>pango_markup</b> enabled|disabled</p>
<p>Enables or disables pango markup for status lines. This has no effect on status lines using the i3bar JSON protocol.</p>
<p><b>position</b> top|bottom</p>
<p>Sets position of the bar. Default is <i>bottom</i>.</p>
<p><b>separator_symbol</b> &lt;symbol&gt;</p>
<p>Specifies the separator symbol to separate blocks on the bar.</p>
<p><b>status_command</b> &lt;status command&gt;</p>
<p>Executes the bar <i>status command</i> with <i>sh -c</i>. Each line of text printed to stdout from this command will be displayed in the status area of the bar. You may also use swaybar's JSON status line protocol. See <b>swaybar-protocol</b>(7) for more information on the protocol</p><p>If running this command via IPC, you can disable a running status command by setting the command to a single dash: <i>swaybar bar bar-0 status_command -</i></p> <p><b>status_edge_padding</b> &lt;padding&gt;</p>
<p>Sets the padding that is used when the status line is at the right edge of the bar. This value will be multiplied by the output scale. The default is <i>3</i>.</p>
<p><b>status_padding</b> &lt;padding&gt;</p>
<p>Sets the vertical padding that is used for the status line. The default is <i>1</i>. If <i>padding</i> is <i>0</i>, blocks will be able to take up the full height of the bar. This value will be multiplied by the output scale.</p>
<p><b>strip_workspace_name</b> yes|no</p>
<p>If set to <i>yes</i>, then workspace names will be omitted from the workspace button and only the custom number will be shown. Default is <i>no</i>.</p>
<p><b>strip_workspace_numbers</b> yes|no</p>
<p>If set to <i>yes</i>, then workspace numbers will be omitted from the workspace button and only the custom name will be shown. Default is <i>no</i>.</p>
<p><b>unbindcode</b> [--release] &lt;event-code&gt;</p>
<p>Removes the binding with the given &lt;event-code&gt;.</p>
<p><b>unbindsym</b> [--release] button[1-9]|&lt;event-name&gt;</p>
<p>Removes the binding with the given &lt;button&gt; or &lt;event-name&gt;.</p>
<p><b>wrap_scroll</b> yes|no</p>
<p>Enables or disables wrapping when scrolling through workspaces with the scroll wheel. Default is <i>no</i>.</p>
<p><b>workspace_buttons</b> yes|no</p>
<p>Enables or disables workspace buttons on the bar. Default is <i>yes</i>.</p>
<p><b>workspace_min_width</b> &lt;px&gt; [px]</p>
<p>Specifies the minimum width for the workspace buttons on the bar. Default is <i>0</i>.</p><p>This setting also applies to the current binding mode indicator.</p> <p>The following commands may only be used at runtime.</p>
<p><b>mode</b> toggle [&lt;bar_id&gt;]</p>
<p>Toggles the current mode between <i>hide</i> and <i>dock</i>. Any other mode is treated as <i>hide</i>.</p> <h3>TRAY</h3>
<p>Swaybar provides a system tray where third-party applications may place icons. The following commands configure the tray.</p>
<p><b>tray_bindcode</b> &lt;event-code&gt; ContextMenu|Activate|SecondaryActivate|ScrollDown|ScrollLeft|ScrollRight|ScrollUp|nop</p>
<p>Executes the action when the mouse button has been pressed. The buttons can be given as an event code, which can be obtained from <b>libinput debug-events</b>. To disable the default behavior for a button, use the command <i>nop</i>.</p>
<p><b>tray_bindsym</b> button[1-9]|&lt;event-name&gt; ContextMenu|Activate|SecondaryActivate|ScrollDown|ScrollLeft|ScrollRight|ScrollUp|nop</p>
<p>Executes the action when the mouse button has been pressed. The buttons can be given as a x11 button number or an event name, which can be obtained from <b>libinput debug-events</b>. Use the command <i>nop</i> to disable the default action (Activate for button1, ContextMenu for button2 and SecondaryActivate for button3).</p>
<p><b>tray_padding</b> &lt;px&gt; [px]</p>
<p>Sets the pixel padding of the system tray. This padding will surround the tray on all sides and between each item. The default value for <i>px</i> is 2.</p>
<p><b>tray_output</b> none|&lt;output&gt;|*</p>
<p>Restrict the tray to a certain output, can be specified multiple times. If omitted, the tray will be displayed on all outputs. Unlike i3bar, swaybar can show icons on any number of bars and outputs without races. <i>*</i> can be given at any point to reset it to display on all outputs.</p>
<p><b>icon_theme</b> &lt;name&gt;</p>
<p>Sets the icon theme that sway will look for item icons in. This option has no default value, because sway will always default to the fallback theme, hicolor.</p> <h3>COLORS</h3>
<p>Colors are defined within a <i>colors { }</i> block inside a <i>bar { }</i> block. Colors must be defined in hex: <i>#RRGGBB</i> or <i>#RRGGBBAA</i>.</p>
<p><b>background</b> &lt;color&gt;</p>
<p>Background color of the bar.</p>
<p><b>statusline</b> &lt;color&gt;</p>
<p>Text color to be used for the statusline.</p>
<p><b>separator</b> &lt;color&gt;</p>
<p>Text color to be used for the separator.</p>
<p><b>focused_background</b> &lt;color&gt;</p>
<p>Background color of the bar on the currently focused monitor output. If not used, the color will be taken from <i>background</i>.</p>
<p><b>focused_statusline</b> &lt;color&gt;</p>
<p>Text color to be used for the statusline on the currently focused monitor output. If not used, the color will be taken from <i>statusline</i>.</p>
<p><b>focused_separator</b> &lt;color&gt;</p>
<p>Text color to be used for the separator on the currently focused monitor output. If not used, the color will be taken from <i>separator</i>.</p>
<p><b>focused_workspace</b> &lt;border&gt; &lt;background&gt; &lt;text&gt;</p>
<p>Border, background and text color for a workspace button when the workspace has focus.</p>
<p><b>active_workspace</b> &lt;border&gt; &lt;background&gt; &lt;text&gt;</p>
<p>Border, background and text color for a workspace button when the workspace is active (visible) on some output, but the focus is on another one. You can only tell this apart from the focused workspace when you are using multiple monitors.</p>
<p><b>inactive_workspace</b> &lt;border&gt; &lt;background&gt; &lt;text&gt;</p>
<p>Border, background and text color for a workspace button when the workspace does not have focus and is not active (visible) on any output. This will be the case for most workspaces.</p>
<p><b>urgent_workspace</b> &lt;border&gt; &lt;background&gt; &lt;text&gt;</p>
<p>Border, background and text color for a workspace button when the workspace contains a window with the urgency hint set.</p>
<p><b>binding_mode</b> &lt;border&gt; &lt;background&gt; &lt;text&gt;</p>
<p>Border, background and text color for the binding mode indicator. If not used, the colors will be taken from <i>urgent_workspace</i>.</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(5) <b>swaybar-protocol</b>(7)</p>
