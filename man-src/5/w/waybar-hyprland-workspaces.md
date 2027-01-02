---
title: "waybar-hyprland-workspaces(5)"
name: "waybar-hyprland-workspaces"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-hyprland-workspaces/"
description: "waybar – hyprland workspaces module"
---

<p>waybar – hyprland workspaces module</p> <h2>DESCRIPTION</h2>
<p>The <b>workspaces</b> module displays the currently used workspaces in hyprland compositor.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>hyprland/workspaces</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {id} <br/> The format, how information should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the workspace ID and state, the corresponding icon gets selected. See <b>icons</b>.</p>
<p><b>window-rewrite</b>: <br/> typeof: object <br/> Regex rules to map window class to an icon or preferred method of representation for a workspace's window.</p>
<p>Keys are the rules, while the values are the methods of representation. Values may use the placeholders {class} and {title} to use the window's original class and/or title respectively. Rules may specify `class&lt;...&gt;`, `title&lt;...&gt;`, or both in order to fine-tune the matching. You may assign an empty value to a rule to have it ignored from generating any representation in workspaces.
<br/>
This setting is ignored if <b>workspace-taskbar.enable</b> is set to true.</p>
<p><b>window-rewrite-default</b>: <br/> typeof: string <br/> default: &quot;?&quot; <br/> The default method of representation for a workspace's window. This will be used for windows whose classes do not match any of the rules in <b>window-rewrite</b>. <br/> This setting is ignored if <b>workspace-taskbar.enable</b> is set to true.</p>
<p><b>format-window-separator</b>: <br/> typeof: string <br/> default: &quot; &quot; <br/> The separator to be used between windows in a workspace. <br/> This setting is ignored if <b>workspace-taskbar.enable</b> is set to true.</p>
<p><b>workspace-taskbar</b>: <br/> typeof: object <br/> Contains settings for the workspace taskbar, an alternative mode for the workspaces module which displays the window icons as images instead of text.</p> 
<p><b>enable</b>:
<br/>
typeof: bool
<br/>
default: false
<br/>
Enables the workspace taskbar mode.</p><p><b>update-active-window</b>: <br/> typeof: bool <br/> default: false <br/> If true, the active/focused window will have an 'active' class. Could cause higher CPU usage due to more frequent redraws.</p>
<p><b>reverse-direction</b>: <br/> typeof: bool <br/> default: false <br/> If true, the taskbar windows will be added in reverse order (right to left if orientation is horizontal, bottom to top if vertical).</p>
<p><b>active-window-position</b>: <br/> typeof: &quot;none&quot; | &quot;first&quot; | &quot;last&quot; <br/> default: &quot;none&quot; <br/> If set to &quot;first&quot;, the active window will be moved at the beginning of the taskbar. If set to &quot;last&quot;, it will be moved at the end. It will only work if <b>update-active-window</b> is set to true.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {icon} <br/> Format to use for each window in the workspace taskbar. Available placeholders are {icon} and {title}.</p>
<p><b>icon-size</b>: <br/> typeof: int <br/> default: 16 <br/> Size of the icons in the workspace taskbar.</p>
<p><b>icon-theme</b>: <br/> typeof: string | array <br/> default: [] <br/> Icon theme to use for the workspace taskbar. If an array is provided, the first theme that is found for a given icon will be used. If no theme is found (or the array is empty), the default icon theme is used.</p>
<p><b>orientation</b>: <br/> typeof: &quot;horizontal&quot; | &quot;vertical&quot; <br/> default: horizontal <br/> Direction in which the workspace taskbar is displayed.</p>
<p><b>ignore-list</b>: <br/> typeof: array <br/> default: [] <br/> Regex patterns to match against window class or window title. If a window's class OR title matches any of the patterns, it will not be shown.</p>
<p><b>on-click-window</b>: <br/> typeof: string <br/> default: &quot;&quot; <br/> Command to run when a window is clicked. Available placeholders are: <br/> - {address} Hyprland address of the clicked window. <br/> - {button} Pressed button number, see https://api.gtkd.org/gdk.c.types.GdkEventButton.button.html. <br/> See https://github.com/Alexays/Waybar/wiki/Module:-Hyprland#workspace-taskbars-example for a full example.</p> <p><b>show-special</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, special workspaces will be shown.</p>
<p><b>special-visible-only</b>: <br/> typeof: bool <br/> default: false <br/> If this and show-special are to true, special workspaces will be shown only if visible.</p>
<p><b>persistent-only</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, only persistent workspaces will be shown on bar.</p>
<p><b>all-outputs</b>: <br/> typeof: bool <br/> default: false <br/> If set to false workspaces group will be shown only in assigned output. Otherwise, all workspace groups are shown.</p>
<p><b>active-only</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, only the active workspace will be shown.</p>
<p><b>move-to-monitor</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, open the workspace on the current monitor when clicking on a workspace button.</p>
<p>Otherwise, the workspace will open on the monitor where it was previously assigned. Analog to using `focusworkspaceoncurrentmonitor` dispatcher instead of `workspace` in Hyprland.</p>
<p><b>ignore-workspaces</b>: <br/> typeof: array <br/> default: [] <br/> Regexes to match against workspaces names. If there's a match, the workspace will not be shown. This takes precedence over <b>show-special</b>, <b>all-outputs</b>, and <b>active-only</b>.</p>
<p><b>sort-by</b>: <br/> typeof: string <br/> default: &quot;default&quot; <br/> If set to number, workspaces will sort by number.</p>
<p>If set to name, workspaces will sort by name. If set to id, workspaces will sort by id. If set to special-centered, workspaces will sort by default with special workspaces in the center. If none of those, workspaces will sort with default behavior.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{id}</b>: id of workspace assigned by compositor</p>
<p><b>{name}</b>: workspace name assigned by compositor</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p> <h2>ICONS</h2>
<p>Additional to workspace name matching, the following <b>format-icons</b> can be set.</p>

