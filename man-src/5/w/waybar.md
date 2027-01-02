---
title: "waybar(5)"
name: "waybar"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar/"
description: "waybar – configuration file"
---

<p>waybar – configuration file</p> <h2>DESCRIPTION</h2>
<p>The configuration uses the JSONC file format and is named <b>config</b> or <b>config.jsonc</b>.</p>
<p>Valid locations for this file are:</p>

<ul> <li><b>$XDG_CONFIG_HOME/waybar/</b></li> <li><b>~/.config/waybar/</b></li> <li><b>~/waybar/</b></li> <li><b>/etc/xdg/waybar/</b></li> <li><b>/etc/xdg/waybar/</b></li>
</ul>
<p>A good starting point is the default configuration found at https://github.com/Alexays/Waybar/blob/master/resources/config.jsonc Also, a minimal example configuration can be found at the bottom of this man page.</p>
<p>The visual display elements for waybar use a CSS stylesheet, see <b>waybar-styles(5)</b> for details.</p> <h2>BAR CONFIGURATION</h2>
<p><b>expand-center</b> <br/> typeof: bool <br/> default: false <br/> Enables the modules-center to consume all left over space dynamically.</p>
<p><b>expand-left</b> <br/> typeof: bool <br/> default: false <br/> Enables the modules-left to consume all left over space dynamically.</p>
<p><b>expand-right</b> <br/> typeof: bool <br/> default: false <br/> Enables the modules-left to consume all left over space dynamically.</p>
<p><b>layer</b> <br/> typeof: string <br/> default: bottom <br/> Decide if the bar is displayed in front (<b>top</b>) of the windows or behind (<b>bottom</b>)</p>
<p>them.</p>
<p><b>output</b> <br/> typeof: string|array <br/> Specifies on which screen this bar will be displayed. Exclamation mark(<b>!</b>) can be used to exclude specific output.</p>
<p>Output specification follows sway's and can either be the output port such as &quot;HDMI-A-1&quot; or a string consisting of the make, model, and serial such as &quot;Some Company ABC123 0x00000000&quot;. See <b>sway-output(5)</b> for details. In an array, star '<b>*</b>' can be used at the end to accept all outputs, in case all previous entries are exclusions.</p>
<p><b>position</b> <br/> typeof: string <br/> default: top <br/> Bar position, can be <b>top</b>, <b>bottom</b>, <b>left</b>, <b>right</b>.</p>
<p><b>height</b> <br/> typeof: integer <br/> Height to be used by the bar if possible. Leave blank for a dynamic value.</p>
<p><b>width</b> <br/> typeof: integer <br/> Width to be used by the bar if possible. Leave blank for a dynamic value.</p>
<p><b>modules-left</b> <br/> typeof: array <br/> Modules that will be displayed on the left.</p>
<p><b>modules-center</b> <br/> typeof: array <br/> Modules that will be displayed in the center.</p>
<p><b>modules-right</b> <br/> typeof: array</p>
<p>Modules that will be displayed on the right.</p>
<p><b>margin</b> <br/> typeof: string <br/> Margins value using the CSS format without units.</p>
<p><b>margin-&lt;top|left|bottom|right&gt;</b> <br/> typeof: integer <br/> Margins value without units.</p>
<p><b>no-center</b> <br/> typeof: bool <br/> default: false <br/> Option to disable the center modules fully useful together with expand-*.</p>
<p><b>spacing</b> <br/> typeof: integer <br/> Size of gaps in between the different modules.</p>
<p><b>name</b> <br/> typeof: string <br/> Optional name added as a CSS class, for styling multiple waybars.</p>
<p><b>mode</b> <br/> typeof: string <br/> Selects one of the preconfigured display modes. This is an equivalent of the sway-bar(5) <b>mode</b> command and supports the same values: <b>dock</b>, <b>hide</b>, <b>invisible</b>, <b>overlay</b>. <br/> Note: <b>hide</b> and <b>invisible</b> modes may be not as useful without Sway IPC.</p>
<p><b>start_hidden</b> <br/> typeof: bool <br/> default: <b>false</b> <br/> Option to start the bar hidden.</p>
<p><b>modifier-reset</b> <br/> typeof: string <br/> default: <b>press</b></p>
<p>Defines the timing of modifier key to reset the bar visibility. To reset the visibility of the bar with the press of the modifier key use <b>press</b>. Use <b>release</b> to reset the visibility upon the release of the modifier key and only if no other action happened while the key was pressed. This prevents hiding the bar when the modifier is used to switch a workspace, change binding mode, or start a keybinding.</p>
<p><b>exclusive</b> <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to request an exclusive zone from the compositor. Disable this to allow drawing application windows underneath or on top of the bar.</p>
<p><b>fixed-center</b> <br/> typeof: bool <br/> default: <b>true</b></p>
<p>Prefer fixed center position for the `modules-center` block. The center block will stay in the middle of the bar whenever possible. It can still be pushed around if other blocks need more space. When false, the center block is centered in the space between the left and right block.</p>
<p><b>passthrough</b> <br/> typeof: bool <br/> default: <b>false</b> <br/> Option to pass any pointer events to the window under the bar.</p>
<p>Intended to be used with either <b>top</b> or <b>overlay</b> layers and without exclusive zone.</p>
<p><b>ipc</b> <br/> typeof: bool <br/> default: false <br/> Option to subscribe to the Sway IPC bar configuration and visibility events and control waybar with <b>swaymsg bar</b> commands. <br/> Requires <b>bar_id</b> value from sway configuration to be either passed with the <b>-b</b> command line argument or specified with the <b>id</b> option.</p>
<p><b>id</b> <br/> typeof: string <br/> <b>bar_id</b> for the Sway IPC. Use this if you need to override the value passed with the <b>-b bar_id</b> command line argument for the specific bar instance.</p>
<p><b>include</b> <br/> typeof: string|array <br/> Paths to additional configuration files.</p>
<p>Each file can contain a single object with any of the bar configuration options. In case of duplicate options, the first defined value takes precedence, i.e. including file -&gt; first included file -&gt; etc. Nested includes are permitted, but make sure to avoid circular imports. For a multi-bar config, the include directive affects only current bar configuration object.</p>
<p><b>reload_style_on_change</b> <br/> typeof: bool <br/> default: <b>false</b> <br/> Option to enable reloading the css style if a modification is detected on the style sheet file or any imported css files.</p>
<p><b>on-sigusr1</b> <br/> typeof: string <br/> default: <b>toggle</b> <br/> Action that is performed when receiving SIGUSR1 kill signal. <br/> Possible values: <b>show</b>, <b>hide</b>, <b>toggle</b>, <b>reload</b>, <b>noop</b>. <br/> Default value: <b>toggle</b>.</p>
<p><b>on-sigusr2</b> <br/> typeof: string <br/> default: <b>reload</b> <br/> Action that is performed when receiving SIGUSR2 kill signal. <br/> Possible values: <b>show</b>, <b>hide</b>, <b>toggle</b>, <b>reload</b>, <b>noop</b>. <br/> Default value: <b>reload</b>.</p> <h2>MODULE FORMAT</h2>
<p>You can use PangoMarkupFormat (See https://developer.gnome.org/pango/stable/PangoMarkupFormat.html#PangoMarkupFormat).</p>
<p>e.g.</p>
 <pre>&quot;format&quot;: &quot;&lt;span style=&quot;italic&quot;&gt;{}&lt;/span&gt;&quot;</pre> <h2>MULTIPLE INSTANCES OF A MODULE</h2>
<p>If you want to have a second instance of a module, you can suffix it by a '#' and a custom name. For example, if you want a second battery module, you can add <b>&quot;battery#bat2&quot;</b> to your modules. To configure the newly added module, you then also add a module configuration with the same name.</p>
<p>This could then look something like this <b>(this is an incomplete example)</b>:</p>
 <pre>&quot;modules-right&quot;: [&quot;battery&quot;, &quot;battery#bat2&quot;],
&quot;battery&quot;: {
	&quot;bat&quot;: &quot;BAT1&quot;
},
&quot;battery#bat2&quot;: {
	&quot;bat&quot;: &quot;BAT2&quot;
}</pre> <h2>MINIMAL CONFIGURATION</h2>
<p>A minimal <b>config</b> file could look like this:</p>
 <pre>{
	&quot;layer&quot;: &quot;top&quot;,
	&quot;modules-left&quot;: [&quot;sway/workspaces&quot;, &quot;sway/mode&quot;],
	&quot;modules-center&quot;: [&quot;sway/window&quot;],
	&quot;modules-right&quot;: [&quot;battery&quot;, &quot;clock&quot;],
	&quot;sway/window&quot;: {
		&quot;max-length&quot;: 50
	},
	&quot;battery&quot;: {
		&quot;format&quot;: &quot;{capacity}% {icon}&quot;,
		&quot;format-icons&quot;: [&quot;&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;, &quot;&quot;]
	},
	&quot;clock&quot;: {
		&quot;format-alt&quot;: &quot;{:%a, %d. %b  %H:%M}&quot;
	}
}</pre> <h2>SIGNALS</h2>
<p>Waybar accepts the following signals:</p>
<p><b>SIGUSR1</b></p>
<p>By default toggles the bar visibility (hides if shown, shows if hidden)</p><p><b>SIGUSR2</b></p><p>By default reloads (resets) the bar</p><p><b>SIGINT</b></p><p>Quits the bar</p>
<p>For example, to toggle the bar programmatically, you can invoke `killall -SIGUSR1 waybar`.</p> <h3>User signal configuration</h3>
<p>Config parameters <b>on-sigusr1</b> and <b>on-sigusr2</b> change what happens when bars receive <b>SIGUSR1</b> and <b>SIGUSR2</b> signals.</p>
<p>This means that commands `killall -SIGUSR1 waybar` and `killall -SIGUSR2 waybar` can perform user-configured action.</p>
<p>It also means that if an external script has the PID of the bar then it can perform more complex `show`/`hide`/`reload` logic for each instance of Waybar. One can find the PID e.g. by doing `pgrep -a waybar` which could then match by config name or other parameters.</p> <h3>Kill parameter meanings</h3>
<p><b>show</b> Switches state to visible (per bar). <b>hide</b> Switches state to hidden (per bar). <b>toggle</b> Switches state between visible and hidden (per bar). <b>reload</b> Reloads all waybars of current waybar process (basically equivalent to restarting with updated config which sets initial visibility values). <b>noop</b> Does nothing when the kill signal is received.</p> <h2>MULTI OUTPUT CONFIGURATION</h2> <h3>Limit a configuration to some outputs</h3> <pre>{
	&quot;layer&quot;: &quot;top&quot;,
	&quot;output&quot;: &quot;eDP-1&quot;,
	&quot;modules-left&quot;: [&quot;sway/workspaces&quot;, &quot;sway/mode&quot;],
	...
}
</pre>  <pre>{
	&quot;layer&quot;: &quot;top&quot;,
	&quot;output&quot;: [&quot;eDP-1&quot;, &quot;VGA&quot;],
	&quot;modules-left&quot;: [&quot;sway/workspaces&quot;, &quot;sway/mode&quot;],
	...
}
</pre> <h3>Configuration of multiple outputs</h3>
<p>Don't specify an output to create multiple bars on the same screen.</p>
 <pre>[{
	&quot;layer&quot;: &quot;top&quot;,
	&quot;output&quot;: &quot;eDP-1&quot;,
	&quot;modules-left&quot;: [&quot;sway/workspaces&quot;, &quot;sway/mode&quot;],
	...
}, {
	&quot;layer&quot;: &quot;top&quot;,
	&quot;output&quot;: &quot;VGA&quot;,
	&quot;modules-right&quot;: [&quot;clock&quot;],
	...
}]
</pre> <h3>Rotating modules</h3>
<p>When positioning Waybar on the left or right side of the screen, sometimes it's useful to be able to rotate the contents of a module so the text runs vertically. This can be done using the &quot;rotate&quot; property of the module. Example:</p>
 <pre>{
	&quot;clock&quot;: {
		&quot;rotate&quot;: 90
	}
}</pre> <p>Valid options for the &quot;rotate&quot; property are: 0, 90, 180, and 270.</p> <h3>Swapping icon and label</h3>
<p>If a module displays both a label and an icon, it might be desirable to swap them (for instance, for panels on the left or right of the screen, or for user adopting a right-to-left script). This can be achieved with the &quot;swap-icon-label&quot; property, taking a boolean. Example:</p> <pre>{
	&quot;sway/window&quot;: {
		&quot;swap-icon-label&quot;: true
	}
}</pre> <h3>Grouping modules</h3>
<p>Module groups allow stacking modules in any direction. By default, when the bar is positioned on the top or bottom of the screen, modules in a group are stacked vertically. Likewise, when positioned on the left or right, modules in a group are stacked horizontally. This can be changed with the &quot;orientation&quot; property.</p>
<p>A module group is defined by specifying a module named &quot;group/some-group-name&quot;. The group must also be configured with a list of contained modules. Example:</p>
 <pre>{
	&quot;modules-right&quot;: [&quot;group/hardware&quot;, &quot;clock&quot;],
	&quot;group/hardware&quot;: {
		&quot;orientation&quot;: &quot;vertical&quot;,
		&quot;modules&quot;: [
			&quot;cpu&quot;,
			&quot;memory&quot;,
			&quot;battery&quot;
		]
	},
	...
}</pre> <p>Valid options for the (optional) &quot;orientation&quot; property are: &quot;horizontal&quot;, &quot;vertical&quot;, &quot;inherit&quot;, and &quot;orthogonal&quot; (default).</p> <h3>Group Drawers</h3>
<p>A group may hide all but one element, showing them only on mouse hover. In order to configure this, you can use the `drawer` property, whose value is an object with the following properties:</p>
<p><b>transition-duration</b>: <br/> typeof: integer <br/> default: 500 <br/> Defines the duration of the transition animation in milliseconds.</p>
<p><b>children-class</b>: <br/> typeof: string <br/> default: &quot;hidden&quot; <br/> Defines the CSS class to be applied to the hidden elements.</p>
<p><b>click-to-reveal</b>: <br/> typeof: bool <br/> default: false <br/> Whether left click should reveal the content rather than mouse over. Note that grouped modules may still process their own on-click events.</p>
<p><b>transition-left-to-right</b>: <br/> typeof: bool <br/> default: true <br/> Defines the direction of the transition animation. If true, the hidden elements will slide from left to right. If false, they will slide from right to left.</p>
<p>When the bar is vertical, it reads as top-to-bottom.</p>
 <pre>&quot;group/power&quot;: {
    &quot;orientation&quot;: &quot;inherit&quot;,
    &quot;drawer&quot;: {
        &quot;transition-duration&quot;: 500,
        &quot;children-class&quot;: &quot;not-power&quot;,
        &quot;transition-left-to-right&quot;: false,
    },
    &quot;modules&quot;: [
        &quot;custom/power&quot;, // First element is the &quot;group leader&quot; and won't ever be hidden
        &quot;custom/quit&quot;,
        &quot;custom/lock&quot;,
        &quot;custom/reboot&quot;,
    ]
},</pre> <h2>SUPPORTED MODULES</h2>
<ul> <li><b>waybar-backlight(5)</b></li> <li><b>waybar-battery(5)</b></li> <li><b>waybar-bluetooth(5)</b></li> <li><b>waybar-cava(5)</b></li> <li><b>waybar-clock(5)</b></li> <li><b>waybar-cpu(5)</b></li> <li><b>waybar-custom(5)</b></li> <li><b>waybar-disk(5)</b></li> <li><b>waybar-dwl-tags(5)</b></li> <li><b>waybar-dwl-window(5)</b></li> <li><b>waybar-gamemode(5)</b></li> <li><b>waybar-hyprland-language(5)</b></li> <li><b>waybar-hyprland-submap(5)</b></li> <li><b>waybar-hyprland-window(5)</b></li> <li><b>waybar-hyprland-workspaces(5)</b></li> <li><b>waybar-niri-language(5)</b></li> <li><b>waybar-niri-window(5)</b></li> <li><b>waybar-niri-workspaces(5)</b></li> <li><b>waybar-idle-inhibitor(5)</b></li> <li><b>waybar-image(5)</b></li> <li><b>waybar-inhibitor(5)</b></li> <li><b>waybar-jack(5)</b></li> <li><b>waybar-keyboard-state(5)</b></li> <li><b>waybar-memory(5)</b></li> <li><b>waybar-mpd(5)</b></li> <li><b>waybar-mpris(5)</b></li> <li><b>waybar-network(5)</b></li> <li><b>waybar-pulseaudio(5)</b></li> <li><b>waybar-river-layout(5)</b></li> <li><b>waybar-river-mode(5)</b></li> <li><b>waybar-river-tags(5)</b></li> <li><b>waybar-river-window(5)</b></li> <li><b>waybar-sndio(5)</b></li> <li><b>waybar-states(5)</b></li> <li><b>waybar-sway-language(5)</b></li> <li><b>waybar-sway-mode(5)</b></li> <li><b>waybar-sway-scratchpad(5)</b></li> <li><b>waybar-sway-window(5)</b></li> <li><b>waybar-sway-workspaces(5)</b></li> <li><b>waybar-temperature(5)</b></li> <li><b>waybar-tray(5)</b></li> <li><b>waybar-upower(5)</b></li> <li><b>waybar-wireplumber(5)</b></li> <li><b>waybar-wlr-taskbar(5)</b></li> <li><b>waybar-wlr-workspaces(5)</b></li>
</ul> <h2>SEE ALSO</h2>
<p><b>sway-output(5)</b> <b>waybar-styles(5)</b></p>
