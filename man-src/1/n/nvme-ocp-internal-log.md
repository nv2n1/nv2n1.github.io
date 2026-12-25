---
title: "nvme-ocp-internal-log(1)"
name: "nvme-ocp-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-ocp-internal-log/"
description: "nvme-ocp-internal-log – Conditionally retrieves 07h Telemetry Host-Initiated log, C9h OCP Strings Log from an NVMe device or from user-specified file path. Takes retrieved logs and decodes into human-readable output format specified by user."
---

<p>nvme-ocp-internal-log – Conditionally retrieves 07h Telemetry Host-Initiated log, C9h OCP Strings Log from an NVMe device or from user-specified file path. Takes retrieved logs and decodes into human-readable output format specified by user.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme ocp internal-log &lt;device&gt;
                        [--telemetry-log=&lt;file&gt; | -l &lt;file&gt;]
                        [--string-log=&lt;file&gt; | -s &lt;file&gt;]
                        [--output-file=&lt;file&gt; | -f &lt;file&gt;]
                        [--output-format=&lt;fmt&gt; | -o &lt;fmt&gt;]
                        [--data-area=&lt;da&gt; | -a &lt;da&gt;]
                        [--telemetry-type=&lt;type&gt; | -t &lt;type&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Conditionally retrieves 07h Telemetry Host-Initiated log, C9h OCP Strings Log from an NVMe device or from user-specified file path. Takes retrieved logs and decodes (or) parses into human-readable output format specified by user.</p>
<p>The &lt;device&gt; parameter is mandatory and may be either the NVMe character device (ex: /dev/nvme0), or a namespace block device (ex: /dev/nvme0n1).</p>
<p>This will only work on OCP compliant devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-l &lt;file&gt;, --telemetry-log=&lt;file&gt;</p>
<p>File name to existing Telemetry Host-Initiated raw binary data to be used. If no path is specified, a live retrieval of payload on &lt;device&gt; will be performed.</p>
<p>-s &lt;file&gt;, --string-log=&lt;file&gt;</p>
<p>File name to existing OCP String Log raw binary data to be used. If no path is specified, a live retrieval of payload on &lt;device&gt; will be performed.</p>
<p>-f &lt;file&gt;, --output-file=&lt;file&gt;</p>
<p>Filepath name used as the prefix for the telemetry and string log bin files along with the human-readable parsed output file.</p>
<p>-o &lt;fmt&gt;, --output-format=&lt;fmt&gt;</p>
<p>Set the reporting format to <i>normal</i>, <i>json</i>. Only one output format can be used at a time, the default value is <i>json</i>.</p>
<p>-a &lt;da&gt;, --data-area=&lt;da&gt;</p>
<p>Retrieves the specific data area requested. Valid inputs are 1, 2, 3, or 4. If this option is not specified, the default value is 1.</p>
<p>-t &lt;type&gt;, --telemetry-type=&lt;type&gt;</p>
<p>Set the telemetry type to <i>host</i>, <i>host0</i>, <i>host1</i> or <i>controller</i>. If set to host1, controller shall capture the Telemetry Host-Initiated data representing the internal state of the controller at the time the associated Get Log Page command is processed. If set to host0, controller shall not update this data.</p> <h2>EXAMPLES</h2>
<p>•Retrieve in both OCP String Log and Telemetry Host-Initiated Log from device. Decode default data-area(s) in default format and output to console.</p> <pre># nvme ocp internal-log /dev/nvme0</pre> 
<p>•Retrieve Telemetry Host-Initiated data, reads in the OCP String Log locally. Decode default data-area(s) in default format.</p> <pre># nvme ocp internal-log /dev/nvme0 --string-log=ocp_string_log.bin
 --output-file=output_file.json</pre> 
<p>•Retrieve OCP String Log, reads in the Telemetry Host-Initiated Log locally. Decode data-areas 1 and 2, and output in json format.</p> <pre># nvme ocp internal-log /dev/nvme0 --telemetry-log=host_telemetry.bin
 --output-format=json --output-file=output_file.json --data-area=2</pre> 
<p>•Reads in both OCP String Log and Telemetry Host-Initiated Log locally. Decode data-areas 1 and 2, and output in normal text format.</p> <pre># nvme ocp internal-log /dev/nvme0 --string-log=ocp_string_log.bin
 --telemetry-log=host_telemetry.bin --output-format=normal
 --output-file=output_file.txt --data-area=2</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite</p>
