---
title: "yambar-modules-foreign-toplevel(5)"
name: "yambar-modules-foreign-toplevel"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-foreign-toplevel/"
description: "foreign-toplevel – This module provides information about toplevel windows in Wayland"
---

<p>foreign-toplevel – This module provides information about toplevel windows in Wayland</p> <h2>DESCRIPTION</h2>
<p>This module uses the <i>wlr foreign toplevel management</i> Wayland protocol to provide information about currently open windows, such as their application ID, window title, and their current state (maximized/minimized/fullscreen/activated).</p>
<p>The configuration for the foreign-toplevel module specifies a <i>template</i> particle. This particle will be instantiated once for each window.</p>
<p>Note: Wayland only.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>app-id</td> <td>string</td> <td>The application ID (typically the application name)</td> </tr> <tr> <td>title</td> <td>string</td> <td>The window title</td> </tr> <tr> <td>maximized</td> <td>bool</td> <td>True if the window is currently maximized</td> </tr> <tr> <td>minimized</td> <td>bool</td> <td>True if the window is currently minimized</td> </tr> <tr> <td>fullscreen</td> <td>bool</td> <td>True if the window is currently fullscreened</td> </tr> <tr> <td>activated</td> <td>bool</td> <td>True if the window is currently activated (i.e. has focus)</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>content</td> <td>particle</td> <td>yes</td> <td>Template particle that will be instantiated once for each window</td> </tr> <tr> <td>all-monitors</td> <td>bool</td> <td>no</td> <td>When set to true, only windows on the same monitor the bar will be used. The default is false.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - foreign-toplevel:
        content:
          map:
            conditions:
              ~activated: {empty: {}}
              activated:
                - string: {text: &quot;{app-id}: {title}&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
