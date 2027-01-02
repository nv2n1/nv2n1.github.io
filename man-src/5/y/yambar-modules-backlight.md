---
title: "yambar-modules-backlight(5)"
name: "yambar-modules-backlight"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-backlight/"
description: "backlight – This module reads monitor backlight status"
---

<p>backlight – This module reads monitor backlight status</p> <h2>DESCRIPTION</h2>
<p>This module reads monitor backlight status from <i>/sys/class/backlight</i>, and uses <b>udev</b> to monitor for changes.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>brightness</td> <td>range</td> <td>The current brightness level, in absolute value</td> </tr> <tr> <td>percent</td> <td>range</td> <td>The current brightness level, in percent</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>string</td> <td>yes</td> <td>The backlight device's name (one of the names in <b>/sys/class/backlight</b>)</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - backlight:
        name: intel_backlight
        content:
          string: {text: &quot;backlight: {percent}%&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
