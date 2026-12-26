---
title: "sg_turs(8)"
name: "sg_turs"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_turs/"
description: "sg_turs – send one or more SCSI TEST UNIT READY commands"
---

<p>sg_turs – send one or more SCSI TEST UNIT READY commands</p> <h2>SYNOPSIS</h2>
<p>sg_turs [--ascq=ASC[,ASQ]] [--delay=MS] [--help] [--low] [--num=NUM] [--number=NUM] [--progress] [--time] [--timeout=SE] [--verbose] [--version] DEVICE</p><p>sg_turs [-d=MS] [-n=NUM] [-p] [-t] [-v] [-V] DEVICE</p><h2>DESCRIPTION</h2>
<p>This utility sends one or more SCSI TEST UNIT READY commands to the <i>DEVICE</i>. This may be useful for timing the per command overhead. Note that TEST UNIT READY has no associated data, just a 6 byte command (with each byte a zero) and a returned SCSI status value.</p>
<p>This utility supports two command line syntaxes, the preferred one is shown first in the synopsis and explained in this section. A later section on the old command line syntax outlines the second group of options.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--ascq</b>=<i>ASC[,ASQ]</i></dt> 
<dd>checks the sense data associated with a sense key of NOT READY. If there is a match on <i>ASC</i> and, if given, with <i>ASQ</i> then this utility sets its exit status to 36. That is an alternate good code because an exit status of 0 would imply the unit is ready.</dd>
</dl>
<p>The reason this option was added is USB card readers (e.g. SD card readers) that often yield an additional sense code of 0x3a,0x0 for &quot;no medium present&quot; when there is no SD card in the reader. There are variations of additional sense code 0x3a so it is best not to give the <i>ASQ</i> value so any ascq code will match.</p>
<dl> 
<dt><b>-d</b>, <b>--delay</b>=<i>MS</i></dt> 
<dd>this option causes a delay of <i>MS</i> milliseconds to occur before each TEST UNIT READY command is issued.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-l</b>, <b>--low</b></dt> 
<dd>when [<i>--progress</i>] is not being used, this utility tries to complete the SCSI TEST UNIT READY command(s) as quickly as possible. Usually it calls a library function to do each TUR (sg_ll_test_unit_ready). With this option it uses the lower level sg_pt interface (see sg_pt.h) to save a little time on each TUR.</dd> 
<dt><b>-n</b>, <b>--num</b>=<i>NUM</i></dt> 
<dd>performs TEST UNIT READY <i>NUM</i> times. If not given defaults to 1. These suffix multipliers are permitted: c C *1; w W *2; b B *512; k K KiB *1,024; KB *1,000; m M MiB *1,048,576; MB *1,000,000; g G GiB *1,073,741,824; and GB *1,000,000,000 . Also a suffix of the form &quot;x&lt;n&gt;&quot; multiplies the leading number by &lt;n&gt;. Alternatively a hex number may be given, prefixed by either '0x' or has a trailing 'h'.</dd> 
<dt><b>--number</b>=<i>NUM</i></dt> 
<dd>same as <i>--num=NUM</i>. Added for compatibility with sg_requests and other utilities in this package. The sg_request utility has taken over the role of polling the progress indication which was originally assigned to the TEST UNIT READY command. This is a change by T10.</dd> 
<dt><b>-O</b>, <b>--old</b></dt> 
<dd>Switch to older style options. Please use as first option.</dd> 
<dt><b>-p</b>, <b>--progress</b></dt> 
<dd>show progress indication (a percentage) if available. If <i>--num=NUM</i> is given, <i>NUM</i> is greater than 1 and an initial progress indication was detected then this utility waits 30 seconds before subsequent checks. If the <i>--delay=MS</i> option is given then it will wait for that number of milliseconds instead of 30 seconds. Exits when <i>NUM</i> is reached or there are no more progress indications. Ignores <i>--time</i> option. See NOTES section below.</dd> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>after completing the requested number of TEST UNIT READY commands, outputs the total duration and the average number of commands executed per second.</dd> 
<dt><b>-T</b>, <b>--timeout</b>=<i>SE</i></dt> 
<dd>where <i>SE</i> is the command timeout of each TEST UNIT READY command. The unit for <i>SE</i> is seconds and if 0 is given, it is mapped to 60 seconds which is the default. An alternate long option form is <i>--tmo=SE</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version string then exit.</dd>
</dl> <h2>NOTES</h2>
<p>The progress indication is optionally part of the sense data. When a prior command that takes a long time to complete (and typically precludes other media access commands) is still underway, the progress indication can be used to determine how long before the device returns to its normal state. Around SPC-3 T10 changed the preferred command for polling the progress indication from TEST UNIT READY to REQUEST SENSE (see the sg_requests utility).</p>
<p>The SCSI FORMAT command for disks used with the IMMED bit set is an example of an operation that takes a significant amount of time and precludes other media access during that time. The IMMED bit set instructs the FORMAT command to return control to the application client once the format has commenced (see SBC-3). Several long duration SCSI commands associated with tape drives also use the progress indication (see SSC-3).</p>
<p>The <i>DEVICE</i> is opened with a read-only flag (e.g. in Unix with the O_RDONLY flag).</p>
<p>Early standards suggested that the SCSI TEST UNIT READY command be used for polling the progress indication. More recent standards seem to suggest the SCSI REQUEST SENSE command should be used instead.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_turs is 0 when it is successful (e.g. in the case of a mechanical disk, it is spun up and ready to accept IO commands). For this utility the other exit status values of interest are 2, 12, 13 and 36. 12 is for the case when the sense key is &quot;not ready&quot; [0x2] and the additional sense code ends with &quot;Target port in standby state&quot; [0x4, 0xb]. 13 is for the case when the sense key is &quot;not ready&quot; [0x2] and the additional sense code is &quot;Target port in unavailable state&quot; [0x4, 0xc]. The exit status of 36 is associated with <i>--ascq=ASC[,ASQ]</i> option. All other cases when the sense key is &quot;not ready&quot; [0x2] will set the exit status to 2. For other exit status values see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>OLDER COMMAND LINE OPTIONS</h2>
<p>The options in this section were the only ones available prior to sg3_utils version 1.23 . Since then this utility defaults to the newer command line options which can be overridden by using <i>--old</i> (or <i>-O</i>) as the first option. See the ENVIRONMENT VARIABLES section for another way to force the use of these older command line options.</p>
<dl> 
<dt><b>-d</b>, <b>--delay</b>=<i>MS</i></dt> 
<dd>this option causes a delay of <i>MS</i> milliseconds to occur before each TEST UNIT READY command is issued.</dd> 
<dt><b>-n</b>=<i>NUM</i></dt> 
<dd>performs TEST UNIT READY <i>NUM</i> times. If not given defaults to 1. Equivalent to <i>--num=NUM</i> in the main description.</dd> 
<dt><b>-N</b>, <b>--new</b></dt> 
<dd>Switch to the newer style options.</dd> 
<dt><b>-p</b></dt> 
<dd>show progress indication (a percentage) if available. Equivalent to <i>--progress</i> in the main description.</dd> 
<dt><b>-t</b></dt> 
<dd>after completing the requested number of TEST UNIT READY commands, outputs the total duration and the average number of commands executed per second. Equivalent to <i>--time</i> in the main description.</dd> 
<dt><b>-v</b></dt> 
<dd>increase level of verbosity.</dd> 
<dt><b>-V</b></dt> 
<dd>print out version string then exit.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>Since sg3_utils version 1.23 the environment variable SG3_UTILS_OLD_OPTS can be given. When it is present this utility will expect the older command line options. So the presence of this environment variable is equivalent to using <i>--old</i> (or <i>-O</i>) as the first command line option.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2023 Douglas Gilbert <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_inq, sg_requests (sg3_utils)</b></p>
