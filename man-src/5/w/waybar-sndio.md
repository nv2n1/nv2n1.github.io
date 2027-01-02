---
title: "waybar-sndio(5)"
name: "waybar-sndio"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-sndio/"
description: "waybar – sndio module"
---

<p>waybar – sndio module</p> <h2>DESCRIPTION</h2>
<p>The <b>sndio</b> module displays the current volume reported by sndio(7).</p>
<p>Additionally, you can control the volume by scrolling <b>up</b> or <b>down</b> while the cursor is over the module, and clicking on the module toggles mute.</p> <h2>CONFIGURATION</h2>
<p><b>format</b>: <br/> typeof: string <br/> default: {volume}% <br/> The format for how information should be displayed.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>scroll-step</b>: <br/> typeof: int <br/> default: 5 <br/> The speed at which to change the volume when scrolling.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p>This replaces the default behaviour of toggling mute.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module. <br/> This replaces the default behaviour of volume control.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module. <br/> This replaces the default behaviour of volume control.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{volume}</b>: Volume in percentage.</p>
<p><b>{raw_value}</b>: Volume as value reported by sndio.</p> <h2>EXAMPLES</h2> <pre>&quot;sndio&quot;: {
	&quot;format&quot;: &quot;{raw_value} 🎜&quot;,
	&quot;scroll-step&quot;: 3
}</pre> <h2>STYLE</h2>
<ul> <li><b>#sndio</b></li> <li><b>#sndio.muted</b></li>
</ul>
