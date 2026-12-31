---
title: "smp_ena_dis_zoning(8)"
name: "smp_ena_dis_zoning"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_ena_dis_zoning/"
description: "smp_ena_dis_zoning – invoke ENABLE DISABLE ZONING SMP function"
---

<p>smp_ena_dis_zoning – invoke ENABLE DISABLE ZONING SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_ena_dis_zoning [--disable] [--ena-dis=ED] [--expected=EX] [--help] [--hex] [--interface=PARAMS] [--raw] [--sa=SAS_ADDR] [--save=SAV] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) ENABLE DISABLE ZONING function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>If neither <i>--disable</i> nor <i>--ena-dis=ED</i> options are given then enable zoning (i.e. &quot;--ena-dis=1&quot;) is assumed.</p>
<p>This function does not change the state of the current zoning enabled flag (as seen in the REPORT GENERAL response). Such a state change will occur on a subsequent invocation of the ZONE ACTIVATE function.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-d</b>, <b>--disable</b></dt> 
<dd>set the 'enable disable zoning' field in the SMP request to 2 which will disable zoning.</dd> 
<dt><b>-e</b>, <b>--ena-dis</b>=<i>ED</i></dt> 
<dd>set the 'enable disable zoning' field in the SMP request. <i>ED</i> may take these values: 0 for no change, 1 for enable zoning (default) and 2 for disable zoning. If this option and the <i>--disable</i> option are both given then they cannot contradict one another.</dd> 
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
<dt><b>-S</b>, <b>--save</b>=<i>SAV</i></dt> 
<dd>set the 'save' field in the SMP request. <i>SAV</i> may take these values: 0 for updating the shadow values (default), 1 for updating the saved values, 2 for updating shadow values and if available the saved values, 3 for updating both saved and shadow values.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The SMP ENABLE DISABLE ZONING function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_lock, smp_zone_activate, smp_zone_unlock(smp_utils)</b></p>
