---
title: "wob.ini(5)"
name: "wob-ini"
section: "5"
letter: "w"
url: "/docs/linux/man/5-wob-ini/"
description: "wob.ini – wob configuration file"
---

<p>wob.ini – wob configuration file</p>
<p>You can run `wob -vv` to find the default values.</p> <h2>SECTION: default</h2>
<p><b>timeout</b></p>
<p>Timeout after which wob hides itself, in milliseconds.</p>
<p><b>max</b></p>
<p>This value will be represented as fully filled bar.</p>
<p><b>width</b></p>
<p>Width of wob, in pixels.</p>
<p><b>height</b></p>
<p>Height of wob, in pixels.</p>
<p><b>border_offset</b></p>
<p>Border offset, in pixels.</p>
<p><b>border_size</b></p>
<p>Border size, in pixels.</p>
<p><b>bar_padding</b></p>
<p>Bar padding, in pixels.</p>
<p><b>anchor</b></p>
<p>Anchor point, combination of <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>center</b>.</p><p>Example: <b>bottom</b> <b>right</b></p> <p><b>margin</b></p>
<p>Anchor margin, in pixels. Either as a single value or 4 values (top right bottom left).</p>
<p><b>border_color</b></p>
<p>Border color, in RRGGBB[AA] format.</p>
<p><b>background_color</b></p>
<p>Background color, in RRGGBB[AA] format.</p>
<p><b>bar_color</b></p>
<p>Bar color, in RRGGBB[AA] format.</p>
<p><b>overflow_mode</b></p>
<p>Overflow mode, one of <b>wrap</b>, and <b>nowrap</b>.</p><p><b>wrap</b>: wrap value so <b>max</b> + 20 will be displayed as 20</p>
<p><b>nowrap</b> values &gt; <b>max</b> will be displayed as just <b>max</b></p> <p><b>overflow_bar_color</b></p>
<p>Overflow bar color, in RRGGBB[AA] format.</p>
<p><b>overflow_background_color</b></p>
<p>Overflow background color, in RRGGBB[AA] format.</p>
<p><b>overflow_border_color</b></p>
<p>Overflow border color, in RRGGBB[AA] format.</p>
<p><b>orientation</b></p>
<p>Orientation of the bar, one of <b>horizontal</b> and <b>vertical</b>.</p><p><b>width</b> and <b>height</b> is kept as is, you most likely want to set <b>height</b> greater than <b>width</b> in <b>vertical</b> mode</p> <h2>SECTION: output.*</h2>
<p>Replace <b>*</b> with user friendly name of your choosing.</p>
<p><b>match</b></p>
<p>Substring to match the output.</p><p>Example: DP-1, Dell U2722DE</p> <p><b>width</b></p>
<p>Width of wob, in pixels.</p>
<p><b>height</b></p>
<p>Height of wob, in pixels.</p>
<p><b>border_offset</b></p>
<p>Border offset, in pixels.</p>
<p><b>border_size</b></p>
<p>Border size, in pixels.</p>
<p><b>bar_padding</b></p>
<p>Bar padding, in pixels.</p>
<p><b>anchor</b></p>
<p>Anchor point, combination of <b>top</b>, <b>left</b>, <b>right</b>, <b>bottom</b>, <b>center</b>.</p><p>Example: <b>bottom</b> <b>right</b></p> <p><b>margin</b></p>
<p>Anchor margin, in pixels. Either as a single value or 4 values (top right bottom left).</p> <h2>SECTION: style.*</h2>
<p><b>border_color</b></p>
<p>Border color, in RRGGBB[AA] format.</p>
<p><b>background_color</b></p>
<p>Background color, in RRGGBB[AA] format.</p>
<p><b>bar_color</b></p>
<p>Bar color, in RRGGBB[AA] format.</p>
<p><b>overflow_bar_color</b></p>
<p>Overflow bar color, in RRGGBB[AA] format.</p>
<p><b>overflow_background_color</b></p>
<p>Overflow background color, in RRGGBB[AA] format.</p>
<p><b>overflow_border_color</b></p>
<p>Overflow border color, in RRGGBB[AA] format.</p> <h2>EXAMPLE</h2> <pre>timeout = 1000
max = 100
bar_color = FFFFFF
[output.left]
name = DP-1
[output.ips]
match = DELL U2722DE
width = 200
height = 30
[style.muted]
background_color = 032cfc</pre> <h2>See also</h2>
<p><b>wob</b>(1)</p>
