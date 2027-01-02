---
title: "waybar-river-window(5)"
name: "waybar-river-window"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-river-window/"
description: "waybar – river window module"
---

<p>waybar – river window module</p> <h2>DESCRIPTION</h2>
<p>The <b>window</b> module displays the title of the currently focused window in river</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>river/window</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {} <br/> The format, how information should be displayed. On {} data gets inserted.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>EXAMPLES</h2> <pre>&quot;river/window&quot;: {
	&quot;format&quot;: &quot;{}&quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#window</b></li> <li><b>#window.focused</b> Applied when the output this module's bar belongs to is focused.</li>
</ul>
