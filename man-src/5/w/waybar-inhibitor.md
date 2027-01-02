---
title: "waybar-inhibitor(5)"
name: "waybar-inhibitor"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-inhibitor/"
description: "waybar – inhibitor module"
---

<p>waybar – inhibitor module</p> <h2>DESCRIPTION</h2>
<p>The <b>inhibitor</b> module allows one to take an inhibitor lock that logind provides. See <b><a href="/docs/linux/man/1-systemd-inhibit/">systemd-inhibit</a></b>(1) for more information.</p> <h2>CONFIGURATION</h2>
<p><b>what</b>: <br/> typeof: string or array <br/> The inhibitor lock or locks that should be taken when active. The available inhibitor locks are <b>idle</b>, <b>shutdown</b>, <b>sleep</b>, <b>handle-power-key</b>, <b>handle-suspend-key</b>, <b>handle-hibernate-key</b> and <b>handle-lid-switch</b>.</p>
<p><b>format</b>: <br/> typeof: string <br/> The format, how the state should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array <br/> Based on the current state, the corresponding icon gets selected.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module. A click also toggles the state</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu. Cannot be &quot;on-click&quot;.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{status}</b>: status (<b>activated</b> or <b>deactivated</b>)</p>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b></p> <h2>EXAMPLES</h2> <pre>&quot;inhibitor&quot;: {
	&quot;what&quot;: &quot;handle-lid-switch&quot;,
	&quot;format&quot;: &quot;{icon}&quot;,
	&quot;format-icons&quot;: {
		&quot;activated&quot;: &quot;&quot;,
		&quot;deactivated&quot;: &quot;&quot;
	}
}</pre>
