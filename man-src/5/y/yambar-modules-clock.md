---
title: "yambar-modules-clock(5)"
name: "yambar-modules-clock"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-clock/"
description: "clock – This module provides the current date and time"
---

<p>clock – This module provides the current date and time</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>time</td> <td>string</td> <td>Current time, formatted using the <i>time-format</i> attribute</td> </tr> <tr> <td>date</td> <td>string</td> <td>Current date, formatted using the <i>date-format</i> attribute</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>time-format</td> <td>string</td> <td>no</td> <td><b>strftime</b> formatter for the <i>time</i> tag (default=<b>%H:%M</b>)</td> </tr> <tr> <td>date-format</td> <td>string</td> <td>no</td> <td><b>strftime</b> formatter for the <i>date</i> date (default=<b>%x</b>)</td> </tr> <tr> <td>utc</td> <td>bool</td> <td>no</td> <td>Use GMT instead of local timezone (default=false)</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - clock:
        time-format: &quot;%H:%M %Z&quot;
        content:
          string: {text: &quot;{date} {time}&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
