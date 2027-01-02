---
title: "sway(5)"
name: "sway"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sway/"
description: "sway – configuration file and commands"
---

<p>sway – configuration file and commands</p> <h2>DESCRIPTION</h2>
<p>A sway configuration file is a list of sway commands that are executed by sway on startup. These commands usually consist of setting your preferences and setting key bindings. An example config is likely present in /etc/sway/config for you to check out.</p>
<p>Lines in the configuration file might be extended through multiple lines by adding a '\' character at the end of line. e.g.:</p>
 <pre>bindsym Shift+XF86AudioRaiseVolume exec \
	pactl set-sink-volume @DEFAULT_SINK@ -1%</pre> <p>Commands can also be given as a block in the form <b>command { &lt;subcommands...&gt;</b> <b>}</b>. Anything before the opening <b>{</b> will be prepended to the lines inside the block. For example:</p>
 <pre>output eDP-1 {
	background ~/wallpaper.png fill
	resolution 1920x1080
}</pre> <p>is identical to</p>
 <pre>output eDP-1 background ~/wallpaper.png fill
output eDP-1 resolution 1920x1080</pre> <p>These commands can be executed in your config file, via <b>swaymsg</b>(1), or via the bindsym command.</p> <h2>COMMAND CONVENTIONS</h2>
<p>Commands are split into several arguments using spaces. You can enclose arguments with quotation marks (<b>&quot;...&quot;</b> or <b>'...'</b>) to add spaces to a single argument. You may also run several commands in order by separating each with <b>,</b> or <b>;</b>. Criteria is retained across commands separated by <b>,</b>, but will be reset (and allow for new criteria, if desired) for commands separated by a <b>;</b>.</p>
<p>Throughout the documentation, <b>|</b> is used to distinguish between arguments for which you may only select one. <b>[...]</b> is used for optional arguments, and <b>&lt;...&gt;</b> for arguments where you are expected to supply some value.</p> <h2>COMMANDS</h2>
<p>This section only lists general commands. For input and output commands, refer to <b>sway-input</b>(5) and <b>sway-output</b>(5).</p> <h3>Config only commands</h3>
<p>The following commands may only be used in the configuration file.</p>
<p><b>bar</b> [&lt;bar-id&gt;] &lt;bar-subcommands...&gt;</p>
<p>For details on bar subcommands, see <b>sway-bar</b>(5).</p>
<p><b>default_orientation</b> horizontal|vertical|auto</p>
<p>Sets the default container layout for tiled containers.</p>
<p><b>include</b> &lt;paths...&gt;</p>
<p>Include files from <i>paths</i>. <i>paths</i> can include either a full path or a path relative to the parent config, and expands shell syntax (see <b><a href="/docs/linux/man/3-wordexp/">wordexp</a></b>(3) for details). The same include file can only be included once; subsequent attempts will be ignored.</p>
<p><b>swaybg_command</b> &lt;command&gt;</p>
<p>Executes custom background <i>command</i>. Default is <i>swaybg</i>. Refer to <b>sway-output</b>(5) for more information.</p><p>It can be disabled by setting the command to a single dash: <i>swaybg_command -</i></p> <p><b>swaynag_command</b> &lt;command&gt;</p>
<p>Executes custom command for <i>swaynag</i>. Default is <i>swaynag</i>. Additional arguments may be appended to the end. This should only be used to either direct sway to call swaynag from a custom path or to provide additional arguments. This should be placed at the top of the config for the best results.</p><p>It can be disabled by setting the command to a single dash: <i>swaynag_command -</i></p> <p><b>workspace_layout</b> default|stacking|tabbed</p>
<p>Specifies the initial layout for new containers in an empty workspace.</p>
<p><b>xwayland</b> enable|disable|force</p>
<p>Enables or disables Xwayland support, which allows X11 applications to be used. <i>enable</i> will lazily load Xwayland so Xwayland will not be launched until the first client attempts to connect. In some cases, such as slower machines, it may be desirable to have Xwayland started immediately by using <i>force</i> instead of <i>enable</i>.</p> <h3>Runtime only commands</h3>
<p>The following commands cannot be used directly in the configuration file. They are expected to be used with <b>bindsym</b> or at runtime through <b>swaymsg</b>(1).</p>
<p><b>border</b> none|normal|csd|pixel [&lt;n&gt;]</p>
<p>Set border style for focused window. <i>normal</i> includes a border of thickness <i>n</i> and a title bar. <i>pixel</i> is a border without title bar <i>n</i> pixels thick. The title bar always shows in stacking or tabbed layouts. <i>csd</i> is short for client-side-decorations, which allows the client to draw its own decorations. Default is <i>normal</i> with border thickness 2.</p>
<p><b>border</b> toggle</p>
<p>Cycles through the available border styles.</p>
<p><b>exit</b></p>
<p>Exit sway and end your Wayland session.</p>
<p><b>floating</b> enable|disable|toggle</p>
<p>Make focused window floating, non-floating, or the opposite of what it is now.</p>
<p>&lt;criteria&gt; <b>focus</b></p>
<p>Moves focus to the container that matches the specified criteria.</p>
<p><b>focus</b> up|right|down|left</p>
<p>Moves focus to the next container in the specified direction.</p>
<p><b>focus</b> prev|next [sibling]</p>
<p>Moves focus to the previous or next container in the current layout. By default, the last active child of the newly focused container will be focused. The <i>sibling</i> option indicates not to immediately focus a child of the container.</p>
<p><b>focus</b> child</p>
<p>Moves focus to the last-focused child of the focused container.</p>
<p><b>focus</b> parent</p>
<p>Moves focus to the parent of the focused container.</p>
<p><b>focus</b> output up|right|down|left</p>
<p>Moves focus to the next output in the specified direction.</p>
<p><b>focus</b> output &lt;name&gt;</p>
<p>Moves focus to the named output.</p>
<p><b>focus</b> tiling</p>
<p>Sets focus to the last focused tiling container.</p>
<p><b>focus</b> floating</p>
<p>Sets focus to the last focused floating container.</p>
<p><b>focus</b> mode_toggle</p>
<p>Moves focus between the floating and tiled layers.</p>
<p><b>fullscreen</b> [enable|disable|toggle] [global]</p>
<p>Makes focused window fullscreen, non-fullscreen, or the opposite of what it is now. If no argument is given, it does the same as <i>toggle</i>. If <i>global</i> is specified, the window will be fullscreen across all outputs.</p>
<p><b>gaps</b> inner|outer|horizontal|vertical|top|right|bottom|left all|current set|plus|minus|toggle &lt;amount&gt;</p>
<p>Changes the <i>inner</i> or <i>outer</i> gaps for either <i>all</i> workspaces or the <i>current</i> workspace. <i>outer</i> gaps can be altered per side with <i>top</i>, <i>right</i>, <i>bottom</i>, and <i>left</i> or per direction with <i>horizontal</i> and <i>vertical</i>.</p>
<p><b>inhibit_idle</b> focus|fullscreen|open|none|visible</p>
<p>Set/unset an idle inhibitor for the window. <i>focus</i> will inhibit idle when the window is focused by any seat. <i>fullscreen</i> will inhibit idle when the view is fullscreen (or a descendant of a fullscreen container) and is visible. <i>open</i> will inhibit idle until the window is closed (or the inhibitor is unset/changed). <i>visible</i> will inhibit idle when the window is visible on any output. <i>none</i> will remove any existing idle inhibitor for the window.</p><p>This can also be used with criteria to set an idle inhibitor for any existing window or with <i>for_window</i> to set idle inhibitors for future windows.</p> <p><b>layout</b> default|splith|splitv|stacking|tabbed</p>
<p>Sets the layout mode of the focused container.</p><p>When using the <i>stacking</i> layout, only the focused window in the container is displayed, with the opened windows' list on the top of the container.</p>
<p>The <i>tabbed</i> layout is similar to <i>stacking</i>, but the windows’ list is vertically split.</p> <p><b>layout</b> toggle [split|all]</p>
<p>Cycles the layout mode of the focused container though a preset list of layouts. If no argument is given, then it cycles through stacking, tabbed and the last split layout. If <i>split</i> is given, then it cycles through splith and splitv. If <i>all</i> is given, then it cycles through every layout.</p>
<p><b>layout</b> toggle [split|tabbed|stacking|splitv|splith] [split|tabbed|stacking|splitv|splith]...</p>
<p>Cycles the layout mode of the focused container through a list of layouts.</p>
<p><b>max_render_time</b> off|&lt;msec&gt;</p>
<p>Controls when the relevant application is told to render this window, as a positive number of milliseconds before the next time sway composites the output. A smaller number leads to fresher rendered frames being composited by sway and lower perceived input latency, but if set too low, the application may not finish rendering before sway composites the output, leading to delayed frames.</p><p>When set to off, the relevant application is told to render this window immediately after display refresh. How much time is left for rendering before sway composites the output at that point depends on the output <b>max_render_time</b> setting.</p>
<p>To set this up for optimal latency:</p>
<dl> 
<dt>1.</dt> 
<dd>Set up <b>output max_render_time</b> (see <b>sway-output</b>(5)).</dd> 
<dt>2.</dt> 
<dd>Put the target application in <i>full-screen</i> and have it continuously render something.</dd> 
<dt>3.</dt> 
<dd>Start by setting <b>max_render_time 1</b>. If the application drops frames, increment by <b>1</b>.</dd>
</dl>
<p>This setting only has an effect if a per-output <b>max_render_time</b> is in effect on the output the window is currently on. See <b>sway-output</b>(5) for further details.</p> <p><b>allow_tearing</b> yes|no</p>
<p>Allows or disallows screen tearing as a result of immediate page flips for a fullscreen application.</p><p>When this option is not set, the tearing hints provided by the application determine whether tearing is allowed. When <i>yes</i> is specified, the application allows tearing regardless of the tearing hints. When <i>no</i> is specified, tearing will never be allowed on the application, regardless of the tearing hints.</p>
<p>This setting only has an effect if tearing is allowed on the output through the per-output <b>allow_tearing</b> setting. See <b>sway-output</b>(5) for further details.</p> <p><b>move</b> left|right|up|down [&lt;px&gt; px]</p>
<p>Moves the focused container in the direction specified. The optional <i>px</i> argument specifies how many pixels to move the container. If unspecified, the default is 10 pixels. Pixels are ignored when moving tiled containers.</p>
<p><b>move</b> [absolute] position &lt;pos_x&gt; [px|ppt] &lt;pos_y&gt; [px|ppt]</p>
<p>Moves the focused container to the specified position in the workspace. The position can be specified in pixels or percentage points, omitting the unit defaults to pixels. If <i>absolute</i> is used, the position is relative to all outputs. <i>absolute</i> can not be used with percentage points.</p>
<p><b>move</b> [absolute] position center</p>
<p>Moves the focused container to be centered on the workspace. If <i>absolute</i> is used, it is moved to the center of all outputs.</p>
<p><b>move</b> position cursor|mouse|pointer</p>
<p>Moves the focused container to be centered on the cursor.</p>
<p><b>move</b> [container|window] [to] mark &lt;mark&gt;</p>
<p>Moves the focused container to the specified mark.</p>
<p><b>move</b> [--no-auto-back-and-forth] [container|window] [to] workspace [number] &lt;name&gt;</p>
<p>Moves the focused container to the specified workspace. The string <i>number</i> is optional and is used to match a workspace with the same number, even if it has a different name.</p>
<p><b>move</b> [container|window] [to] workspace prev|next|current</p>
<p>Moves the focused container to the previous, next or current workspace on this output, or if no workspaces remain, the previous or next output.</p>
<p><b>move</b> [container|window] [to] workspace prev_on_output|next_on_output</p>
<p>Moves the focused container to the previous or next workspace on this output, wrapping around if already at the first or last workspace.</p>
<p><b>move</b> [container|window] [to] workspace back_and_forth</p>
<p>Moves the focused container to previously focused workspace.</p>
<p><b>move</b> [container|window] [to] output &lt;name-or-id&gt;|current</p>
<p>Moves the focused container to the specified output.</p>
<p><b>move</b> [container|window] [to] output up|right|down|left</p>
<p>Moves the focused container to next output in the specified direction.</p>
<p><b>move</b> [container|window] [to] scratchpad</p>
<p>Moves the focused container to the scratchpad.</p>
<p><b>move</b> workspace [to] output &lt;name-or-id&gt;|current</p>
<p>Moves the focused workspace to the specified output.</p>
<p><b>move</b> workspace to [output] &lt;name-or-id&gt;|current</p>
<p>Moves the focused workspace to the specified output.</p>
<p><b>move</b> workspace [to] output up|right|down|left</p>
<p>Moves the focused workspace to next output in the specified direction.</p>
<p><b>move</b> workspace to [output] up|right|down|left</p>
<p>Moves the focused workspace to next output in the specified direction.</p>
<p><b>nop</b> &lt;comment&gt;</p>
<p>A no operation command that can be used to override default behaviour. The optional comment argument is ignored, but logged for debugging purposes.</p>
<p><b>reload</b></p>
<p>Reloads the sway config file and applies any changes. The config file is located at path specified by the command line arguments when started, otherwise according to the priority stated in <b>sway</b>(1).</p>
<p><b>rename</b> workspace [&lt;old_name&gt;] to &lt;new_name&gt;</p>
<p>Rename either &lt;old_name&gt; or the focused workspace to the &lt;new_name&gt;</p>
<p><b>resize</b> shrink|grow up|right|down|left|width|height [&lt;amount&gt; [px|ppt]]</p>
<p>Resizes the currently focused container by <i>amount</i>, specified in pixels or percentage points. If the units are omitted, floating containers are resized in px and tiled containers by ppt. <i>amount</i> will default to 10 if omitted. For tiling containers, space is taken/given from the container in the specified direction. If <i>width</i> or <i>height</i> is specified, space will be taken/given from all other containers.</p>
<p><b>resize</b> set height &lt;height&gt; [px|ppt]</p>
<p>Sets the height of the container to <i>height</i>, specified in pixels or percentage points. If the units are omitted, floating containers are resized in px and tiled containers by ppt. If <i>height</i> is 0, the container will not be resized. For tiling containers, space is taken/given from all other containers.</p>
<p><b>resize</b> set [width] &lt;width&gt; [px|ppt]</p>
<p>Sets the width of the container to <i>width</i>, specified in pixels or percentage points. If the units are omitted, floating containers are resized in px and tiled containers by ppt. If <i>width</i> is 0, the container will not be resized. For tiling containers, space is taken/given from all other containers.</p>
<p><b>resize</b> set [width] &lt;width&gt; [px|ppt] [height] &lt;height&gt; [px|ppt]</p>
<p>Sets the width and height of the container to <i>width</i> and <i>height</i>, specified in pixels or percentage points. If the units are omitted, floating containers are resized in px and tiled containers by ppt. If <i>width</i> or <i>height</i> is 0, the container will not be resized on that axis. For tiling containers, space is taken/given from all other containers.</p>
<p><b>scratchpad</b> show</p>
<p>Shows a window from the scratchpad. Repeatedly using this command will cycle through the windows in the scratchpad.</p>
<p><b>shortcuts_inhibitor</b> enable|disable</p>
<p>Enables or disables the ability of clients to inhibit keyboard shortcuts for a window. This is primarily useful for virtualization and remote desktop software. It affects either the currently focused window or a set of windows selected by criteria. Subcommand <i>disable</i> additionally deactivates any active inhibitors for the given window(s). Criteria are particularly useful with the <b>for_window</b> command to configure a class of windows differently from the per-seat defaults established by the <b>seat</b> subcommand of the same name. See <b>sway-input</b>(5) for more ways to affect inhibitors.</p>
<p><b>split</b> vertical|v|horizontal|h|none|n|toggle|t</p>
<p>Splits the current container, vertically or horizontally. When <i>none</i> is specified, the effect of a previous split is undone if the current container is the only child of a split parent. When <i>toggle</i> is specified, the current container is split opposite to the parent container's layout.</p>
<p><b>splith</b></p>
<p>Equivalent to <b>split horizontal</b></p>
<p><b>splitv</b></p>
<p>Equivalent to <b>split vertical</b></p>
<p><b>splitt</b></p>
<p>Equivalent to <b>split toggle</b></p>
<p><b>sticky</b> enable|disable|toggle</p>
<p>&quot;Sticks&quot; a floating window to the current output so that it shows up on all workspaces.</p>
<p><b>swap</b> container with id|con_id|mark &lt;arg&gt;</p>
<p>Swaps the position, geometry, and fullscreen status of two containers. The first container can be selected either by criteria or focus. The second container can be selected by <i>id</i>, <i>con_id</i>, or <i>mark</i>. <i>id</i> can only be used with xwayland windows. If the first container has focus, it will retain focus unless it is moved to a different workspace or the second container becomes fullscreen on the same workspace as the first container. In either of those cases, the second container will gain focus.</p>
<p><b>title_format</b> &lt;format&gt;</p>
<p>Sets the format of window titles. The following placeholders may be used:</p><p><b>%title</b></p>
<p>The title supplied by the window</p>
<p><b>%app_id</b></p>
<p>The wayland app ID (applicable to wayland windows only)</p>
<p><b>%class</b></p>
<p>The X11 classname (applicable to xwayland windows only)</p>
<p><b>%instance</b></p>
<p>The X11 instance (applicable to xwayland windows only)</p>
<p><b>%shell</b></p>
<p>The protocol the window is using (typically xwayland or xdg_shell)</p>
<p><b>%sandbox_engine</b></p>
<p>The associated sandbox engine</p>
<p><b>%sandbox_app_id</b></p>
<p>The app ID provided by the associated sandbox engine</p>
<p><b>%sandbox_instance_id</b></p>
<p>The instance ID provided by the associated sandbox engine</p>
<p>This command is typically used with <b>for_window</b> criteria. For example:</p>

<p>for_window [title=&quot;.&quot;] title_format &quot;&lt;b&gt;%title&lt;/b&gt; (%app_id)&quot;</p>
<p>Note that markup requires pango to be enabled via the <b>font</b> command.</p>
<p>The default format is &quot;%title&quot;.</p> <h3>Config or runtime commands</h3>
<p>The following commands may be used either in the configuration file or at runtime.</p>
<p><b>assign</b> &lt;criteria&gt; [→] [workspace] [number] &lt;workspace&gt;</p>
<p>Assigns windows matching <i>criteria</i> (see <b>CRITERIA</b> for details) to <i>workspace</i>. The → (U+2192) is optional and cosmetic. This command is equivalent to:</p>
<p>for_window &lt;criteria&gt; move container to workspace &lt;workspace&gt;</p> <p><b>assign</b> &lt;criteria&gt; [→] output left|right|up|down|&lt;name&gt;</p>
<p>Assigns windows matching <i>criteria</i> (see <b>CRITERIA</b> for details) to the specified output. The → (U+2192) is optional and cosmetic. This command is equivalent to:</p>
<p>for_window &lt;criteria&gt; move container to output &lt;output&gt;</p> <p><b>bindsym</b> [--whole-window] [--border] [--exclude-titlebar] [--release] [--locked] [--to-code] [--input-device=&lt;device&gt;] [--no-warn] [--no-repeat] [--inhibited] [Group&lt;1-4&gt;+]&lt;key combo&gt; &lt;command&gt;</p>
<p>Binds <i>key combo</i> to execute the sway command <i>command</i> when pressed. You may use XKB key names here (<b>wev</b>(1) is a good tool for discovering these). With the flag <i>--release</i>, the command is executed when the key combo is released. If <i>input-device</i> is given, the binding will only be executed for that input device and will be executed instead of any binding that is generic to all devices. If a group number is given, then the binding will only be available for that group. By default, if you overwrite a binding, swaynag will give you a warning. To silence this, use the <i>--no-warn</i> flag.</p><p>For specifying modifier keys, you can use the XKB modifier names <i>Shift</i>, <i>Lock</i> (for Caps Lock), <i>Control</i>, <i>Mod1</i> (for Alt), <i>Mod2</i> (for Num Lock), <i>Mod3</i> (for XKB modifier Mod3), <i>Mod4</i> (for the Logo key), and <i>Mod5</i> (for AltGr). In addition, you can use the aliases <i>Ctrl</i> (for Control), <i>Alt</i> (for Alt), and <i>Super</i> (for the Logo key).</p>
<p>Unless the flag <i>--locked</i> is set, the command will not be run when a screen locking program is active. If there is a matching binding with and without <i>--locked</i>, the one with will be preferred when locked and the one without will be preferred when unlocked. If there are matching bindings and one has both <i>--input-device</i> and <i>--locked</i> and the other has neither, the former will be preferred even when unlocked.</p>
<p>Unless the flag <i>--inhibited</i> is set, the command will not be run when a keyboard shortcuts inhibitor is active for the currently focused window. Such inhibitors are usually requested by remote desktop and virtualization software to enable the user to send keyboard shortcuts to the remote or virtual session. The <i>--inhibited</i> flag allows one to define bindings which will be exempt from pass-through to such software. The same preference logic as for <i>--locked</i> applies.</p>
<p>Unless the flag <i>--no-repeat</i> is set, the command will be run repeatedly when the key is held, according to the repeat settings specified in the input configuration.</p>
<p>Bindings to keysyms are layout-dependent. This can be changed with the <i>--to-code</i> flag. In this case, the keysyms will be translated into the corresponding keycodes in the first configured layout.</p>
<p>Mouse bindings operate on the container under the cursor instead of the container that has focus. Mouse buttons can either be specified in the form <i>button[1-9]</i> or by using the name of the event code (ex <i>BTN_LEFT</i> or <i>BTN_RIGHT</i>). For the former option, the buttons will be mapped to their values in X11 (1=left, 2=middle, 3=right, 4=scroll up, 5=scroll down, 6=scroll left, 7=scroll right, 8=back, 9=forward). For the latter option, you can find the event names using <i>libinput debug-events</i>.</p>
<p>The priority for matching bindings is as follows: input device, group, and locked state.</p>
<p><i>--whole-window</i>, <i>--border</i>, and <i>--exclude-titlebar</i> are mouse-only options which affect the region in which the mouse bindings can be triggered. By default, mouse bindings are only triggered when over the title bar. With the <i>--border</i> option, the border of the window will be included in this region. With the <i>--whole-window</i> option, the cursor can be anywhere over a window including the title, border, and content. <i>--exclude-titlebar</i> can be used in conjunction with any other option to specify that the titlebar should be excluded from the region of consideration.</p>
<p>If <i>--whole-window</i> is given, the command can be triggered when the cursor is over an empty workspace. Using a mouse binding over a layer surface's exclusive region is not currently possible.</p>
<p>Example:</p> <pre>		# Execute firefox when alt, shift, and f are pressed together
		bindsym Mod1+Shift+f exec firefox</pre> 
<p><b>bindcode</b> [--whole-window] [--border] [--exclude-titlebar] [--release] [--locked] [--input-device=&lt;device&gt;] [--no-warn] [--no-repeat] [--inhibited] [Group&lt;1-4&gt;+]&lt;code&gt; &lt;command&gt; is also available for binding with key/button codes instead of key/button names.</p>
<p><b>bindswitch</b> [--locked] [--no-warn] [--reload] &lt;switch&gt;:&lt;state&gt; &lt;command&gt;</p>
<p>Binds &lt;switch&gt; to execute the sway command <i>command</i> on state changes. Supported switches are <i>lid</i> (laptop lid), <i>tablet</i> (tablet mode) and <i>keypad_slide</i> (whether the device keypad is exposed or not) switches. Valid values for <i>state</i> are <i>on</i>, <i>off</i> and <i>toggle</i>. These switches are on when the device lid is shut, when tablet mode is active and when the keypad is exposed respectively. <i>toggle</i> is also supported to run a command both when the switch is toggled on or off.</p><p>Unless the flag <i>--locked</i> is set, the command will not be run when a screen locking program is active. If there is a matching binding with and without <i>--locked</i>, the one with will be preferred when locked and the one without will be preferred when unlocked.</p>
<p>If the <i>--reload</i> flag is given, the binding will also be executed when the config is reloaded. <i>toggle</i> bindings will not be executed on reload. The <i>--locked</i> flag will operate as normal so if the config is reloaded while locked and <i>--locked</i> is not given, the binding will not be executed.</p>
<p>By default, if you overwrite a binding, swaynag will give you a warning. To silence this, use the <i>--no-warn</i> flag.</p>
<p>Example:</p> <pre>		# Show the virtual keyboard when tablet mode is entered.
		bindswitch tablet:on busctl call --user sm.puri.OSK0 /sm/puri/OSK0 sm.puri.OSK0 SetVisible b true
		# Log a message when the laptop lid is opened or closed.
		bindswitch lid:toggle exec echo &quot;Lid moved&quot;</pre> <p><b>bindgesture</b> [--exact] [--input-device=&lt;device&gt;] [--no-warn] &lt;gesture&gt;[:&lt;fingers&gt;][:directions] &lt;command&gt;</p>
<p>Binds <i>gesture</i> to execute the sway command <i>command</i> when detected. Currently supports the <i>hold</i>, <i>pinch</i> or <i>swipe</i> gesture. Optionally can be limited to bind to a certain number of <i>fingers</i> or, for a <i>pinch</i> or <i>swipe</i> gesture, to certain <i>directions</i>.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>type</b></td> <td><b>fingers</b></td> <td><b>direction</b></td> </tr> <tr> <td>hold</td> <td style="text-align: center;">1 - 5</td> <td>none</td> </tr> <tr> <td>swipe</td> <td style="text-align: center;">3 - 5</td> <td>up, down, left, right</td> </tr> <tr> <td>pinch</td> <td style="text-align: center;">2 - 5</td> <td>all above + inward, outward, clockwise, counterclockwise</td> </tr>
</table>

<p>The <i>fingers</i> can be limited to any sensible number or left empty to accept any finger counts. Valid directions are <i>up</i>, <i>down</i>, <i>left</i> and <i>right</i>, as well as <i>inward</i>, <i>outward</i>, <i>clockwise</i>, <i>counterclockwise</i> for the <i>pinch</i> gesture. Multiple directions can be combined by a plus.</p><p>If a <i>input-device</i> is given, the binding will only be executed for that input device and will be executed instead of any binding that is generic to all devices. By default, if you overwrite a binding, swaynag will give you a warning. To silence this, use the <i>--no-warn</i> flag.</p>
<p>The <i>--exact</i> flag can be used to ensure a binding only matches when exactly all specified directions are matched and nothing more. If there is matching binding with <i>--exact</i>, it will be preferred.</p>
<p>The priority for matching bindings is as follows: input device, then exact matches followed by matches with the highest number of matching directions.</p>
<p>Gestures executed while the pointer is above a bar are not handled by sway. See the respective documentation, e.g. <b>bindgesture</b> in <b>sway-bar</b>(5).</p>
<p>Example:</p> <pre>		# Allow switching between workspaces with left and right swipes
		bindgesture swipe:right workspace prev
		bindgesture swipe:left workspace next
		# Allow container movements by pinching them
		bindgesture pinch:inward+up move up
		bindgesture pinch:inward+down move down
		bindgesture pinch:inward+left move left
		bindgesture pinch:inward+right move right
</pre> <p><b>client.background</b> &lt;color&gt;</p>
<p>This command is ignored and is only present for i3 compatibility.</p>
<p><b>client.&lt;class&gt;</b> &lt;border&gt; &lt;background&gt; &lt;text&gt; [&lt;indicator&gt; [&lt;child_border&gt;]]</p>
<p>Configures the color of window borders and title bars. The first three colors are required. When omitted <i>indicator</i> will use a sane default and <i>child_border</i> will use the color set for <i>background</i>. Colors may be specified in hex, either as <i>#RRGGBB</i> or <i>#RRGGBBAA</i>.</p><p>The available classes are:</p>
<p><b>client.focused</b></p>
<p>The window that has focus.</p>
<p><b>client.focused_inactive</b></p>
<p>The most recently focused window within a container which is not focused.</p>
<p><b>client.focused_tab_title</b></p>
<p>A window that has focused descendant container. Tab or stack container title that is the parent of the focused container but is not directly focused. Defaults to focused_inactive if not specified and does not use the indicator and child_border colors.</p>
<p><b>client.placeholder</b></p>
<p>Ignored (present for i3 compatibility).</p>
<p><b>client.unfocused</b></p>
<p>A window that does not have focus.</p>
<p><b>client.urgent</b></p>
<p>A window with an urgency hint. <b>Note</b>: Native Wayland windows do not support urgency. Urgency only works for Xwayland windows.</p>
<p>The meaning of each color is:</p>
<p><i>border</i></p>
<p>The border around the title bar.</p>
<p><i>background</i></p>
<p>The background of the title bar.</p>
<p><i>text</i></p>
<p>The text color of the title bar.</p>
<p><i>indicator</i></p>
<p>The color used to indicate where a new window will open. In a tiled container, this would paint the right border of the current window if a new window would be opened to the right.</p>
<p><i>child_border</i></p>
<p>The border around the window itself.</p> <p>The default colors are:</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>class</b></td> <td><i>border</i></td> <td><i>background</i></td> <td><i>text</i></td> <td><i>indicator</i></td> <td><i>child_border</i></td> </tr> <tr> <td><b>background</b></td> <td>n/a</td> <td>#ffffff</td> <td>n/a</td> <td>n/a</td> <td>n/a</td> </tr> <tr> <td><b>focused</b></td> <td>#4c7899</td> <td>#285577</td> <td>#ffffff</td> <td>#2e9ef4</td> <td>#285577</td> </tr> <tr> <td><b>focused_inactive</b></td> <td>#333333</td> <td>#5f676a</td> <td>#ffffff</td> <td>#484e50</td> <td>#5f676a</td> </tr> <tr> <td><b>focused_tab_title</b></td> <td>#333333</td> <td>#5f676a</td> <td>#ffffff</td> <td>n/a</td> <td>n/a</td> </tr> <tr> <td><b>unfocused</b></td> <td>#333333</td> <td>#222222</td> <td>#888888</td> <td>#292d2e</td> <td>#222222</td> </tr> <tr> <td><b>urgent</b></td> <td>#2f343a</td> <td>#900000</td> <td>#ffffff</td> <td>#900000</td> <td>#900000</td> </tr> <tr> <td><b>placeholder</b></td> <td>#000000</td> <td>#0c0c0c</td> <td>#ffffff</td> <td>#000000</td> <td>#0c0c0c</td> </tr>
</table>

<p><b>default_border</b> normal|none|pixel [&lt;n&gt;]</p>
<p>Set default border style for new tiled windows. Config reload won't affect existing windows, only newly created ones after the reload.</p>
<p><b>default_floating_border</b> normal|none|pixel [&lt;n&gt;]</p>
<p>Set default border style for new floating windows. This only applies to windows that are spawned in floating mode, not windows that become floating afterwards.</p>
<p><b>exec</b> &lt;shell command&gt;</p>
<p>Executes <i>shell command</i> with sh.</p>
<p><b>exec_always</b> &lt;shell command&gt;</p>
<p>Like <b>exec</b>, but the shell command will be executed <i>again</i> after <b>reload</b>.</p>
<p><b>floating_maximum_size</b> &lt;width&gt; x &lt;height&gt;</p>
<p>Specifies the maximum size of floating windows. -1 x -1 removes the upper limit. The default is 0 x 0, which will use the width and height of the entire output layout as the maximums</p>
<p><b>floating_minimum_size</b> &lt;width&gt; x &lt;height&gt;</p>
<p>Specifies the minimum size of floating windows. The default is 75 x 50.</p>
<p><b>floating_modifier</b> &lt;modifier&gt; [normal|inverse]</p>
<p>When the <i>modifier</i> key is held down, you may hold left click to move windows, and right click to resize them. Setting <i>modifier</i> to <i>none</i> disables this feature. If <i>inverse</i> is specified, left click is used for resizing and right click for moving.</p>
<p><b>focus_follows_mouse</b> yes|no|always</p>
<p>If set to <i>yes</i>, moving your mouse over a window will focus that window. If set to <i>always</i>, the window under the cursor will always be focused, even after switching between workspaces.</p>
<p><b>focus_on_window_activation</b> smart|urgent|focus|none</p>
<p>This option determines what to do when a client requests window activation. If set to <i>urgent</i>, the urgent state will be set for that window. If set to <i>focus</i>, the window will become focused. If set to <i>smart</i>, the window will become focused only if it is already visible, otherwise the urgent state will be set. Default is <i>urgent</i>.</p>
<p><b>focus_wrapping</b> yes|no|force|workspace</p>
<p>This option determines what to do when attempting to focus over the edge of a container. If set to <i>no</i>, the focused container will retain focus, if there are no other containers in the direction. If set to <i>yes</i>, focus will be wrapped to the opposite edge of the container, if there are no other containers in the direction. If set to <i>force</i>, focus will be wrapped to the opposite edge of the container, even if there are other containers in the direction. If set to <i>workspace</i>, focus will wrap like in the <i>yes</i> case and additionally wrap when moving outside of workspaces boundaries. Default is <i>yes</i>.</p>
<p><b>font</b> [pango:]&lt;font&gt;</p>
<p>Sets font to use for the title bars. To enable support for pango markup, preface the font name with <i>pango:</i>. For example, <i>monospace 10</i> is the default font. To enable support for pango markup, <i>pango:monospace 10</i> should be used instead. Regardless of whether pango markup is enabled, <i>font</i> should be specified as a pango font description. For more information on pango font descriptions, see https://docs.gtk.org/Pango/type_func.FontDescription.from_string.html#description</p>
<p><b>force_display_urgency_hint</b> &lt;timeout&gt; [ms]</p>
<p>If an application on another workspace sets an urgency hint, switching to this workspace may lead to immediate focus of the application, which also means the window decoration color would be immediately reset to <b>client.focused</b>. This may make it unnecessarily hard to tell which window originally raised the event. This option allows one to set a <i>timeout</i> in ms to delay the urgency hint reset.</p>
<p><b>titlebar_border_thickness</b> &lt;thickness&gt;</p>
<p>Thickness of the titlebar border in pixels</p>
<p><b>titlebar_padding</b> &lt;horizontal&gt; [&lt;vertical&gt;]</p>
<p>Padding of the text in the titlebar. <i>horizontal</i> value affects horizontal padding of the text while <i>vertical</i> value affects vertical padding (space above and below text). Padding includes titlebar borders so their value should be greater than titlebar_border_thickness. If <i>vertical</i> value is not specified it is set to the <i>horizontal</i> value.</p>
<p><b>for_window</b> &lt;criteria&gt; &lt;command&gt;</p>
<p>Whenever a window that matches <i>criteria</i> appears, run list of commands. See <b>CRITERIA</b> for more details.</p>
<p><b>gaps</b> inner|outer|horizontal|vertical|top|right|bottom|left &lt;amount&gt;</p>
<p>Sets default <i>amount</i> pixels of <i>inner</i> or <i>outer</i> gap, where the inner affects spacing around each window and outer affects the spacing around each workspace. Outer gaps are in addition to inner gaps. To reduce or remove outer gaps, outer gaps can be set to a negative value. <i>outer</i> gaps can also be specified per side with <i>top</i>, <i>right</i>, <i>bottom</i>, and <i>left</i> or per direction with <i>horizontal</i> and <i>vertical</i>.</p><p>This affects new workspaces only, and is used when the workspace doesn't have its own gaps settings (see: workspace &lt;ws&gt; gaps ...).</p> <p><b>hide_edge_borders</b> [--i3] none|vertical|horizontal|both|smart|smart_no_gaps</p>
<p>Hides window borders adjacent to the screen edges. Default is <i>none</i>. The <i>--i3</i> option enables i3-compatible behavior to hide the title bar on tabbed and stacked containers with one child. The <i>smart</i>|<i>smart_no_gaps</i> options are equivalent to setting <i>smart_borders</i> smart|no_gaps and <i>hide_edge_borders</i> none.</p>
<p><b>input</b> &lt;input_device&gt; &lt;input-subcommands...&gt;</p>
<p>For details on input subcommands, see <b>sway-input</b>(5).</p><p>* may be used in lieu of a specific device name to configure all input devices. A list of input device names may be obtained via <b>swaymsg -t</b> <b>get_inputs</b>.</p> <p><b>seat</b> &lt;seat&gt; &lt;seat-subcommands...&gt;</p>
<p>For details on seat subcommands, see <b>sway-input</b>(5).</p>
<p><b>kill</b></p>
<p>Kills (closes) the currently focused container and all of its children.</p>
<p><b>smart_borders</b> on|no_gaps|off</p>
<p>If smart_borders are <i>on</i>, borders will only be enabled if the workspace has more than one visible child. If smart_borders is set to <i>no_gaps</i>, borders will only be enabled if the workspace has more than one visible child and gaps equal to zero.</p>
<p><b>smart_gaps</b> on|off|toggle|inverse_outer</p>
<p>If smart_gaps are <i>on</i> gaps will only be enabled if a workspace has more than one child. If smart_gaps are <i>inverse_outer</i> outer gaps will only be enabled if a workspace has exactly one child.</p>
<p><b>mark</b> --add|--replace [--toggle] &lt;identifier&gt;</p>
<p>Marks are arbitrary labels that can be used to identify certain windows and then jump to them at a later time. Each <i>identifier</i> can only be set on a single window at a time since they act as a unique identifier. By default, <b>mark</b> sets <i>identifier</i> as the only mark on a window. <i>--add</i> will instead add <i>identifier</i> to the list of current marks for that window. If <i>--toggle</i> is specified mark will remove <i>identifier</i> if it is already marked.</p>
<p><b>mode</b> &lt;mode&gt;</p>
<p>Switches to the specified mode. The default mode is <i>default</i>.</p>
<p><b>mode</b> [--pango_markup] &lt;mode&gt; &lt;mode-subcommands...&gt;</p>
<p>The only valid <i>mode-subcommands...</i> are <b>bindsym</b>, <b>bindcode</b>, <b>bindswitch</b>, and <b>set</b>. If <i>--pango_markup</i> is given, then <i>mode</i> will be interpreted as pango markup.</p>
<p><b>mouse_warping</b> output|container|none</p>
<p>If <i>output</i> is specified, the mouse will be moved to new outputs as you move focus between them. If <i>container</i> is specified, the mouse will be moved to the middle of the container on switch. Default is <i>output</i>.</p>
<p><b>no_focus</b> &lt;criteria&gt;</p>
<p>Prevents windows matching &lt;criteria&gt; from being focused automatically when they're created. This has no effect on the first window in a workspace.</p>
<p><b>output</b> &lt;output_name&gt; &lt;output-subcommands...&gt;</p>
<p>For details on output subcommands, see <b>sway-output</b>(5).</p><p>* may be used in lieu of a specific output name to configure all outputs. A list of output names may be obtained via <b>swaymsg -t get_outputs</b>.</p> <p><b>popup_during_fullscreen</b> smart|ignore|leave_fullscreen</p>
<p>Determines what to do when a fullscreen window opens a dialog. If <i>smart</i> (the default), the dialog will be displayed. If <i>ignore</i>, the dialog will not be rendered. If <i>leave_fullscreen</i>, the window will exit fullscreen mode and the dialog will be rendered.</p>
<p><b>primary_selection</b> enabled|disabled</p>
<p>Enable or disable the primary selection clipboard. May only be configured at launch. Default is <i>enabled</i>.</p>
<p><b>set</b> $&lt;name&gt; &lt;value&gt;</p>
<p>Sets variable $<i>name</i> to <i>value</i>. You can use the new variable in the arguments of future commands. When the variable is used, it can be escaped with an additional $ (ie $$<i>name</i>) to have the replacement happen at run time instead of when reading the config. However, it does not always make sense for the variable to be replaced at run time since some arguments do need to be known at config time.</p>
<p><b>show_marks</b> yes|no</p>
<p>If <b>show_marks</b> is yes, marks will be displayed in the window borders. Any mark that starts with an underscore will not be drawn even if <b>show_marks</b> is yes. The default is <i>yes</i>.</p>
<p><b>opacity</b> [set|plus|minus] &lt;value&gt;</p>
<p>Adjusts the opacity of the window between 0 (completely transparent) and 1 (completely opaque). If the operation is omitted, <i>set</i> will be used.</p>
<p><b>tiling_drag</b> enable|disable|toggle</p>
<p>Sets whether or not tiling containers can be dragged with the mouse. If <i>enabled</i> (default), the <i>floating_mod</i> can be used to drag tiling, as well as floating, containers. Using the left mouse button on title bars without the <i>floating_mod</i> will also allow the container to be dragged. <i>toggle</i> should not be used in the config file.</p>
<p><b>tiling_drag_threshold</b> &lt;threshold&gt;</p>
<p>Sets the threshold that must be exceeded for a container to be dragged by its titlebar. This has no effect if <i>floating_mod</i> is used or if <i>tiling_drag</i> is set to <i>disable</i>. Once the threshold has been exceeded once, the drag starts and the cursor can come back inside the threshold without stopping the drag. <i>threshold</i> is multiplied by the scale of the output that the cursor on. The default is 9.</p>
<p><b>title_align</b> left|center|right</p>
<p>Sets the title alignment. If <i>right</i> is selected and <i>show_marks</i> is set to <i>yes</i>, the marks will be shown on the <i>left</i> side instead of the <i>right</i> side.</p>
<p><b>unbindswitch</b> &lt;switch&gt;:&lt;state&gt;</p>
<p>Removes a binding for when &lt;switch&gt; changes to &lt;state&gt;.</p>
<p><b>unbindgesture</b> [--exact] [--input-device=&lt;device&gt;] &lt;gesture&gt;[:&lt;fingers&gt;][:directions]</p>
<p>Removes a binding for the specified <i>gesture</i>, <i>fingers</i> and <i>directions</i> combination.</p>
<p><b>unbindsym</b> [--whole-window] [--border] [--exclude-titlebar] [--release] [--locked] [--to-code] [--input-device=&lt;device&gt;] &lt;key combo&gt;</p>
<p>Removes the binding for <i>key combo</i> that was previously bound with the given flags. If <i>input-device</i> is given, only the binding for that input device will be unbound.</p><p><b>unbindcode</b> [--whole-window] [--border] [--exclude-titlebar] [--release] [--locked] [--input-device=&lt;device&gt;] &lt;code&gt; is also available for unbinding with key/button codes instead of key/button names.</p> <p><b>unmark</b> [&lt;identifier&gt;]</p>
<p><b>unmark</b> will remove <i>identifier</i> from the list of current marks on a window. If <i>identifier</i> is omitted, all marks are removed.</p>
<p><b>urgent</b> enable|disable|allow|deny</p>
<p>Using <i>enable</i> or <i>disable</i> manually sets or unsets the window's urgent state. Using <i>allow</i> or <i>deny</i> controls the window's ability to set itself as urgent. By default, windows are allowed to set their own urgency.</p>
<p><b>workspace</b> [--no-auto-back-and-forth] [number] &lt;[num:]name&gt;</p>
<p>Switches to the specified workspace. The <i>num:</i> portion of the name is optional and will be used for ordering. If <i>num:</i> is not given and <i>name</i> is a number, then it will be also be used for ordering.</p><p>If the <i>no-auto-back-and-forth</i> option is given, then this command will not perform a back-and-forth operation when the workspace is already focused and <i>workspace_auto_back_and_forth</i> is enabled.</p>
<p>If the <i>number</i> keyword is specified and a workspace with the number already exists, then the workspace with the number will be used. If a workspace with the number does not exist, a new workspace will be created with the name <i>name</i>.</p> <p><b>workspace</b> prev|next</p>
<p>Switches to the next workspace on the current output or on the next output if currently on the last workspace.</p>
<p><b>workspace</b> prev_on_output|next_on_output</p>
<p>Switches to the next workspace on the current output.</p>
<p><b>workspace</b> back_and_forth</p>
<p>Switches to the previously focused workspace.</p>
<p><b>workspace</b> &lt;name&gt; gaps inner|outer|horizontal|vertical|top|right|bottom|left &lt;amount&gt;</p>
<p>Specifies that workspace <i>name</i> should have the given gaps settings when it is created.</p><p>This command does not affect existing workspaces. To alter the gaps of an existing workspace, use the <i>gaps</i> command.</p> <p><b>workspace</b> &lt;name&gt; output &lt;outputs...&gt;</p>
<p>Specifies that workspace <i>name</i> should be shown on the specified <i>outputs</i>. Multiple outputs can be listed and the first available will be used. If the workspace gets placed on an output further down the list and an output that is higher on the list becomes available, the workspace will be moved to the higher priority output.</p><p>This command does not affect existing workspaces. To move an existing workspace, use the <i>move</i> command in combination with the <i>workspace</i> criteria (non-empty workspaces only) or <i>workspace</i> command (to switch to the workspace before moving).</p> <p><b>workspace_auto_back_and_forth</b> yes|no</p>
<p>When <i>yes</i>, repeating a workspace switch command will switch back to the prior workspace. For example, if you are currently on workspace 1, switch to workspace 2, then invoke the <b>workspace 2</b> command again, you will be returned to workspace 1. Default is <i>no</i>.</p> <h2>CRITERIA</h2>
<p>A criteria is a string in the form of, for example:</p>
 <pre>[app_id=&quot;some-application&quot; title=&quot;[Rr]egex.*&quot;]</pre> <p>The string contains one or more (space separated) attribute/value pairs. They are used by some commands to choose which windows to execute actions on. All attributes must match for the criteria to match. Criteria is retained across commands separated by a <b>,</b>, but will be reset (and allow for new criteria, if desired) for commands separated by a <b>;</b>.</p>
<p>Criteria may be used with either the <b>for_window</b> or <b>assign</b> commands to specify operations to perform on new windows. A criteria may also be used to perform specific commands (ones that normally act upon one window) on all windows that match that criteria. For example:</p>
<p>Focus on a window with the mark &quot;IRC&quot;:</p>
 <pre>[con_mark=&quot;IRC&quot;] focus</pre> <p>Kill all windows where the title contains &quot;Emacs&quot;:</p>
 <pre>[title=&quot;Emacs&quot;] kill</pre> <p>Several attributes allow regular expressions. These use Perl-compatible regular expressions (PCRE2), which are documented in <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3) and summarized in <b><a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a></b>(3). For example, this moves all windows with titles ending in &quot;sway&quot; or &quot;Sway&quot; to workspace 1:</p>
 <pre>[title=&quot;[Ss]way$&quot;] move workspace 1</pre> <p>You may like to use swaymsg -t get_tree for finding the values of these properties in practice for your applications.</p>
