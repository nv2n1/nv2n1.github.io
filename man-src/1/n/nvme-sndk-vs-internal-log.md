---
title: "nvme-sndk-vs-internal-log(1)"
name: "nvme-sndk-vs-internal-log"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nvme-sndk-vs-internal-log/"
description: "nvme-sndk-vs-internal-log – Retrieve sndk device's internal firmware log and save to file."
---

<p>nvme-sndk-vs-internal-log – Retrieve sndk device's internal firmware log and save to file.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme sndk vs-internal-log &lt;device&gt; [--output-file=&lt;FILE&gt;, -o &lt;FILE&gt;]
                        [--transfer-size=&lt;SIZE&gt;, -s &lt;SIZE&gt;]
                        [--data-area=&lt;DATA AREA&gt;, -d &lt;DATA_AREA&gt;]
                        [--file-size=&lt;FILE SIZE&gt;, -f &lt;FILE SIZE&gt;]
                        [--offset=&lt;OFFSET&gt;, -e &lt;OFFSET&gt;]
                        [--type=&lt;TYPE&gt;, -t &lt;type&gt;] [--verbose, -v]</code></pre><h2>DESCRIPTION</h2>
<p>For the NVMe device given, sends the sndk Vendor Specific Internal Log request and saves the result to a file.</p>
<p>The &lt;device&gt; parameter is mandatory NVMe character device (ex: /dev/nvme0).</p>
<p>This will only work on Sandisk devices supporting this feature. Results for any other device are undefined.</p> <h2>OPTIONS</h2>
<p>-o &lt;FILE&gt;, --output-file=&lt;FILE&gt;</p>
<p>Output file; defaults to device serial number followed by &quot;<i>internal_fw_log</i>&lt;date&gt;_&lt;time&gt;.bin&quot; suffix</p>
<p>-s &lt;SIZE&gt;, --transfer-size=&lt;SIZE&gt;</p>
<p>Transfer size; defaults to 0x10000 (65536 decimal) bytes</p>
<p>-d &lt;DATA AREA&gt;, --data-area=&lt;DATA AREA&gt;</p>
<p>DUI data area to retrieve. The DUI data areas from 1 to &lt;DATA AREA&gt; will be retrieved. This parameter is currently only supported on the SN340, SN640, SN730, and SN840 devices.</p>
<p>-f &lt;FILE SIZE&gt;, --file-size=&lt;FILE SIZE&gt;</p>
<p>Specifies the desired size of the data file starting at the passed in offset. This allows the user to retrieve the data in several smaller files of the passed in size. This parameter is currently only supported on the SN340 device.</p>
<p>-e &lt;OFFSET&gt;, --offset=&lt;OFFSET&gt;</p>
<p>Specifies the data offset at which to start retrieving the data. This parameter is used in combination with the file size parameter to retrieve the data in several smaller files. This parameter is currently only supported on the SN340 device.</p>
<p>-t &lt;TYPE&gt;, --type=&lt;TYPE&gt;</p>
<p>Specifies the telemetry type - NONE, HOST, or CONTROLLER. This parameter is used to get either the host generated or controller initiated telemetry log page. If not specified or none is specified, the command will return the default E6 log data. This parameter is currently only supported on the SN640 and SN840 devices.</p>
<p>-v &lt;VERBOSE&gt;, --verbose=&lt;VERBOSE&gt;</p>
<p>Provides additional debug messages for certain drives.</p> <h2>EXAMPLES</h2>
<p>•Gets the internal firmware log from the device and saves to default file in current directory (e.g. STM00019F3F9_internal_fw_log_20171127_095704.bin):</p> <pre># nvme sndk vs-internal-log /dev/nvme0</pre> 
<p>•Gets the internal firmware log from the device and saves to defined file in current directory (e.g. test.bin):</p> <pre># nvme sndk vs-internal-log /dev/nvme0 -o test.bin</pre> 
<p>•Gets the internal firmware log from the device and saves to defined file with pathname (e.g. /tmp/test):</p> <pre># nvme sndk vs-internal-log /dev/nvme0 -o /tmp/test</pre> 
<p>•Gets the internal firmware log from the device transferring the data in 64k chunks and saves to default file in current directory (e.g. STM00019F3F9_internal_fw_log_20171127_100754.bin):</p> <pre># nvme sndk vs-internal-log /dev/nvme0 -s 0x10000</pre> 
<p>•Gets the internal firmware log from the device transferring the data in 16k chunks and saves to default file in current directory (e.g. STM00019F3F9_internal_fw_log_20171127_100950.bin):</p> <pre># nvme sndk vs-internal-log /dev/nvme0 -s 16384</pre> 
<p>•Gets the internal firmware log up to data area 3 from the device in 3 files of 0x1000000 bytes:</p> <pre># nvme sndk vs-internal-log /dev/nvme0 -d 3 -f 0x1000000 -t 0x0000000 -o /tmp/sn340_dui_data_1.bin
# nvme sndk vs-internal-log /dev/nvme0 -d 3 -f 0x1000000 -t 0x1000000 -o /tmp/sn340_dui_data_2.bin
# nvme sndk vs-internal-log /dev/nvme0 -d 3 -f 0x1000000 -t 0x2000000 -o /tmp/sn340_dui_data_3.bin</pre> 
<p>•Gets the host telemetry log page to data area 3 from the device and stores it in file host-telem-log-da3.bin:</p> <pre># nvme sndk vs-internal-log /dev/nvme1 -t host -o host-telem-log-da3.bin -d 3</pre> 
<p>•Gets the controller telemetry log page to data area 3 from the device and stores it in file ctlr-telem-log-da3.bin:</p> <pre># nvme sndk vs-internal-log /dev/nvme1 -t controller -o ctlr-telem-log-da3.bin -d 3</pre> <h2>NVME</h2>
<p>Part of the nvme-user suite.</p>
