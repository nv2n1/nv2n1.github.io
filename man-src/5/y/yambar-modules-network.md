---
title: "yambar-modules-network(5)"
name: "yambar-modules-network"
section: "5"
letter: "y"
url: "/docs/linux/man/5-yambar-modules-network/"
description: "network – This module monitors network connection state"
---

<p>network – This module monitors network connection state</p> <h2>DESCRIPTION</h2>
<p>This module monitors network connection state; disconnected/connected state and MAC/IP addresses. It instantiates the provided <i>content</i> particle for each network interface.</p>
<p>Note: while the module internally tracks all assigned IPv4/IPv6 addresses, it currently exposes only a single IPv4 and a single IPv6 address per network interface.</p> <h2>TAGS</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Description</b></td> </tr> <tr> <td>name</td> <td>string</td> <td>Network interface name</td> </tr> <tr> <td>index</td> <td>int</td> <td>Network interface index</td> </tr> <tr> <td>carrier</td> <td>bool</td> <td>True if the interface has CARRIER. That is, if it is physically connected.</td> </tr> <tr> <td>state</td> <td>string</td> <td>One of <b>unknown</b>, <b>not present</b>, <b>down</b>, <b>lower layers down</b>, <b>testing</b>, <b>dormant</b> or <b>up</b>. You are probably interested in <b>down</b> and <b>up</b>.</td> </tr> <tr> <td>mac</td> <td>string</td> <td>MAC address</td> </tr> <tr> <td>ipv4</td> <td>string</td> <td>IPv4 address assigned to the interface, or <b>&quot;&quot;</b> if none</td> </tr> <tr> <td>ipv6</td> <td>string</td> <td>IPv6 address assigned to the interface, or <b>&quot;&quot;</b> if none</td> </tr> <tr> <td>ssid</td> <td>string</td> <td>SSID the adapter is connected to (Wi-Fi only)</td> </tr> <tr> <td>signal</td> <td>int</td> <td>Signal strength, in dBm (Wi-Fi only)</td> </tr> <tr> <td>quality</td> <td>range</td> <td>Quality of the signal, in percent (Wi-Fi only)</td> </tr> <tr> <td>rx-bitrate</td> <td>int</td> <td>RX bitrate, in bits/s</td> </tr> <tr> <td>tx-bitrate</td> <td>int</td> <td>TX bitrate in bits/s</td> </tr> <tr> <td>dl-speed</td> <td>int</td> <td>Download speed in bits/s</td> </tr> <tr> <td>ul-speed</td> <td>int</td> <td>Upload speed in bits/s</td> </tr>
</table>
 <h2>CONFIGURATION</h2>
<table border="1" style="border-style: solid;"> <tr> <td><b>Name</b></td> <td><b>Type</b></td> <td><b>Req</b></td> <td><b>Description</b></td> </tr> <tr> <td>left-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, in the left side of each rendered volume</td> </tr> <tr> <td>right-spacing</td> <td>int</td> <td>no</td> <td>Space, in pixels, on the right side of each rendered volume</td> </tr> <tr> <td>spacing</td> <td>int</td> <td>no</td> <td>Short-hand for setting both <i>left-spacing</i> and <i>right-spacing</i></td> </tr> <tr> <td>poll-interval</td> <td>int</td> <td>no</td> <td>Periodically (in milliseconds) update the signal, quality, rx+tx bitrate, and ul+dl speed tags (default=0). Setting it to 0 disables updates. Cannot be less than 250ms.</td> </tr>
</table>
 <h2>EXAMPLES</h2> <pre>bar:
  left:
    - network:
        content:
          map:
            default:
              string: {text: &quot;{name}: {state} ({ipv4})&quot;}
            conditions:
              ipv4 == &quot;&quot;:
                string: {text: &quot;{name}: {state}&quot;}</pre> <h2>SEE ALSO</h2>
<p><b>yambar-modules</b>(5), <b>yambar-particles</b>(5), <b>yambar-tags</b>(5), <b>yambar-decorations</b>(5)</p>
