---
title: "smp_conf_zone_man_pass(8)"
name: "smp_conf_zone_man_pass"
section: "8"
letter: "s"
url: "/docs/linux/man/8-smp_conf_zone_man_pass/"
description: "smp_conf_zone_man_pass – invoke CONFIGURE ZONE MANAGER PASSWORD function"
---

<p>smp_conf_zone_man_pass – invoke CONFIGURE ZONE MANAGER PASSWORD function</p> <h2>SYNOPSIS</h2>
<pre><code>smp_conf_zone_man_pass [--expected=EX] [--fpass=FP] [--help] [--hex] [--interface=PARAMS] [--new-fpass=NF] [--new-pass=NP] [--password=PA] [--raw] [--sa=SAS_ADDR] [--save=SAV] [--verbose] [--version] SMP_DEVICE[,N]</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SAS Serial Management Protocol (SMP) CONFIGURE ZONE MANAGER PASSWORD function request to an SMP target. The SMP target is identified by the <i>SMP_DEVICE</i> and the <i>--sa=SAS_ADDR</i>. Depending on the interface, the <i>SAS_ADDR</i> may be deduced from the <i>SMP_DEVICE</i>. The mpt interface uses <i>SMP_DEVICE</i> to identify a HBA (an SMP initiator) and needs the additional <i>,N</i> to differentiate between HBAs if there are multiple present.</p> <h2>OPTIONS</h2>
<p>Mandatory arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-E</b>, <b>--expected</b>=<i>EX</i></dt> 
<dd>set the 'expected expander change count' field in the SMP request. The value <i>EX</i> is from 0 to 65535 inclusive with 0 being the default value. When <i>EX</i> is greater than zero then if the value doesn't match the expander change count of the SMP target (i.e. the expander) when the request arrives then the target ignores the request and sets a function result of &quot;invalid expander change count&quot; in the response.</dd> 
<dt><b>-F</b>, <b>--fpass</b>=<i>FP</i></dt> 
<dd>where <i>FP</i> is the name of a file which contains the existing password. The password may be in ASCII in which case it is on one line surrounded by either single quotes are double quotes. Alternatively the password may be given in ASCII hexadecimal; either as bytes separated by space, tab, comma or newline, or as longer strings of hexadecimal bytes in which every 2 digits represents a byte. Empty lines and those starting with &quot;#&quot; are ignored. A line starting with '-1' causes all remaining bytes in the password to be filled with 0xff.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output the response (less the CRC field) in hexadecimal.</dd> 
<dt><b>-I</b>, <b>--interface</b>=<i>PARAMS</i></dt> 
<dd>interface specific parameters. In this case &quot;interface&quot; refers to the path through the operating system to the SMP initiator. See the smp_utils man page for more information.</dd> 
<dt><b>-N</b>, <b>--new-fpass</b>=<i>NF</i></dt> 
<dd>where <i>NF</i> is the name of a file which contains the new password. The format of this file is the same as the file given in <i>--fpass=FP</i>.</dd> 
<dt><b>-n</b>, <b>--new-pass</b>=<i>NP</i></dt> 
<dd>where <i>NP</i> is the new zone manager password which may be up to 32 bytes long. This option cannot be give together with the <i>--new-fpass=NF</i> option. The default password is 32 NULLs (zero bytes) and <i>PA</i> is padded with NULLs to the right (to make it 32 bytes long in the request).</dd> 
<dt><b>-P</b>, <b>--password</b>=<i>PA</i></dt> 
<dd>where <i>PA</i> is the existing zone manager password which may be up to 32 bytes long. This option cannot be give together with the <i>--fpass=FP</i> option. The default password is 32 NULLs (zero bytes) and <i>PA</i> is padded with NULLs to the right (to make it 32 bytes long in the request).</dd> 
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
</dl> <h2>NOTES</h2>
<p>Hexadecimal bytes (or longer hexadecimal strings) should not have a leading &quot;0x&quot; or trailing &quot;h&quot; decoration.</p>
<p>The &quot;well known&quot; DISABLE password is 32 bytes of 0xff. The new password can only be DISABLED if physical presence is supported and asserted.</p> <h2>CONFORMING TO</h2>
<p>The SMP CONFIGURE ZONE MANAGER PASSWORD function was introduced in SAS-2 .</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011 Douglas Gilbert <br/> This software is distributed under a FreeBSD license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>smp_utils, smp_zone_lock, smp_rep_zone_man_pass(smp_utils)</b></p>
