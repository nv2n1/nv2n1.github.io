---
title: "waybar-river-tags(5)"
name: "waybar-river-tags"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-river-tags/"
description: "waybar – river tags module"
---

<p>waybar – river tags module</p> <h2>DESCRIPTION</h2>
<p>The <b>tags</b> module displays the current state of tags in river.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>river/tags</b></p>
<p><b>num-tags</b>: <br/> typeof: uint <br/> default: 9 <br/> The number of tags that should be displayed. Max 32.</p>
<p><b>tag-labels</b>: <br/> typeof: array <br/> The label to display for each tag.</p>
<p><b>disable-click</b>: <br/> typeof: bool <br/> default: false <br/> If set to false, you can left-click to set focused tag. Right-click to toggle tag focus. If set to true this behaviour is disabled.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p>
<p><b>hide-vacant</b>: <br/> typeof: bool <br/> default: false <br/> Only show relevant tags: tags that are either focused or have a window on them.</p> <h2>EXAMPLE</h2> <pre>&quot;river/tags&quot;: {
	&quot;num-tags&quot;: 5
}</pre> <h2>STYLE</h2>
<ul> <li><b>#tags button</b></li> <li><b>#tags button.occupied</b></li> <li><b>#tags button.focused</b></li> <li><b>#tags button.urgent</b></li>
</ul>
<p>Note that occupied/focused/urgent status may overlap. That is, a tag may be both occupied and focused at the same time.</p> <h2>SEE ALSO</h2>
<p>waybar(5), river(1)</p>
