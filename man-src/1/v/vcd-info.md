---

title: "vcd-info(1)"
name: "vcd-info"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcd-info/"
description: "vcd-info – Display (selectively) the contents of a Video CD or CD image"
---

<p>vcd-info – Display (selectively) the contents of a Video CD or CD image</p> <h2>SYNOPSIS</h2>
<pre><code>vcd-info [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-a</b>, <b>--access-mode</b>=<i>ACCESS</i></dt> 
<dd>set CD-ROM access mode (IOCTL, READ_10, READ_CD)</dd> 
<dt><b>-b</b>, <b>--bin-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;bin&quot; CD-ROM disk image file as source</dd> 
<dt><b>-c</b>, <b>--cue-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;cue&quot; CD-ROM disk image file as source</dd> 
<dt><b>-N</b>, <b>--nrg-file</b>[=<i>FILE</i>]</dt> 
<dd>set Nero CD-ROM disk image file as source</dd> 
<dt><b>--toc-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;toc&quot; CD-ROM disk image file as source</dd> 
<dt><b>-i</b>, <b>--input</b>[=<i>FILE</i>]</dt> 
<dd>set source and determine if &quot;bin&quot; image or device</dd> 
<dt><b>--no-ext-psd</b></dt> 
<dd>ignore information in <i>/EXT/PSD_X.VCD</i></dd> 
<dt><b>--sector-2336</b></dt> 
<dd>use 2336 byte sector mode for image file</dd> 
<dt><b>-C</b>, <b>--cdrom-device</b>[=<i>DEVICE</i>]</dt> 
<dd>set CD-ROM device as source</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>INT</i></dt> 
<dd>Set debugging output to LEVEL</dd> 
<dt><b>-t</b>, <b>--terse</b></dt> 
<dd>same as <b>--no-header</b> <b>--no-banner</b> <b>--no-delimiter</b></dd> 
<dt><b>-B</b>, <b>--no-banner</b></dt> 
<dd>do not show program banner header and RCS version string</dd> 
<dt><b>-D</b>, <b>--no-delimiter</b></dt> 
<dd>do not show delimiter lines around various sections of output</dd> 
<dt><b>-H</b>, <b>--no-header</b></dt> 
<dd>do not show section header titles</dd> 
<dt><b>--show-entries</b>=<i>STRING</i></dt> 
<dd>show specific entry of the ENTRIES section</dd> 
<dt><b>-E</b>, <b>--show-entries-all</b></dt> 
<dd>show ENTRIES section</dd> 
<dt><b>-F</b>, <b>--show-filesystem</b></dt> 
<dd>show filesystem info</dd> 
<dt><b>--show-info</b>=<i>STRING</i></dt> 
<dd>show specific entry of the INFO section</dd> 
<dt><b>-I</b>, <b>--show-info-all</b></dt> 
<dd>show INFO section</dd> 
<dt><b>-L</b>, <b>--show-lot</b></dt> 
<dd>show LOT section</dd> 
<dt><b>-p</b>, <b>--show-psd</b></dt> 
<dd>show PSD section(s)</dd> 
<dt><b>-P</b>, <b>--show-pvd-all</b></dt> 
<dd>show PVD section(s)</dd> 
<dt><b>--show-pvd</b>=<i>STRING</i></dt> 
<dd>show a specific entry of the Primary Volume Descriptor (PVD) section</dd> 
<dt><b>-s</b>, <b>--show-scandata</b></dt> 
<dd>show scan data</dd> 
<dt><b>-X</b>, <b>--show-search</b></dt> 
<dd>show search data</dd> 
<dt><b>-S</b>, <b>--show-source</b></dt> 
<dd>show source image filename and size</dd> 
<dt><b>-T</b>, <b>--show-tracks</b></dt> 
<dd>show tracks</dd> 
<dt><b>-f</b>, <b>--show-format</b></dt> 
<dd>show VCD format (VCD 1.1, VCD 2.0, SVCD, ...)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>show only critical messages</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and copyright information and exit</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Herbert Valerio Riedel and Rocky Bernstein.</p>
<p>http://www.gnu.org/software/vcdimager/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2003 Herbert Valerio Riedel &lt;hvr@gnu.org&gt;</p>
<dl> 
 
<dd>2003 Rocky Bernstein &lt;rocky@gnu.org&gt;</dd>
</dl>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
