---
title: "sway-input(5)"
name: "sway-input"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sway-input/"
description: "sway-input – input configuration file and commands"
---

<p>sway-input – input configuration file and commands</p> <h2>DESCRIPTION</h2>
<p>Sway allows for configuration of devices within the sway configuration file. To obtain a list of available device identifiers, run <b>swaymsg -t get_inputs</b>. Settings can also be applied to all input devices by using the wildcard, <i>*</i>, in place of <i>&lt;identifier&gt;</i> in the commands below. In addition, the settings can be applied to a type of device, by using <i>type:&lt;input_type&gt;</i> in place of <i>&lt;identifier&gt;</i>.</p>
<p>In the configuration file, settings with a more specific selector take precedence over more general ones: <i>&lt;identifier&gt;</i> &gt; <i>type:&lt;input_type&gt;</i> &gt; <i>*</i>. When executing input commands, however, the settings are applied to all matching input devices! This means that <i>type:&lt;input_type&gt;</i> can override previously set <i>&lt;identifier&gt;</i> settings, even though in a configuration file they would take precedence. Similarly <i>*</i> can override both <i>&lt;identifier&gt;</i> and <i>type:&lt;input_type&gt;</i> settings, if applied later.</p>
<p>Tip: If the configuration settings do not appear to be taking effect, you could try using <i>*</i> instead of <i>&lt;identifier&gt;</i>. If it works with the wildcard, try using a different identifier from <b>swaymsg -t get_inputs</b> until you find the correct input device.</p>
<p>Current available input types are:</p>

