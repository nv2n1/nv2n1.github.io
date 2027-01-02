---
title: "waybar-pulseaudio-slider(5)"
name: "waybar-pulseaudio-slider"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-pulseaudio-slider/"
description: "waybar – pulseaudio slider module"
---

<p>waybar – pulseaudio slider module</p> <h2>DESCRIPTION</h2>
<p>The <b>pulseaudio slider</b> module displays and controls the current volume of the default sink or source as a bar.</p>
<p>The volume can be controlled by dragging the slider across the bar or clicking on a specific position.</p> <h2>CONFIGURATION</h2>
<p><b>min</b>: <br/> typeof: int <br/> default: 0 <br/> The minimum volume value the slider should display and set.</p>
<p><b>max</b>: <br/> typeof: int <br/> default: 100 <br/> The maximum volume value the slider should display and set.</p>
<p><b>orientation</b>: <br/> typeof: string <br/> default: horizontal <br/> The orientation of the slider. Can be either `horizontal` or `vertical`.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>EXAMPLES</h2> <pre>&quot;modules-right&quot;: [
    &quot;pulseaudio/slider&quot;,
],
&quot;pulseaudio/slider&quot;: {
    &quot;min&quot;: 0,
    &quot;max&quot;: 100,
    &quot;orientation&quot;: &quot;horizontal&quot;
}</pre> <h2>STYLE</h2>
<p>The slider is a component with multiple CSS Nodes, of which the following are exposed:</p>
<p><b>#pulseaudio-slider</b>: <br/> Controls the style of the box <b>around</b> the slider and bar.</p>
<p><b>#pulseaudio-slider slider</b>: <br/> Controls the style of the slider handle.</p>
<p><b>#pulseaudio-slider trough</b>: <br/> Controls the style of the part of the bar that has not been filled.</p>
<p><b>#pulseaudio-slider highlight</b>: <br/> Controls the style of the part of the bar that has been filled.</p> <h3>STYLE EXAMPLE</h3> <pre>#pulseaudio-slider slider {
    min-height: 0px;
    min-width: 0px;
    opacity: 0;
    background-image: none;
    border: none;
    box-shadow: none;
}
#pulseaudio-slider trough {
    min-height: 80px;
    min-width: 10px;
    border-radius: 5px;
    background: black;
}
#pulseaudio-slider highlight {
    min-width: 10px;
    border-radius: 5px;
    background: green;
}</pre>
