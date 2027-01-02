---
title: "yambar-modules-mem(5)"
name: "yambar-modules-mem"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-mem/"
description: "mem – This module provides the memory usage"
---

<p>mem – This module provides the memory usage</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>free</td> <td>int</td> <td>Free memory in bytes</td> </tr> <tr> <td>used</td> <td>int</td> <td>Used memory in bytes</td> </tr> <tr> <td>total</td> <td>int</td> <td>Total memory in bytes</td> </tr> <tr> <td>percent_free</td> <td>range</td> <td>Free memory in percent</td> </tr> <tr> <td>percent_used</td> <td>range</td> <td>Used memory in percent</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>poll-interval</td> <td>string</td> <td>no</td> <td>Refresh interval of the memory usage stats in milliseconds (default=500). Cannot be less then 250ms.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - mem:
        poll-interval: 2500
        content:
          string: {text: &quot;{used:mb}MB&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
