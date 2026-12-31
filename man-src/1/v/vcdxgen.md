---

title: "vcdxgen(1)"
name: "vcdxgen"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcdxgen/"
description: "vcdxgen – XML VCD-description generator"
---

<p>vcdxgen – XML VCD-description generator</p> <h2>SYNOPSIS</h2>
<pre><code>vcdxgen mpeg-track1 [mpeg-track2...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>specify xml file for output (default: 'videocd.xml')</dd> 
<dt><b>-t</b>, <b>--type</b>=<i>TYPE</i></dt> 
<dd>select VideoCD type ('vcd11', 'vcd2', 'svcd' or 'hqvcd') (default: 'vcd2')</dd> 
<dt><b>-l</b>, <b>--iso-volume-label</b>=<i>LABEL</i></dt> 
<dd>specify ISO volume label for video cd (default: 'VIDEOCD')</dd> 
<dt><b>--iso-application-id</b>=<i>LABEL</i></dt> 
<dd>specify ISO application id for video cd (default: '')</dd> 
<dt><b>--info-album-id</b>=<i>LABEL</i></dt> 
<dd>specify album id for video cd set (default: '')</dd> 
<dt><b>--volume-count</b>=<i>NUMBER</i></dt> 
<dd>specify number of volumes in album set</dd> 
<dt><b>--volume-number</b>=<i>NUMBER</i></dt> 
<dd>specify album set sequence number (&lt; volume-count)</dd> 
<dt><b>--broken-svcd-mode</b></dt> 
<dd>enable non-compliant compatibility mode for broken devices</dd> 
<dt><b>--update-scan-offsets</b></dt> 
<dd>update scan data offsets in video mpeg2 stream</dd> 
<dt><b>--nopbc</b></dt> 
<dd>don't create PBC</dd> 
<dt><b>--add-dirtree</b>=<i>DIR</i></dt> 
<dd>add directory contents recursively to ISO fs root</dd> 
<dt><b>--add-dir</b>=<i>ISO_DIRNAME</i></dt> 
<dd>add empty dir to ISO fs</dd> 
<dt><b>--add-file</b>=<i>FILE</i>,ISO_FILENAME</dt> 
<dd>add single file to ISO fs</dd> 
<dt><b>--add-file-2336</b>=<i>FILE</i>,ISO_FILENAME</dt> 
<dd>add file containing full 2336 byte sectors to ISO fs</dd> 
<dt><b>--filename-encoding</b>=<i>STRING</i></dt> 
<dd>use given charset encoding for filenames instead of UTF8</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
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
