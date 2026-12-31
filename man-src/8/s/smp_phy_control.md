---
title: "smp_phy_control(8)"
name: "smp_phy_control"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_phy_control/"
description: "smp_phy_control – invoke PHY CONTROL SMP function"
---

<p>smp_phy_control – invoke PHY CONTROL SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_phy_control [--attached=ADN] [--expected=EX] [--help] [--hex] [--interface=PARAMS] [--max=MA] [--min=MI] [--op=OP] [--phy=ID] [--pptv=TI] [--pwrdis=PDC] [--raw] [--sa=SAS_ADDR] [--sas_pa=CO] [--sas_sl=CO] [--sata_pa=CO] [--sata_sl=CO] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) PHY CONTROL function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>The PHY CONTROL function is used to change the state of a phy within an SMP target. SMP targets are typically SAS expanders which have multiple phys. Certain operation values (e.g. 'lr' (link reset) and 'hr' (hard reset)) change the state of the attached phy. Sending such operation values to the phy in the SMP target that is attached to the originator (i.e. the SMP initiator) may lead to a bad response.</p>
<p>Invoking this utility with no arguments (other than <i>SMP_DEVICE</i> which might be in an environment variable and <i>--sa=SAS_ADDR</i> which might be in an environment variable or not needed) is harmless. In other words a phy's state is only changed when either <i>--max=MA</i>, <i>--min=MI</i>, <i>--op=OP</i> or <i>--pptv=TI</i> is given with a non default value.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--attached</b>=<i>ADN</i></dt> 
<dd>specifies the attached device name (<i>ADN</i>). The default value is 0 . The <i>ADN</i> is in decimal but is likely to be a SAS address which is typically shown in hexadecimal. To specify a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it. This option is ignored by the expander unless the '--op=sadn' option is also given.</dd> 
<dt><b>-E</b>, <b>--expected</b>=<i>EX</i></dt> 
<dd>set the 'expected expander change count' field in the SMP request. The value <i>EX</i> is from 0 to 65535 inclusive with 0 being the default value. When <i>EX</i> is greater than zero then if the value doesn't match the expander change count of the SMP target (i.e. the expander) when the request arrives then the target ignores the request and sets a function result of &quot;invalid expander change count&quot; in the response.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-M</b>, <b>--max</b>=<i>MA</i></dt> 
<dd>permits the programmed maximum physical link rate to be changed on the gven phy. Permitted values are: <br/> <b>0</b> : no change <br/> <b>8</b> : 1.5 Gbps <br/> <b>9</b> : 3 Gbps <br/> <b>10</b> : 6 Gbps <br/> <b>11</b> : 12 Gbps <br/> <b>12</b> : 22.5 Gbps <br/> Default value is 0.</dd> 
<dt><b>-m</b>, <b>--min</b>=<i>MI</i></dt> 
<dd>permits the programmed minimum physical link rate to be changed on the given phy. Permitted values are: <br/> <b>0</b> : no change <br/> <b>8</b> : 1.5 Gbps <br/> <b>9</b> : 3 Gbps <br/> <b>10</b> : 6 Gbps <br/> <b>11</b> : 12 Gbps <br/> <b>12</b> : 22.5 Gbps <br/> Default value is 0.</dd> 
<dt><b>-o</b>, <b>--op</b>=<i>OP</i></dt> 
<dd>specifies the operation to be performed on the given phy. The <i>OP</i> argument can be either numeric or a string. If a number is given, it is put into the 'phy operation' field of the request. Allowable strings are abbreviations of which only the first two characters need to match. Each line in the following list contains a numeric value, a string and then a brief explanation: <br/> <b>0</b> : <b>nop</b> : no operation <br/> <b>1</b> : <b>lr</b> : link reset <br/> <b>2</b> : <b>hr</b> : hard reset <br/> <b>3</b> : <b>dis</b> : disable phy <br/> <b>5</b> : <b>cel</b> : clear error log <br/> <b>6</b> : <b>ca</b> : clear affiliation <br/> <b>7</b> : <b>tspss</b>: transmit SATA port selection signal <br/> <b>8</b> : <b>citnl</b>: clear STP I_T nexus loss (bit) <br/> <b>9</b> : <b>sadn</b> : set attached device name <br/> The default value is 0 (no operation).</dd> 
<dt><b>-p</b>, <b>--phy</b>=<i>ID</i></dt> 
<dd>phy identifier. <i>ID</i> is a value between 0 and 254. Default is 0.</dd> 
<dt><b>-P</b>, <b>--pptv</b>=<i>TI</i></dt> 
<dd>partial pathway timeout value. The units are microseconds and the permitted values are between 0 and 15 inclusive. 7 microseconds is recommended by sas2r07.</dd> 
<dt><b>-D</b>, <b>--pwrdis</b>=<i>PDC</i></dt> 
<dd>where <i>PDC</i> is the power disable control value. The default value is 0 which means no change. The value of 1 is reserved; 2, if supported, instructs the management device server to negate the POWER DISABLE signal; while 3, if supported, instructs it to assert that signal. This applies to the phy given by <i>ID</i> (which defaults to 0).</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. Typically this is an expander. This option may not be needed if the <i>SMP_DEVICE</i> has the target's SAS address within it. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-q</b>, <b>--sas_pa</b>=<i>CO</i></dt> 
<dd>set the Enable SAS Partial field to <i>CO</i> which is two bits wide. The defined values for <i>CO</i> are 0 for no change; 1 for manage partial phy power conditions; 2 for disable partial phy power conditions.</dd> 
<dt><b>-l</b>, <b>--sas_sl</b>=<i>CO</i></dt> 
<dd>set the Enable SAS Slumber field to <i>CO</i> which is two bits wide. The defined values for <i>CO</i> are 0 for no change; 1 for manage slumber phy power conditions; 2 for disable slumber phy power conditions.</dd> 
<dt><b>-Q</b>, <b>--sata_pa</b>=<i>CO</i></dt> 
<dd>set the Enable SATA Partial field to <i>CO</i> which is two bits wide. The defined values for <i>CO</i> are 0 for no change; 1 for manage partial phy power conditions; 2 for disable partial phy power conditions.</dd> 
<dt><b>-L</b>, <b>--sata_sl</b>=<i>CO</i></dt> 
<dd>set the Enable SATA Slumber field to <i>CO</i> which is two bits wide. The defined values for <i>CO</i> are 0 for no change; 1 for manage slumber phy power conditions; 2 for disable slumber phy power conditions.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>Once an expander phy has been disabled with <i>--op=dis</i> then it can be later re-enabled with a link reset or hard reset (e.g. <i>--op=lr</i>).</p> <h2>EXAMPLES</h2>
<p>See &quot;Examples&quot; section in http://sg.danny.cz/sg/smp_utils.html</p> <h2>CONFORMING TO</h2>
<p>The SMP PHY CONTROL function was introduced in SAS-1 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2015 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_discover(smp_utils)</b></p>
