---
title: "scsi_readcap(8)"
name: "scsi_readcap"
section: "8"
letter: "s"
url: "/docs/linux/man/8-scsi_readcap/"
description: "scsi_readcap – do SCSI READ CAPACITY command on disks"
---

<p>scsi_readcap – do SCSI READ CAPACITY command on disks</p> <h2>SYNOPSIS</h2>
<pre><code>scsi_readcap [--brief] [--help]
    [--long] [--verbose] DEVICE [DEVICE]*</code></pre><h2>DESCRIPTION</h2>
<p>This bash shell script calls the sg_readcap utility on each given <i>DEVICE</i>. This will send a SCSI READ CAPACITY command to each <i>DEVICE</i>.</p>
<p>The default action of this script is to send the 10 byte cdb READ CAPACITY(10) command to each <i>DEVICE</i>. If a response indicates the number of blocks is greater than or equal to '2**32 - 1' then the READ CAPACITY(16) is sent and its response is output.</p> <h2>OPTIONS</h2>
<p>Arguments to long options are mandatory for short options as well.</p>
<dl> 
<dt><b>-b</b>, <b>--brief</b></dt> 
<dd>shortens the output to two hexadecimal numbers, both prefixed by '0x'. The first number is the number of blocks available and the second is the size of each blocks in bytes (e.g. '0x12a19eb0 0x200'). If an error is detected '0x0 0x0' is output and the script continues if there are more <i>DEVICE</i>s.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print out the usage message then exit.</dd> 
<dt><b>-l</b>, <b>--long</b></dt> 
<dd>the default is to send the READ CAPACITY(10) command (i.e. the 10 byte cdb variant). When this option is given the READ CAPACITY(16) command is sent. The latter command yields more information in its response.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase level or verbosity.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The exit status of this script is 0 when it is successful. Otherwise the exit status is that of the last sg_readcap utility called. See the <a href="/docs/linux/man/8-sg3_utils/">sg3_utils</a>(8) man page.</p> <h2>AUTHORS</h2>
<p>Written by D. Gilbert</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2009-2013 Douglas Gilbert <br/> This software is distributed under a BSD-2-Clause license. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p><b>sg_readcap (sg3_utils)</b></p>
