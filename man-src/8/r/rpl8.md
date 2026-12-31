---
title: "rpl8(8)"
name: "rpl8"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpl8/"
description: "rpl8 – Firmware loader for DVD drives"
---

<p>rpl8 – Firmware loader for DVD drives</p> <h2>SYNOPSIS</h2>
<pre><code>rpl8 /dev/cdrom [-[dump-only]|firmwarefile]</code></pre><h2>DESCRIPTION</h2>
<p><b>rpl8</b> is a program for Linux 2.4 and upwards that uploads firmware to DVD drives (mostly DVD+RW).</p>
<p><b>rpl8</b> stands for RICOH Program Loader 8, though it also supports Program Loader 9.</p>
<p>The program never updates Program Loader code so that you should always be able to downgrade your firmware in case something goes wrong.</p>
<p>So far <b>rpl8</b> has been tested with the following: <br/> * HP dvd100i <br/> * Ricoh MP5120A <br/> * Philips DVDRW208 <br/> * HP dvd200i</p>
<p>To run <b>rpl8</b> correctly, make sure you have no media in drive. Optionally go to single user mode and reboot after uploading the new firmware.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-[<b>dump-only</b>]</dt> 
<dd>Only backs up the firmware. Note that you might have to reboot even after this.</dd>
</dl> <h2>BUGS</h2>
<p>Getting messages like this is &quot;normal&quot;</p>
<dl> 
 
<dd>ide-scsi: Strange, packet command initiated yet DRQ isn't asserted</dd>
</dl> <h2>AUTHOR</h2>
<p><b>rpl8</b> is in public domain.</p>
<p>This manual page was written by Elias Kunnas &lt;elias_kunnas@welho.com&gt;, for the Debian project (but may be used by others).</p>
