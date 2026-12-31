---
title: "smp_conf_phy_event(8)"
name: "smp_conf_phy_event"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_conf_phy_event/"
description: "smp_conf_phy_event – invoke CONFIGURE PHY EVENT function"
---

<p>smp_conf_phy_event – invoke CONFIGURE PHY EVENT function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_conf_phy_event [--clear] [--enumerate] [--expected=EX] [--file=FILE] [--help] [--hex] [--interface=PARAMS] [--pes=PES,PES...] [--phy=ID] [--raw] [--sa=SAS_ADDR] [--thres=THR,THR...] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) CONFIGURE PHY EVENT function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>The function request contains zero or more phy event configuration descriptors. Each descriptor is 8 byte long and contains a phy event source (one byte long) and optionally a peak value detector threshold which is 32 bits long (4 bytes). These values can either be supplied on the command line as the arguments to the <i>--pes</i> and <i>--thres</i> options, or within a <i>FILE</i> given to the <i>--file</i> option.</p>
<p>Once a phy event source has been configured by this function, its counters should be readable with the REPORT PHY EVENT or REPORT PHY EVENT LIST functions. Peak value detector thresholds should only be non-zero for phy event sources whose type is &quot;peak value detector&quot;. If the threshold value is exceeded the expander will originate a Broadcast(Expander).</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-C</b>, <b>--clear</b></dt> 
<dd>sets the CLEAR PEAKS bit the in function request. This will cause all peak value detectors associated with this phy (i.e. <i>ID</i>) to be cleared to zero.</dd> 
<dt><b>-e</b>, <b>--enumerate</b></dt> 
<dd>enumerate all of the known Phy Event Source names, one per line preceded by its value in hex. Ignores <i>SMP_DEVICE</i> if it is given; most other options are also ignored. Exits after displaying the names.</dd> 
<dt><b>-E</b>, <b>--expected</b>=<i>EX</i></dt> 
<dd>set the 'expected expander change count' field in the SMP request. The value <i>EX</i> is from 0 to 65535 inclusive with 0 being the default value. When <i>EX</i> is greater than zero then if the value doesn't match the expander change count of the SMP target (i.e. the expander) when the request arrives then the target ignores the request and sets a function result of &quot;invalid expander change count&quot; in the response.</dd> 
<dt><b>-f</b>, <b>--file</b>=<i>FILE</i></dt> 
<dd>where <i>FILE</i> is a file name containing pairs of values. The first member of each pair is a phy event source and the second member of the pair is a peak value detector threshold. Values are interpreted as decimal unless prefixed by '0x' or '0X' (or it has a trailing 'h' or 'H'). Everything from and including a &quot;#&quot; on a line is ignored as are blank lines. Values may be comma, space and tab separated or appear on separate lines. This option cannot be present with the <i>--pes</i> option.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-p</b>, <b>--phy</b>=<i>ID</i></dt> 
<dd>phy identifier. <i>ID</i> is a value between 0 and 254 (default 0).</dd> 
<dt><b>-P</b>, <b>--pes</b>=<i>PES,PES...</i></dt> 
<dd>where <i>PES,PES...</i> is a string of comma (or space) separated values that are interpreted as phy event sources (each a value from 0 to 255). Each number is interpreted as decimal unless prefixed by '0x' or '0X' (or it has a trailing 'h' or 'H'). An argument that contains any space separators needs to be quoted (or otherwise escaped). When this option is given then the <i>--thres</i> option may also be given and they should contain the same number of elements in their arguments.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. The mpt interface needs this option and it will typically be an expander's SAS address. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-T</b>, <b>--thres</b>=<i>THR,THR...</i></dt> 
<dd>where <i>THR,THR...</i> is a string of comma (or space) separated values that are interpreted as peak value detector thresholds (each a 32 bit value). Each number is interpreted as decimal unless prefixed by '0x' or '0X' (or it has a trailing 'h' or 'H'). An argument that contains any space separators needs to be quoted (or otherwise escaped). When this option is given then the <i>--pes</i> option must also be given and they should contain the same number of elements in their arguments.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The SMP CONFIGURE PHY EVENT function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_rep_phy_event, smp_rep_phy_event_list</b></p>
