---
title: "smp_zone_unlock(8)"
name: "smp_zone_unlock"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_zone_unlock/"
description: "smp_zone_unlock – invoke ZONE UNLOCK SMP function"
---

<p>smp_zone_unlock – invoke ZONE UNLOCK SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_zone_unlock [--activate] [--expected=EX] [--help] [--hex] [--interface=PARAMS] [--raw] [--sa=SAS_ADDR] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) ZONE UNLOCK function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>If this function is successful then a Broadcast (Change) is sent from either each zone group whose zone permission table entries or zone phy information has changed; or from zone group 1. Broadcast (Change) should cause a management application client behind an SMP initiator port (e.g. a SAS HBA) to start a discover process.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--activate</b></dt> 
<dd>sets the ACTIVATE REQUIRED bit in the function request. When it is set the function call will fail with a function result of NOT ACTIVATED if the expander has not &quot;processed the activate step&quot;.</dd> 
<dt><b>-E</b>, <b>--expected</b>=<i>EX</i></dt> 
<dd>set the 'expected expander change count' field in the SMP request. The value <i>EX</i> is from 0 to 65535 inclusive with 0 being the default value. When <i>EX</i> is greater than zero then if the value doesn't match the expander change count of the SMP target (i.e. the expander) when the request arrives then the target ignores the request and sets a function result of &quot;invalid expander change count&quot; in the response.</dd> 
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
</dl> <h2>CONFORMING TO</h2>
<p>The SMP ZONE UNLOCK function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_zone_activate, smp_zone_lock, smp_ena_dis_zoning(smp_utils)</b></p>
