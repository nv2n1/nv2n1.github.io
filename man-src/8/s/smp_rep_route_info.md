---
title: "smp_rep_route_info(8)"
name: "smp_rep_route_info"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_rep_route_info/"
description: "smp_rep_route_info – invoke REPORT ROUTE INFORMATION SMP function"
---

<p>smp_rep_route_info – invoke REPORT ROUTE INFORMATION SMP function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_rep_route_info [--help] [--hex] [--index=IN] [--interface=PARAMS] [--multiple] [--num=NUM] [--phy=ID] [--raw] [--sa=SAS_ADDR] [--verbose] [--version] [--zero] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) REPORT ROUTE INFORMATION function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p>
<p>There are two expander route table types: phy-based and expander-based. The expander-based route table was introduced in SAS-2 and supersedes the phy-based route tables. The REPORT ROUTE INFORMATION function is associated with a phy-based route table. The CONFIGURE ROUTE INFORMATION function is provided to manually set up a phy-based route table.</p>
<p>Each phy in a SAS expander that has an associated routing attribute of &quot;table&quot; has a router table. The number of rows (or entries) in each router table is given by the &quot;expander route indexes&quot; field in the response of the REPORT GENERAL function.</p>
<p>When the <i>--multiple</i> option is given, the REPORT ROUTE INFORMATION function is called multiple times. The index value increments on each iteration, starting from <i>--index=IN</i> (default 0). If <i>--num=NUM</i> is given and <i>NUM</i> is greater than zero then that is the maximum number of iterations performed. If <i>--num=NUM</i> is not given (or <i>NUM</i> is zero) then iterations continue until there are 4 adjacent disabled route entries (or some error is detected).</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-i</b>, <b>--index</b>=<i>IN</i></dt> 
<dd>expander route index. <i>IN</i> is a value between 0 and 65535. Default is 0. More precisely the maximum index value is (expander_route_indexes - 1).</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-m</b>, <b>--multiple</b></dt> 
<dd>call the REPORT ROUTE INFORMATION function multiple times, starting at <i>--index=IN</i>, incrementing the index value on each iteration for a maximum of <i>--num=NUM</i> iterations. For each enabled route table entry, one line is output. If <i>--num=NUM</i> is not given (or <i>NUM</i> is zero) then iterations continue until 4 adjacent disabled entries are found (or some error occurs).</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>NUM</i></dt> 
<dd>used with <i>--multiple</i> option to specify the maximum number of iterations.</dd> 
<dt><b>-p</b>, <b>--phy</b>=<i>ID</i></dt> 
<dd>phy identifier. <i>ID</i> is a value between 0 and 254. Default is 0.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>send the response (less the CRC field) to stdout in binary. All error messages are sent to stderr.</dd> 
<dt><b>-s</b>, <b>--sa</b>=<i>SAS_ADDR</i></dt> 
<dd>specifies the SAS address of the SMP target device. Typically this is an expander. This option may not be needed if the <i>SMP_DEVICE</i> has the target's SAS address within it. The <i>SAS_ADDR</i> is in decimal but most SAS addresses are shown in hexadecimal. To give a number in hexadecimal either prefix it with '0x' or put a trailing 'h' on it.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the verbosity of the output. Can be used multiple times.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-z</b>, <b>--zero</b></dt> 
<dd>zero the Allocated Response Length field in the request. This option also zeros the Request Length field in the request. This is required for strict SAS-1.1 compliance. However this option should not be given in SAS-2 and later; if it is given an abridged response may result.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>The SMP REPORT ROUTE INFORMATION function was introduced in SAS-1 . The &quot;Expander change count&quot; field was added in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_rep_general(smp_utils)</b></p>
