---
title: "smp_rep_broadcast(8)"
name: "smp_rep_broadcast"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_rep_broadcast/"
description: "smp_rep_broadcast – invoke REPORT BROADCAST SMP function"
---

<p>smp_rep_broadcast – invoke REPORT BROADCAST SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_rep_broadcast [--broadcast=BT] [--help] [--hex] [--interface=PARAMS] [--raw] [--sa=SAS_ADDR] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) REPORT BROADCAST function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--broadcast</b>=<i>BT</i></dt> 
<dd><i>BT</i> is the broadcast type, an integer in the range 0 (default) to 15. Broadcast (Change) corresponds to 0. Other known broadcast types are listed in the NOTES section. <i>BT</i> may be decimal (default) or hexadecimal prefixed by '0x' (or '0X') or with a 'h' (or 'H') suffix.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. The mpt interface needs this option and it will typically be an expander's SAS address. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>The following is a list of broadcast types: <br/> 0 Broadcast (Change) <br/> 1 Broadcast (Reserved change 0) <br/> 2 Broadcast (Reserved change 1) <br/> 3 Broadcast (SES) <br/> 4 Broadcast (Expander) <br/> 5 Broadcast (Asynchronous event) <br/> 6 Broadcast (Reserved 3) <br/> 7 Broadcast (Reserved 4) <br/> 8 Broadcast (Zone activate)</p>
<p>The remaining zone types (9 to 15) may be issued by the ZONED BROADCAST function.</p> <h2>CONFORMING TO</h2>
<p>The SMP REPORT BROADCAST function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2012 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_zoned_broadcast(smp_utils)</b></p>
