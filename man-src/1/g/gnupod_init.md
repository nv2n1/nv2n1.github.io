---
title: "gnupod_INIT(1)"
name: "gnupod_init"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnupod_init/"
description: "gnupod_INIT.pl – manual page for gnupod_INIT.pl 1.00"
---

<p>gnupod_INIT.pl – manual page for gnupod_INIT.pl 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>gnupod_INIT.pl [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Prepares a 'virgin' iPod for GNUpod</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-m</b>, <b>--mount=DIRECTORY</b></dt> 
<dd>iPod mountpoint. Note, gnupod_INIT.pl ignores $IPOD_MOUNTPOINT</dd> 
<dt><b>-d</b>, <b>--disable-convert</b></dt> 
<dd>Don't try to convert an existing iTunesDB (Only for experts)</dd> 
<dt><b>-f</b>, <b>--france</b></dt> 
<dd>Create IPOD_MOUNTPOINT/iPod_Control/Device/Limit. This File tells iPods with Firmware 1.x to limit the Volume to 100dB (EU/France law...). Firmware 2.x ignores this File. (But you can use the --volume switch of mktunes.pl)</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Adrian Ulrich</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gnupod@nongnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © Adrian Ulrich <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnupod</b> is maintained as a Texinfo manual. If the <b>info program</b> and <b>GNUpod</b> are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnupod</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
