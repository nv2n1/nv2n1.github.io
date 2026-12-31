---

title: "cd-info(1)"
name: "cd-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-info/"
description: "cd-info – shows Information about a CD or CD-image"
---

<p>cd-info – shows Information about a CD or CD-image</p> <h2>SYNOPSIS</h2>
<pre><code>cd-info [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-a</b>, <b>--access-mode</b>=<i>STRING</i></dt> 
<dd>Set CD access method</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>INT</i></dt> 
<dd>Set debugging to LEVEL</dd> 
<dt><b>-T</b>, <b>--no-tracks</b></dt> 
<dd>Don't show track information</dd> 
<dt><b>-A</b>, <b>--no-analyze</b></dt> 
<dd>Don't show filesystem analysis</dd> 
<dt><b>--no-cddb</b></dt> 
<dd>Does nothing since this program is not</dd> 
<dt><b>-P</b>, <b>--cddb-port</b>=<i>INT</i></dt> 
<dd>CDDB-enabled</dd>
</dl>
<p><b>-H</b>, <b>--cddb-http</b></p>
<p><b>--cddb-server</b>=<i>STRING</i></p>
<p><b>--cddb-cache</b>=<i>STRING</i></p>
<p><b>--cddb-email</b>=<i>STRING</i></p>
<p><b>--no-cddb-cache</b></p>
<p><b>--cddb-timeout</b>=<i>INT</i></p>
<dl> 
<dt><b>--no-device-info</b></dt> 
<dd>Don't show device info, just CD info</dd> 
<dt><b>--no-disc-mode</b></dt> 
<dd>Don't show disc-mode info</dd> 
<dt><b>--dvd</b></dt> 
<dd>Attempt to give DVD information if a DVD is found.</dd> 
<dt><b>-v</b>, <b>--no-vcd</b></dt> 
<dd>Don't look up Video CD information - for this build, this is always set</dd> 
<dt><b>-I</b>, <b>--no-ioctl</b></dt> 
<dd>Don't show ioctl() information</dd> 
<dt><b>-b</b>, <b>--bin-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;bin&quot; CD-ROM disk image file as source</dd> 
<dt><b>-c</b>, <b>--cue-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;cue&quot; CD-ROM disk image file as source</dd> 
<dt><b>-N</b>, <b>--nrg-file</b>[=<i>FILE</i>]</dt> 
<dd>set Nero CD-ROM disk image file as source</dd> 
<dt><b>-t</b>, <b>--toc-file</b>[=<i>FILE</i>]</dt> 
<dd>set cdrdao CD-ROM disk image file as source</dd> 
<dt><b>-i</b>, <b>--input</b>[=<i>FILE</i>]</dt> 
<dd>set source and determine if &quot;bin&quot; image or device</dd> 
<dt><b>--iso9660</b></dt> 
<dd>print directory contents of any ISO-9660 filesystems</dd> 
<dt><b>-C</b>, <b>--cdrom-device</b>[=<i>DEVICE</i>]</dt> 
<dd>set CD-ROM device as source</dd> 
<dt><b>-l</b>, <b>--list-drives</b></dt> 
<dd>Give a list of CD-drives</dd> 
<dt><b>--no-header</b></dt> 
<dd>Don't display header and copyright (for regression testing)</dd> 
<dt><b>--no-joliet</b></dt> 
<dd>Don't use Joliet extensions</dd> 
<dt><b>--no-rock-ridge</b></dt> 
<dd>Don't use Rock-Ridge-extension information</dd> 
<dt><b>--no-xa</b></dt> 
<dd>Don't use XA-extension information</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't produce warning output</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and copyright information and exit</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>Rocky Bernstein rocky@gnu.org, based on the cdinfo program by Gerd Knorr &lt;kraxel@bytesex.org&gt; and Heiko Eissfeldt &lt;heiko@hexco.de&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2005, 2007-2008, 2011-2015, 2017, 2025 R. Bernstein <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. Have driver: GNU/Linux ioctl and MMC driver Have driver: cdrdao (TOC) disk image driver Have driver: bin/cuesheet disk image driver Have driver: Nero NRG disk image driver No CD-ROM device found.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cd-drive/">cd-drive</a>(1) for CD-ROM characteristics; <a href="/docs/linux/man/1-iso-info/">iso-info</a>(1) for information about an ISO-9660 image.</p>
