---
title: "pcf2vpnc(1)"
name: "pcf2vpnc"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcf2vpnc/"
description: "pcf2vpnc – converts VPN-config files from pcf to vpnc-format"
---

<p>pcf2vpnc – converts VPN-config files from pcf to vpnc-format</p> <h2>SYNOPSIS</h2>
<pre><code>pcf2vpnc &lt;pcf file&gt; [vpnc file]</code></pre><h2>DESCRIPTION</h2>
<p>This script accompanies <b>vpnc</b>. It attempts to convert *.pcf-configuration files often spread with proprietary (read Cisco) VPN-clients into vpnc-configuration files, usually named <b>*.conf</b>.</p>
<p>If [<i>vpnc file</i>] is not specified, the result will be printed to STDOUT. If specified, it will be written to that file. Please make sure that it has appropriate permissions as it may contain sensitive data!</p> <h2>AUTHOR</h2>
<p>pcf2vpnc was originally written by Stefan Tomanek. Updates and this man-page were made by Wolfram Sang (ninja(at)the-dreams.de).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vpnc/">vpnc</a>(8)</b> <b>cisco-decrypt(8)</b></p>
