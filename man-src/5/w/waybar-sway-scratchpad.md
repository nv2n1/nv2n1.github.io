---
title: "waybar-sway-scratchpad(5)"
name: "waybar-sway-scratchpad"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-sway-scratchpad/"
description: "waybar – sway scratchpad module"
---

<p>waybar – sway scratchpad module</p> <h2>DESCRIPTION</h2>
<p>The <b>scratchpad</b> module displays the scratchpad status in Sway</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>sway/scratchpad</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {icon} {count} <br/> The format, how information should be displayed.</p>
<p><b>show-empty</b>: <br/> typeof: bool <br/> default: false <br/> Option to show module when scratchpad is empty.</p>
<p><b>format-icons</b>: <br/> typeof: array/object <br/> Based on the current scratchpad window counts, the corresponding icon gets selected.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: {app}: {title} <br/> The format, how information in the tooltip should be displayed.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{icon}</b>: Icon, as defined in <b>format-icons</b>.</p>
<p><b>{count}</b>: Number of windows in the scratchpad.</p>
<p><b>{app}</b>: Name of the application in the scratchpad.</p>
<p><b>{title}</b>: Title of the application in the scratchpad.</p> <h2>EXAMPLES</h2> <pre>&quot;sway/scratchpad&quot;: {
	&quot;format&quot;: &quot;{icon} {count}&quot;,
	&quot;show-empty&quot;: false,
	&quot;format-icons&quot;: [&quot;&quot;, &quot;&quot;],
	&quot;tooltip&quot;: true,
	&quot;tooltip-format&quot;: &quot;{app}: {title}&quot;
}</pre> <h2>STYLE</h2>
<ul> <li><b>#scratchpad</b></li> <li><b>#scratchpad.empty</b></li>
</ul>
