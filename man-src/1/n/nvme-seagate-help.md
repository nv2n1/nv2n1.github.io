---
title: "nvme-seagate-help(1)"
name: "nvme-seagate-help"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-seagate-help/"
description: "nvme-seagate-help – Shows the Seagate plugin's help information"
---

<p>nvme-seagate-help – Shows the Seagate plugin's help information</p> <h2>SYNOPSIS</h2>
<pre><code>nvme seagate help</code></pre><h2>DESCRIPTION</h2>
<p>Provides the help information for the Seagate plugin.</p> <h2>OPTIONS</h2>
<p>No Options</p> <h2>EXAMPLES</h2>
<p>Get help information for specific seagate sub-commands.</p>
<p>Seagate vendor specific extensions</p>
<p>The following are all implemented sub-commands:</p> <pre>vs-temperature-stats            Retrieve Seagate temperature statistics
vs-log-page-sup                 Retrieve Seagate Supported Log-pages Information
vs-smart-add-log                Retrieve Seagate extended-SMART Information
vs-pcie-stats                   Retrieve Seagate PCIe error statistics
clear-pcie-correctable-errors   Clear Seagate PCIe error statistics
get-host-tele                   Retrieve Seagate Host-Initiated Telemetry
get-ctrl-tele                   Retrieve Seagate Controller-Initiated Telemetry
vs-internal-log                 Retrieve Seagate Controller-Initiated Telemetry in binary format
plugin-version                  Shows Seagate plugin's version information
version                         Shows the program version
help                            Display this help</pre> <p>See <i>nvme seagate help &lt;command&gt;</i> for more information on a specific command</p>
 <pre># nvme seagate help</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
