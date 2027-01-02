---
title: "waybar-disk(5)"
name: "waybar-disk"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-disk/"
description: "waybar – disk module"
---

<p>waybar – disk module</p> <h2>DESCRIPTION</h2>
<p>The <b>disk</b> module displays the current disk space used.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>disk</b></p>
<p><b>path</b>: <br/> typeof: string <br/> default: &quot;/&quot; <br/> Any path residing in the filesystem or mountpoint for which the information should be displayed.</p>
<p><b>interval</b>: <br/> typeof: integer <br/> default: 30 <br/> The interval in which the information gets polled.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: &quot;{percentage_used}%&quot; <br/> The format, how information should be displayed.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of disk utilization states that get activated on certain percentage thresholds (percentage_used). See <b>waybar-states(5)</b>.</p>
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
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: &quot;{used} out of {total} used ({percentage_used}%)&quot; <br/> The format of the information displayed in the tooltip.</p>
<p><b>unit</b>: <br/> typeof: string <br/> Use with specific_free, specific_used, and specific_total to force calculation to always be in a certain unit. Accepts kB, kiB, MB, Mib, GB, GiB, TB, TiB.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{percentage_used}</b>: Percentage of disk in use.</p>
<p><b>{percentage_free}</b>: Percentage of free disk space</p>
<p><b>{total}</b>: Total amount of space on the disk, partition, or mountpoint. Automatically selects unit based on size remaining.</p>
<p><b>{used}</b>: Amount of used disk space. Automatically selects unit based on size remaining.</p>
<p><b>{free}</b>: Amount of available disk space for normal users. Automatically selects unit based on size remaining.</p>
<p><b>{path}</b>: The path specified in the configuration.</p>
<p><b>{specific_total}</b>: Total amount of space on the disk, partition, or mountpoint in a specific unit. Defaults to bytes.</p>
<p><b>{specific_used}</b>: Amount of used disk space in a specific unit. Defaults to bytes.</p>
<p><b>{specific_free}</b>: Amount of available disk space for normal users in a specific unit. Defaults to bytes.</p> <h2>EXAMPLES</h2> <pre>&quot;disk&quot;: {
	&quot;interval&quot;: 30,
	&quot;format&quot;: &quot;{percentage_free}% free on {path}&quot;,
}</pre>  <pre>&quot;disk&quot;: {
	&quot;interval&quot;: 30,
	&quot;format&quot;: &quot;{specific_free:0.2f} GB out of {specific_total:0.2f} GB available. Alternatively {free} out of {total} available&quot;,
	&quot;unit&quot;: &quot;GB&quot;
	// 1434.25 GB out of 2000.00 GB available. Alternatively 1.4TiB out of 1.9TiB available.
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#disk</b></dd>
</dl>
