---
title: "pflash(8)"
name: "pflash"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pflash/"
description: "pflash – manual page for Open-Power Flash tool"
---

<p>pflash – manual page for Open-Power Flash tool</p> <h2>SYNOPSIS</h2>
<pre><code>pflash [options] commands...</code></pre><h2>DESCRIPTION</h2>
<p>pflash is a tool to access the flash modules on such systems and update the OpenPower firmware.</p> <h3>Options</h3>
<dl> 
<dt><b>-a</b> <i>address</i>, <b>--address</b>=<i>address</i></dt> 
<dd>Specify the start address for erasing, reading or flashing</dd> 
<dt><b>-s</b> <i>size</i>, <b>--size</b>=<i>size</i></dt> 
<dd>Specify the size in bytes for erasing, reading or flashing</dd> 
<dt><b>-P</b> <i>part_name</i>, <b>--partition</b>=<i>part_name</i></dt> 
<dd>Specify the partition whose content is to be erased programmed or read. This is an alternative to <b>-a</b> and <b>-s</b> if both <b>-P</b> and <b>-s</b> are specified, the smallest of the two will be used</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Don't ask for confirmation before erasing or flashing</dd> 
<dt><b>-d</b>, <b>--dummy</b></dt> 
<dd>Don't write to flash</dd> 
<dt><b>-m</b>, <b>--mtd</b></dt> 
<dd>Avoid accessing the flash directly if the BMC supports it. This will access the flash through the kernel MTD layer and not the flash directly</dd> 
<dt><b>-b</b>, <b>--bmc</b></dt> 
<dd>Target BMC flash instead of host flash. Note: This carries a high chance of bricking your BMC if you don't know what you're doing. Consider <b>--mtd</b> to be safe(r)</dd> 
<dt><b>-F</b> <i>filename</i>, <b>--flash-file</b> <i>filename</i></dt> 
<dd>Target filename instead of actual flash.</dd> 
<dt><b>-S</b>, <b>--side</b></dt> 
<dd>Side of the flash on which to operate, 0 (default) or 1</dd> 
<dt><b>-T</b>, <b>--toc</b></dt> 
<dd>libffs TOC on which to operate, defaults to 0. leading 0x is required for interpretation of a hex value</dd>
</dl> <h3>Commands:</h3>
<dl> 
<dt><b>-4</b>, <b>--enable-4B</b></dt> 
<dd>Switch the flash and controller to 4-bytes address mode (no confirmation needed).</dd> 
<dt><b>-3</b>, <b>--disable-4B</b></dt> 
<dd>Switch the flash and controller to 3-bytes address mode (no confirmation needed).</dd> 
<dt><b>-r</b> <i>file</i>, <b>--read</b>=<i>file</i></dt> 
<dd>Read flash content from address into file, use <b>-s</b> to specify the size to read (or it will use the source file size if used in conjunction with <b>-p</b> and <b>-s</b> is not specified). When using <b>-r</b> together with <b>-e</b> or <b>-p</b>, the read will be performed first</dd> 
<dt><b>-E</b>, <b>--erase-all</b></dt> 
<dd>Erase entire flash chip (Not supported on all chips/controllers)</dd> 
<dt><b>-e</b>, <b>--erase</b></dt> 
<dd>Erase the specified region. If size or address are not specified, but '--program' is used, then the file size will be used (rounded to an erase block) and the address defaults to 0.</dd> 
<dt><b>-p</b> <i>file</i>, <b>--program</b>=<i>file</i></dt> 
<dd>Will program the file to flash. If the address is not specified, it will use 0. If the size is not specified it will use the file size. Otherwise it will limit to the specified size (whatever is smaller). If used in conjunction with any erase command, the erase will take place first.</dd> 
<dt><b>-t</b>, <b>--tune</b></dt> 
<dd>Just tune the flash controller &amp; access size (Implicit for all other operations)</dd> 
<dt><b>-c</b> <b>--clear</b></dt> 
<dd>Used to ECC clear a partition of the flash Must be used in conjunction with <b>-P</b>. Will erase the partition and then set all the ECC bits as they should be</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Display some information about the flash.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>This message.</dd>
</dl>
