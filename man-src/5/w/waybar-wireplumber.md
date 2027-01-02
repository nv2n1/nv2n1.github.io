---
title: "waybar-wireplumber(5)"
name: "waybar-wireplumber"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-wireplumber/"
description: "waybar – WirePlumber module"
---

<p>waybar – WirePlumber module</p> <h2>DESCRIPTION</h2>
<p>The <b>wireplumber</b> module displays the current volume reported by WirePlumber.</p> <h2>CONFIGURATION</h2>
<p><b>format</b>: <br/> typeof: string <br/> default: <b>{volume}%</b> <br/> The format, how information should be displayed. This format is used when other formats aren't specified.</p>
<p><b>format-muted</b>: <br/> typeof: string <br/> This format is used when the sound is muted.</p>
<p><b>node-type</b>: <br/> typeof: string <br/> default: <b>Audio/Sink</b> <br/> The WirePlumber node type to attach to. Use <b>Audio/Source</b> to manage microphones etc.</p>
<p><b>tooltip</b>: <br/> typeof: bool <br/> default: <b>true</b> <br/> Option to disable tooltip on hover.</p>
<p><b>tooltip-format</b>: <br/> typeof: string <br/> default: <b>{node_name}</b> <br/> The format of information displayed in the tooltip.</p>
<p><b>rotate</b>: <br/> typeof: integer <br/> Positive value to rotate the text label (in 90 degree increments).</p>
<p><b>states</b>: <br/> typeof: object <br/> A number of volume states which get activated on certain volume levels. See <b>waybar-states(5)</b>.</p>
<p><b>max-length</b>: <br/> typeof: integer <br/> The maximum length in character the module should display.</p>
<p><b>min-length</b>: <br/> typeof: integer <br/> The minimum length in characters the module should accept.</p>
<p><b>align</b>: <br/> typeof: float <br/> The alignment of the label within the module, where 0 is left-aligned and 1 is right-aligned. If the module is rotated, it will follow the flow of the text.</p>
<p><b>justify</b>: <br/> typeof: string <br/> The alignment of the text within the module's label, allowing options 'left', 'right', or 'center' to define the positioning.</p>
<p><b>scroll-step</b>: <br/> typeof: float <br/> default: 1.0 <br/> The speed at which to change the volume when scrolling.</p>
<p><b>on-click</b>: <br/> typeof: string <br/> Command to execute when clicked on the module.</p>
<p><b>on-click-middle</b>: <br/> typeof: string <br/> Command to execute when middle-clicked on the module using mousewheel.</p>
<p><b>on-click-right</b>: <br/> typeof: string <br/> Command to execute when you right-click on the module.</p>
<p><b>on-update</b>: <br/> typeof: string <br/> Command to execute when the module is updated.</p>
<p><b>on-scroll-up</b>: <br/> typeof: string <br/> Command to execute when scrolling up on the module. This replaces the default behaviour of volume control.</p>
<p><b>on-scroll-down</b>: <br/> typeof: string <br/> Command to execute when scrolling down on the module. This replaces the default behaviour of volume control.</p>
<p><b>max-volume</b>: <br/> typeof: float <br/> default: 100 <br/> The maximum volume that can be set, in percentage.</p>
<p><b>menu</b>: <br/> typeof: string <br/> Action that popups the menu.</p>
<p><b>menu-file</b>: <br/> typeof: string <br/> Location of the menu descriptor file. There need to be an element of type</p>
<p>GtkMenu with id <b>menu</b></p>
<p><b>menu-actions</b>: <br/> typeof: array <br/> The actions corresponding to the buttons of the menu.</p> <h2>FORMAT REPLACEMENTS</h2>
<p><b>{volume}</b>: Volume in percentage.</p>
<p><b>{node_name}</b>: The node's nickname as reported by WirePlumber (<b>node.nick</b> property)</p> <h2>EXAMPLES</h2> <h3>Basic:</h3> <pre>&quot;wireplumber&quot;: {
	&quot;format&quot;: &quot;{volume}%&quot;,
	&quot;format-muted&quot;: &quot;&quot;,
	&quot;on-click&quot;: &quot;helvum&quot;
}</pre> <h3>Separate Sink and Source Widgets</h3> <pre>&quot;wireplumber#sink&quot;: {
    &quot;format&quot;: &quot;{volume}% {icon}&quot;,
    &quot;format-muted&quot;: &quot;&quot;,
    &quot;format-icons&quot;: [&quot;&quot;, &quot;&quot;, &quot;&quot;],
    &quot;on-click&quot;: &quot;helvum&quot;,
    &quot;on-click-right&quot;: &quot;wpctl set-mute @DEFAULT_AUDIO_SINK@ toggle&quot;,
    &quot;scroll-step&quot;: 5
},
&quot;wireplumber#source&quot;: {
    &quot;node-type&quot;: &quot;Audio/Source&quot;,
    &quot;format&quot;: &quot;{volume}% &quot;,
    &quot;format-muted&quot;: &quot;&quot;,
    &quot;on-click-right&quot;: &quot;wpctl set-mute @DEFAULT_AUDIO_SOURCE@ toggle&quot;,
    &quot;scroll-step&quot;: 5
}</pre> <h2>STYLE</h2>
<ul> <li><b>#wireplumber</b></li> <li><b>#wireplumber.muted</b></li>
</ul>
