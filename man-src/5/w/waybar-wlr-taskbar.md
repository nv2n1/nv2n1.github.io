---
title: "waybar-wlr-taskbar(5)"
name: "waybar-wlr-taskbar"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-wlr-taskbar/"
description: "waybar – wlr taskbar module"
---

<p>waybar – wlr taskbar module</p> <h2>DESCRIPTION</h2>
<p>The <b>taskbar</b> module displays the currently open applications. This module requires a compositor that implements the foreign-toplevel-manager interface.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>wlr/taskbar</b></p>
<p><b>all-outputs</b>: <br/> typeof: bool <br/> default: false <br/> If set to false applications on the waybar's current output will be shown. Otherwise, all applications are shown.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {icon} <br/> The format, how information should be displayed.</p>
<p><b>icon-theme</b>: <br/> typeof: array|string <br/> The names of the icon-themes that should be used to find an icon. The list will be traversed from left to right. If omitted, the system default will be used.</p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> default: 16 <br/> The size of the icon.</p>
<p><b>markup</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, pango markup will be accepted in format and tooltip-format.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> If set to false no tooltip will be shown.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: {title} <br/> The format, how information in the tooltip should be displayed.</p>
<p><b>active-first</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, always reorder the tasks in the taskbar so that the currently active one is first. Otherwise don't reorder.</p>
<p><b>sort-by-app-id</b>: <br/> typeof: bool <br/> default: false <br/> If set to true, group tasks by their app_id. Cannot be used with 'active-first'.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> The action which should be triggered when clicking on the application button with the left mouse button.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> The action which should be triggered when clicking on the application button with the middle mouse button.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> The action which should be triggered when clicking on the application button with the right mouse button.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>ignore-list</b>: <br/> typeof: array <br/> List of app_id/titles to be invisible.</p>
<p><b>app_ids-mapping</b>: <br/> typeof: object <br/> Dictionary of app_id to be replaced with</p>
<p><b>rewrite</b>: <br/> typeof: object <br/> Rules to rewrite the module format output. See <b>rewrite rules</b>.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{icon}</b>: The icon of the application.</p>
<p><b>{name}</b>: The application name as in desktop file if appropriate desktop files are found, otherwise same as {app_id}</p>
<p><b>{title}</b>: The title of the application.</p>
<p><b>{app_id}</b>: The app_id (== application name) of the application.</p>
<p><b>{state}</b>: The state (minimized, maximized, active, fullscreen) of the application.</p>
<p><b>{short_state}</b>: The state (minimize == m, maximized == M, active == A, fullscreen == F) represented as one character of the application.</p> <h2>CLICK ACTIONS</h2>
<p><b>activate</b>: Bring the application into foreground.</p>
<p><b>minimize</b>: Toggle application's minimized state.</p>
<p><b>minimize-raise</b>: Bring the application into foreground or toggle its minimized state.</p>
<p><b>maximize</b>: Toggle application's maximized state.</p>
<p><b>fullscreen</b>: Toggle application's fullscreen state.</p>
<p><b>close</b>: Close the application.</p> <h2>REWRITE RULES</h2>
<p><b>rewrite</b> is an object where keys are regular expressions and values are rewrite rules if the expression matches. Rules may contain references to captures of the expression.</p>
<p>Regular expression and replacement follow ECMA-script rules.</p>
<p>If no expression matches, the format output is left unchanged.</p>
<p>Invalid expressions (e.g., mismatched parentheses) are skipped.</p> <h2>EXAMPLES</h2> <pre>&quot;wlr/taskbar&quot;: {
	&quot;format&quot;: &quot;{icon}&quot;,
	&quot;icon-size&quot;: 14,
	&quot;icon-theme&quot;: &quot;Numix-Circle&quot;,
	&quot;tooltip-format&quot;: &quot;{title}&quot;,
	&quot;on-click&quot;: &quot;activate&quot;,
	&quot;on-click-middle&quot;: &quot;close&quot;,
	&quot;ignore-list&quot;: [
	    &quot;Alacritty&quot;
	],
	&quot;app_ids-mapping&quot;: {
		&quot;firefoxdeveloperedition&quot;: &quot;firefox-developer-edition&quot;
	},
	&quot;rewrite&quot;: {
		&quot;Firefox Web Browser&quot;: &quot;Firefox&quot;,
		&quot;Foot Server&quot;: &quot;Terminal&quot;
	}
}</pre> <h2>Style</h2>
<ul> <li><b>#taskbar</b></li> <li><b>#taskbar button</b></li> <li><b>#taskbar button.maximized</b></li> <li><b>#taskbar button.minimized</b></li> <li><b>#taskbar button.active</b></li> <li><b>#taskbar button.fullscreen</b></li>
</ul>
