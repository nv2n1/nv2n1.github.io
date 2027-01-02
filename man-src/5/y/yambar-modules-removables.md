---
title: "yambar-modules-removables(5)"
name: "yambar-modules-removables"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-removables/"
description: "removables – This module detects removable drives"
---

<p>removables – This module detects removable drives</p> <h2>DESCRIPTION</h2>
<p>This module detects removable drives (USB sticks, CD-ROMs) and instantiates the provided <i>content</i> particle for each detected drive.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>vendor</td> <td>string</td> <td>Name of the drive vendor</td> </tr> <tr> <td>model</td> <td>string</td> <td>Drive model name</td> </tr> <tr> <td>optical</td> <td>bool</td> <td>True if the drive is an optical drive (CD-ROM, DVD-ROM etc)</td> </tr> <tr> <td>audio</td> <td>bool</td> <td>True if an optical drive has an audio CD inserted (i.e. this property is always false for non-optical drives).</td> </tr> <tr> <td>device</td> <td>string</td> <td>Volume device name (typically <b>/dev/sd?</b>)</td> </tr> <tr> <td>size</td> <td>range</td> <td>The volume's size, in bytes. The tag's maximum value is set to the underlying block device's size</td> </tr> <tr> <td>label</td> <td>string</td> <td>The volume's label, or its size if it has no label</td> </tr> <tr> <td>mounted</td> <td>bool</td> <td>True if the volume is mounted</td> </tr> <tr> <td>mount_point</td> <td>string</td> <td>Path where the volume is mounted, or <b>&quot;&quot;</b> if it is not mounted</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>left-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, in the left side of each rendered volume</td> </tr> <tr> <td>right-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the right side of each rendered volume</td> </tr> <tr> <td>spacing</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-spacing</i> and <i>right-spacing</i></td> </tr> <tr> <td>ignore</td> <td>list of strings</td> <td>no</td> <td>List of device paths that should be ignored (e.g. /dev/mmcblk0, or /dev/mmcblk0p1)</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  right:
    - removables:
        content:
          map:
            conditions:
              ~mounted:
                string:
                  on-click: udisksctl mount -b {device}
                  text: &quot;{label}&quot;
              mounted:
                string:
                  on-click: udisksctl unmount -b {device}
                  text: &quot;{label}&quot;
                  deco: {underline: {size: 2, color: ffffffff}}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
