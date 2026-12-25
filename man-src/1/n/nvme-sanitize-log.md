---
title: "nvme-sanitize-log(1)"
name: "nvme-sanitize-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sanitize-log/"
description: "nvme-sanitize-log – Send NVMe sanitize-log Command, return result"
---

<p>nvme-sanitize-log – Send NVMe sanitize-log Command, return result</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sanitize-log &lt;device&gt; [--rae | -r] [--human-readable | -H]
                        [--raw-binary | -b]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;] [--verbose | -v]</code></pre><h2>DESCRIPTION</h2>
<p>Retrieves the NVMe Sanitize log page from an NVMe device and provides the status of sanitize command.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>Expected status and description :-</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Status Code</b></td> <td style="vertical-align: top;"><b>Description</b></td> </tr> <tr> <td style="vertical-align: top;">0x0000</td> <td style="vertical-align: top;">NVM subsystem has never been sanitized.</td> </tr> <tr> <td style="vertical-align: top;">0x0001</td> <td style="vertical-align: top;">The most recent sanitize operation completed successfully.</td> </tr> <tr> <td style="vertical-align: top;">0x0002</td> <td style="vertical-align: top;">A sanitize operation is currently in progress.</td> </tr> <tr> <td style="vertical-align: top;">0x0003</td> <td style="vertical-align: top;">The most recent sanitize operation failed.</td> </tr> <tr> <td style="vertical-align: top;">0x0100</td> <td style="vertical-align: top;">Global Data Erased bit If set to 1 then non-volatile storage in the NVM subsystem has not been written to: a) since being manufactured and the NVM subsystem has never been sanitized; or b) since the most recent successful sanitize operation. If cleared to 0, then non-volatile storage in the NVM subsystem has been written to: a) since being manufactured and the NVM subsystem has never been sanitized; or b) since the most recent successful sanitize operation of the NVM subsystem.</td> </tr>
</table>

<p>Sanitize Progress - percentage complete</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-r, --rae</p>
<p>Retain an Asynchronous Event.</p>
<p>-H, --human-readable</p>
<p>This option will parse and format many of the bit fields into human-readable formats.</p>
<p>-b, --raw-binary</p>
<p>Print the raw buffer to stdout. Structure is not parsed by program. This overrides the vendor specific and human readable options.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i> or <i>binary</i>. Only one output format can be used at a time.</p>
<p>-v, --verbose</p>
<p>Increase the information detail in the output.</p> <h2>EXAMPLES</h2>
<p>•Has the program issue Sanitize-log Command :</p> <pre># nvme sanitize-log /dev/nvme0</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
