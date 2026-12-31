---

title: "totem-video-thumbnailer(1)"
name: "totem-video-thumbnailer"
section: "1"
letter: "t"
url: "/docs/linux/man/1-totem-video-thumbnailer/"
description: "totem-video-thumbnailer – video thumbnailer for the GNOME desktop"
---

<p>totem-video-thumbnailer – video thumbnailer for the GNOME desktop</p> <h2>SYNOPSYS</h2>
<p><b>totem-video-thumbnailer</b> [-j|--jpeg] [-l|--no-limit] [-s size] input output [backend options]</p> <h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>totem-video-thumbnailer</b> command. This manual page was written for the Debian Project because the original program does not have a manual page.</p>
<p><b>totem-video-thumbnailer</b> is used internally by GNOME applications such as <b>nautilus</b> to generate PNG thumbnails of video files. While it is possible to invoke it manually, it is usually done automatically by <b>nautilus</b>.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><b>input</b></dt> 
<dd>The input filename. This can be in any format that <b>totem</b> can play.</dd> 
<dt><b>output</b></dt> 
<dd>The output filename, output in PNG format.</dd> 
<dt><b>backend options</b></dt> 
<dd>Options to be passed to the backend (i.e. <b>gstreamer</b>).</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-j</b> <b>--jpeg</b></dt> 
<dd>Switch the output format to JPEG. The default is PNG.</dd> 
<dt><b>-l</b> <b>--no-limit</b></dt> 
<dd>Don't limit the thumbnailing time to 30 seconds. For debugging purposes.</dd> 
<dt><b>-s size</b></dt> 
<dd>The size of the thumbnail. Example: &quot;64x64&quot;. The default is &quot;128x96&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>totem-video-thumbnailer</b> was written by Bastien Nocera &lt;hadess@hadess.net&gt;.</p>
<p>This manual page was written by Zack Cerza &lt;zcerza@coe.neu.edu&gt; for the Debian Project (but may be used by others).</p> <h2>SEE ALSO</h2>
<dl> 
<dt><b>totem</b>, <b>nautilus</b></dt> 

</dl>
