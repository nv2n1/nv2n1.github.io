---
title: "smp_rep_zone_man_pass(8)"
name: "smp_rep_zone_man_pass"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_rep_zone_man_pass/"
description: "smp_rep_zone_man_pass – invoke REPORT ZONE MANAGER PASSWORD function"
---

<p>smp_rep_zone_man_pass – invoke REPORT ZONE MANAGER PASSWORD function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_rep_zone_man_pass [--fpass=FP] [--help] [--hex] [--interface=PARAMS] [--phex] [--raw] [--report=RT] [--sa=SAS_ADDR] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) REPORT ZONE MANAGER PASSWORD function requests to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-F</b>, <b>--fpass</b>=<i>FP</i></dt> 
<dd>where <i>FP</i> is the name of a file which the password will be written to. The default action (in the absence of this option) is to write the password to stdout.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal. To only see the password in hexadecimal use the <i>--phex</i> option.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-p</b>, <b>--phex</b></dt> 
<dd>Output the password in comma separated hexadecimal bytes. In the absence of this option the password is output in ASCII surrounded by single quotes. Note the hexadecimal bytes are output with a hex indication (i.e. there is nos leading &quot;0x&quot; nor trailing &quot;h&quot;).</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-R</b>, <b>--report</b>=<i>RT</i></dt> 
<dd>set the 'report type' field in the SMP request. <i>RT</i> may take these values: 0 for report the current zone manager password (default); 1 is reserved; 2 for report the saved zone manager password; 3 for report the default zone manager password.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. The mpt interface needs this option and it will typically be an expander's SAS address. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The SMP REPORT ZONE MANAGER PASSWORD function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_conf_zone_man_pass, smp_zone_lock(smp_utils)</b></p>
