---
title: "mktunes(1)"
name: "mktunes"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mktunes/"
description: "mktunes.pl – manual page for mktunes.pl 1.00"
---

<p>mktunes.pl – manual page for mktunes.pl 1.00</p> <h2>SYNOPSIS</h2>
<pre><code>mktunes.pl [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>Convert GNUtunesDB.xml into iTunesDB format</p>
<dl> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>-m</b>, <b>--mount=DIRECTORY</b></dt> 
<dd>iPod mountpoint. Default is $IPOD_MOUNTPOINT</dd> 
<dt><b>-n</b>, <b>--ipod-name=NAME</b></dt> 
<dd>iPod Name (For unlabeled iPods). iTunes displays this name, not the label.</dd> 
<dt><b>-v</b>, <b>--volume=VALUE</b></dt> 
<dd>Adjust volume +-VALUE% (example: --volume +5)</dd> 
<dt><b>-e</b>, <b>--energy</b></dt> 
<dd>Save energy (= Disable scrolling title)</dd> 
<dt><b>-g</b>, <b>--fwguid=HEXVAL</b></dt> 
<dd>Enforce iPod serial/firewire-guid. Late 2007 iPod models (3gen Nano, Classic, Touch) refuse to work unless the iTunesDB has been signed with a sha1 hash. This hash helps to detect corrupted databases, prevents sharing an iTunesDB between multiple iPods and locks out non-apple software. GNUpod is able to create the required hash value if it knows the iPods serial number, this is a 16 chars long hex value such as: '000ba3100310abcf' and should be autodetected on GNU/Linux (via /proc/bus/usb/devices) and Solaris (via prtconf -v). Use this switch to set the serial if the autodetection somehow fails to find the correct serial number of your iPod. You can also specify the value in your configuration file (gnupodrc) as 'mktunes.fwguid = 000ba3100310abcf'.</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Adrian Ulrich</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bug-gnupod@nongnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © Adrian Ulrich <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>gnupod</b> is maintained as a Texinfo manual. If the <b>info program</b> and <b>GNUpod</b> are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnupod</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
