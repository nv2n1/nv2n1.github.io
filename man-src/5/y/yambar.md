---
title: "yambar(5)"
name: "yambar"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar/"
description: "yambar – configuration file"
---

<p>yambar – configuration file</p> <h2>DESCRIPTION</h2>
<p>A yambar configuration file is a yaml formatted document containing an associative array named <i>bar</i>. You may define other top-level entities and reference them using anchors.</p>
<p>Besides the normal yaml types, there are a couple of yambar specific types that are frequently used:</p>

<dl> 
<dt>•</dt> 
<dd><b>font</b>: this is a comma separated list of fonts in <i>fontconfig</i> format. Example of valid values:</dd>
</dl> <ul> <li>Font Awesome 6 Brands</li> <li>Font Awesome 6 Free:style=solid</li> <li>Dina:pixelsize=10:slant=italic</li> <li>Dina:pixelsize=10:weight=bold</li>
</ul> <dl> 
<dt>•</dt> 
<dd><b>color</b>: an rgba hexstring; <i>RRGGBBAA</i>. Examples:</dd>
</dl> <ul> <li>ffffffff: white, no transparency</li> <li>000000ff: black, no transparency</li> <li>00ff00ff: green, no transparency</li> <li>ff000099: red, semi-transparent</li>
</ul> <h2>FORMAT</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>height</td> <td>int</td> <td>yes</td> <td>The height of the bar, in pixels (<b>not</b> including border)</td> </tr> <tr> <td>location</td> <td>enum</td> <td>yes</td> <td>one of <i>top</i> or <i>bottom</i></td> </tr> <tr> <td>background</td> <td>color</td> <td>yes</td> <td>Background color</td> </tr> <tr> <td>monitor</td> <td>string</td> <td>no</td> <td>Monitor to place the bar on. If not specified, the primary monitor will be used</td> </tr> <tr> <td>layer</td> <td>string</td> <td>no</td> <td>Layer to put bar on. One of <i>overlay</i>, <i>top</i>, <i>bottom</i> or <i>background</i>. Wayland only. Default: <i>bottom</i>.</td> </tr> <tr> <td>left-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, added <b>before</b> each module</td> </tr> <tr> <td>right-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, added <b>after</b> each module</td> </tr> <tr> <td>spacing</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-spacing</i> and <i>right-spacing</i></td> </tr> <tr> <td>left-margin</td> <td>int</td> <td>no</td> <td>Left-side margin, in pixels</td> </tr> <tr> <td>right-margin</td> <td>int</td> <td>no</td> <td>Right-side margin, in pixels</td> </tr> <tr> <td>margin</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-margin</i> and <i>right-margin</i></td> </tr> <tr> <td>border</td> <td>associative array</td> <td>no</td> <td>Configures the border around the status bar</td> </tr> <tr> <td>border.left-width</td> <td>int</td> <td>no</td> <td>Width of the border on the left side, in pixels</td> </tr> <tr> <td>border.right-width</td> <td>int</td> <td>no</td> <td>Width of the border on the right side, in pixels</td> </tr> <tr> <td>border.top-width</td> <td>int</td> <td>no</td> <td>Width of the border on the top side, in pixels</td> </tr> <tr> <td>border.bottom-width</td> <td>int</td> <td>no</td> <td>Width of the border on the bottom side, in pixels</td> </tr> <tr> <td>border.width</td> <td>int</td> <td>no</td> <td>Short-hand for setting <i>border.left/right/top/bottom-width</i></td> </tr> <tr> <td>border.color</td> <td>color</td> <td>no</td> <td>The color of the border</td> </tr> <tr> <td>border.left-margin</td> <td>int</td> <td>no</td> <td>Left-side margin, in pixels, from screen edge to bar</td> </tr> <tr> <td>border.right-margin</td> <td>int</td> <td>no</td> <td>Right-side margin, in pixels, from screen edge to bar</td> </tr> <tr> <td>border.top-margin</td> <td>int</td> <td>no</td> <td>Top margin, in pixels, from screen edge to bar</td> </tr> <tr> <td>border.bottom-margin</td> <td>int</td> <td>no</td> <td>Bottom margin, in pixels, from screen edge to bar</td> </tr> <tr> <td>border.margin</td> <td>int</td> <td>no</td> <td>Short-hand for setting <i>border.left/right/top/bottom-margin</i></td> </tr> <tr> <td>font</td> <td>font</td> <td>no</td> <td>Default font to use in modules and particles. May also be a comma separated list of several fonts, in which case the first font is the primary font, and the rest fallback fonts. These are yambar custom fallback fonts that will be searched before the fontconfig provided fallback list.</td> </tr> <tr> <td>font-shaping</td> <td>enum</td> <td>no</td> <td>Default setting for font-shaping, for use in particles. One of <i>full</i> or <i>none</i>. When set to <i>full</i> (the default), strings will be &quot;shaped&quot; using HarfBuzz. Requires support in fcft.</td> </tr> <tr> <td>foreground</td> <td>color</td> <td>no</td> <td>Default foreground (text) color to use</td> </tr> <tr> <td>trackpad-sensitivity</td> <td>int</td> <td>no</td> <td>How easy it is to trigger wheel-up and wheel-down on-click handlers. Higher values means you need to drag your finger a longer distance. The default is 30.</td> </tr> <tr> <td>left</td> <td>list</td> <td>no</td> <td>Left-aligned modules (see <b>yambar-modules</b>(5))</td> </tr> <tr> <td>center</td> <td>list</td> <td>no</td> <td>Center-aligned modules (see <b>yambar-modules</b>(5))</td> </tr> <tr> <td>right</td> <td>list</td> <td>no</td> <td>Right-aligned modules (see <b>yambar-modules</b>(5))</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>Top-oriented bar with a single, right-aligned, module: the <b>clock</b>, rendered as a simple string displaying only the time (not date).</p>
 <pre>bar:
  location: top
  height: 26
  background: 00000066
  right:
    - clock:
        content:
          - string: {text: &quot;{time}&quot;}</pre> <h2>FILES</h2>
<p>The configuration file is searched for (in this order):</p>

<ul> <li><i>$XDG_CONFIG_HOME/yambar/config.yml</i></li> <li><i>$HOME/.config/yambar/config.yml</i></li>
</ul> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
