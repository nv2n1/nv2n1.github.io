---
title: "waybar-memory(5)"
name: "waybar-memory"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-memory/"
description: "waybar – memory module"
---

<p>waybar – memory module</p> <h2>DESCRIPTION</h2>
<p>The <b>memory</b> module displays the current memory utilization.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>memory</b></p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 30 <br/> The interval in which the information gets polled.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {percentage}% <br/> The format, how information should be displayed.</p>
<p><b>format-icons</b>: <br/> typeof: array/object <br/> Based on the current percentage, the corresponding icon gets selected. <br/> The order is <b>low</b> to <b>high</b>. Or by the state if it is an object.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of memory utilization states which get activated on certain percentage thresholds. See <b>waybar-states(5)</b>.</p>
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
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{percentage}</b>: Percentage of memory in use.</p>
<p><b>{swapPercentage}</b>: Percentage of swap in use.</p>
<p><b>{total}</b>: Amount of total memory available in GiB.</p>
<p><b>{swapTotal}</b>: Amount of total swap available in GiB.</p>
<p><b>{used}</b>: Amount of used memory in GiB.</p>
<p><b>{swapUsed}</b>: Amount of used swap in GiB.</p>
<p><b>{avail}</b>: Amount of available memory in GiB.</p>
<p><b>{swapAvail}</b>: Amount of available swap in GiB.</p>
<p><b>{swapState}</b>: Signals if swap is activated or not</p> <h2>EXAMPLES</h2> <pre>&quot;memory&quot;: {
	&quot;interval&quot;: 30,
	&quot;format&quot;: &quot;{}% &quot;,
	&quot;max-length&quot;: 10
}</pre> <h3>FORMATTED MEMORY VALUES</h3> <pre>&quot;memory&quot;: {
	&quot;interval&quot;: 30,
	&quot;format&quot;: &quot;{used:0.1f}G/{total:0.1f}G &quot;
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#memory</b></dd>
</dl>
