---
title: "iwgtk(5)"
name: "iwgtk"
section: "5"
letter: "i"
url: "/docs/linux/man/5-iwgtk/"
description: "iwgtk – Configuration file"
---

<p>iwgtk – Configuration file</p> <h2>LOCATION</h2>
<p>The system-wide configuration file is located at <b>$(sysconfdir)/iwgtk.conf</b>. <b>$(sysconfdir)</b> is usually either <b>/etc</b> or <b>/usr/local/etc</b>, depending on your build-time <b>prefix</b> setting. <b>iwgtk.conf</b> can be copied to <b>~/.config/iwgtk.conf</b> if user-specific configuration is desired. If a user configuration file exists, then the system-wide configuration file will be ignored.</p> <h2>SYNTAX</h2>
<p>The configuration file uses the &quot;key file&quot; syntax, which consists of groups of key-value pairs. Blank lines are ignored, and lines beginning with a &quot;#&quot; are considered comments.</p>
<p>Groups are started by a header line containing the group name enclosed in square brackets. A group is ended implicitly by the start of the next group or by the end of the file. Every option must be contained in a group. If a group contains the same option key multiple times, the last occurrence wins. Unrecognized group or option keys are silently ignored. Any option which is not explicitly specified will take on its default value. Group names, option keys, and values are all case-sensitive.</p>
<p>Options have the form key=value. Spaces before or after the '=' character are ignored. Newline, tab, carriage return and backslash characters in values must be escaped as \n, \t, \r, and \\, respectively. To preserve leading spaces in values, these may be escaped as \s.</p>
<p>Possible option types include strings, integers, and booleans. Boolean options must be specified as either &quot;true&quot; or &quot;false&quot;. Although colors are technically specified as strings, they are regarded herein as a distinct type.</p> <h2>COLOR VALUES</h2>
<p>Color values may consist of:</p>
<ul> <li>A standard name (Taken from the CSS specification).</li> <li>A hexadecimal value in the form &quot;#rgb&quot;, &quot;#rrggbb&quot;, &quot;#rrrgggbbb&quot; or &quot;#rrrrggggbbbb&quot;</li> <li>A hexadecimal value in the form &quot;#rgba&quot;, &quot;#rrggbbaa&quot;, or &quot;#rrrrggggbbbbaaaa&quot;</li> <li>A RGB color in the form &quot;rgb(r,g,b)&quot; (In this case the color will have full opacity)</li> <li>A RGBA color in the form &quot;rgba(r,g,b,a)&quot;</li>
</ul>
<p>Where &quot;r&quot;, &quot;g&quot;, &quot;b&quot;, and &quot;a&quot; are respectively the red, green, blue and alpha color values. In the last two cases, &quot;r&quot;, &quot;g&quot;, and &quot;b&quot; are either integers in the range 0 to 255 or percentage values in the range 0% to 100%, and &quot;a&quot; is a floating point value in the range 0 to 1.</p>
<p>See: https://docs.gtk.org/gdk4/method.RGBA.parse.html</p>
<p>List of standard color names: <br/> https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/color_keywords</p> <h2>OPTIONS</h2> <h3>[indicator.colors.station]</h3>
<p>Indicator icon colors: station mode</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>connected</td> <td>color</td> <td>lime</td> </tr> <tr> <td>connecting</td> <td>color</td> <td>yellow</td> </tr> <tr> <td>disconnected</td> <td>color</td> <td>gray</td> </tr>
</table>
 <h3>[indicator.colors.ap]</h3>
<p>Indicator icon colors: AP mode</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>up</td> <td>color</td> <td>lime</td> </tr> <tr> <td>down</td> <td>color</td> <td>gray</td> </tr>
</table>
 <h3>[indicator.colors.adhoc]</h3>
<p>Indicator icon colors: ad-hoc mode</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>up</td> <td>color</td> <td>lime</td> </tr> <tr> <td>down</td> <td>color</td> <td>gray</td> </tr>
</table>
 <h3>[indicator.colors.disabled]</h3>
<p>Indicator icon colors: disabled device or adapter</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>device</td> <td>color</td> <td>gray</td> </tr> <tr> <td>adapter</td> <td>color</td> <td>gray</td> </tr>
</table>
 <h3>[network.colors]</h3>
<p>Available network list - Signal strength icon colors</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>connected</td> <td>color</td> <td>lime</td> </tr> <tr> <td>connecting</td> <td>color</td> <td>yellow</td> </tr> <tr> <td>known</td> <td>color</td> <td>darkgreen</td> </tr> <tr> <td>unknown</td> <td>color</td> <td>gray</td> </tr> <tr> <td>hidden</td> <td>color</td> <td>gray</td> </tr>
</table>
 <h3>[known-network]</h3>
<p>Known network list - last connection date/time - format string</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>last-connection-time.format</td> <td>string</td> <td>%x\n%l:%M %p</td> </tr>
</table>
 <h3>[window]</h3>
<p>Dark mode and window dimensions</p>

<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Type</b></td> <td style="text-align: center;"><b>Default value</b></td> </tr> <tr> <td>dark</td> <td>boolean</td> <td>false</td> </tr> <tr> <td>width</td> <td>integer</td> <td>440</td> </tr> <tr> <td>height</td> <td>integer</td> <td>600</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><i>iwgtk</i>(1)</p>
