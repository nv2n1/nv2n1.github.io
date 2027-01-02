---
title: "waybar-backlight-slider(5)"
name: "waybar-backlight-slider"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-backlight-slider/"
description: "waybar – backlight slider module"
---

<p>waybar – backlight slider module</p> <h2>DESCRIPTION</h2>
<p>The <b>backlight slider</b> module displays and controls the current brightness of the default or preferred device.</p>
<p>The brightness can be controlled by dragging the slider across the bar or clicking on a specific position.</p> <h2>CONFIGURATION</h2>
<p><b>min</b>: <br/> typeof: int <br/> default: 0 <br/> The minimum volume value the slider should display and set.</p>
<p><b>max</b>: <br/> typeof: int <br/> default: 100 <br/> The maximum volume value the slider should display and set.</p>
<p><b>orientation</b>: <br/> typeof: string <br/> default: horizontal <br/> The orientation of the slider. Can be either `horizontal` or `vertical`.</p>
<p><b>device</b>: <br/> typeof: string <br/> The name of the preferred device to control. If left empty, a device will be chosen automatically.</p>
<p><b>expand</b>: <br/> typeof: bool <br/> default: false <br/> Enables this module to consume all left over space dynamically.</p> <h2>EXAMPLES</h2> <pre>&quot;modules-right&quot;: [
    &quot;backlight/slider&quot;,
],
&quot;backlight/slider&quot;: {
    &quot;min&quot;: 0,
    &quot;max&quot;: 100,
    &quot;orientation&quot;: &quot;horizontal&quot;,
    &quot;device&quot;: &quot;intel_backlight&quot;
}</pre> <h2>STYLE</h2>
<p>The slider is a component with multiple CSS Nodes, of which the following are exposed:</p>
<p><b>#backlight-slider</b>: <br/> Controls the style of the box <b>around</b> the slider and bar.</p>
<p><b>#backlight-slider slider</b>: <br/> Controls the style of the slider handle.</p>
<p><b>#backlight-slider trough</b>: <br/> Controls the style of the part of the bar that has not been filled.</p>
<p><b>#backlight-slider highlight</b>: <br/> Controls the style of the part of the bar that has been filled.</p> <h3>STYLE EXAMPLE</h3> <pre>#backlight-slider slider {
    min-height: 0px;
    min-width: 0px;
    opacity: 0;
    background-image: none;
    border: none;
    box-shadow: none;
}
#backlight-slider trough {
    min-height: 80px;
    min-width: 10px;
    border-radius: 5px;
    background-color: black;
}
#backlight-slider highlight {
    min-width: 10px;
    border-radius: 5px;
    background-color: red;
}</pre>
