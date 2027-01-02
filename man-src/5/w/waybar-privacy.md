---
title: "waybar-privacy(5)"
name: "waybar-privacy"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-privacy/"
description: "waybar – privacy module"
---

<p>waybar – privacy module</p> <h2>DESCRIPTION</h2>
<p>The <b>privacy</b> module displays if any application is capturing audio, sharing <br/> the screen or playing audio.</p> <h2>CONFIGURATION</h2>
<p><b>icon-spacing</b>: <br/> typeof: integer <br/> default: 4 <br/> The spacing between each privacy icon.</p>
<p><b>icon-size</b>: <br/> typeof: integer <br/> default: 20 <br/> The size of each privacy icon.</p>
<p><b>transition-duration</b>: <br/> typeof: integer <br/> default: 250 <br/> Option to disable tooltip on hover.</p>
<p><b>modules</b> <br/> typeof: array of objects <br/> default: [{&quot;type&quot;: &quot;screenshare&quot;}, {&quot;type&quot;: &quot;audio-in&quot;}] <br/> Which privacy modules to monitor. See <b>MODULES CONFIGURATION</b> for <br/> more information.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p>
<p><b>ignore-monitor</b> <br/> typeof: bool <br/> default: true <br/> Ignore streams with <b>stream.monitor</b> property.</p>
<p><b>ignore</b> <br/> typeof: array of objects <br/> default: [] <br/> Additional streams to be ignored. See <b>IGNORE CONFIGURATION</b> for <br/> more information.</p> <h2>MODULES CONFIGURATION</h2>
<p><b>type</b>: <br/> typeof: string <br/> values: &quot;screenshare&quot;, &quot;audio-in&quot;, &quot;audio-out&quot; <br/> Specifies which module to use and configure.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-icon-size</b>: <br/> typeof: integer <br/> default: 24 <br/> The size of each icon in the tooltip.</p> <h2>IGNORE CONFIGURATION</h2>
<p><b>type</b>: <br/> typeof: string</p>
<p><b>name</b>: <br/> typeof: string</p> <h2>EXAMPLES</h2> <pre>&quot;privacy&quot;: {
	&quot;icon-spacing&quot;: 4,
	&quot;icon-size&quot;: 18,
	&quot;transition-duration&quot;: 250,
	&quot;modules&quot;: [
		{
			&quot;type&quot;: &quot;screenshare&quot;,
			&quot;tooltip&quot;: true,
			&quot;tooltip-icon-size&quot;: 24
		},
		{
			&quot;type&quot;: &quot;audio-out&quot;,
			&quot;tooltip&quot;: true,
			&quot;tooltip-icon-size&quot;: 24
		},
		{
			&quot;type&quot;: &quot;audio-in&quot;,
			&quot;tooltip&quot;: true,
			&quot;tooltip-icon-size&quot;: 24
		}
	],
	&quot;ignore-monitor&quot;: true,
	&quot;ignore&quot;: [
		{
			&quot;type&quot;: &quot;audio-in&quot;,
			&quot;name&quot;: &quot;cava&quot;
		},
		{
			&quot;type&quot;: &quot;screenshare&quot;,
			&quot;name&quot;: &quot;obs&quot;
		}
	]
},</pre> <h2>STYLE</h2>
<ul> <li><b>#privacy</b></li> <li><b>#privacy-item</b></li> <li><b>#privacy-item.screenshare</b></li> <li><b>#privacy-item.audio-in</b></li> <li><b>#privacy-item.audio-out</b></li>
</ul>
