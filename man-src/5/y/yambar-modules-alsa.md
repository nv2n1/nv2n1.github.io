---
title: "yambar-modules-alsa(5)"
name: "yambar-modules-alsa"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-alsa/"
description: "alsa – Monitors an alsa soundcard for volume and mute/unmute changes"
---

<p>alsa – Monitors an alsa soundcard for volume and mute/unmute changes</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>online</td> <td>bool</td> <td>True when the ALSA device has successfully been opened</td> </tr> <tr> <td>dB</td> <td>range</td> <td>Volume level (in dB), with min and max as start and end range values.</td> </tr> <tr> <td>volume</td> <td>range</td> <td>Volume level (raw), with min and max as start and end range values</td> </tr> <tr> <td>percent</td> <td>range</td> <td>Volume level, as a percentage. This value is based on the <b>dB</b> tag if available, otherwise the <b>volume</b> tag.</td> </tr> <tr> <td>muted</td> <td>bool</td> <td>True if muted, otherwise false</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>card</td> <td>string</td> <td>yes</td> <td>The soundcard name. <b>default</b> might work.</td> </tr> <tr> <td>mixer</td> <td>string</td> <td>yes</td> <td>Mixer channel to monitor. <i>Master</i> might work.</td> </tr> <tr> <td>volume</td> <td>string</td> <td>no</td> <td>The name of the channel to use as source for the volume level (default: first available channel, usually &quot;Front Left&quot;).</td> </tr> <tr> <td>muted</td> <td>string</td> <td>no</td> <td>The name of the channel to use as source for the muted state (default: first available channel, usually &quot;Front Left&quot;).</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - alsa:
        card: hw:PCH
        mixer: Master
        content: {string: {text: &quot;{volume}&quot;}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
