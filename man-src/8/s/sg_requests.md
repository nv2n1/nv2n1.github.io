---
title: "sg_requests(8)"
name: "sg_requests"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_requests/"
description: "sg_requests – send one or more SCSI REQUEST SENSE commands"
---

<p>sg_requests – send one or more SCSI REQUEST SENSE commands</p> <h2>SYNOPSIS</h2>
<pre><code>sg_requests [--desc] [--error]
    [--help] [--hex] [--maxlen=LEN] [--num=NUM]
    [--number=NUM] [--progress] [--raw] [--status]
    [--time] [--timeout=SE] [--verbose] [--version]
    DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Send SCSI REQUEST SENSE command to <i>DEVICE</i> and output the parameter data response which is expected to be in sense data format. Both fixed and descriptor sense data formats are supported.</p>
<p>Multiple REQUEST SENSE commands can be sent with the <i>--num=NUM</i> option. This can be used for timing purposes or monitoring the progress indication.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-d</b>, <b>--desc</b></dt> 
<dd>sets the DESC bit in the REQUEST SENSE SCSI cdb. The <i>DEVICE</i> should return sense data in descriptor (rather than fixed) format. This will only occur if the <i>DEVICE</i> recognizes descriptor format (SPC-3 and later). If the device is pre SPC-3 then setting a bit in a reserved field may cause a check condition status with an illegal request sense key, but will most likely be ignored.</dd> 
<dt><b>-e</b>, <b>--error</b></dt> 
<dd>when used once it changes the REQUEST SENSE opcode from 0x3 to 0xff which should be rejected by the <i>DEVICE</i>. There is a small chance that the device vendor has implemented a vendor specific command at that opcode (0xff). When used twice the pass-through call to send the SCSI command is bypassed. The idea here is to measure the user space overhead of this package's library to set up and process the response of a SCSI command. This option will be typically used with the <i>--num=NUM</i> and <i>--time</i> options where <i>NUM</i> is a large number (e.g. 1000000).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>output response in ASCII hexadecimal.</dd> 
<dt><b>-m</b>, <b>--maxlen</b>=<i>LEN</i></dt> 
<dd>where <i>LEN</i> is the (maximum) response length in bytes. It is placed in the cdb's &quot;allocation length&quot; field. If not given (or <i>LEN</i> is zero) then 252 is used. The maximum value of <i>LEN</i> is 255 (but SPC-4 recommends 252).</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>NUM</i></dt> 
<dd>perform <i>NUM</i> SCSI REQUEST SENSE commands, stopping when either <i>NUM</i> is reached or an error occurs. The default value for <i>NUM</i> is 1 .</dd> 
<dt><b>--number</b>=<i>NUM</i></dt> 
<dd>same action as <i>--num=NUM</i>. Added for compatibility with sg_turs.</dd> 
<dt><b>-p</b>, <b>--progress</b></dt> 
<dd>show progress indication (a percentage) if available. If <i>--num=NUM</i> is given, <i>NUM</i> is greater than 1 and an initial progress indication was detected then this utility waits 30 seconds before subsequent checks. Exits when <i>NUM</i> is reached or there are no more progress indications. Ignores <i>--hex</i>, <i>--raw</i> and <i>--time</i> options. See NOTES section below.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>output response in binary (to stdout).</dd> 
<dt><b>-s</b>, <b>--status</b></dt> 
<dd>if the REQUEST SENSE command finished without error (as indicated by its SCSI status) then the contents of the parameter data are analysed as sense data and the exit status is set accordingly. The default action (i.e. when this option is not given) is to ignore the contents of the parameter data for the purposes of setting the exit status. Some types of error set a sense key of &quot;NO SENSE&quot; with non-zero information in the additional sense code (e.g. the FAILURE PREDICTION THRESHOLD EXCEEDED group of codes); this results in an exit status value of 10. If the sense key is &quot;NO SENSE&quot; and both asc and ascq are zero then the exit status is set to 0 . See the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page for exit status values.</dd> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>time the SCSI REQUEST SENSE command(s) and calculate the average number of operations per second.</dd> 
<dt><b>-T</b>, <b>--timeout</b>=<i>SE</i></dt> 
<dd>where <i>SE</i> is the command timeout of each TEST UNIT READY command. The unit for <i>SE</i> is seconds and if 0 is given, it is mapped to 60 seconds which is the default. An alternate long option form is <i>--tmo=SE</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output). Additionally the response (if received) is output in ASCII-HEX. Use this option multiple times for greater verbosity.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd>
</dl> <h2>NOTES</h2>
<p>In SCSI 1 and 2 the REQUEST SENSE command was very important for error and warning processing in SCSI. The autosense capability rendered this command almost superfluous.</p>
<p>However recent SCSI drafts (e.g. SPC-4 rev 14 and SBC-3 rev 14) increase the utility of the REQUEST SENSE command. Idle and standby (low) power conditions can be detected with this command.</p>
<p>The REQUEST SENSE command is not marked as mandatory in SPC-3 (i.e. for all SCSI devices) but is marked as mandatory in SBC-2 (i.e. for disks), SSC-3 (i.e. for tapes) and MMC-4 (i.e. for CD/DVD/HD-DVD/BD drives).</p>
<p>The progress indication is optionally part of the sense data. When a prior command that takes a long time to complete (and typically precludes other media access commands) is still underway, the progress indication can be used to determine how long before the device returns to its normal state.</p>
<p>The SCSI FORMAT command for disks used with the IMMED bit set is an example of an operation that takes a significant amount of time and precludes other media access during that time. The IMMED bit set instructs the FORMAT command to return control to the application client once the format has commenced (see SBC-3). Several long duration SCSI commands associated with tape drives also use the progress indication (see SSC-3).</p>
<p>Early standards suggested that the SCSI TEST UNIT READY command be used for polling the progress indication (see the sg_turs utility). Since SPC-3 the standards suggest that the SCSI REQUEST SENSE command should be used instead.</p>
<p>The <i>DEVICE</i> is opened with a read-only flag (e.g. in Unix with the O_RDONLY flag).</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_requests is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2004-2023 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_turs (sg3_utils)</b></p>