<ul> <li><b>default</b>: Will be shown, when no string match is found and none of the below conditions have defined icons.</li> <li><b>active</b>: Will be shown, when workspace is active</li> <li><b>special</b>: Will be shown on non-active special workspaces</li> <li><b>empty</b>: Will be shown on non-active, non-special empty persistent workspaces</li> <li><b>visible</b>: Will be shown on workspaces that are visible but not active. For example: this is useful if you want your visible workspaces on other monitors to have the same look as active.</li> <li><b>persistent</b>: Will be shown on non-empty persistent workspaces</li>
</ul> <h2>EXAMPLES</h2> <pre>&quot;hyprland/workspaces&quot;: {
	&quot;format&quot;: &quot;{name}: {icon}&quot;,
	&quot;format-icons&quot;: {
		&quot;1&quot;: &quot;&quot;,
		&quot;2&quot;: &quot;&quot;,
		&quot;3&quot;: &quot;&quot;,
		&quot;4&quot;: &quot;&quot;,
		&quot;5&quot;: &quot;&quot;,
		&quot;active&quot;: &quot;&quot;,
		&quot;default&quot;: &quot;&quot;
	},
	&quot;persistent-workspaces&quot;: {
		&quot;*&quot;: 5, // 5 workspaces by default on every monitor
		&quot;HDMI-A-1&quot;: 3 // but only three on HDMI-A-1
	}
}</pre>  <pre>&quot;hyprland/workspaces&quot;: {
	&quot;format&quot;: &quot;{name}: {icon}&quot;,
	&quot;format-icons&quot;: {
		&quot;1&quot;: &quot;&quot;,
		&quot;2&quot;: &quot;&quot;,
		&quot;3&quot;: &quot;&quot;,
		&quot;4&quot;: &quot;&quot;,
		&quot;5&quot;: &quot;&quot;,
		&quot;active&quot;: &quot;&quot;,
		&quot;default&quot;: &quot;&quot;
	},
	&quot;persistent-workspaces&quot;: {
		&quot;*&quot;: [ 2,3,4,5 ], // 2-5 on every monitor
		&quot;HDMI-A-1&quot;: [ 1 ] // but only workspace 1 on HDMI-A-1
	}
}</pre>  <pre>&quot;hyprland/workspaces&quot;: {
	&quot;format&quot;: &quot;{name}n{windows}&quot;,
	&quot;format-window-separator&quot;: &quot;n&quot;,
	&quot;window-rewrite-default&quot;: &quot;&quot;,
	&quot;window-rewrite&quot;: {
		&quot;title&lt;.*youtube.*&gt;&quot;: &quot;&quot;, // Windows whose titles contain &quot;youtube&quot;
		&quot;class&lt;firefox&gt;&quot;: &quot;&quot;, // Windows whose classes are &quot;firefox&quot;
		&quot;class&lt;firefox&gt; title&lt;.*github.*&gt;&quot;: &quot;&quot;, // Windows whose class is &quot;firefox&quot; and title contains &quot;github&quot;. Note that &quot;class&quot; always comes first.
		&quot;foot&quot;: &quot;&quot;, // Windows that contain &quot;foot&quot; in either class or title. For optimization reasons, it will only match against a title if at least one other window explicitly matches against a title.
		&quot;code&quot;: &quot;󰨞&quot;,
		&quot;title&lt;.* - (.*) - VSCodium&gt;&quot;: &quot;codium $1&quot;  // captures part of the window title and formats it into output
	}
}</pre>  <pre>&quot;hyprland/workspaces&quot;: {
	// Formatting omitted for brevity
	&quot;ignore-workspaces&quot;: [
		&quot;(special:)?chrome-sharing-indicator&quot;
	]
}</pre> <h2>Style</h2>
<ul> <li><b>#workspaces</b></li> <li><b>#workspaces button</b></li> <li><b>#workspaces button.active</b></li> <li><b>#workspaces button.empty</b></li> <li><b>#workspaces button.visible</b></li> <li><b>#workspaces button.persistent</b></li> <li><b>#workspaces button.special</b></li> <li><b>#workspaces button.urgent</b></li> <li><b>#workspaces button.hosting-monitor</b> (gets applied if workspace-monitor == waybar-monitor)</li> <li><b>#workspaces .workspace-label</b></li> <li><b>#workspaces .taskbar-window</b> (each window in the taskbar, only if 'workspace-taskbar.enable' is true)</li> <li><b>#workspaces .taskbar-window.active</b> (applied to the focused window, only if 'workspace-taskbar.update-active-window' is true)</li>
</ul>
