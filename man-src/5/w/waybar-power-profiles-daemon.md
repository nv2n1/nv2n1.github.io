---
title: "waybar-power-profiles-daemon(5)"
name: "waybar-power-profiles-daemon"
section: "5"
letter: "w"
url: "/docs/linux/man/5-waybar-power-profiles-daemon/"
description: "waybar – power-profiles-daemon module"
---

<p>waybar – power-profiles-daemon module</p> <h2>DESCRIPTION</h2>
<p>The <b>power-profiles-daemon</b> module displays the active power-profiles-daemon profile and cycle through the available profiles on click.</p> <h2>FILES</h2>
<p>$XDG_CONFIG_HOME/waybar/config</p> <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td style="text-align: center;"><b>Option</b></td> <td style="text-align: center;"><b>Typeof</b></td> <td style="text-align: center;"><b>Default</b></td> <td style="text-align: center;"><b>Description</b></td> </tr> <tr> <td><b>format</b></td> <td>string</td> <td>&quot;{icon}&quot;</td> <td>Message displayed on the bar. {icon} and {profile} are respectively substituted with the icon representing the active profile and its full name.</td> </tr> <tr> <td><b>tooltip-format</b></td> <td>string</td> <td>&quot;Power profile: {profile}\nDriver: {driver}&quot;</td> <td>Messaged displayed in the module tooltip. {icon} and {profile} are respectively substituted with the icon representing the active profile and its full name.</td> </tr> <tr> <td><b>tooltip</b></td> <td>bool</td> <td>true</td> <td>Display the tooltip.</td> </tr> <tr> <td><b>format-icons</b></td> <td>object</td> <td>See default value in the example below.</td> <td>Icons used to represent the various power-profile. <b>Note</b>: the default configuration uses the font-awesome icons. You may want to override it if you don't have this font installed on your system.</td> </tr> <tr> <td><b>expand</b>:</td> <td>bool</td> <td>false</td> <td>Enables this module to consume all left over space dynamically.</td> </tr>
</table>
 <h2>CONFIGURATION EXAMPLES</h2>
<p>Compact display (default config):</p>
 <pre>&quot;power-profiles-daemon&quot;: {
  &quot;format&quot;: &quot;{icon}&quot;,
  &quot;tooltip-format&quot;: &quot;Power profile: {profile}nDriver: {driver}&quot;,
  &quot;tooltip&quot;: true,
  &quot;format-icons&quot;: {
    &quot;default&quot;: &quot;&quot;,
    &quot;performance&quot;: &quot;&quot;,
    &quot;balanced&quot;: &quot;&quot;,
    &quot;power-saver&quot;: &quot;&quot;
  }
}</pre> <p>Display the full profile name:</p>
 <pre>&quot;power-profiles-daemon&quot;: {
  &quot;format&quot;: &quot;{icon}   {profile}&quot;,
  &quot;tooltip-format&quot;: &quot;Power profile: {profile}nDriver: {driver}&quot;,
  &quot;tooltip&quot;: true,
  &quot;format-icons&quot;: {
    &quot;default&quot;: &quot;&quot;,
    &quot;performance&quot;: &quot;&quot;,
    &quot;balanced&quot;: &quot;&quot;,
    &quot;power-saver&quot;: &quot;&quot;
  }
}</pre>
