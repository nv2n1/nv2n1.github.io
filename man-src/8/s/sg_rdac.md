---
title: "sg_rdac(8)"
name: "sg_rdac"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sg_rdac/"
description: "sg_rdac – display or modify SCSI RDAC Redundant Controller mode page"
---

<p>sg_rdac – display or modify SCSI RDAC Redundant Controller mode page</p> <h2>SYNOPSIS</h2>
<pre><code>sg_rdac [-6] [-a] [-f=LUN] [-v]
    [-V] DEVICE</code></pre><h2>DESCRIPTION</h2>
<p>sg_rdac displays or modifies the RDAC controller settings via the Redundant Controller mode page (0x2C). When modifying the settings it allows one to transfer the ownership of individual drives to the controller the command was received on.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-6</b></dt> 
<dd>Use the 6 byte cdb variants of the SCSI MODE SENSE and MODE SELECT commands. The default action (in the absence of this option) is to use the 10 byte cdb variants.</dd> 
<dt><b>-a</b></dt> 
<dd>Transfer all (visible) devices</dd> 
<dt><b>-f</b>=<i>LUN</i></dt> 
<dd>Transfer the device identified by <i>LUN</i>. This command will only work if the controller supports 'Dual Active Mode' (aka active/active mode). <i>LUN</i> is a decimal number which cannot exceed 31 when the <i>-6</i> option is given, otherwise is cannot exceed 255.</dd> 
<dt><b>-v</b></dt> 
<dd>be verbose</dd> 
<dt><b>-V</b></dt> 
<dd>print version string then exit</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of sg_rdac is 0 when it is successful. Otherwise see the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHOR</h2>
<p>Written by Hannes Reinecke &lt;hare at suse dot com&gt;, based on sg_emc_trespass.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;dgilbert at interlog dot com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2017 Hannes Reinecke, Douglas Gilbert. <br/> This software is distributed under the GPL version 2. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