<ul> <li>touchpad</li> <li>pointer</li> <li>keyboard</li> <li>touch</li> <li>tablet_tool</li> <li>tablet_pad</li> <li>switch</li>
</ul>
<p>Note: The type configurations are applied as the devices appear and get applied on top of the existing device configurations.</p> <h2>INPUT COMMANDS</h2> <h3>KEYBOARD CONFIGURATION</h3>
<p><b>input</b> &lt;identifier&gt; repeat_delay &lt;milliseconds&gt;</p>
<p>Sets the amount of time a key must be held before it starts repeating.</p>
<p><b>input</b> &lt;identifier&gt; repeat_rate &lt;characters per second&gt;</p>
<p>Sets the frequency of key repeats once the repeat_delay has passed.</p>
<p>For more information on these xkb configuration options, see <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a></b>(7).</p>
<p><b>input</b> &lt;identifier&gt; xkb_file &lt;file_name&gt;</p>
<p>Sets all xkb configurations from a complete .xkb file. This file can be dumped from <i>xkbcomp $DISPLAY keymap.xkb</i>. This setting overrides xkb_layout, xkb_model, xkb_options, xkb_rules, and xkb_variant settings.</p>
<p><b>input</b> &lt;identifier&gt; xkb_layout &lt;layout_name&gt;</p>
<p>Sets the layout of the keyboard like <i>us</i> or <i>de</i>.</p><p>Multiple layouts can be specified by separating them with commas.</p> <p><b>input</b> &lt;identifier&gt; xkb_model &lt;model_name&gt;</p>
<p>Sets the model of the keyboard. This has an influence for some extra keys your keyboard might have.</p>
<p><b>input</b> &lt;identifier&gt; xkb_options &lt;options&gt;</p>
<p>Sets extra xkb configuration options for the keyboard.</p><p>Multiple options can be specified by separating them with commas.</p> <p><b>input</b> &lt;identifier&gt; xkb_rules &lt;rules&gt;</p>
<p>Sets files of rules to be used for keyboard mapping composition.</p>
<p><b>input</b> &lt;identifier&gt; xkb_switch_layout &lt;index&gt;|next|prev</p>
<p>Changes the active keyboard layout to &lt;index&gt; counting from zero or to next or previous layout on the list. If there is no next or previous layout, this command hops to the other end of the list.</p><p>This can be used when multiple layouts are configured with <b>xkb_layout</b>. A list of layouts you can switch between can be obtained with <b>swaymsg -t get_inputs</b>.</p> <p><b>input</b> &lt;identifier&gt; xkb_variant &lt;variant&gt;</p>
<p>Sets the variant of the keyboard like <i>dvorak</i> or <i>colemak</i>.</p>
<p>The following commands may only be used in the configuration file.</p>
<p><b>input</b> &lt;identifier&gt; xkb_capslock enabled|disabled</p>
<p>Initially enables or disables CapsLock on startup, the default is disabled.</p>
<p><b>input</b> &lt;identifier&gt; xkb_numlock enabled|disabled</p>
<p>Initially enables or disables NumLock on startup, the default is disabled.</p> <h3>TABLET CONFIGURATION</h3>
<p><b>input</b> &lt;identifier&gt; tool_mode &lt;tool&gt; &lt;absolute|relative&gt;</p>
<p>Sets whether movement of a tablet tool should be treated as absolute or relative; the default is absolute.</p><p>Valid values for <i>&lt;tool&gt;</i> are currently &quot;pen&quot;, &quot;eraser&quot;, &quot;brush&quot;, &quot;pencil&quot;, &quot;airbrush&quot;, and the wildcard <i>*</i>, which matches all tools.</p>
<p>Mouse and lens tools ignore this setting and are always treated as relative.</p> <h3>MAPPING CONFIGURATION</h3>
<p><b>input</b> &lt;identifier&gt; map_to_output &lt;identifier&gt;</p>
<p>Maps inputs from this device to the specified output. Only meaningful if the device is a pointer, touch, or drawing tablet device.</p><p>The wildcard <i>*</i> can be used to map the input device to the whole desktop layout.</p> <p><b>input</b> &lt;identifier&gt; map_to_region &lt;X&gt; &lt;Y&gt; &lt;width&gt; &lt;height&gt;</p>
<p>Maps inputs from this device to the specified region of the global output layout. Only meaningful if the device is a pointer, touch, or drawing tablet device.</p>
<p><b>input</b> &lt;identifier&gt; map_from_region &lt;X1xY1&gt; &lt;X2xY2&gt;</p>
<p>Ignores inputs from this device that do not occur within the specified region. Can be in millimeters (e.g. 10x20mm 20x40mm) or the fraction of the full available space in terms of 0..1 (e.g. 0.5x0.5 0.7x0.7). Not all devices support millimeters. Only meaningful if the device is not a keyboard and provides events in absolute terms (such as a drawing tablet or touch screen - most pointers provide events relative to the previous frame).</p><p>Commonly used to maintain the aspect ratio of the input device and screen. Cropping a 16:10 input region to match a 16:9 display can use 0x0 1x0.9 as the argument.</p> <h3>LIBINPUT CONFIGURATION</h3>
<p><b>input</b> &lt;identifier&gt; accel_profile adaptive|flat</p>
<p>Sets the pointer acceleration profile for the specified input device.</p>
<p><b>input</b> &lt;identifier&gt; calibration_matrix &lt;6 space-separated floating point values&gt;</p>
<p>Sets the calibration matrix.</p>
<p><b>input</b> &lt;identifier&gt; click_method none|button_areas|clickfinger</p>
<p>Changes the click method for the specified device.</p>
<p><b>input</b> &lt;identifier&gt; clickfinger_button_map lrm|lmr</p>
<p>Specifies which button mapping to use for clickfinger. <i>lrm</i> treats 1 finger as left click, 2 fingers as right click, and 3 fingers as middle click. <i>lmr</i> treats 1 finger as left click, 2 fingers as middle click, and 3 fingers as right click.</p>
<p><b>input</b> &lt;identifier&gt; drag enabled|disabled</p>
<p>Enables or disables tap-and-drag for specified input device.</p>
<p><b>input</b> &lt;identifier&gt; drag_lock enabled|disabled|enabled_sticky</p>
<p>Enables or disables drag lock for specified input device. The default is <i>disabled</i>.</p>
<p><b>input</b> &lt;identifier&gt; dwt enabled|disabled</p>
<p>Enables or disables disable-while-typing for the specified input device.</p>
<p><b>input</b> &lt;identifier&gt; dwtp enabled|disabled</p>
<p>Enables or disables disable-while-trackpointing for the specified input device.</p>
<p><b>input</b> &lt;identifier&gt; events enabled|disabled|disabled_on_external_mouse|toggle [&lt;toggle-modes&gt;]</p>
<p>Enables or disables send_events for specified input device. Disabling send_events disables the input device.</p><p>The <i>toggle</i> option cannot be used in the config. If no toggle modes are listed, all supported modes for the device will be toggled through in the order: enabled,	disabled_on_external_mouse, disabled, (loop back). If toggle modes are listed, they will be cycled through, defaulting to the first mode listed if the current mode is not in the list. They will also not be checked to see if they are supported for the device and may fail.</p> <p><b>input</b> &lt;identifier&gt; left_handed enabled|disabled</p>
<p>Enables or disables left handed mode for specified input device.</p>
<p><b>input</b> &lt;identifier&gt; middle_emulation enabled|disabled</p>
<p>Enables or disables middle click emulation.</p>
<p><b>input</b> &lt;identifier&gt; natural_scroll enabled|disabled</p>
<p>Enables or disables natural (inverted) scrolling for the specified input device.</p>
<p><b>input</b> &lt;identifier&gt; pointer_accel [&lt;-1|1&gt;]</p>
<p>Changes the pointer acceleration for the specified input device.</p>
<p><b>input</b> &lt;identifier&gt; rotation_angle &lt;angle&gt;</p>
<p>Sets the rotation angle of the device to the given clockwise angle in degrees. The angle must be between 0.0 (inclusive) and 360.0 (exclusive).</p>
<p><b>input</b> &lt;identifier&gt; scroll_button disable|button[1-3,8,9]|&lt;event-code-or-name&gt;</p>
<p>Sets the button used for scroll_method on_button_down. The button can be given as an event name or code, which can be obtained from <b>libinput</b> <b>debug-events</b>, or as a x11 mouse button (button[1-3,8,9]). If set to <i>disable</i>, it disables the scroll_method on_button_down.</p>
<p><b>input</b> &lt;identifier&gt; scroll_button_lock enabled|disabled</p>
<p>Enables or disables scroll button lock for specified input device.</p>
<p><b>input</b> &lt;identifier&gt; scroll_factor &lt;floating point value&gt;</p>
<p>Changes the scroll factor for the specified input device. Scroll speed will be scaled by the given value, which must be non-negative.</p>
<p><b>input</b> &lt;identifier&gt; scroll_method none|two_finger|edge|on_button_down</p>
<p>Changes the scroll method for the specified input device.</p>
<p><b>input</b> &lt;identifier&gt; tap enabled|disabled</p>
<p>Enables or disables tap for specified input device.</p>
<p><b>input</b> &lt;identifier&gt; tap_button_map lrm|lmr</p>
<p>Specifies which button mapping to use for tapping. <i>lrm</i> treats 1 finger as left click, 2 fingers as right click, and 3 fingers as middle click. <i>lmr</i> treats 1 finger as left click, 2 fingers as middle click, and 3 fingers as right click.</p> <h3>SEAT CONFIGURATION</h3>
<p>Configure options for multiseat mode.</p>
<p>A <b>seat</b> is a collection of input devices that act independently of each other. Seats are identified by name and the default seat is <i>seat0</i> if no seats are configured. While sway is running, <i>-</i> (hyphen) can be used as an alias for the current seat. Each seat has an independent keyboard focus and a separate cursor that is controlled by the pointer devices of the seat. This is useful for multiple people using the desktop at the same time with their own devices (each sitting in their own &quot;seat&quot;). The wildcard character, <i>*</i>, can also be used in place of <i>&lt;identifier&gt;</i> to change settings for all seats.</p>
<p>Tip: If the configuration settings do not appear to be taking effect, you could try using <i>*</i> instead of <i>&lt;identifier&gt;</i>. If it works with the wildcard, try using a different identifier from <b>swaymsg -t get_seats</b> until you find the correct seat.</p>
<p><b>seat</b> &lt;name&gt; attach &lt;input_identifier&gt;</p>
<p>Attach an input device to this seat by its input identifier. A special value of &quot;*&quot; will attach all devices to the seat.</p>
<p><b>seat</b> &lt;seat&gt; cursor move|set &lt;x&gt; &lt;y&gt;</p>
<p>Move specified seat's cursor relative to current position or wrap to absolute coordinates (with respect to the global coordinate space). Specifying either value as 0 will not update that coordinate.</p><p>Deprecated: use the virtual-pointer Wayland protocol instead.</p> <p><b>seat</b> &lt;seat&gt; cursor press|release button[1-9]|&lt;event-name-or-code&gt;</p>
<p>Simulate pressing (or releasing) the specified mouse button on the specified seat. The button can either be provided as a button event name or event code, which can be obtained from <b>libinput debug-events</b>, or as an x11 mouse button (button[1-9]). If using button[4-7], which map to axes, an axis event will be simulated, however <i>press</i> and <i>release</i> will be ignored and both will occur.</p><p>Deprecated: use the virtual-pointer Wayland protocol instead.</p> <p><b>seat</b> &lt;name&gt; fallback true|false</p>
<p>Set this seat as the fallback seat. A fallback seat will attach any device not explicitly attached to another seat (similar to a &quot;default&quot; seat).</p>
<p><b>seat</b> &lt;name&gt; hide_cursor &lt;timeout&gt;|when-typing [enable|disable]</p>
<p>Hides the cursor image after the specified event occurred.</p><p>If <i>timeout</i> is specified, then the cursor will be hidden after <i>timeout</i> (in milliseconds) has elapsed with no activity on the cursor. A timeout of 0 (default) disables hiding the cursor. The minimal timeout is 100 and any value less than that (aside from 0), will be increased to 100.</p>
<p>If <i>when-typing</i> is enabled, then the cursor will be hidden whenever a key is pressed.</p>
<p>Be aware that this setting can interfere with input handling in games and certain types of software (Gimp, Blender etc) that rely on simultaneous input from mouse and keyboard.</p> <p><b>seat</b> &lt;name&gt; idle_inhibit &lt;sources...&gt;</p>
<p>Sets the set of input event sources which can prevent the seat from becoming idle, as a space separated list of source names. Valid names are &quot;keyboard&quot;, &quot;pointer&quot;, &quot;touchpad&quot;, &quot;touch&quot;, &quot;tablet_pad&quot;, &quot;tablet_tool&quot;, and &quot;switch&quot;. The default behavior is to prevent idle on any event.</p>
<p><b>seat</b> &lt;name&gt; keyboard_grouping none|smart</p>
<p>Set how the keyboards in the seat are grouped together. Currently, there are two options. <i>none</i> will disable all keyboard grouping. This will make it so each keyboard device has its own isolated state. <i>smart</i> will group the keyboards in the seat by their keymap and repeat info. This is useful for when the keyboard appears as multiple separate input devices. In this mode, the effective layout is synced between the keyboards in the group. The default is <i>smart</i>. To restore the behavior of older versions of sway, use <i>none</i>.</p>
<p><b>seat</b> &lt;name&gt; pointer_constraint enable|disable|escape</p>
<p>Enables or disables the ability for clients to capture the cursor (enabled by default) for the seat. This is primarily useful for video games. The &quot;escape&quot; command can be used at runtime to escape from a captured client.</p>
<p><b>seat</b> &lt;name&gt; shortcuts_inhibitor enable|disable|activate|deactivate|toggle</p>
<p>Enables or disables the ability of clients to inhibit keyboard shortcuts for the seat. This is primarily useful for virtualization and remote desktop software. Subcommands <i>enable</i> and <i>disable</i> affect whether future inhibitors are honoured by default, i.e. activated automatically, the default being <i>enable</i>. When used at runtime, <i>disable</i> also disables any currently active inhibitors. <i>activate</i>, <i>deactivate</i> and <i>toggle</i> are only usable at runtime and change the state of a potentially existing inhibitor on the currently focused window. This can be used with the current seat alias (<i>-</i>) to affect only the currently focused window of the current seat. Subcommand <i>deactivate</i> is particularly useful in an <i>--inhibited</i> <b>bindsym</b> to escape a state where shortcuts are inhibited and the client becomes uncooperative. It is worth noting that whether disabled or deactivated inhibitors are removed is entirely up to the client. Depending on the client it may therefore be possible to (re-)activate them later. Any visual indication that an inhibitor is present is currently left to the client as well.</p>
<p><b>seat</b> &lt;name&gt; xcursor_theme &lt;theme&gt; [&lt;size&gt;]</p>
<p>Override the system default XCursor theme. The default seat's (<i>seat0</i>) theme is also used as the default cursor theme in XWayland, and exported through the <i>XCURSOR_THEME</i> and <i>XCURSOR_SIZE</i> environment variables.</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(5) <b>sway-output</b>(5) <b><a href="/docs/linux/man/7-xkeyboard-config/">xkeyboard-config</a></b>(7)</p>
