---
title: "waybar-jack(5)"
name: "waybar-jack"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-jack/"
description: "waybar – JACK module"
---

<p>waybar – JACK module</p> <h2>DESCRIPTION</h2>
<p>The <b>jack</b> module displays the current state of the JACK server.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>jack</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: <b>{load}%</b> <br/> The format, how information should be displayed. This format is used when other formats aren't specified.</p>
<p><b>format-connected</b>: <br/> typeof: string <br/> This format is used when the module is connected to the JACK server.</p>
<p><b>format-disconnected</b>: <br/> typeof: string <br/> This format is used when the module is not connected to the JACK server.</p>
<p><b>format-xrun</b>: <br/> typeof: string <br/> This format is used for one polling interval when the JACK server reports an xrun.</p>
<p><b>realtime</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to drop real-time privileges for the JACK client opened by Waybar.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: <b>{bufsize}/{samplerate} {latency}ms</b> <br/> The format of information displayed in the tooltip.</p>
<p><b>interval</b>: <br/> typeof: integer or float <br/> default: 1 <br/> The interval in which the information gets polled.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{load}</b>: The current CPU load estimated by JACK.</p>
<p><b>{bufsize}</b>: The size of the JACK buffer.</p>
<p><b>{samplerate}</b>: The sample rate at which the JACK server is running.</p>
<p><b>{latency}</b>: The duration, in ms, of the current buffer size.</p>
<p><b>{xruns}</b>: The number of xruns reported by the JACK server since starting Waybar.</p> <h2>EXAMPLES</h2> <pre>&quot;jack&quot;: {
	&quot;format&quot;: &quot;DSP {}%&quot;,
	&quot;format-xrun&quot;: &quot;{xruns} xruns&quot;,
	&quot;format-disconnected&quot;: &quot;DSP off&quot;,
	&quot;realtime&quot;: true
}</pre> <h2>STYLE</h2>
<ul> <li><b>#jack</b></li> <li><b>#jack.connected</b></li> <li><b>#jack.disconnected</b></li> <li><b>#jack.xrun</b></li>
</ul>
