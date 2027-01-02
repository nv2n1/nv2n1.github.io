---
title: "waybar-niri-workspaces(5)"
name: "waybar-niri-workspaces"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-niri-workspaces/"
description: "waybar – niri workspaces module"
---

<p>waybar – niri workspaces module</p> <h2>DESCRIPTION</h2>
<p>The <b>workspaces</b> module displays the currently used workspaces in niri.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>niri/workspaces</b></p>
<p><b>all-outputs</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, workspaces will only be shown on the output they are on. If set to true all workspaces will be shown on every output.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {value} <br/> The format, how information should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the workspace name, index and state, the corresponding icon gets selected. See <b>icons</b>.</p>
<p><b>disable-click</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, you can click to change workspace. If set to true this behaviour is disabled.</p>
<p><b>disable-markup</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, button label will escape pango markup.</p>
<p><b>current-only</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, only the active or focused workspace will be shown.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{value}</b>: Name of the workspace, or index for unnamed workspaces, as defined by niri.</p>
<p><b>{name}</b>: Name of the workspace for named workspaces.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p>
<p><b>{index}</b>: Index of the workspace on its output.</p>
<p><b>{output}</b>: Output where the workspace is located.</p> <h2>ICONS</h2>
<p>Additional to workspace name matching, the following <b>format-icons</b> can be set.</p>

<ul> <li><b>default</b>: Will be shown, when no string matches are found.</li> <li><b>focused</b>: Will be shown, when workspace is focused.</li> <li><b>active</b>: Will be shown, when workspace is active on its output.</li> <li><b>urgent</b>: Will be shown, when workspace has urgent windows.</li> <li><b>empty</b>: Will be shown, when workspace is empty.</li>
</ul> <h2>EXAMPLES</h2> <pre>&quot;niri/workspaces&quot;: {
	&quot;format&quot;: &quot;{icon}&quot;,
	&quot;format-icons&quot;: {
		// Named workspaces
		// (you need to configure them in niri)
		&quot;browser&quot;: &quot;&quot;,
		&quot;discord&quot;: &quot;&quot;,
		&quot;chat&quot;: &quot;&lt;b&gt;&lt;/b&gt;&quot;,
		// Icons by state
		&quot;active&quot;: &quot;&quot;,
		&quot;default&quot;: &quot;&quot;
	}
}</pre> <h2>Style</h2>
<ul> <li><b>#workspaces button</b></li> <li><b>#workspaces button.focused</b>: The single focused workspace.</li> <li><b>#workspaces button.active</b>: The workspace is active (visible) on its output.</li> <li><b>#workspaces button.urgent</b>: The workspace has one or more urgent windows.</li> <li><b>#workspaces button.empty</b>: The workspace is empty.</li> <li><b>#workspaces button.current_output</b>: The workspace is from the same output as the bar that it is displayed on.</li> <li><b>#workspaces button#niri-workspace-&lt;name&gt;</b>: Workspaces named this, or index for unnamed workspaces.</li>
</ul>
