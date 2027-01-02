---
title: "waybar-gamemode(5)"
name: "waybar-gamemode"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-gamemode/"
description: "waybar – gamemode module"
---

<p>waybar – gamemode module</p> <h2>DESCRIPTION</h2>
<p>The <b>gamemode</b> module displays if any game or application is running with <br/> Feral Gamemode optimizations.</p> <h2>CONFIGURATION</h2>
<p><b>format</b>: <br/> typeof: string <br/> default: {glyph} <br/> The text format.</p>
<p><b>format-alt</b>: <br/> typeof: string <br/> default: {glyph} {count} <br/> The text format when toggled.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: Games running: {glyph} <br/> The text format of the tooltip.</p>
<p><b>hide-not-running</b>: <br/> typeof: bool <br/> default: true <br/> Defines if the module should be hidden if no games are running.</p>
<p><b>use-icon</b>: <br/> typeof: bool <br/> default: true <br/> Defines if the module should display a GTK icon instead of the specified <b>glyph</b></p>
<p><b>glyph</b>: <br/> typeof: string <br/> default:  <br/> The string icon to display. Only visible if <b>use-icon</b> is set to false.</p>
<p><b>icon-name</b>: <br/> typeof: string <br/> default: input-gaming-symbolic <br/> The GTK icon to display. Only visible if <b>use-icon</b> is set to true.</p>
<p><b>icon-size</b>: <br/> typeof: unsigned integer <br/> default: 20 <br/> Defines the size of the icons.</p>
<p><b>icon-spacing</b>: <br/> typeof: unsigned integer <br/> default: 4 <br/> Defines the spacing between the icon and the text.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{glyph}</b>: The string icon glyph to use instead.</p>
<p><b>{count}</b>: The number of games running with gamemode optimizations.</p> <h2>TOOLTIP FORMAT REPLACEMENTS</h2>
<p><b>{count}</b>: The number of games running with gamemode optimizations.</p> <h2>EXAMPLES</h2> <pre>&quot;gamemode&quot;: {
	&quot;format&quot;: &quot;{glyph}&quot;,
	&quot;format-alt&quot;: &quot;{glyph} {count}&quot;,
	&quot;glyph&quot;: &quot;&quot;,
	&quot;hide-not-running&quot;: true,
	&quot;use-icon&quot;: true,
	&quot;icon-name&quot;: &quot;input-gaming-symbolic&quot;,
	&quot;icon-spacing&quot;: 4,
	&quot;icon-size&quot;: 20,
	&quot;tooltip&quot;: true,
	&quot;tooltip-format&quot;: &quot;Games running: {count}&quot;
}
</pre> <h2>STYLE</h2>
<ul> <li><b>#gamemode</b></li> <li><b>#gamemode.running</b></li>
</ul>
