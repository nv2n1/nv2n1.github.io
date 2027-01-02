---
title: "waybar-niri-language(5)"
name: "waybar-niri-language"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-niri-language/"
description: "waybar – niri language module"
---

<p>waybar – niri language module</p> <h2>DESCRIPTION</h2>
<p>The <b>language</b> module displays the currently selected language in niri.</p> <h2>CONFIGURATION</h2>
<p>Addressed by <b>niri/language</b></p>
<p><b>format</b>: <br/> typeof: string <br/> default: {} <br/> The format, how information should be displayed.</p>
<p><b>format-&lt;lang&gt;</b> <br/> typeof: string <br/> Provide an alternative name to display per language where &lt;lang&gt; is the language of your choosing. Can be passed multiple times with multiple languages as shown by the example below.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{short}</b>: Short name of layout (e.g. &quot;us&quot;). Equals to {}.</p>
<p><b>{shortDescription}</b>: Short description of layout (e.g. &quot;en&quot;).</p>
<p><b>{long}</b>: Long name of layout (e.g. &quot;English (Dvorak)&quot;).</p>
<p><b>{variant}</b>: Variant of layout (e.g. &quot;dvorak&quot;).</p> <h2>EXAMPLES</h2> <pre>&quot;niri/language&quot;: {
	&quot;format&quot;: &quot;Lang: {long}&quot;,
	&quot;format-en&quot;: &quot;AMERICA, HELL YEAH!&quot;,
	&quot;format-tr&quot;: &quot;As bayrakları&quot;
}</pre> <h2>STYLE</h2>
<dl> 
<dt>•</dt> 
<dd><b>#language</b></dd>
</dl>
<p>Additionally, a CSS class matching the current layout's short name is added to the widget. This allows per-language styling, for example:</p>
 <pre>#language.us { color: #00ff00; }
#language.de { color: #ff0000; }
#language.fr { color: #0000ff; }</pre>
