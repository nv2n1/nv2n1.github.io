---
title: "sg_sat_read_gplog(8)"
name: "sg_sat_read_gplog"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_sat_read_gplog/"
description: "sg_sat_read_gplog – use ATA READ LOG EXT or SMART READ LOG command via a SCSI to ATA Translation (SAT) layer"
---

<p>sg_sat_read_gplog – use ATA READ LOG EXT or SMART READ LOG command via a SCSI to ATA Translation (SAT) layer</p> <h2>SYNOPSIS</h2>
<pre><code>sg_sat_read_gplog [--address=LA_L] [--ck_cond] [--count=CO] [--dma] [--help] [--hex] [--len=CMD_LEN] [--log=LA_L] [--page=PN] [--ppt=PPT] [--readonly] [--smart] [--verbose] [--version] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>This utility sends an ATA READ LOG EXT, an ATA READ LOG DMA EXT, or an ATA SMART READ LOG command to the <i>DEVICE</i>. The default is to send one of the first two commands to read &quot;general purpose log&quot; page(s). Only (S)ATA devices (e.g. disks) but not ATAPI devices (e.g. DVD readers) support the general purpose log pages. Rather than send the READ LOG (DMA) EXT command directly to the device it is sent via a SCSI transport which is assumed to contain a SCSI to ATA Translation (SAT) Layer (SATL). The SATL may be in an operating system driver, in host bus adapter (HBA) firmware or in some external enclosure.</p>
<p>This utility does not currently attempt to decode the response from the ATA disk, rather it outputs the response in ASCII hexadecimal grouped in 8 bit bytes or 16 bit words. Following ATA conventions those words are decoded little endian (note that SCSI commands use a big endian representation). Log address 0, page number 0 is the 'directory' log page and it is decoded if no <i>--hex</i> option is given. In the future this utility may attempt to decode other log pages. Perhaps other ATA utility will be able to decode these log pages given hex output from this utility.</p>
<p>Fetching all log pages seems as simple as reading the directory log page then accessing those log addresses that have more than zero associated page numbers. Unfortunately it is not that simple. Some log addresses (looking specifically at 0xe1 (&quot;SCT Data transfer&quot;)) need a SCT command executed prior to fetching the log page at that log address. Other log addresses might be problematic (e.g. it has been suggested that the &quot;Device vendor specific logs&quot; 0xa0:0xdf) so maybe they also should be avoided. That is the reason the <i>--address=LA_L</i> and <i>--log=LA_L</i> options are designed to take a list of ranges.</p>
<p>The SAT-4 standard (SAT ANSI INCITS 491-201r7 prior draft: sat4r06.pdf at www.t10.org) defines three SCSI &quot;ATA PASS-THROUGH&quot; commands: one using a 12 byte &quot;cdb&quot;, another using a 16 bytes cdb, and the third a 32 byte cdb. This utility defaults to using the 16 byte cdb variant.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-a</b>, <b>--address</b>=<i>LA_L</i></dt> 
<dd>where <i>LA_L</i> is as single &quot;log address&quot;, a range of log addresses, or a list of (ranges of) log addresses. A log address is a number between 0 and 255 (0xff) where log address 0, page number 0, is a directory. A range of log addresses has the form &quot;lo:hi&quot; where log address &quot;hi&quot; must be greater than or equal to &quot;lo&quot;. A log address list is a comma separated list of log addresses or log address ranges. <br/> Each log address contain up to 256 (SMART log) or 65536 (General purpose log) page numbers, starting at page number 0. The number of page numbers available for each log address is enumerated in the log directory page. <br/> Summary of <i>LA_L</i> syntax: lo:hi,lo2:hi2,lo3:hi3 ...</dd> 
<dt><b>-C</b>, <b>--ck_cond</b></dt> 
<dd>sets the CK_COND bit in the ATA PASS-THROUGH SCSI cdb. The default setting is clear (i.e. 0). When set the SATL should yield a sense buffer containing a ATA Result descriptor irrespective of whether the ATA command succeeded or failed. When clear the SATL should only yield a sense buffer containing an ATA Result descriptor if the ATA command failed.</dd> 
<dt><b>-c</b>, <b>--count</b>=<i>CO</i></dt> 
<dd>the number <i>CO</i> is placed in the &quot;count&quot; field in the ATA READ LOG EXT command. This specified the number of 512-byte log pages of data to be read from the specified log address. The given page address starting at the given page number is read. The last page number read will be (<i>PN</i> + <i>CO</i> - 1) if it exists. <br/> The maximum value of <i>CO</i> is 0xffff (65,535) for general purpose log pages and 0xff (255) for SMART log pages. <br/> An error is typically reported if the given <i>--page=</i>PN (default 0) plus <i>CO</i> exceeds the number shown in the log directory (log address 0) for the given log address. <br/> Note that the <i>CO</i> only applies to the current log address; in other words there is no wrap around to the beginning of the next log address.</dd> 
<dt><b>-d</b>, <b>--dma</b></dt> 
<dd>use the ATA READ LOG DMA EXT command instead of ATA READ LOG EXT command. Some devices require this to return valid log data.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>outputs the usage message summarizing command line options then exits. Ignores <i>DEVICE</i> if given.</dd> 
<dt><b>-H</b>, <b>--hex</b></dt> 
<dd>when given once, the response is output in ASCII hexadecimal bytes. When given twice, then the response is grouped into 16 bit words using ATA conventions (i.e. little endian); this is the default output (i.e. when this option is not given). When given thrice (i.e. '-HHH') the output is in hex, grouped in 16 bit words (without a leading offset and trailing ASCII on each line), in a format that is acceptable for 'hdparm --Istdin' to process.</dd>
</dl>
<p>If this option is invoked four times (e.g. '-HHHH') log pages are output as hex bytes, with no leading address at the start of each line. That makes the hex easier for computers to decode (but not humans). If this option is invoked five times then a comment line, starting with a '#' character is output before each 512 byte log page. The comment describes the following log page.</p>
<dl> 
<dt><b>-l</b>, <b>--len</b>=<i>CMD_LEN</i></dt> 
<dd>where <i>CMD_LEN</i> is the command (cdb) length of the SCSI ATA PASS-THROUGH command that is used to tunnel ATA commands. Three values are permitted: 12, 16 and 32 (bytes long). The 12 byte variant has the most restrictions (e.g. its 'count' field is a single byte) but older systems may not permit 16 or 32 byte commands.</dd> 
<dt><b>-L</b>, <b>--log</b>=<i>LA_L</i></dt> 
<dd>see the <i>--address=LA_L</i> option.</dd> 
<dt><b>-p</b>, <b>--page</b>=<i>PN</i></dt> 
<dd>the number <i>PN</i> is the page number (within the log address) and is placed in bits 32:16 of the &quot;lba&quot; field of the ATA READ LOG (DMA) EXT command. The default value placed in the &quot;lba&quot; field is 0. <br/> The maximum value of <i>PN</i> is 0xffff (65,535) for general purpose log pages and 0xff (255) for SMART log pages. In the latter case <i>PN</i> must be 0 and <i>CO</i> is 255.</dd>
</dl>
<p>When multiple log addresses are specified (via the <i>LA_L</i> argument) then this option is treated differently. With multiple log addresses and if <i>PN</i> is greater than 0 then it acts as an upper limit of the number of page numbers that will be output for each log address. The actual number of 512 byte log pages output will also depend on the number of page numbers shown in the directory log page for the current log address.</p>
<dl> 
<dt><b>-P</b>, <b>--ppt</b>=<i>PPT</i></dt> 
<dd>where <i>PPT</i> is the number of pages to transfer from the <i>DEVICE</i> per ATA READ LOG EXT or an ATA READ LOG DMA EX command invocation. The default value is 128 (or 64 kibiBytes) which is chosen because most OSes have an upper limit on the size of transfers to and from a device with a single command. When the number of log pages given with the <i>--count=CO</i> option is large , it can exceed what an OS will allow in a single command invocation. Hence the need for this option.</dd> 
<dt><b>-l</b>, <b>--len</b>={32|16|12}</dt> 
<dd>this is the length of the SCSI cdb used for the ATA PASS-THROUGH commands. The argument can either be 32, 16 or 12. The default is 16. Some SCSI transports cannot convey SCSI commands longer than 12 bytes.</dd> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>causes the <i>DEVICE</i> to be opened with the read-only flag (O_RDONLY in Unix). The default action is to open <i>DEVICE</i> with the read-write flag (O_RDWR in Unix). In some cases sending power management commands to ATA disks are defeated by OS actions on the close() if the <i>DEVICE</i> was opened with the read-write flag (e.g. the OS might think it needs to flush something to disk).</dd> 
<dt><b>-s</b>, <b>--smart</b></dt> 
<dd>in the ATA SMART feature set, &quot;SMART&quot; log pages have been present for a long time and pre-date the later addition of the &quot;general purpose&quot; log pages. So this utility can be easily be extended to read &quot;SMART&quot; log pages instead of the general purpose log pages. That is exactly what this option does. <br/> The ATA SMART READ LOG command has no page number field, all fetches start from page number 0. Also the number of page numbers (in it log address) is limited to a single byte (so 255). The general purpose log directory page and the SMART log directory page have the same format (given the single byte restriction on the number of page numbers in each SMART log address).</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increases the level or verbosity.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print out version string</dd>
</dl> <h2>NOTES</h2>
<p>Prior to Linux kernel 2.6.29 USB mass storage limited sense data to 18 bytes which made the <b>--ck_cond</b> option yield strange (truncated) results.</p>
<p>There are slight differences in handling when a single log address is being fetched, and when multiple log pages are being fetched. In the single log address case the log address, the page number and the count going into the corresponding fields in the ATA READ LOG EXT or ATA SMART READ LOG command. When multiple log addresses are given, the 'directory' log page (log_address=0, page_number=0) is first loaded. Then only log addresses which the directory indicates have more than zero log page numbers, are fetched. The count of log page numbers accessed may be further restricted by the <i>--page=PN</i> option if <i>PN</i> is greater than zero.</p> <h2>EXAMPLES</h2>
<p>First here is an example avoiding the problematic log addresses noted in the DESCRIPTION section above.</p>
<p> <br/> sg_sat_read_gplog -a 0:0xb,0xd:0x9f,0xe0,0xe2:255 /dev/sdc</p>
<p>The above is using the short form of the <i>--address=LA_L</i> option with a list that avoids log addresses 0xc, 0xa0 to 0xdf and 0xe1 . The output will include all log addresses, apart from those exclusions, that the directory indicates have more than 0 page numbers. <br/> The following invocation uses the SMART READ LOG command instead of the READ LOG EXT command:</p>
<p> <br/> sg_sat_read_gplog --smart -a 0:0xb,0xd:0x9f,0xe0,0xe2:255 /dev/sdc</p> <h2>EXIT STATUS</h2>
<p>The exit status of sg_sat_read_gplog is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHOR</h2>
<p>Written by Hannes Reinecke and Douglas Gilbert</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014-2023 Hannes Reinecke, SUSE Linux GmbH <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_sat_identify(sg3_utils), sg_inq(sg3_utils), sdparm(sdparm),</b> <b>hdparm(hdparm), smartctl(smartmontools)</b></p>
