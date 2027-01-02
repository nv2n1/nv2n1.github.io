---
title: "waybar-hyprland-submap(5)"
name: "waybar-hyprland-submap"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-hyprland-submap/"
description: "waybar – hyprland submap module"
---

<p>waybar – hyprland submap module</p> <h2>DESCRIPTION</h2>
<p>The <b>submap</b> module displays the currently active submap similar to <b>sway/mode</b>.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>hyprland/submap</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {} <br/> The format, how information should be displayed. On {} the currently active submap is displayed.</p>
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
<p><b>always-on</b>: <br/> typeof: bool <br/> default: false <br/> Option to display the widget even when there's no active submap.</p>
<p><b>default-submap</b> <br/> typeof: string <br/> default: Default <br/> Option to set the submap name to display when not in an active submap.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>EXAMPLES</h2> <pre>&quot;hyprland/submap&quot;: {
	&quot;format&quot;: &quot;✌️ {}&quot;,
	&quot;max-length&quot;: 8,
	&quot;tooltip&quot;: false
}</pre> <h2>STYLE</h2>
<ul> <li><b>#submap</b></li> <li><b>#submap.&lt;name&gt;</b></li>
</ul>