<p>The following attributes may be matched with:</p>
<p><b>all</b></p>
<p>Matches all windows.</p>
<p><b>app_id</b></p>
<p>Compare value against the app id. Can be a regular expression. If value is __focused__, then the app id must be the same as that of the currently focused window. <i>app_id</i> are specific to Wayland applications.</p>
<p><b>class</b></p>
<p>Compare value against the window class. Can be a regular expression. If value is __focused__, then the window class must be the same as that of the currently focused window. <i>class</i> are specific to X11 applications and require XWayland.</p>
<p><b>con_id</b></p>
<p>Compare against the internal container ID, which you can find via IPC. If value is __focused__, then the id must be the same as that of the currently focused window.</p>
<p><b>con_mark</b></p>
<p>Compare against the window marks. Can be a regular expression.</p>
<p><b>floating</b></p>
<p>Matches floating windows.</p>
<p><b>id</b></p>
<p>Compare value against the X11 window ID. Must be numeric. id is specific to X11 applications and requires XWayland.</p>
<p><b>instance</b></p>
<p>Compare value against the window instance. Can be a regular expression. If value is __focused__, then the window instance must be the same as that of the currently focused window. instance is specific to X11 applications and requires XWayland.</p>
<p><b>pid</b></p>
<p>Compare value against the window's process ID. Must be numeric.</p>
<p><b>shell</b></p>
<p>Compare value against the window shell, such as &quot;xdg_shell&quot; or &quot;xwayland&quot;. Can be a regular expression. If value is __focused__, then the shell must be the same as that of the currently focused window.</p>
<p><b>tag</b></p>
<p>Compare value against the tag. <i>tag</i> is specific to Wayland applications.</p>
<p><b>tiling</b></p>
<p>Matches tiling windows.</p>
<p><b>title</b></p>
<p>Compare against the window title. Can be a regular expression. If value is __focused__, then the window title must be the same as that of the currently focused window.</p>
<p><b>urgent</b></p>
<p>Compares the urgent state of the window. Can be <i>first</i>, <i>last</i>, <i>latest</i>, <i>newest</i>, <i>oldest</i> or <i>recent</i>.</p>
<p><b>window_role</b></p>
<p>Compare against the window role (WM_WINDOW_ROLE). Can be a regular expression. If value is __focused__, then the window role must be the same as that of the currently focused window. window_role is specific to X11 applications and requires XWayland.</p>
<p><b>window_type</b></p>
<p>Compare against the window type (_NET_WM_WINDOW_TYPE). Possible values are normal, dialog, utility, toolbar, splash, menu, dropdown_menu, popup_menu, tooltip and notification. window_type is specific to X11 applications and requires XWayland.</p>
<p><b>workspace</b></p>
<p>Compare against the workspace name for this window. Can be a regular expression. If the value is __focused__, then all the windows on the currently focused workspace matches.</p>
<p><b>sandbox_engine</b></p>
<p>Compare against the associated sandbox engine. Can be a regular expression. If the value is __focused__, then the sandbox engine must be the same as that of the currently focused window.</p>
<p><b>sandbox_app_id</b></p>
<p>Compare against the app ID provided by the associated sandbox engine. Can be a regular expression. If the value is __focused__, then the sandbox app ID must be the same as that of the currently focused window.</p>
<p><b>sandbox_instance_id</b></p>
<p>Compare against the instance ID provided by the associated sandbox engine. Can be a regular expression. If the value is __focused__, then the sandbox instance ID must be the same as that of the currently focused window.</p> <h2>SEE ALSO</h2>
<p><b>sway</b>(1) <b>sway-input</b>(5) <b>sway-output</b>(5) <b>sway-bar</b>(5) <b>sway-ipc</b>(7) <b><a href="/docs/linux/man/3-pcre2pattern/">pcre2pattern</a></b>(3) <b><a href="/docs/linux/man/3-pcre2syntax/">pcre2syntax</a></b>(3)</p>
