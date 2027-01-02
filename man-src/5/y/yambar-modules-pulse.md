---
title: "yambar-modules-pulse(5)"
name: "yambar-modules-pulse"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-pulse/"
description: "pulse – Monitors a PulseAudio source and/or sink"
---

<p>pulse – Monitors a PulseAudio source and/or sink</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>online</td> <td>bool</td> <td>True when connected to the PulseAudio server</td> </tr> <tr> <td>sink_online</td> <td>bool</td> <td>True when the sink is present</td> </tr> <tr> <td>source_online</td> <td>bool</td> <td>True when the source is present</td> </tr> <tr> <td>sink_percent</td> <td>range</td> <td>Sink volume level, as a percentage</td> </tr> <tr> <td>source_percent</td> <td>range</td> <td>Source volume level, as a percentage</td> </tr> <tr> <td>sink_muted</td> <td>bool</td> <td>True if the sink is muted, otherwise false</td> </tr> <tr> <td>source_muted</td> <td>bool</td> <td>True if the source is muted, otherwise false</td> </tr> <tr> <td>sink_port</td> <td>string</td> <td>Description of the active sink port</td> </tr> <tr> <td>source_port</td> <td>string</td> <td>Description of the active source port</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>sink</td> <td>string</td> <td>no</td> <td>Name of sink to monitor (default: <i>@DEFAULT_SINK@</i>).</td> </tr> <tr> <td>source</td> <td>string</td> <td>no</td> <td>Name of source to monitor (default: <i>@DEFAULT_SOURCE@</i>).</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - pulse:
	    content: 
		  string: {text: &quot;{sink_percent}% ({sink_port})&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
