---
title: "nvme-sndk-vs-error-reason-identifier(1)"
name: "nvme-sndk-vs-error-reason-identifier"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-error-reason-identifier/"
description: "nvme-sndk-vs-error-reason-identifier – Retrieve sndk device's telemetry log error reason identifier field"
---

<p>nvme-sndk-vs-error-reason-identifier – Retrieve sndk device's telemetry log error reason identifier field</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-error-reason-identifier &lt;device&gt; [--log-id=&lt;NUM&gt;, -i &lt;NUM&gt;] [--file=&lt;FILE&gt;, -o &lt;FILE&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, retrieve the telemetry log error reason id field for either the host generated or controller initiated log. The controller initiated telemetry log page option must be enabled to retrieve the error reason id for that log page id.</p>
<p>The &lt;device&gt; parameter is mandatory and must be the NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p>
<p>On success it returns 0, error code otherwise.</p> <h2>OPTIONS</h2>
<p>-i &lt;id&gt;, --log-id=&lt;id&gt;</p>
<p>Specifies the telemetry log id of the error reason identifier to retrieve. Use id 7 for the host generated log page. Use id 8 for the controller initiated log page. The default is 7/host generated</p>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file; defaults to &quot;&lt;device serial number&gt;_error_reason_identifier_host_&lt;date&gt;_&lt;time&gt;.bin&quot; for the host generated log or &quot;&lt;device serial number&gt;_error_reason_identifier_ctlr_&lt;date&gt;_&lt;time&gt;.bin&quot; for the controller initiated log.</p> <h2>EXAMPLES</h2>
<p>•Retrieves the host generated error reason identifier field and save it in file host_gen_error_reason_id.bin.</p> <pre># nvme sndk vs-error-reason-identifier /dev/nvme0 -i 7 -o host_gen_error_reason_id.bin</pre> 
<p>•Retrieves the controller initiated error reason identifier field and save it in file ctlr_init_error_reason_id.bin.</p> <pre># nvme sndk vs-error-reason-identifier /dev/nvme0 -i 8 -o ctlr_init_error_reason_id.bin</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
