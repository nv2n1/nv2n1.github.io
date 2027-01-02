---
title: "yambar-modules-xkb(5)"
name: "yambar-modules-xkb"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-xkb/"
description: "xkb – This module monitors the currently active XKB keyboard layout"
---

<p>xkb – This module monitors the currently active XKB keyboard layout</p> <h2>DESCRIPTION</h2>
<p>This module monitors the currently active XKB keyboard layout and lock-key states.</p>
<p>Note: this module is X11 only. It does not work in Wayland.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>string</td> <td>Name of currently selected layout, long version (e.g. &quot;English (US)&quot;)</td> </tr> <tr> <td>symbol</td> <td>string</td> <td>Name of currently selected layout, short version (e.g. &quot;us&quot;)</td> </tr> <tr> <td>caps_lock</td> <td>bool</td> <td>True if <b>CapsLock</b> is enabled</td> </tr> <tr> <td>num_lock</td> <td>bool</td> <td>True if <b>NumLock</b> is enabled</td> </tr> <tr> <td>scroll_lock</td> <td>bool</td> <td>True if <b>ScrollLock</b> is enabled</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<p>No additional attributes supported, only the generic ones (see <b>GENERIC CONFIGURATION</b> in <b>yambar-modules</b>(5))</p> <h2>EXAMPLES</h2> <pre>bar:
  left:
    - xkb:
        content:
          string: {text: &quot;{symbol}&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules-sway-xkb</b>(5), <b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
