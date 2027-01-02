---
title: "yambar-modules-battery(5)"
name: "yambar-modules-battery"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-battery/"
description: "battery – This module reads battery status"
---

<p>battery – This module reads battery status</p> <h2>DESCRIPTION</h2>
<p>This module reads battery status from <i>/sys/class/power_supply</i> and uses <b>udev</b> to monitor for changes.</p>
<p>Note that it is common (and &quot;normal&quot;) for batteries to be in the state <b>unknown</b> under certain conditions.</p>
<p>For example, some have been seen to enter the <b>unknown</b> state when charging and the capacity reaches ~90%. The battery then stays in <b>unknown</b>, rather than <b>charging</b>, until it has been fully charged and enters the state <b>full</b>.</p>
<p>This does not happen with all batteries, and other batteries may enter the state <b>unknown</b> under other conditions.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>string</td> <td>Battery device name</td> </tr> <tr> <td>manufacturer</td> <td>string</td> <td>Name of the battery manufacturer</td> </tr> <tr> <td>model</td> <td>string</td> <td>Battery model name</td> </tr> <tr> <td>state</td> <td>string</td> <td>One of <b>full</b>, <b>not charging</b>, <b>charging</b>, <b>discharging</b> or <b>unknown</b></td> </tr> <tr> <td>capacity</td> <td>range</td> <td>capacity left, in percent</td> </tr> <tr> <td>estimate</td> <td>string</td> <td>Estimated time left (to empty while discharging, or to full while charging), formatted as HH:MM.</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>string</td> <td>yes</td> <td>Battery device name (one of the names in <b>/sys/class/power_supply</b>)</td> </tr> <tr> <td>poll-interval</td> <td>int</td> <td>no</td> <td>How often, in milliseconds, to poll for capacity changes (default=<b>60000</b>). Set to `0` to disable polling (<b>warning</b>: many batteries do not support asynchronous reporting). Cannot be less than 250ms.</td> </tr> <tr> <td>battery-scale</td> <td>int</td> <td>no</td> <td>How much to scale down the battery charge amount. Some batteries report too high resulting in bad discharge estimates. Default=1.</td> </tr> <tr> <td>smoothing-secs</td> <td>int</td> <td>no</td> <td>How many seconds to perform smoothing over for battery discharge estimates. Default=100s.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - battery:
        name: BAT0
        poll-interval: 30000
        content:
          string: {text: &quot;BAT: {capacity}% {estimate}&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
