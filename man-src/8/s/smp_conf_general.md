---
title: "smp_conf_general(8)"
name: "smp_conf_general"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_conf_general/"
description: "smp_conf_general – invoke CONFIGURE GENERAL SMP function"
---

<p>smp_conf_general – invoke CONFIGURE GENERAL SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_conf_general [--connect=CO] [--expected=EX] [--help] [--hex] [--inactivity=IN] [--interface=PARAMS] [--nexus=NE] [--open=OP] [--power=PD] [--raw] [--reduced=RE] [--sa=SAS_ADDR] [--ssp=CTL] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) CONFIGURE GENERAL function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-c</b>, <b>--connect</b>=<i>CO</i></dt> 
<dd>sets the &quot;update STP maximum connect time limit&quot; flag and the corresponding &quot;STP maximum connect time limit&quot; field to <i>CO</i>. Unit of <i>CO</i> is 100 microseconds. A <i>CO</i> of zero is taken to mean no maximum connection time limit.</dd> 
<dt><b>-E</b>, <b>--expected</b>=<i>EX</i></dt> 
<dd>set the 'expected expander change count' field in the SMP request. The value <i>EX</i> is from 0 to 65535 inclusive with 0 being the default value. When <i>EX</i> is greater than zero then if the value doesn't match the expander change count of the SMP target (i.e. the expander) when the request arrives then the target ignores the request and sets a function result of &quot;invalid expander change count&quot; in the response.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-i</b>, <b>--inactivity</b>=<i>IN</i></dt> 
<dd>sets the &quot;update STP bus inactivity time limit&quot; flag and the corresponding &quot;STP bus inactivity time limit&quot; field to <i>IN</i>. Unit of <i>IN</i> is 100 microseconds. A <i>IN</i> of zero is taken to mean no bus inactivity time limit.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-n</b>, <b>--nexus</b>=<i>NE</i></dt> 
<dd>sets the &quot;update STP SMP I_T nexus loss time&quot; flag and the corresponding &quot;STP SMP I_T nexus loss time&quot; field to <i>NE</i>. Unit of <i>NE</i> is one millisecond. A <i>NE</i> of zero is taken to mean a vendor specific amount of time; a <i>NE</i> of 65535 means the port shall never recognize an I_T nexus loss.</dd> 
<dt><b>-o</b>, <b>--open</b>=<i>OP</i></dt> 
<dd>sets the &quot;update STP reject to open limit&quot; flag and the corresponding &quot;STP reject to open limit&quot; field to <i>OP</i>. Unit of <i>OP</i> is 10 microseconds.</dd> 
<dt><b>-p</b>, <b>--power</b>=<i>PD</i></dt> 
<dd>sets the &quot;update power done timeout&quot; flag and the corresponding &quot;power doen timeout&quot; field to <i>PD</i>. Unit of <i>PD</i> is 1 second. A <i>PD</i> value of 0 is interpreted as don't change the current value. The maximum value of <i>PD</i> is 255 and means the time limit is vendor specific.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-R</b>, <b>--reduced</b>=<i>RE</i></dt> 
<dd>sets the &quot;update Initial time to reduced functionality&quot; flag and the corresponding &quot;Initial time to reduced functionality&quot; field to <i>RE</i>. Unit of <i>RE</i> is 100 milliseconds. The maximum permitted <i>RE</i> value is 255 which corresponds to 25.5 seconds.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. Typically this is an expander. This option may not be needed if the <i>SMP_DEVICE</i> has the target's SAS address within it. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-S</b>, <b>--ssp</b>=<i>CTL</i></dt> 
<dd>sets the &quot;update SSP time limit&quot; flag and the corresponding &quot;SSP maximum connect time limit&quot; field to <i>CTL</i>. Unit of <i>CTL</i> is 100 microseconds. A <i>CTL</i> of zero is taken to meanthat there is no SSP connect time limit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The SMP CONFIGURE GENERAL function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2015 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_rep_general(smp_utils)</b></p>
