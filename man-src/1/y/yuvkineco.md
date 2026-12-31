---

title: "yuvkineco(1)"
name: "yuvkineco"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yuvkineco/"
description: "yuvkineco – revert 2-3 pulldown movie"
---

<p>yuvkineco – revert 2-3 pulldown movie</p>
 <h2>SYNOPSIS</h2>
<pre><code>yuvkineco [options] [-C PATH]
yuvkineco [options] -O|N PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>yuvkineco</b> reverts to original non-interlaced frames, from NTSC video which was film sourced and 2-3 pulled down. Input fps code must be 4(29.97fps), output fps code can be selected from 1(23.97fps) to 4(29.97fps). If 2, 3 or 4 selected, duplicated frames remain but they are reverted to non-interlaced. If input was non-interlaced only remove duplicate frames. Interlaced frame detection may fail in conditions like: <br/> Pull down cycle changed (video editing). <br/> Low quality pull down. <br/> Motionless scene. <br/> If <b>-C</b> <i>PATH</i> was specified, <b>yuvkineco</b> outputs 2-3 pull down cycle list to the file. You can edit this file by hand and feed it to <b>yuvkineco</b> with <b>-O</b> or <b>-N</b> option to correct mistake of 1st <b>yuvkineco</b>. Try <b>-C</b> and see cycle list. <br/> EXAMPLE #1: for 24p movie / automatically <br/> <b>lav2yuv 60i.eli | \</b> <br/> <b> yuvkineco -F 1 | yuv2lav -f a -I 0 -o 24p.avi</b> <br/> EXAMPLE #2: for 30p/24p mix / automatically <br/> <b>lav2yuv 60i.eli | \</b> <br/> <b> yuvkineco -F 4 | yuv2lav -f a -I 0 -o 30p.avi</b> <br/> EXAMPLE #3: for 24p movie / check and repair <br/> <b>lav2yuv 60i.eli | \</b> <br/> <b> yuvkineco -F 1 -C 60i.23c | \</b> <br/> <b> yuv2lav -f a -I 1 -o take1.avi</b> <br/> <b> glav -F +n take1.avi</b>  # check and edit 60i.23c <br/> <b>lav2yuv take1.avi | \</b> <br/> <b> yuvkineco -F 1 -N 60i.23c | \</b> <br/> <b> yuv2lav -f a -I 0 -o take2.avi</b> <br/> EXAMPLE #4: for 24p movie / check and retry <br/> <b>lav2yuv 60i.eli | \</b> <br/> <b> yuvkineco -F 1 -C 60i.23c | \</b> <br/> <b> yuv2lav -f a -I 0 -o take1.avi</b> <br/> <b> glav -F +n take1.avi</b>  # check and edit 60i.23c <br/> <b>lav2yuv 60i.eli | \</b> <br/> <b> yuvkineco -F 1 -O 60i.23c | \</b> <br/> <b> yuv2lav -f a -I 0 -o take2.avi</b></p>
 <h2>OPTIONS</h2>
<p><b>yuvkineco</b> accepts the following options:</p>
<dl> 
<dt><b>-F</b><i> FPSCODE</i></dt> 
<dd>Set output fps code (default: same as input).</dd> 
<dt><b>-C</b><i> PATH</i></dt> 
<dd>Specify 2-3 pull down cycle list file name to write.</dd> 
<dt><b>-O</b><i> PATH</i></dt> 
<dd>Specify cycle list name to read with old yuv stream to retry.</dd> 
<dt><b>-N</b><i> PATH</i></dt> 
<dd>Specify cycle list name to read with new yuv stream to repair.</dd> 
<dt><b>-n</b><i> LEVEL</i></dt> 
<dd>Specify noise level of input (default: 10). This affects both pulldown cycle detection and deinterlacing.</dd> 
<dt><b>-c</b><i> THRESHOLD</i></dt> 
<dd>Specify threshold to decide pictures in 2 frames are same (default: 4). <b>yuvkineco</b> compares several frames, searches pair of frame they contain same pictures, to decide which frame should be dropped. If <i>THRESHOLD</i> is 0, pair which has smallest difference will be selected. If 16, selected from pairs those have differences smaller than average.</dd> 
<dt><b>-i</b><i> PERMIL</i></dt> 
<dd><b>yuvkineco</b> deinterlaces each frame after 2-3 pulldown reverting process, specify how much pixels deinterlaced to decide to use or not use deinterlacing result (default: 10). If <i>PERMIL</i> is 10 and 1% or more of pixels deinterlaced, deinterlacing result will be used. If 0, always deinterlacing result will be used. If 1000, deinterlacing result will not be used, but deinterlacing process will run on all of frames. To disable deinterlacing process, specify negative value.</dd> 
<dt><b>-u</b></dt> 
<dd>Set interlace information in header of output to unknown (default: non-interlaced).  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>yuvkineco</b> was written by Kawamata/Hitoshi. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i></p>

<dl> 
<dt>For more info, see our website at</dt> 
<dd><i>http://mjpeg.sourceforge.net/</i>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1),</p>
