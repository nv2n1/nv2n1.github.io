---
title: "waybar-sway-window(5)"
name: "waybar-sway-window"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-sway-window/"
description: "waybar – sway window module"
---

<p>waybar – sway window module</p> <h2>DESCRIPTION</h2>
<p>The <b>window</b> module displays the title of the currently focused window in Sway</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>sway/window</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {title} <br/> The format, how information should be displayed.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>all-outputs</b>: <br/> typeof: bool <br/> default: false <br/> Option to show the focused window along with its workspace styles on all outputs.</p>
<p><b>offscreen-css</b>: <br/> typeof: bool <br/> default: false <br/> Only effective when all-outputs is true. Adds style according to present windows on unfocused outputs instead of showing the focused window and style.</p>
<p><b>offscreen-css-text</b>: <br/> typeof: string <br/> Only effective when both all-outputs and offscreen-style are true. On screens currently not focused, show the given text along with that workspace styles.</p>
<p><b>show-focused-workspace-name</b>: <br/> typeof: bool <br/> default: false <br/> If the workspace itself is focused and the workspace contains nodes or floating_nodes, show the workspace name. If not set, text remains empty but styles according to nodes in the workspace are still applied.</p>
<p><b>show-hidden-marks</b>: <br/> typeof: bool <br/> default: false <br/> For the <b>{marks}</b> format replacement, include hidden marks that start with an underscore.</p>
<p><b>rewrite</b>: <br/> typeof: object <br/> Rules to rewrite the module format output. See <b>rewrite rules</b>.</p>
<p><b>icon</b>: <br/> typeof: bool <br/> default: false <br/> Option to hide the application icon.</p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> default: 24 <br/> Option to change the size of the application icon.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{title}</b>: The title of the focused window.</p>
<p><b>{app_id}</b>: The app_id of the focused window.</p>
<p><b>{shell}</b>: The shell of the focused window. It's 'xwayland' when the window is running through xwayland, otherwise, it's 'xdg-shell'.</p>
<p><b>{marks}</b>: Marks of the window.</p> <h2>REWRITE RULES</h2>
<p><b>rewrite</b> is an object where keys are regular expressions and values are rewrite rules if the expression matches. Rules may contain references to captures of the expression.</p>
<p>Regular expression and replacement follow ECMA-script rules.</p>
<p>If no expression matches, the format output is left unchanged.</p>
<p>Invalid expressions (e.g., mismatched parentheses) are skipped.</p> <h2>EXAMPLES</h2> <pre>&quot;sway/window&quot;: {
	&quot;format&quot;: &quot;{}&quot;,
	&quot;max-length&quot;: 50,
	&quot;rewrite&quot;: {
		&quot;(.*) - Mozilla Firefox&quot;: &quot;🌎 $1&quot;,
		&quot;(.*) - zsh&quot;: &quot;&gt; [$1]&quot;
	}
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#window</b></dd>
</dl>
<p>The following classes are applied to the entire Waybar rather than just the window widget:</p>

<ul> <li><b>window#waybar.empty</b> When no windows are in the workspace, or screen is not focused and offscreen-css option is not set</li> <li><b>window#waybar.solo</b> When one tiled window is in the workspace</li> <li><b>window#waybar.floating</b> When there are only floating windows in the workspace</li> <li><b>window#waybar.stacked</b> When there is more than one window in the workspace and the workspace layout is stacked</li> <li><b>window#waybar.tabbed</b> When there is more than one window in the workspace and the workspace layout is tabbed</li> <li><b>window#waybar.tiled</b> When there is more than one window in the workspace and the workspace layout is splith or splitv</li> <li><b>window#waybar.&lt;app_id&gt;</b> Where <b>app_id</b> is the app_id or <b>instance</b> name like (<b>chromium</b>) of the only window in the workspace</li>
</ul>
