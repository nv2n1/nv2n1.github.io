---
title: "smp_rep_phy_err_log(8)"
name: "smp_rep_phy_err_log"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_rep_phy_err_log/"
description: "smp_rep_phy_err_log – invoke REPORT PHY ERROR LOG SMP function"
---

<p>smp_rep_phy_err_log – invoke REPORT PHY ERROR LOG SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_rep_phy_err_log [--help] [--hex] [--interface=PARAMS] [--phy=ID] [--raw] [--sa=SAS_ADDR] [--verbose] [--version] [--zero] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) REPORT PHY ERROR LOG function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-p</b>, <b>--phy</b>=<i>ID</i></dt> 
<dd>phy identifier. <i>ID</i> is a value between 0 and 254. Default is 0.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. Typically this is an expander. This option may not be needed if the <i>SMP_DEVICE</i> has the target's SAS address within it. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-z</b>, <b>--zero</b></dt> 
<dd>zero the Allocated Response Length field in the request. This option also zeros the Request Length field in the request. This is required for strict SAS-1.1 compliance. However this option should not be given in SAS-2 and later; if it is given an abridged response may result.</dd>
</dl> <h2>NOTES</h2>
<p>Similar information is maintained for SAS SSP target phys (e.g. on a SAS disk). It can be obtained from the Protocol Specific Port log page with the sg_logs utility.</p>
<p>Similar information may be obtained for SAS initiator phys (e.g. on a SAS HBA). As an example in Linux 2.6.28 error information can be found in this directory /sys/class/sas_phy/phy-4:0 (for the phy 0 in SCSI/SAS host 4).</p>
<p>Similar information may be obtained for SATA device phys (e.g. on a SATA disk). If there is a SAT layer between OS and the SATA device then the sg_sat_phy_event utility can fetch the information.</p> <h2>CONFORMING TO</h2>
<p>The SMP REPORT PHY ERROR LOG function was introduced in SAS-1 . The &quot;Expander change count&quot; field was added in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_phy_control(smp_utils), sg_logs(sg3_utils),</b> <b>sg_sat_phy_event(sg3_utils)</b></p>
