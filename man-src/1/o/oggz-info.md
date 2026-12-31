---

title: "oggz-info(1)"
name: "oggz-info"
section: "1"
letter: "o"
url: "/docs/linux/man/1-oggz-info/"
description: "oggz-info – Display information about one or more Ogg files and their bitstreams."
---

<p>oggz-info – Display information about one or more Ogg files and their bitstreams.</p>
 <h2>SYNOPSIS</h2>
<p>oggz-info [-l | --length ] [-b | --bitrate ] [-g | --page-stats ] [-p | --packet-stats ] [-k | --skeleton ] [-a | --all ] filename ...</p><p>oggz-info [-h | --help ] [-v | --version ]</p><h2>Description</h2>
<p><b>oggz-info</b> displays information about one or more Ogg files and their bitstreams.</p>
 <h2>Options</h2>
<p><b>oggz-info</b> accepts the following options:</p>
 <h3>Display options</h3>
<dl> 
<dt>-l, --length</dt> 
<dd>Display content lengths.</dd> 
<dt>-b, --bitrate</dt> 
<dd>Display bitrate information.</dd> 
<dt>-g, --page-stats</dt> 
<dd>Display Ogg page statistics.</dd> 
<dt>-p, --packet-stats</dt> 
<dd>Display Ogg packet statistics.</dd> 
<dt>-k, --skeleton</dt> 
<dd>Display Extra data from OggSkeleton bitstream.</dd> 
<dt>-a, --all</dt> 
<dd>Display all information.</dd>
</dl> <h3>Miscellaneous options</h3>
<dl> 
<dt>-h, --help</dt> 
<dd>Display usage information and exit.</dd> 
<dt>-v, --version</dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>Units of measurement</h2>
<p><b>oggz-info</b> displays information using the following units:</p>
 <h3>Byte lengths</h3>
<dl> 
<dt>bytes</dt> 
<dd>(8 bits)</dd> 
<dt>kB</dt> 
<dd>kilobytes (1024 bytes)</dd> 
<dt>MB</dt> 
<dd>megabytes (1024*1024 bytes)</dd> 
<dt>GB</dt> 
<dd>gigabytes (1024*1024*1024 bytes)</dd>
</dl> <h3>Bitrates</h3>
<dl> 
<dt>bps</dt> 
<dd>bits per second (bit/s)</dd> 
<dt>kbps</dt> 
<dd>kilobits per second (1000 bit/s)</dd> 
<dt>Mbps</dt> 
<dd>megabits per second (1000000 bit/s)</dd> 
<dt>Gbps</dt> 
<dd>gigabits per second (1000000000 bit/s)  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Describe all bitstreams in file.ogg:</p>

<p>oggz info file.ogg</p>
 <h2>AUTHOR</h2>
<p>Conrad Parker March 10, 2005;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005 CSIRO Australia</p>
 <h2>SEE ALSO</h2>
<p><b>oggz-dump</b><b>(1)</b>, <b>oggz-rip</b><b>(1)</b>, <b>oggz-diff</b><b>(1)</b> <b>hogg</b><b>(1)</b></p>
