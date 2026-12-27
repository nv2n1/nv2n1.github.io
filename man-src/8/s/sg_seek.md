---
title: "sg_seek(8)"
name: "sg_seek"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_seek/"
description: "sg_seek – send SCSI SEEK, PRE-FETCH(10) or PRE-FETCH(16) command"
---

<p>sg_seek – send SCSI SEEK, PRE-FETCH(10) or PRE-FETCH(16) command</p> <h2>SYNOPSIS</h2>
<pre><code>sg_seek [--10] [--count=NC] [--grpnum=GN] [--help] [--immed] [--lba=LBA] [--num-blocks=NUM] [--pre-fetch] [--readonly] [--skip=SB] [--time] [--verbose] [--version] [--wrap-offset=WO] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>Sends a SCSI SEEK(10), PRE-FETCH(10) or PRE-FETCH(16) command to the <i>DEVICE</i>. The SEEK command has been obsolete since SBC-2 (2005) but still is supported on some hard disks and even some SSDs (solid state disks). The PRE-FETCH command can be viewed as SEEK's modern replacement. Instead of talking about moving the disk heads to the track containing the sort after LBA, it talks about bringing the sort after LBA (and a given number of blocks) into the disk's cache. Also the PRE-FETCH commands have an IMMED field.</p>
<p>The PRE-FETCH commands can report &quot;real&quot; errors but usually they will report one of two &quot;good&quot; statuses. To do this they return the rarely used CONDITION MET status. If the number of blocks does actually fit in the cache (when IMMED=0) or there is enough room in the cache when the command arrives (when IMMED=1) then a CONDITION MET status is returned. If the requested number of blocks did not fit (IMMED=0) or would not fit (IMMED=1) then status GOOD is returned. So if a disk has a large cache and PRE-FETCH is used sparingly then the command is more likely to return CONDITION MET than GOOD. This presents some SCSI sub-systems with problems as due to its rareness they mishandle CONDITION MET and treat it as an error (see NOTES section below).</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-T</b>, <b>--10</b></dt> 
<dd>use a 10 byte cdb command, either SEEK(10) or PRE-FETCH(10) command. In the absence of the <i>--pre-fetch</i> option, the SEEK(10) command is used. If the <i>--pre-fetch</i> option is given without this option then a PRE-FETCH(16) command is used.</dd> 
<dt><b>-c</b>, <b>--count</b>=<i>NC</i></dt> 
<dd><i>NC</i> is the number of commands (one of SEEK(10), PRE-FETCH(10) or PRE-FETCH(16)) that will be executed. The default value is 1. If an error occurs it is noted and the program continues until <i>NC</i> is exhausted. If <i>NC</i> is 0 then options are checked and the <i>DEVICE</i> is opened but no commands are sent.</dd> 
<dt><b>-g</b>, <b>--grpnum</b>=<i>GN</i></dt> 
<dd><i>GN</i> is the group number, a value between 0 and 63 (in hex: 0x3f). The default value is 0. This option is ignored if the selected command is SEEK(10).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>output the usage message then exit.</dd> 
<dt><b>-i</b>, <b>--immed</b></dt> 
<dd>this option only applies to PRE-FETCH(10) and PRE-FETCH(16), setting the IMMED bit. Without this option, the <i>DEVICE</i> returns after it has completed transferring all, or part of, the requested blocks into the cache. If this option is given the <i>DEVICE</i> returns after it has done sanity checks on the cdb (e.g. making sure the <i>LBA</i> is greater than the number of available blocks) and before it does the transfer into the cache. <br/> Note that even when this option is given, the return status from the PRE-FETCH commands is still either CONDITION MET status (if the cache seems to have enough free space for the transfer) or a GOOD status (if the cache does not seem to have enough free space).</dd> 
<dt><b>-l</b>, <b>--lba</b>=<i>LBA</i></dt> 
<dd><i>LBA</i> is the starting logical block address that is placed in the command descriptor block (cdb) of the selected command. Note that the <i>LBA</i> field in SEEK(10) and PRE-FETCH(10) is a 32 bit quantity, while with PRE-FETCH(16) it is a 64 bit quantity. The default value is 0 .</dd> 
<dt><b>-n</b>, <b>--num-blocks</b>=<i>NUM</i></dt> 
<dd><i>NUM</i> is the number of blocks, starting at and including <i>LBA</i>, to place in the <i>DEVICE</i>'s cache. The SEEK(10) command does not use the <i>NUM</i> value. For PRE-FETCH(10) <i>NUM</i> is a 16 bit quantity, while for PRE-FETCH(16) it is a 32 bit quantity. The default value is 1 . If <i>NUM</i> is 0 then the <i>DEVICE</i> will attempt to transfer all blocks from the given <i>LBA</i> to the end of the medium.</dd> 
<dt><b>-p</b>, <b>--pre-fetch</b></dt> 
<dd>this option selects either PRE-FETCH(10) or PRE-FETCH(16) commands. With the <i>--10</i> also given, the PRE-FETCH(10) command is selected; without that option PRE-FETCH(16) is selected. The default (in the absence of this and other 'selecting' options) the SEEK(10) command is selected.</dd> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>this option sets a 'read-only' flag when the underlying operating system opens the given <i>DEVICE</i>. This may not work since operating systems can not easily determine whether a pass-through is a logical read or write operation so they take a risk averse stance and require read-write type <i>DEVICE</i> opens irrespective of what is performed by the pass-through.</dd> 
<dt><b>-s</b>, <b>--skip</b>=<i>SB</i></dt> 
<dd><i>SB</i> is the number of logical block addresses to skip, between repeated commands when <i>NC</i> is greater than 1. The default value of <i>SB</i> is 1 . <i>SB</i> may be set to 0 so that all <i>NC</i> PRE-FETCH commands use the same <i>LBA</i>.</dd> 
<dt><b>-t</b>, <b>--time</b></dt> 
<dd>if given the elapsed time to execute <i>NC</i> commands is recorded. This is printed out before this utility exits. If <i>NC</i> is greater than 1 then the the &quot;per command&quot; time is also printed.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase the level of verbosity, (i.e. debug output).</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print the version string and then exit.</dd> 
<dt><b>-w</b>, <b>--wrap-offset</b>=<i>WO</i></dt> 
<dd><i>WO</i> is the number of blocks, relative to <i>LBA</i>, that when exceeded, set the next command's logical block address back to <i>LBA</i>. Whether this &quot;reset-to-LBA&quot; action occurs depends on the values <i>NC</i> and <i>SB</i>.</dd>
</dl> <h2>NOTES</h2>
<p>Prior to Linux kernel 4.17 the CONDITION MET status was logged as an error. Recent versions of FreeBSD handle the CONDITION MET status properly.</p>
<p>If either the <i>--count=NC</i> or <i>--verbose</i> option is given then a summary line like the following is output:</p>
<p> <br/> Command count=5, number of condition_mets=3, number of goods=2</p>
<p>before the utility exits.</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_seek is 0 (GOOD) or 25 (CONDITION_MET) when this utility is successful. If multiple commands are executed (e.g. when <i>NC</i> is greater than 1) then the result of the last executed SEEK or PRE-FETCH command sets the exit status. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by Douglas Gilbert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_vpd(sg3_utils); sdparm(sdparm)</b></p>
