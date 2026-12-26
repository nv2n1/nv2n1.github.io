---
title: "sg_safte(8)"
name: "sg_safte"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_safte/"
description: "sg_safte – access SCSI Accessed Fault-Tolerant Enclosure (SAF-TE) device"
---

<p>sg_safte – access SCSI Accessed Fault-Tolerant Enclosure (SAF-TE) device</p> <h2>SYNOPSIS</h2>
<pre><code>sg_safte [--config] [--devstatus]
    [--encstatus] [--flags] [--help] [--hex]
    [--insertions] [--raw] [--usage] [--verbose]
    [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Fetches enclosure status (via a SCSI READ BUFFER command). The <i>DEVICE</i> should be a SAF-TE device which may be a storage array controller (INQUIRY peripheral device type 0xc) or a generic processor device (INQUIRY peripheral device type 0x3).</p>
<p>If no options are given (only the <i>DEVICE</i> argument) then the overall enclosure status as reported by the option <i>--config</i> is reported.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well. The options are arranged in alphabetical order based on the long option name.</p>
<dl> 
<dt><b>-c</b>, <b>--config</b></dt> 
<dd>will issues a <i>Read Enclosure Configuration</i> (READ BUFFER ID 0) cdb to the device, which returns a list of the enclosure hardware resources.</dd> 
<dt><b>-d</b>, <b>--devstatus</b></dt> 
<dd>will issue a <i>Read Device Slot Status</i> (READ BUFFER ID 4) cdb to the device, which returns information about the current state of each drive or slot.</dd> 
<dt><b>-s</b>, <b>--encstatus</b></dt> 
<dd>will issue a <i>Read Enclosure Status</i> (READ BUFFER ID 1) cdb to the device, which returns the operational state of the components.</dd> 
<dt><b>-f</b>, <b>--flags</b></dt> 
<dd>will issue a <i>Read Global Flags</i> (READ BUFFER ID 5) cdb to the device, which read the most recent state of the global flags of the RAID processor device.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response to a READ BUFFER command in ASCII hex to stdout. If used once, output the response to the first READ BUFFER command (i.e. with buffer_id=0). This should be the enclosure configuration. If used twice (or more often), the response to subsequent READ BUFFER commands is output.</dd> 
<dt><b>-i</b>, <b>--insertions</b></dt> 
<dd>will issue a <i>Read Device Insertions</i> (READ BUFFER ID 3) cdb to the device, which returns information about the number of times devices have been inserted whilst the RAID system was powered on.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output the response to a READ BUFFER command in binary to stdout. If used once, output the response to the first READ BUFFER command (i.e. with buffer_id=0). This should be the enclosure configuration. If used twice (or more often), the response to subsequent READ BUFFER commands is output.</dd> 
<dt><b>-u</b>, <b>--usage</b></dt> 
<dd>will issue a <i>Read Usage Statistics</i> (READ BUFFER ID 2) cdb to the device, which returns the information on total usage time and number of power-on cycles of the RAID device.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>This implementation is based on the intermediate review document dated 19970414 and named &quot;SR041497.pdf&quot;. So it is quite old. Intel and nStor are the authors. Intel have a zip archive containing this and related documents in the &quot;SAF-TE: SCSI Accessed Fault Tolerant Enclosures Interface Specification&quot; section of this page:</p>
<p>https://www.intel.com/content/www/us/en/servers/ipmi/ipmi-technical-resources.html</p>
<p>Similar functionality is provided by SPC-4 SCSI Enclosure Services (SES) devices (Peripheral device type 0xd), which can be queried with the sg_ses utility.</p> <h2>EXAMPLES</h2>
<p>To view the configuration:</p>
<p> <br/> sg_safte /dev/sg1</p>
<p>To view the device slot status:</p>
<p> <br/> sg_safte --devstatus /dev/sg1</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_safte is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Hannes Reinecke and Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2016 Hannes Reinecke and Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq, sg_ses (in sg3_utils package); safte-monitor (internet)</b></p>
