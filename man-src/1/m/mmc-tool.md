---
title: "mmc-tool(1)"
name: "mmc-tool"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mmc-tool/"
description: "mmc-tool – libcdio Multimedia commands"
---

<p>mmc-tool – libcdio Multimedia commands</p> <h2>SYNOPSIS</h2>
<pre><code>mmc-tool [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
 
<dd>Issues libcdio Multimedia commands. Operations occur in the order in which the options are given and a given operation may appear more than once to have it run more than once.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-b</b>, <b>--blocksize</b>[=<i>INT</i>]</dt> 
<dd>set blocksize. If no block size or a zero blocksize is given we return the current setting.</dd> 
<dt><b>-C</b>, <b>--drive-cap</b> [6|10]</dt> 
<dd>print mode sense 2a data using 6-byte or 10-byte form</dd> 
<dt><b>-c</b>, <b>--close</b> drive</dt> 
<dd>close drive via ALLOW_MEDIUM_REMOVAL</dd> 
<dt><b>-e</b>, <b>--eject</b> [drive]</dt> 
<dd>eject drive via ALLOW_MEDIUM_REMOVAL and a MMC START/STOP command</dd> 
<dt><b>-I</b>, <b>--idle</b></dt> 
<dd>set CD-ROM to idle or power down via MMC START/STOP command</dd> 
<dt><b>-i</b>, <b>--inquiry</b></dt> 
<dd>print HW info via INQUIRY</dd> 
<dt><b>-m</b>, <b>--mcn</b></dt> 
<dd>get media catalog number (AKA UPC)</dd> 
<dt><b>-s</b>, <b>--speed-KB</b>=<i>INT</i></dt> 
<dd>Set drive speed to SPEED K bytes/sec Note: 1x = 176 KB/s</dd> 
<dt><b>-S</b>, <b>--speed-X</b>=<i>INT</i></dt> 
<dd>Set drive speed to INT X Note: 1x = 176 KB/s</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and copyright information and exit</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2005, 2007-2008, 2011-2015, 2017 R. Bernstein <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. Have driver: GNU/Linux ioctl and MMC driver Have driver: cdrdao (TOC) disk image driver Have driver: bin/cuesheet disk image driver Have driver: Nero NRG disk image driver No CD-ROM device found.</p>
