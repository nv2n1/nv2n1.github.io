---
title: "fcnsq(8)"
name: "fcnsq"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcnsq/"
description: "fcnsq – Fibre Channel Name Server Query Tool"
---

<p>fcnsq – Fibre Channel Name Server Query Tool</p> <h2>SYNOPSIS</h2>
<p>fcnsq host --gpn port_id [-q | --quiet]</p><p>fcnsq host --gnn port_id [-q | --quiet]</p><p>fcnsq host --gspn port_id [-q | --quiet]</p><p>fcnsq host --gsnn wwpn [-q | --quiet]</p><p>fcnsq ?</p><h2>DESCRIPTION</h2>
<p>The <b>fcnsq</b> command performs Fibre Channel Name Server queries for a user-specified FC Host. The supported name server query commands include: Get Port Name (GPN), Get Node Name (GNN), Get Symbolic Node Name (GSNN), and Get Symbolic Port Name (GSPN) as described in FC-GS-3 for the Common Transport (CT) services.</p>
<p><b>fcnsq</b> takes the host bsg name as the input for the target host. Host bsg name must be a valid bsg device, e.g., &quot;host12&quot; as derived from /dev/bsg/fc_host12. For each name server query command, the argument is either a Port ID or a World Wide Port Name. Port IDs and World Wide Names must be specified in hexadecimal. To disable verbose output, use the <b>--quiet</b> option.</p> <h2>OPTIONS</h2>
<p><b>host</b> <b>--gpn</b> <i>port_id</i></p>
<p>Get Port Name by Port ID for <i>host</i>.</p>
<p><b>host</b> <b>--gnn</b> <i>port_id</i></p>
<p>Get Node Name by Port ID for <i>host</i>.</p>
<p><b>host</b> <b>--gspn</b> <i>port_id</i></p>
<p>Get Symbolic Port Name by Port ID for <i>host</i>.</p>
<p><b>host</b> <b>--gsnn</b> <i>wwpn</i></p>
<p>Get Symbolic Node Name by World Wide Port Name for <i>host</i>.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Disable verbose output.</p>
<p><b>?</b></p>
<p>Display a help message with basic usage instructions.</p> <h2>EXAMPLES</h2>
<p>Query Get Port Name (GPN) from host12 for Port ID 0xbf0027</p>
 <pre>fcnsq host12 --gpn bf0027</pre> <p>Query Get Node Name (GNN) from host12 for Port ID 0xbf0027</p>
 <pre>fcnsq host12 --gnn bf0027</pre> <p>Query Get Symbolic Port Name (GSPN) from host12 for Port ID 0xbf0027</p>
 <pre>fcnsq host12 --gspn bf0027</pre> <p>Query Get Symbolic Node Name (GSNN) from host12 for WWWPN 0x1000001B213C9DDA</p>
 <pre>fcnsq host12 --gsnn 0x1000001B213C9DDA</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fcoeadm/">fcoeadm</a></b>(8)</p> <h2>SUPPORT</h2>
<p><b>fcnsq</b> is part of the <i>fcoe-utils</i> package, maintained through the <i>Open-FCoE</i> project. Resources for both developers and users can be found at the <i>Open-FCoE</i> website http://open-fcoe.org/.</p>
