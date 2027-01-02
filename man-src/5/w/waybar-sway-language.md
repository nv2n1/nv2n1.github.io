---
title: "waybar-sway-language(5)"
name: "waybar-sway-language"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-sway-language/"
description: "waybar – sway language module"
---

<p>waybar – sway language module</p> <h2>DESCRIPTION</h2>
<p>The <b>language</b> module displays the current keyboard layout in Sway</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>sway/language</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {} <br/> The format, how layout should be displayed.</p>
<p><b>hide-single-layout</b>: <br/> typeof: bool <br/> default: false <br/> Defines visibility of the module if a single layout is configured</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: {} <br/> The format, how layout should be displayed in tooltip.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: true <br/> Option to disable tooltip on hover.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{short}</b>: Short name of layout (e.g. &quot;us&quot;). Equals to {}.</p>
<p><b>{shortDescription}</b>: Short description of layout (e.g. &quot;en&quot;).</p>
<p><b>{long}</b>: Long name of layout (e.g. &quot;English (Dvorak)&quot;).</p>
<p><b>{variant}</b>: Variant of layout (e.g. &quot;dvorak&quot;).</p>
<p><b>{flag}</b>: Country flag of layout.</p> <h2>EXAMPLES</h2> <pre>&quot;sway/language&quot;: {
	&quot;format&quot;: &quot;{}&quot;,
},
&quot;sway/language&quot;: {
	&quot;format&quot;: &quot;{short} {variant}&quot;,
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#language</b></dd>
</dl>
