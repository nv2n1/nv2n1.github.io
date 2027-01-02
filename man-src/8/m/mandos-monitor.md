---
title: "mandos-monitor(8)"
name: "mandos-monitor"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mandos-monitor/"
description: "mandos-monitor – Text-based GUI to control the Mandos server."
---

<p>mandos-monitor – Text-based GUI to control the Mandos server.</p> <h2>SYNOPSIS</h2>
<pre><code>mandos-monitor</code></pre><h2>DESCRIPTION</h2>
<p><b>mandos-monitor</b> is an interactive program to monitor and control the operations of the Mandos server (see <b>mandos</b>(8)).</p> <h2>PURPOSE</h2>
<p>The purpose of this is to enable <i>remote and unattended rebooting</i> of client host computer with an <i>encrypted root file system</i>. See the section called “OVERVIEW” for details.</p> <h2>OVERVIEW</h2>
<p>This is part of the Mandos system for allowing computers to have encrypted root file systems and at the same time be capable of remote and/or unattended reboots. The computers run a small client program in the initial RAM disk environment which will communicate with a server over a network. All network communication is encrypted using TLS. The clients are identified by the server using a TLS key; each client has one unique to it. The server sends the clients an encrypted password. The encrypted password is decrypted by the clients using a separate OpenPGP key, and the password is then used to unlock the root file system, whereupon the computers can continue booting normally.</p>
<p>This program is used to monitor and control the Mandos server. In particular, it can be used to approve Mandos clients which have been configured to require approval. It also shows all significant events reported by the Mandos server.</p> <h2>KEYS</h2>
<p>This program is used to monitor and control the Mandos server. In particular, it can be used to approve Mandos clients which have been configured to require approval. It also shows all significant events reported by the Mandos server.</p>
<p><b>Table 1. Global Keys</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Keys</b></td> <td><b>Function</b></td> </tr> <tr> <td>q, Q</td> <td>Quit</td> </tr> <tr> <td>Ctrl-L</td> <td>Redraw screen</td> </tr> <tr> <td>?, F1</td> <td>Show help</td> </tr> <tr> <td>l, D</td> <td>Toggle log window</td> </tr> <tr> <td>TAB</td> <td>Switch window</td> </tr> <tr> <td>w, i</td> <td>Toggle log window line wrap</td> </tr> <tr> <td>v</td> <td>Toggle verbose logging</td> </tr> <tr> <td>Up, Ctrl-P, k</td> <td>Move up a line</td> </tr> <tr> <td>Down, Ctrl-N, j</td> <td>Move down a line</td> </tr> <tr> <td>PageUp, Meta-V, b</td> <td>Move up a page</td> </tr> <tr> <td>PageDown, Ctrl-V, SPACE, f</td> <td>Move down a page</td> </tr>
</table>

<p><b>Table 2. Client List Keys</b></p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Keys</b></td> <td><b>Function</b></td> </tr> <tr> <td>+</td> <td>Enable client</td> </tr> <tr> <td>-</td> <td>Disable client</td> </tr> <tr> <td>a</td> <td>Approve client</td> </tr> <tr> <td>d</td> <td>Deny client</td> </tr> <tr> <td>R, _, Ctrl-K</td> <td>Remove client</td> </tr> <tr> <td>s</td> <td>Start checker for client</td> </tr> <tr> <td>S</td> <td>Stop checker for client</td> </tr> <tr> <td>C</td> <td>Force a successful check for this client.</td> </tr>
</table>
 <h2>BUGS</h2>
<p>This program can currently only be used to monitor and control a Mandos server with the default D-Bus bus name of <br/> “se.recompile.Mandos”.</p>
<p>Please report bugs to the Mandos development mailing list: &lt;mandos-dev@recompile.se&gt; (subscription required). Note that this list is public. The developers can be reached privately at &lt;mandos@recompile.se&gt; (OpenPGP key fingerprint 153A 37F1 0BBA 0435 987F 2C4A 7223 2973 CA34 C2C4 for encrypted mail).</p> <h2>EXAMPLE</h2>
<p>This program takes no options:</p>
<p><b>mandos-monitor</b></p> <h2>SECURITY</h2>
<p>This program must be permitted to access the Mandos server via the D-Bus interface. This normally requires the root user, but could be configured otherwise by reconfiguring the D-Bus server.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-intro/">intro</a></b>(8mandos), <b>mandos</b>(8), <b>mandos-ctl</b>(8)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010-2019 Teddy Hogeborn, Björn Påhlsson <br/>
</p>
<p>This manual page is part of Mandos.</p>
<p>Mandos is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>Mandos is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with Mandos. If not, see <b>http://www.gnu.org/licenses/</b>.</p>
