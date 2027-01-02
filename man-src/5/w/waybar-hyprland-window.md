---
title: "waybar-hyprland-window(5)"
name: "waybar-hyprland-window"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-hyprland-window/"
description: "waybar – hyprland window module"
---

<p>waybar – hyprland window module</p> <h2>DESCRIPTION</h2>
<p>The <b>window</b> module displays the title of the currently focused window in Hyprland.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>hyprland/window</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {title} <br/> The format, how information should be displayed. On {} the current window title is displayed.</p>
<p><b>rewrite</b>: <br/> typeof: object <br/> Rules to rewrite window title. See <b>rewrite rules</b>.</p>
<p><b>separate-outputs</b>: <br/> typeof: bool <br/> Show the active window of the monitor the bar belongs to, instead of the focused window.</p>
<p><b>icon</b>: <br/> typeof: bool <br/> default: false <br/> Option to hide the application icon.</p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> default: 24 <br/> Option to change the size of the application icon.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p>See the output of &quot;hyprctl clients&quot; for examples</p>
<p><b>{title}</b>: The current title of the focused window.</p>
<p><b>{initialTitle}</b>: The initial title of the focused window.</p>
<p><b>{class}</b>: The current class of the focused window.</p>
<p><b>{initialClass}</b>: The initial class of the focused window.</p> <h2>REWRITE RULES</h2>
<p><b>rewrite</b> is an object where keys are regular expressions and values are rewrite rules if the expression matches. Rules may contain references to captures of the expression.</p>
<p>Regular expression and replacement follow ECMA-script rules.</p>
<p>If no expression matches, the title is left unchanged.</p>
<p>Invalid expressions (e.g., mismatched parentheses) are skipped.</p> <h2>EXAMPLES</h2> <pre>&quot;hyprland/window&quot;: {
	&quot;format&quot;: &quot;{}&quot;,
	&quot;rewrite&quot;: {
		&quot;(.*) - Mozilla Firefox&quot;: &quot;🌎 $1&quot;,
		&quot;(.*) - zsh&quot;: &quot;&gt; [$1]&quot;
	}
}</pre> <h2>STYLE</h2>
<ul> <li><b>#window</b></li> <li><b>window#waybar.empty #window</b> When no windows are in the workspace</li>
</ul>
<p>The following classes are applied to the entire Waybar rather than just the window widget:</p>

<ul> <li><b>window#waybar.empty</b> When no windows are in the workspace</li> <li><b>window#waybar.solo</b> When one tiled window is visible in the workspace (floating windows may be present)</li> <li><b>window#waybar.&lt;app_id&gt;</b> Where <b>&lt;app_id&gt;</b> is the <b>class</b> (e.g. <b>chromium</b>) of the solo tiled window in the workspace (use <b>hyprctl clients</b> to see classes)</li> <li><b>window#waybar.floating</b> When there are only floating windows in the workspace</li> <li><b>window#waybar.fullscreen</b> When there is a fullscreen window in the workspace; useful with Hyprland's <b>fullscreen, 1</b> mode</li> <li><b>window#waybar.swallowing</b> When there is a swallowed window in the workspace</li>
</ul>
