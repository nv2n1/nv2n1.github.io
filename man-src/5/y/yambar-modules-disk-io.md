---
title: "yambar-modules-disk-io(5)"
name: "yambar-modules-disk-io"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-disk-io/"
description: "disk-io – This module keeps track of the amount of bytes being read/written from/to disk. It can distinguish between all partitions currently present in the machine."
---

<p>disk-io – This module keeps track of the amount of bytes being read/written from/to disk. It can distinguish between all partitions currently present in the machine.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>device</td> <td>string</td> <td>Name of the device being tracked (use the command <b>lsblk</b> to see these). There is a special device, &quot;Total&quot;, that reports the total stats for the machine</td> </tr> <tr> <td>is_disk</td> <td>boolean</td> <td>whether or not the device is a disk (e.g. sda, sdb) or a partition (e.g. sda1, sda2, ...). &quot;Total&quot; is advertised as a disk.</td> </tr> <tr> <td>read_speed</td> <td>int</td> <td>bytes read, in bytes/s</td> </tr> <tr> <td>write_speed</td> <td>int</td> <td>bytes written, in bytes/s</td> </tr> <tr> <td>ios_in_progress</td> <td>int</td> <td>number of ios that are happening at the time of polling</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>poll-interval</td> <td>int</td> <td>no</td> <td>Refresh interval of disk's stats in milliseconds (default=500). Cannot be less then 250ms.</td> </tr>
</table>
 <h2>EXAMPLES</h2>
<p>This reports the total amount of bytes being read and written every second, formatting in b/s, kb/s, mb/s, or gb/s, as appropriate.</p>
 <pre>bar:
  left:
    - disk-io:
        poll-interval: 1000
        content:
          map:
            conditions:
              device == Total:
                list:
                  items:
                    - string: {text: &quot;Total read: &quot;}
                    - map:
                        default: {string: {text: &quot;{read_speed} B/s&quot;}}
                        conditions:
                          read_speed &gt; 1073741824:
                            string: {text: &quot;{read_speed:gib} GB/s&quot;}
                          read_speed &gt; 1048576:
                            string: {text: &quot;{read_speed:mib} MB/s&quot;}
                          read_speed &gt; 1024:
                            string: {text: &quot;{read_speed:kib} KB/s&quot;}
                    - string: {text: &quot; | &quot;}
                    - string: {text: &quot;Total written: &quot;}
                    - map:
                        default: {string: {text: &quot;{write_speed} B/s&quot;}}
                        conditions:
                          write_speed &gt; 1073741824:
                            string: {text: &quot;{write_speed:gib} GB/s&quot;}
                          write_speed &gt; 1048576:
                            string: {text: &quot;{write_speed:mib} MB/s&quot;}
                          write_speed &gt; 1024:
                            string: {text: &quot;{write_speed:kib} KB/s&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
