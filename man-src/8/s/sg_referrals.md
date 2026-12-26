---

title: "sg_referrals(8)"
name: "sg_referrals"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_referrals/"
description: "sg_referrals – send SCSI REPORT REFERRALS command"
---

<p>sg_referrals – send SCSI REPORT REFERRALS command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_referrals [--help] [--hex]
    [--lba=LBA] [--maxlen=LEN] [--one-segment]
    [--raw] [--readonly] [--verbose] [--version]
    DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send the SCSI REPORT REFERRALS command to the <i>DEVICE</i> and outputs the response. This command was introduced in (draft) SBC-3 revision 24 and devices that support referrals should support this command.</p>
<p>The default action is to decode the response for all user data segment referral descriptors. The amount of output can be reduced by the <i>--lba</i> and <i>--one-segment</i> options.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output response to this command in ASCII hex.</dd> 
<dt><b>-l</b>, <b>--lba</b>=<i>LBA</i></dt> 
<dd>where <i>LBA</i> is the Logical Block Address (LBA) in the first user data segment the <i>DEVICE</i> should report the referrals parameter data for.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given then 256 is used. 256 is enough space for the response header and user data segment descriptors.</dd> 
<dt><b>-s</b>, <b>--one-segment</b></dt> 
<dd>report the user data segment of the segment specified by the <i>LBA</i> parameter only.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout).</dd> 
<dt><b>-R</b>, <b>--readonly</b></dt> 
<dd>open the <i>DEVICE</i> read-only (e.g. in Unix with the O_RDONLY flag). The default is to open it read-write.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output). Additional output caused by this option is sent to stderr.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>For a discussion of referrals see section 4.25 of sbc3r25.pdf at https://www.t10.org (or the corresponding section of a later draft).</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_referrals is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert and Hannes Reinecke.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2014 Douglas Gilbert and Hannes Reinecke <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-sg_vpd/">sg_vpd</a>(8)</b></p>
