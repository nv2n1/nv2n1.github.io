---
title: "yambar-modules-cpu(5)"
name: "yambar-modules-cpu"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-cpu/"
description: "cpu – This module provides the CPU usage"
---

<p>cpu – This module provides the CPU usage</p> <h2>DESCRIPTION</h2>
<p>This module reports CPU usage, in percent. The <i>content</i> particle is a template that is instantiated once for each core, and once for the total CPU usage.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>id</td> <td>int</td> <td>Core ID. 0..n represents individual cores, and -1 represents the total usage</td> </tr> <tr> <td>cpu</td> <td>range</td> <td>Current usage of CPU core {id}, in percent</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>poll-interval</td> <td>int</td> <td>no</td> <td>Refresh interval of the CPU usage stats in milliseconds (default=500). Cannot be less then 250ms.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <h3>Display total CPU usage as a number</h3> <pre>bar:
  left:
    - cpu:
        poll-interval: 2500
        content:
          map:
            conditions:
              id &lt; 0:
                - string: {text: , font: Font Awesome 6 Free:style=solid}
                - string: {text: &quot;{cpu}%&quot;}</pre> <h3>Display a vertical bar for each core</h3> <pre>bar:
  left:
    - cpu:
        poll-interval: 2500
        content:
          map:
            conditions:
              id &gt;= 0:
                - ramp:
                    tag: cpu
                    items:
                      - string: {text: ▁}
                      - string: {text: ▂}
                      - string: {text: ▃}
                      - string: {text: ▄}
                      - string: {text: ▅}
                      - string: {text: ▆}
                      - string: {text: ▇}
                      - string: {text: █}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
