---

title: "ffmpegthumbnailer(1)"
name: "ffmpegthumbnailer"
section: "1"
letter: "f"
url: "/docs/linux/man/1-ffmpegthumbnailer/"
description: "ffmpegthumbnailer – fast and lightweight video thumbnailer"
---

<p>ffmpegthumbnailer – fast and lightweight video thumbnailer</p> <h2>SYNOPSIS</h2>
<pre><code>ffmpegthumbnailer [options]</code></pre><h2>DESCRIPTION</h2>
<p><i>Ffmpegthumbnailer</i> is a lightweight video thumbnailer that can be used by file managers to create thumbnails for your video files. The thumbnailer uses ffmpeg to decode frames from the video files, so supported videoformats depend on the configuration flags of ffmpeg.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>&lt;s&gt;</dt> 
<dd>: input file</dd> 
<dt><b>-o</b>&lt;s&gt;</dt> 
<dd>: output file</dd> 
<dt><b>-s</b>&lt;n&gt;</dt> 
<dd>: thumbnail size (use 0 for original size) (default: 128)</dd> 
<dt><b>-q</b>&lt;n&gt;</dt> 
<dd>: image quality (0 = bad, 10 = best) (default: 8) (only for jpeg)</dd> 
<dt><b>-c</b>&lt;s&gt;</dt> 
<dd>: override image format (jpeg or png) (default: determined by filename)</dd> 
<dt><b>-t</b>&lt;n|s&gt;</dt> 
<dd>: time to seek to (percentage or absolute time hh:mm:ss) (default: 10%)</dd> 
<dt><b>-a</b></dt> 
<dd>: ignore aspect ratio and generate square thumbnail</dd> 
<dt><b>-f</b></dt> 
<dd>: create a movie strip overlay</dd> 
<dt><b>-m</b></dt> 
<dd>: prefer embedded image metadata over video content</dd> 
<dt><b>-h</b></dt> 
<dd>: display this help</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Dirk Vanden Boer.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;http://code.google.com/p/ffmpegthumbnailer/issues/list&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008 Dirk Vanden Boer &lt;dirk.vdb@gmail.com&gt; <br/> This is free software. You may redistribute copies of it under the terms of the GNU General Public License (version 2 or later) &lt;http://www.gnu.org/licenses/gpl.html&gt;. There is NO WARRANTY, to the extent permitted by law.</p>
