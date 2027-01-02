---
title: "waybar-backlight(5)"
name: "waybar-backlight"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-backlight/"
description: "waybar – backlight module"
---

<p>waybar – backlight module</p> <h2>DESCRIPTION</h2>
<p>The <b>backlight</b> module displays the current backlight level.</p> <h2>CONFIGURATION</h2>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 2 <br/> The interval in which information gets polled.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {percent}% <br/> The format, how information should be displayed. On {} data gets inserted.</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in characters the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of backlight states which get activated on certain brightness levels. See <b>waybar-states(5)</b>.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when the module is clicked.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mouse scroll wheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when the module is right-clicked.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when performing a scroll up on the module. This replaces the default behaviour of brightness control.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string</p>
<p>Command to execute when performing a scroll down on the module. This replaces the default behaviour of brightness control.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double</p>
<p>Threshold to be used when scrolling.</p>
<p><b>reverse-scrolling</b>: <br/> typeof: bool <br/> Option to reverse the scroll direction.</p>
<p><b>scroll-step</b>: <br/> typeof: float <br/> default: 1.0 <br/> The speed at which to change the brightness when scrolling.</p>
<p><b>min-brightness</b>: <br/> typeof: double <br/> default: 0.0 <br/> The minimum brightness of the backlight.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>EXAMPLE:</h2> <pre>&quot;backlight&quot;: {
	&quot;device&quot;: &quot;intel_backlight&quot;,
	&quot;format&quot;: &quot;{percent}% {icon}&quot;,
	&quot;format-icons&quot;: [&quot;&quot;, &quot;&quot;]
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#backlight</b></dd>
</dl>
