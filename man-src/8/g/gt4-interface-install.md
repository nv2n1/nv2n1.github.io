---
title: "gt4-interface-install(8)"
name: "gt4-interface-install"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gt4-interface-install/"
description: "gt4-interface-install – install the LCAS/LCMAPS mapper GSI call-out"
---

<p>gt4-interface-install – install the LCAS/LCMAPS mapper GSI call-out</p> <h2>SYNOPSIS</h2>
<pre><code>gt4-interface-install {install|deinstall|debug}</code></pre><h2>DESCRIPTION</h2>
<p>The lcas-lcmaps-gt4-interface implements an authorization and mapping call-out plug-in for GSI-AuthZ capable Globus services. In order to activate the use of this plug-in, a configuration file has to be placed in /etc/grid-security/gsi-authz.conf. This script gt4-interface-install takes care of these mundane details.</p>
<p>There are three modes op operation.</p>
<dl> 
<dt><b>install</b></dt> 
<dd>Install the /etc/grid-security/gsi-authz.conf file. If such a file was already installed, it is first moved out of the way.</dd> 
<dt><b>deinstall</b></dt> 
<dd>Move the file /etc/grid-security/gsi-authz.conf away. This will disable the call-out.</dd> 
<dt><b>debug</b></dt> 
<dd>Prints a list of variables used by the script. This output may be included in bug reports.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>lcas_lcmaps_gt4_interface</b>(8) <br/> <a href="https://wiki.nikhef.nl/grid/Site_Access_Control"><i>The Nikhef Site Access Control Wiki</i></a>.</p> <h2>AUTHOR</h2>
<p>gt4-interface-install was written by the Grid Middleware Security Team &lt;grid-mw-security@nikhef.nl&gt;.</p>
<p>This manual page was written by Dennis van Dok &lt;dennisvd@nikhef.nl&gt;, for the Debian project (and may be used by others).</p>
