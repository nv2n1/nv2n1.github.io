---
title: "bshell(1)"
name: "bshell"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bshell/"
description: "bssh/bvnc/bshell – Browse for SSH/VNC servers on the local network"
---

<p>bssh/bvnc/bshell – Browse for SSH/VNC servers on the local network</p> <h2>SYNOPSIS</h2>
<p>bssh</p><p>bvnc</p><p>bshell</p><h2>DESCRIPTION</h2>
<p>bssh/bvnc/bshell browses for SSH/VNC servers on the local network, shows them in a GUI for the user to select one and finally calls ssh/vncviewer after a selection was made.</p>
<p>If the binary is called as bssh only ssh servers will be shown. If the binary is called as bvnc only VNC servers will be shown. If the binary is called as bshell both VNC and SSH servers are shown.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s | --ssh</b></dt> 
<dd>Browse for SSH servers (and only SSH servers) regardless under which name the binary is called.</dd> 
<dt><b>-v | --vnc</b></dt> 
<dd>Browse for VNC servers (and only VNC servers) regardless under which name the binary is called.</dd> 
<dt><b>-S | --shell</b></dt> 
<dd>Browse for both VNC and SSH servers regardless under which name the binary is called.</dd> 
<dt><b>-d | --domain=</b> <i>DOMAIN</i></dt> 
<dd>Browse in the specified domain. If omitted bssh/bvnc/bshell will browse in the default browsing domain (usually .local)</dd> 
<dt><b>-h | --help</b></dt> 
<dd>Show help.</dd>
</dl> <h2>AUTHORS</h2>
<p>The Avahi Developers &lt;avahi (at) lists (dot) freedesktop (dot) org&gt;; Avahi is available from <b>http://avahi.org/</b></p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-avahi-browse/">avahi-browse</a>(1)</b>, <b><a href="/docs/linux/man/1-ssh/">ssh</a>(1)</b>, <b><a href="/docs/linux/man/1-vncviewer/">vncviewer</a>(1)</b></p> <h2>COMMENTS</h2>
<p>This man page was written using <b>xml2man(1)</b> by Oliver Kurth.</p>
