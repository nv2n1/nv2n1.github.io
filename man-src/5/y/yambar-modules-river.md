---
title: "yambar-modules-river(5)"
name: "yambar-modules-river"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-river/"
description: "river – This module provides information about the river tags"
---

<p>river – This module provides information about the river tags</p> <h2>DESCRIPTION</h2>
<p>This module uses river's (https://github.com/ifreund/river, a dynamic tiling Wayland compositor) status protocol to provide information about the river tags.</p>
<p>It has an interface similar to the i3/sway module.</p>
<p>The configuration for the river module specifies one <i>title</i> particle, which will be instantiated once for each seat, with tags representing the seats' name, the title of the seats' currently focused view, and its current river &quot;mode&quot;.</p>
<p>It also specifies a <i>content</i> template particle, which is instantiated once for all 32 river tags. This means you probably want to use a <b>map</b> particle to hide unused river tags.</p> <h2>TAGS (for the content particle)</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>id</td> <td>int</td> <td>River tag number</td> </tr> <tr> <td>urgent</td> <td>bool</td> <td>True if the river tag has at least one urgent view.</td> </tr> <tr> <td>visible</td> <td>bool</td> <td>True if the river tag is focused by at least one output (i.e. visible on at least one monitor).</td> </tr> <tr> <td>focused</td> <td>bool</td> <td>True if the river tag is <i>visible</i> and has keyboard focus.</td> </tr> <tr> <td>occupied</td> <td>bool</td> <td>True if the river tag has views (i.e. windows).</td> </tr> <tr> <td>state</td> <td>string</td> <td>Set to <b>urgent</b> if <i>urgent</i> is true, <b>focused</b> if <i>focused</i> is true, <b>unfocused</b> if <i>visible</i> is true, but <i>focused</i> is false, or <b>invisible</b> if the river tag is not visible on any monitors.</td> </tr>
</table>
 <h2>TAGS (for the title particle)</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>seat</td> <td>string</td> <td>The name of the seat.</td> </tr> <tr> <td>title</td> <td>string</td> <td>The seat's focused view's title.</td> </tr> <tr> <td>mode</td> <td>string</td> <td>The seat's current mode (entered with e.g. <b>riverctl enter-mode foobar</b>).</td> </tr> <tr> <td>layout</td> <td>string</td> <td>Current layout of the output currently focused by the seat.</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>title</td> <td>particle</td> <td>no</td> <td>Particle that will be instantiated with the <i>seat</i> and <i>title</i> tags.</td> </tr> <tr> <td>content</td> <td>particle</td> <td>yes</td> <td>Template particle that will be instantiated once for all of the 32 river tags.</td> </tr> <tr> <td>all-monitors</td> <td>bool</td> <td>no</td> <td>When set to false (the default), tags reflect river tags and seats for the monitor yambar is on only. When set to true, tags reflect the union of all monitors.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - river:
        title: {string: { text: &quot;{seat} - {title} ({layout}/{mode})&quot; }}
        content:
          map:
            conditions:
              ~occupied: {empty: {}}
              occupied:
                string:
                  margin: 5
                  text: &quot;{id}: {state}&quot;</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
