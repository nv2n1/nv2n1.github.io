---
title: "waybar-dwl-window(5)"
name: "waybar-dwl-window"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-dwl-window/"
description: "waybar – dwl window module"
---

<p>waybar – dwl window module</p> <h2>DESCRIPTION</h2>
<p>The <b>window</b> module displays the title of the currently focused window in DWL</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>dwl/window</b></p>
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
<p><b>rewrite</b>: <br/> typeof: object <br/> Rules to rewrite the module format output. See <b>rewrite rules</b>.</p>
<p><b>icon</b>: <br/> typeof: bool <br/> default: false <br/> Option to hide the application icon.</p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> default: 24 <br/> Option to change the size of the application icon.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{title}</b>: The title of the focused window.</p>
<p><b>{app_id}</b>: The app_id of the focused window.</p>
<p><b>{layout}</b>: The layout of the focused window.</p> <h2>REWRITE RULES</h2>
<p><b>rewrite</b> is an object where keys are regular expressions and values are rewrite rules if the expression matches. Rules may contain references to captures of the expression.</p>
<p>Regular expression and replacement follow ECMA-script rules.</p>
<p>If no expression matches, the format output is left unchanged.</p>
<p>Invalid expressions (e.g., mismatched parentheses) are skipped.</p> <h2>EXAMPLES</h2> <pre>&quot;dwl/window&quot;: {
	&quot;format&quot;: &quot;{}&quot;,
	&quot;max-length&quot;: 50,
	&quot;rewrite&quot;: {
		&quot;(.*) - Mozilla Firefox&quot;: &quot;🌎 $1&quot;,
		&quot;(.*) - zsh&quot;: &quot;&gt; [$1]&quot;
	}
}</pre>
