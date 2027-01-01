---

title: "cisco-decrypt(1)"
name: "cisco-decrypt"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cisco-decrypt/"
description: "cisco-decrypt – decrypts an obfuscated Cisco vpn client pre-shared key"
---

<p>cisco-decrypt – decrypts an obfuscated Cisco vpn client pre-shared key</p> <h2>SYNOPSIS</h2>
<pre><code>cisco-decrypt &lt;obfuscated pre-shared key&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This command accompanies <b>vpnc</b>. It decrypts the obfuscated pre-shared key from *.pcf-configuration files, which must be specified on the command line.</p>
<p>The result will be printed to STDOUT.</p> <h2>AUTHOR</h2>
<p>cisco-decrypt was originally written by Maurice Massar. This man-page was written by Jörg Mayer, based on the pcf2vpnc manpage written by Wolfram Sang (ninja(at)the-dreams.de).</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, Version 2 any later version published by the Free Software Foundation.</p>
<p>On Debian systems, the complete text of the GNU General Public License can be found in /usr/share/common-licenses/GPL.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-vpnc/">vpnc</a>(8)</b> <b>pcf2vpnc(1)</b></p>
