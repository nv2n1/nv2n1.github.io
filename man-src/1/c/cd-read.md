---

title: "cd-read(1)"
name: "cd-read"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cd-read/"
description: "cd-read – reads Information from a CD or CD-image"
---

<p>cd-read – reads Information from a CD or CD-image</p> <h2>SYNOPSIS</h2>
<pre><code>cd-read [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-a</b>, <b>--access-mode</b>=<i>STRING</i></dt> 
<dd>Set CD control access mode</dd> 
<dt><b>-m</b>, <b>--mode</b>=<i>MODE-TYPE</i></dt> 
<dd>set CD-ROM read mode (audio, m1f1, m1f2, m2mf1, m2f2)</dd> 
<dt><b>-d</b>, <b>--debug</b>=<i>INT</i></dt> 
<dd>Set debugging to LEVEL</dd> 
<dt><b>-x</b>, <b>--hexdump</b></dt> 
<dd>Show output as a hex dump. The default is a hex dump when output goes to stdout and no hex dump when output is to a file.</dd> 
<dt><b>-j</b>, <b>--just-hex</b></dt> 
<dd>Don't display printable chars on hex dump. The default is print chars too.</dd> 
<dt><b>--no-header</b></dt> 
<dd>Don't display header and copyright (for regression testing)</dd> 
<dt><b>--no-hexdump</b></dt> 
<dd>Don't show output as a hex dump.</dd> 
<dt><b>-s</b>, <b>--start</b>=<i>INT</i></dt> 
<dd>Set LBA to start reading from</dd> 
<dt><b>-e</b>, <b>--end</b>=<i>INT</i></dt> 
<dd>Set LBA to end reading from</dd> 
<dt><b>-n</b>, <b>--number</b>=<i>INT</i></dt> 
<dd>Set number of sectors to read</dd> 
<dt><b>-b</b>, <b>--bin-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;bin&quot; CD-ROM disk image file as source</dd> 
<dt><b>-c</b>, <b>--cue-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;cue&quot; CD-ROM disk image file as source</dd> 
<dt><b>-i</b>, <b>--input</b>[=<i>FILE</i>]</dt> 
<dd>set source and determine if &quot;bin&quot; image or device</dd> 
<dt><b>-C</b>, <b>--cdrom-device</b>[=<i>DEVICE</i>]</dt> 
<dd>set CD-ROM device as source</dd> 
<dt><b>-N</b>, <b>--nrg-file</b>[=<i>FILE</i>]</dt> 
<dd>set Nero CD-ROM disk image file as source</dd> 
<dt><b>-t</b>, <b>--toc-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;TOC&quot; CD-ROM disk image file as source</dd> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>Output blocks to file rather than give a hexdump.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and copyright information and exit</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>Rocky Bernstein &lt;rocky@gnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2005, 2007-2008, 2011-2015, 2017, 2025 R. Bernstein <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. Have driver: GNU/Linux ioctl and MMC driver Have driver: cdrdao (TOC) disk image driver Have driver: bin/cuesheet disk image driver Have driver: Nero NRG disk image driver No CD-ROM device found.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cd-info/">cd-info</a>(1) for information about a CD; <a href="/docs/linux/man/1-cd-drive/">cd-drive</a>(1) for CD-ROM characteristics; <a href="/docs/linux/man/1-iso-read/">iso-read</a>(1) for information about an ISO-9660 image.</p>
