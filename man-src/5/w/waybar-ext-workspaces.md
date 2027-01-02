---
title: "waybar-ext-workspaces(5)"
name: "waybar-ext-workspaces"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-ext-workspaces/"
description: "waybar – wlr workspaces module"
---

<p>waybar – wlr workspaces module</p> <h2>DESCRIPTION</h2>
<p>The <b>workspaces</b> module displays the currently used workspaces in wayland compositor.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>ext/workspaces</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {name} <br/> The format, how information should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the workspace name and state, the corresponding icon gets selected. See <b>icons</b>.</p>
<p><b>sort-by-name</b>: <br/> typeof: bool <br/> default: true <br/> Should workspaces be sorted by name. Workspace names will be sorted numerically when all names are numbers.</p>
<p><b>sort-by-coordinates</b>: <br/> typeof: bool <br/> default: false <br/> Should workspaces be sorted by coordinates. <br/> Note that if both <b>sort-by-name</b> and <b>sort-by-coordinates</b> are true sort-by name will be first. If both are false - sort by id will be performed.</p>
<p><b>sort-by-id</b>: <br/> typeof: bool <br/> default: false <br/> Should workspaces be sorted by ID. Workspace ID will be sorted numerically when all ID are numbers. Takes precedence over any other sort-by option.</p>
<p><b>all-outputs</b>: <br/> typeof: bool <br/> default: false <br/> If set to false workspaces group will be shown only in assigned output. Otherwise, all workspace groups are shown.</p>
<p><b>active-only</b>: <br/> typeof: bool <br/> default: false <br/> If set to true only active or urgent workspaces will be shown.</p>
<p><b>ignore-hidden</b>: <br/> typeof: bool <br/> default: true <br/> If set to false hidden workspaces will be shown.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{name}</b>: Name of workspace assigned by compositor.</p>
<p><b>{id}</b>: ID of workspace assigned by compositor.</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p> <h2>CLICK ACTIONS</h2>
<p><b>activate</b>: Switch to workspace.</p>
<p><b>deactivate</b>: Deactivate the workspace.</p>
<p><b>close</b>: Close the workspace.</p> <h2>ICONS</h2>
<p>In addition to workspace name matching, the following <b>format-icons</b> can be set.</p>

<ul> <li><b>default</b>: Will be shown, when no string match is found.</li> <li><b>active</b>: Will be shown, when workspace is active</li>
</ul> <h2>EXAMPLES</h2> <pre>&quot;ext/workspaces&quot;: {
	&quot;format&quot;: &quot;{name}: {icon}&quot;,
	&quot;on-click&quot;: &quot;activate&quot;,
	&quot;format-icons&quot;: {
		&quot;Workspace 1&quot;: &quot;&quot;,
		&quot;Workspace 2&quot;: &quot;&quot;,
		&quot;Workspace 3&quot;: &quot;&quot;,
		&quot;Workspace 4&quot;: &quot;&quot;,
		&quot;active&quot;: &quot;&quot;,
		&quot;default&quot;: &quot;&quot;
	},
	&quot;sort-by-id&quot;: true
}</pre> <h2>Style</h2>
<ul> <li><b>#workspaces</b></li> <li><b>#workspaces button</b></li> <li><b>#workspaces button.active</b></li> <li><b>#workspaces button.urgent</b></li> <li><b>#workspaces button.hidden</b></li>
</ul>
