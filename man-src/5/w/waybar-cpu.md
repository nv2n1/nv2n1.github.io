---
title: "waybar-cpu(5)"
name: "waybar-cpu"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-cpu/"
description: "waybar – cpu module"
---

<p>waybar – cpu module</p> <h2>DESCRIPTION</h2>
<p>The <b>cpu</b> module displays the current CPU utilization.</p> <h2>CONFIGURATION</h2>
<p><b>interval</b>: <br/> typeof: integer or float <br/> default: 10 <br/> The interval in which the information gets polled. <br/> Minimum value is 0.001 (1ms). Values smaller than 1ms will be set to 1ms.</p>
<p><b>format</b>: <br/> typeof: string <br/> default: {usage}% <br/> The format, how information should be displayed. On {} data gets inserted.</p>
<p><b>format-icons</b>: <br/> typeof: array/object <br/> Based on the current usage, the corresponding icon gets selected. <br/> The order is <b>low</b> to <b>high</b>. Or by the state if it is an object.</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of CPU usage states which get activated on certain usage levels. See <b>waybar-states(5)</b>.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module.</p>
<p><b>smooth-scrolling-threshold</b>: <br/> typeof: double <br/> Threshold to be used when scrolling.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{load}</b>: Current CPU load.</p>
<p><b>{usage}</b>: Current overall CPU usage.</p>
<p><b>{usage</b>{n}<b>}</b>: Current CPU core n usage. Cores are numbered from zero, so first core will be {usage0} and 4th will be {usage3}.</p>
<p><b>{avg_frequency}</b>: Current CPU average frequency (based on all cores) in GHz.</p>
<p><b>{max_frequency}</b>: Current CPU max frequency (based on the core with the highest frequency) in GHz.</p>
<p><b>{min_frequency}</b>: Current CPU min frequency (based on the core with the lowest frequency) in GHz.</p>
<p><b>{icon}</b>: Icon for overall CPU usage.</p>
<p><b>{icon</b>{n}<b>}</b>: Icon for CPU core n usage. Use like {icon0}.</p> <h2>EXAMPLES</h2>
<p>Basic configuration:</p>
 <pre>&quot;cpu&quot;: {
	&quot;interval&quot;: 10,
	&quot;format&quot;: &quot;{}% &quot;,
	&quot;max-length&quot;: 10
}</pre> <p>CPU usage per core rendered as icons:</p>
 <pre>&quot;cpu&quot;: {
	&quot;interval&quot;: 1,
	&quot;format&quot;: &quot;{icon0}{icon1}{icon2}{icon3} {usage:&gt;2}% &quot;,
	&quot;format-icons&quot;: [&quot;▁&quot;, &quot;▂&quot;, &quot;▃&quot;, &quot;▄&quot;, &quot;▅&quot;, &quot;▆&quot;, &quot;▇&quot;, &quot;█&quot;],
},</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#cpu</b></dd>
</dl>
