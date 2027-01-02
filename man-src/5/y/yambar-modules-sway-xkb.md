---
title: "yambar-modules-sway-xkb(5)"
name: "yambar-modules-sway-xkb"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-sway-xkb/"
description: "sway-xkb – This module monitor input devices' active XKB layout"
---

<p>sway-xkb – This module monitor input devices' active XKB layout</p> <h2>DESCRIPTION</h2>
<p>This module uses <b>Sway</b> extensions to the I3 IPC API to monitor input devices' active XKB layout. As such, it requires Sway to be running.</p>
<p><b>Note</b> that the <i>content</i> configuration option is a <b>template</b>; <b>sway-xkb</b> will instantiate a particle list, where each item is instantiated from this template, and represents an input device.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>id</td> <td>string</td> <td>Input device identifier</td> </tr> <tr> <td>layout</td> <td>string</td> <td>The input device's currently active XKB layout</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>identifiers</td> <td>list of strings</td> <td>yes</td> <td>Identifiers of input devices to monitor. Use <i>swaymsg -t get_inputs</i> to see available devices.</td> </tr> <tr> <td>content</td> <td>particle</td> <td>yes</td> <td>A particle template; each existing input device will be instantiated with this template.</td> </tr> <tr> <td>left-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, in the left side of each rendered input device</td> </tr> <tr> <td>right-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the right side of each rendered input device</td> </tr> <tr> <td>spacing</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-spacing</i> and <i>right-spacing</i></td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - sway-xkb:
        identifiers:
          - 1523:7:HID_05f3:0007
          - 7247:2:USB_USB_Keykoard
        spacing: 5
        content: {string: {text: &quot;{id}: {layout}&quot;}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules-xkb</b>(5), <b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
