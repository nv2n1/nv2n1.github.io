---
title: "waybar-sway-workspaces(5)"
name: "waybar-sway-workspaces"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-sway-workspaces/"
description: "waybar – sway workspaces module"
---

<p>waybar – sway workspaces module</p> <h2>DESCRIPTION</h2>
<p>The <b>workspaces</b> module displays the currently used workspaces in Sway.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>sway/workspaces</b></p>
<p><b>all-outputs</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, workspaces will only be shown on the output they are on. If set to true all workspaces will be shown on every output.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {value} <br/> The format, how information should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the workspace name and state, the corresponding icon gets selected. See <b>icons</b>.</p>
<p><b>disable-scroll</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, you can scroll to cycle through workspaces. If set to true this behaviour is disabled.</p>
<p><b>reverse-scroll</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, scrolling up will switch to the previous workspace and scrolling down will switch to the next workspace. If set to true, the behavior will be reversed.</p>
<p><b>disable-click</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, you can click to change workspace. If set to true this behaviour is disabled.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>disable-scroll-wraparound</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, scrolling on the workspace indicator will wrap around to the first workspace when reading the end, and vice versa. If set to true this behavior is disabled.</p>
<p><b>enable-bar-scroll</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, you can't scroll to cycle throughout workspaces from the entire bar. If set to true this behaviour is enabled.</p>
<p><b>disable-markup</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, button label will escape pango markup.</p>
<p><b>current-only</b>: <br/> typeof: bool <br/> default: false <br/> If set to true. Only focused workspaces will be shown.</p>
<p><b>persistent-workspaces</b>: <br/> typeof: json (see below) <br/> default: empty <br/> Lists workspaces that should always be shown, even when non-existent</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>disable-auto-back-and-forth</b>: <br/> typeof: bool <br/> Whether to disable <b>workspace_auto_back_and_forth</b> when clicking on workspaces. If this is set to <b>true</b>, clicking on a workspace you are already on won't do anything, even if <b>workspace_auto_back_and_forth</b> is enabled in the Sway configuration.</p>
<p><b>alphabetical_sort</b>: <br/> typeof: bool <br/> Whether to sort workspaces alphabetically. Please note this can make &quot;swaymsg workspace prev/next&quot; move to workspaces inconsistent with the ordering shown in Waybar.</p>
<p>warp-on-scroll: <br/> typeof: bool <br/> default: true <br/> If set to false, you can scroll to cycle through workspaces without mouse warping being enabled. If set to true this behaviour is disabled.</p>
<p><b>window-rewrite</b>: <br/> typeof: object <br/> Regex rules to map window class to an icon or preferred method of representation for a workspace's window.</p>
<p>Keys are the rules, while the values are the methods of representation. Rules may specify `class&lt;...&gt;`, `title&lt;...&gt;`, or both in order to fine-tune the matching. You may assign an empty value to a rule to have it ignored from generating any representation in workspaces. For Wayland windows `class` is matched against the `app_id`, and for X11 windows against the `class` property.</p>
<p><b>window-rewrite-default</b>:</p>
<p>typeof: string
<br/>
default: &quot;?&quot;
<br/>
The default method of representation for a workspace's window. This will be used for windows whose classes do not match any of the rules in <b>window-rewrite</b>.</p>
<p><b>format-window-separator</b>: <br/> typeof: string <br/> default: &quot; &quot; <br/> The separator to be used between windows in a workspace.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{value}</b>: Name of the workspace, as defined by sway.</p>
<p><b>{name}</b>: Number stripped from workspace value.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p>
<p><b>{index}</b>: Index of the workspace.</p>
<p><b>{output}</b>: Output where the workspace is located.</p>
<p><b>{windows}</b>: Result from window-rewrite</p> <h2>ICONS</h2>
<p>Additional to workspace name matching, the following <b>format-icons</b> can be set.</p>

<ul> <li><b>default</b>: Will be shown, when no string matches are found.</li> <li><b>urgent</b>: Will be shown, when workspace is flagged as urgent</li> <li><b>focused</b>: Will be shown, when workspace is focused</li> <li><b>persistent</b>: Will be shown, when workspace is persistent.</li> <li><b>high-priority-named</b>: Icons by names will be shown always for those workspaces, independent by state.</li>
</ul> <h2>PERSISTENT WORKSPACES</h2>
<p>Each entry of <b>persistent_workspace</b> names a workspace that should always be shown. Associated with that value is a list of outputs indicating <b>where</b> the workspace should be shown, an empty list denoting all outputs.</p>
 <pre>&quot;sway/workspaces&quot;: {
	&quot;persistent-workspaces&quot;: {
		&quot;3&quot;: [], // Always show a workspace with name '3', on all outputs if it does not exist
		&quot;4&quot;: [&quot;eDP-1&quot;], // Always show a workspace with name '4', on output 'eDP-1' if it does not exist
		&quot;5&quot;: [&quot;eDP-1&quot;, &quot;DP-2&quot;] // Always show a workspace with name '5', on outputs 'eDP-1' and 'DP-2' if it does not exist
	}
}</pre> <p>n.b.: the list of outputs can be obtained from command line using <b>swaymsg -t get_outputs</b></p> <h2>EXAMPLES</h2> <pre>&quot;sway/workspaces&quot;: {
	&quot;disable-scroll&quot;: true,
	&quot;all-outputs&quot;: true,
	&quot;format&quot;: &quot;{name}: {icon}&quot;,
	&quot;format-icons&quot;: {
		&quot;1&quot;: &quot;&quot;,
		&quot;2&quot;: &quot;&quot;,
		&quot;3&quot;: &quot;&quot;,
		&quot;4&quot;: &quot;&quot;,
		&quot;5&quot;: &quot;&quot;,
		&quot;high-priority-named&quot;: [ &quot;1&quot;, &quot;2&quot; ],
		&quot;urgent&quot;: &quot;&quot;,
		&quot;focused&quot;: &quot;&quot;,
		&quot;default&quot;: &quot;&quot;
	}
}</pre>  <pre>&quot;sway/workspaces&quot;: {
  &quot;format&quot;: &quot;&lt;span size='larger'&gt;{name}&lt;/span&gt; {windows}&quot;,
  &quot;format-window-separator&quot;: &quot; | &quot;,
  &quot;window-rewrite-default&quot;: &quot;{name}&quot;,
  &quot;window-rewrite&quot;: {
    &quot;class&lt;firefox&gt;&quot;: &quot;&quot;,
    &quot;class&lt;kitty&gt;&quot;: &quot;k&quot;,
	&quot;title&lt;.* - (.*) - VSCodium&gt;&quot;: &quot;codium $1&quot;  // captures part of the window title and formats it into output
  }
}</pre> <h2>Style</h2>
<ul> <li><b>#workspaces button</b></li> <li><b>#workspaces button.visible</b></li> <li><b>#workspaces button.focused</b></li> <li><b>#workspaces button.urgent</b></li> <li><b>#workspaces button.persistent</b></li> <li><b>#workspaces button.empty</b></li> <li><b>#workspaces button.current_output</b></li> <li><b>#workspaces button#sway-workspace-${name}</b></li>
</ul>
