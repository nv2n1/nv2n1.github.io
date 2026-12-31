---
title: "smp_phy_test(8)"
name: "smp_phy_test"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_phy_test/"
description: "smp_phy_test – invoke PHY TEST FUNCTION SMP function"
---

<p>smp_phy_test – invoke PHY TEST FUNCTION SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_phy_test [--control=CO] [--dwords=DW] [--expected=EX] [--function=FN] [--help] [--hex] [--interface=PARAMS] [--linkrate=LR] [--pattern=PA] [--phy=ID] [--raw] [--sa=SAS_ADDR] [--sata] [--spread=SC] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) PHY TEST FUNCTION function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>The PHY TEST FUNCTION function can be used to start and stop test pattern transmission. When a phy associated with an SMP target (most likely an expander) starts test pattern transmission then the attached phy (if there is one) sees a link down.</p>
<p>SAS phys associated with SSP targets (e.g. a SAS disk) can generate similar test patterns by using the SEND DIAGNOSTIC SCSI command with page code 3fh . See the sg_senddiag utility.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-c</b>, <b>--control</b>=<i>CO</i></dt> 
<dd>set the 'phy test pattern dwords control' field. The argument <i>CO</i> can be from 0 to 255 inclusive, the default is 0 (each byte in 'dwords' sent as data byte (Dxx.y) without scrambling). Only active when 'pattern' is set to 40h (i.e. &quot;two_dwords&quot;).</dd> 
<dt><b>-d</b>, <b>--dwords</b>=<i>DW</i></dt> 
<dd>set the 'phy test pattern dwords' field which is 8 bytes long. The argument <i>DW</i> would normally be entered in hex with a leading '0x' or a trailing 'h' (otherwise it would be interpreted as decimal). Due to a quirk in the command line parser, the argument value ffffffffffffffffh (i.e. all bits sets) needs to be entered as '-1'.</dd> 
<dt><b>-E</b>, <b>--expected</b>=<i>EX</i></dt> 
<dd>set the 'expected expander change count' field in the SMP request. The value <i>EX</i> is from 0 to 65535 inclusive with 0 being the default value. When <i>EX</i> is greater than zero then if the value doesn't match the expander change count of the SMP target (i.e. the expander) when the request arrives then the target ignores the request and sets a function result of &quot;invalid expander change count&quot; in the response.</dd> 
<dt><b>-f</b>, <b>--function</b>=<i>FN</i></dt> 
<dd>set the 'phy test function' field in the SMP request. Values between 0 and 255 are accepted with the default being 0. The value 0 stops the selected phy performing a phy test function. The value 1 starts the selected phy transmitting the test pattern (and anything that the phy receives is discarded).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-l</b>, <b>--linkrate</b>=<i>LR</i></dt> 
<dd>transmits the test pattern at the specified physical link rate: 8 -&gt; 1.5 Gbps, 9 -&gt; 3 Gbps, 10 -&gt; 6 Gbps, 11 -&gt; 12 Gbps. Default value is 0xa (i.e. 6 Gbps). Prior to version 0.99 the default value was 9 (i.e. 3 Gbps).</dd> 
<dt><b>-P</b>, <b>--pattern</b>=<i>PA</i></dt> 
<dd>specifies the type of test pattern to transmit. SPL-4 (rev 8) values are: 1 -&gt; JTPAT, 2 -&gt; CJTPAT, 3 -&gt; PRBS9, 4 -&gt; PRBS15, 10h -&gt; TRAIN, 11h -&gt; TRAIN_DONE, 12h -&gt; IDLE, 13h -&gt; SCRAMBLED_0, 40h -&gt; TWO_DWORDS. The default value is 2 (i.e. CJTPAT).</dd> 
<dt><b>-p</b>, <b>--phy</b>=<i>ID</i></dt> 
<dd>phy identifier. <i>ID</i> is a value between 0 and 254. Default is 0.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. Typically this is an expander. This option may not be needed if the <i>SMP_DEVICE</i> has the target's SAS address within it. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-t</b>, <b>--sata</b></dt> 
<dd>set phy test function SATA bit. The default action is to leave that bit clear (zero).</dd> 
<dt><b>-S</b>, <b>--spread</b>=<i>SC</i></dt> 
<dd>set the phy test function Spread Spectrum Clocking (SSC) field to <i>SC</i>. Default value is zero (no spreading). Other defined values are 1 for centre spreading and 2 for down spreading.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The SMP PHY TEST function was introduced in SAS-1.1 and enhanced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2017 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, sg_senddiag(sg3_utils)</b></p>
