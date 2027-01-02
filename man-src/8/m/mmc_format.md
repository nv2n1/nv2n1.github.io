---
title: "mmc_format(8)"
name: "mmc_format"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mmc_format/"
description: "mmc_format – format optical media"
---

<p><code>mmc_format</code> – format optical media</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>mmc_format</code></td> <td>[<code>-BDFGHhIMOpRrSsw</code>] [<code>-b</code> <var>blockingnr</var>] [<code>-c</code> <var>cert-num</var>] <var>special</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>mmc_format</code> utility formats optical media conforming to the MMC standard. This includes CD, DVD, and Blu-Ray (BD) media.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-B</code></dt> 
<dd>Blank media when possible before formatting it.</dd> 
<dt><code>-b</code> <var>blockingnr</var></dt> 
<dd>Explicitly select packet size in sectors (for CD-RW only). It is not recommended to change this from its default of 32.</dd> 
<dt><code>-c</code> <var>cert-num</var></dt> 
<dd>Certify media for DVD-RAM / DV-RE. The argument cert-num specifies: <dl> 
<dt>0</dt> 
<dd>no certification</dd> 
<dt>1</dt> 
<dd>full certification</dd> 
<dt>2</dt> 
<dd>quick certification</dd> </dl> </dd> 
<dt><code>-D</code></dt> 
<dd>Debug mode. Print all SCSI/ATAPI command errors.</dd> 
<dt><code>-F</code></dt> 
<dd>Format media.</dd> 
<dt><code>-G</code></dt> 
<dd>Grow last CD-RW/DVD-RW session.</dd> 
<dt><code>-H</code></dt> 
<dd>Show help and print formatting choices for the inserted media.</dd> 
<dt><code>-h</code></dt> 
<dd>Show help and print formatting choices for the inserted media.</dd> 
<dt><code>-I</code></dt> 
<dd>Show help and print formatting choices for the inserted media.</dd> 
<dt><code>-M</code></dt> 
<dd>Select MRW (Mount Rainier) error correcting background format.</dd> 
<dt><code>-O</code></dt> 
<dd>Old style CD-RW formatting; recommended for CD-RW.</dd> 
<dt><code>-p</code></dt> 
<dd>Explicitly set packet format.</dd> 
<dt><code>-R</code></dt> 
<dd>Restart previously stopped MCD-MRW or DVD+RW background format.</dd> 
<dt><code>-r</code></dt> 
<dd>Recompile defect list for DVD-RAM.</dd> 
<dt><code>-S</code></dt> 
<dd>Grow spare space DVD-RAM / BD-RE.</dd> 
<dt><code>-s</code></dt> 
<dd>Format DVD+MRW / BD-RE with extra spare space.</dd> 
<dt><code>-w</code></dt> 
<dd>Wait until completion of background format.</dd>
</dl> <h2>NOTES</h2>
<p>Due to the enormous varieties in optical media, <code>mmc_format</code> is made as generic as possible. This can result in confusion.</p> <h2>EXAMPLES</h2>
<p><code><code>mmc_format -B -O /dev/rcd0d</code></code></p>
<p>Blanks and then formats a CD-RW disc using the “old style” format command. It is recommended to use this “old style” command unless your drive reports that it's not supported; in that case, resort to the default <code>-F</code>. Note that a CD-RW disc can be reformatted without being blanked. Blanking switches between sequential and fixed packet writing by erasing the disc. This can also help to revive old discs.</p>

<p><code><code>mmc_format -F -M /dev/rcd0d</code></code></p>
<p>Format a CD-RW or a DVD+RW to use MRW (Mount Rainier). This format tries to hide media flaws as much as possible by relocation.</p> <h2>SEE ALSO</h2>
<p>scsictl(8)</p> <h2>HISTORY</h2>
<p>The <code>mmc_format</code> command first appeared in NetBSD 5.0.</p> <h2>AUTHORS</h2>
<p>Reinoud Zandijk &lt;<a href="mailto:reinoud@NetBSD.org">reinoud@NetBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p><code>mmc_format</code> could be merged with scsictl(8) but that tool is very hard disk oriented.</p>
