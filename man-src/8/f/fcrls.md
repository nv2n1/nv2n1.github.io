---
title: "fcrls(8)"
name: "fcrls"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcrls/"
description: "fcrls – Fibre Channel Read Link Error Status Block (RLS) tool"
---

<p>fcrls – Fibre Channel Read Link Error Status Block (RLS) tool</p> <h2>SYNOPSIS</h2>
<p>fcrls --port rport_bsg_name [--quiet]</p><p>fcrls --fcid rport_port_FC-ID [--quiet]</p><p>fcrls --help</p><h2>DESCRIPTION</h2>
<p>The <b>fcrls</b> command performs Fibre Channel Read Link Error Status Block (RLS) ELS request (see FC-LS-2) via BSG over a given rport bsg name or FC-ID.</p>
<p><b>fcrls</b> takes either a rport bsg name or a rport port FC-ID as the input. To disable verbose output, use the <b>--quiet</b> option.</p> <h2>OPTIONS</h2>
<p><b>--port</b> <i>rport_bsg_name</i></p>
<p>Send RLS to a rport by FC remote port bsg name, e.g., rport-7:0-1.</p>
<p><b>--fcid</b> <i>rport_port_FC-ID</i></p>
<p>Send RLS to a rport by port FC-ID, e.g., 0xce000d.</p>
<p><b>--quiet</b></p>
<p>Disable verbose output.</p>
<p><b>--help</b></p>
<p>Display a help message with basic usage instructions.</p> <h2>EXAMPLES</h2>
<p>Sends RLS to the FC remote port as rport-7:0-1</p>
 <pre>fcrls --port rport-7:0-1</pre> <p>Sends RLS to the FC remote port with 0xce000d as its port FC-ID</p>
 <pre>fcrls --fcid 0xce000d</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fcoeadm/">fcoeadm</a></b>(8)</p> <h2>SUPPORT</h2>
<p><b>fcrls</b> is part of the <i>fcoe-utils</i> package, maintained through the <i>Open-FCoE</i> project. Resources for both developers and users can be found at the <i>Open-FCoE</i> website http://open-fcoe.org/.</p>
