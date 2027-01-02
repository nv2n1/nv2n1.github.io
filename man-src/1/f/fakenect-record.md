---
title: "fakenect-record(1)"
name: "fakenect-record"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fakenect-record/"
description: "fakenect-record – program to save dumps from kinect to file"
---

<p>fakenect-record – program to save dumps from kinect to file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>fakenect-record</code></td> <td>[<b>-h</b>] [<b>-ffmpeg</b>] [<b>-ffmpeg-opts</b> <i><i>options</i></i>] <i>outputdir</i> <br/> </td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>fakenect-record</b> dumps the output of the kinect in <i>outputdir</i> folder. It saves the acceleration, depth, and rgb data as individual files with names in the form &quot;TYPE-CURRENTIME-TIMESTAMP&quot; where:</p>
<dl> 
<dt> *</dt> 
<dd>TYPE is either (a)ccel, (d)epth, or (r)gb</dd> 
<dt> *</dt> 
<dd>TIMESTAMP corresponds to the timestamp associated with the observation (or in the case of accel, the last timestamp seen)</dd> 
<dt> *</dt> 
<dd>CURRENTTIME corresponds to a floating point version of the time in seconds.</dd>
</dl>
<p>The purpose of storing the current time is so that delays can be recreated exactly as they occurred. For RGB and DEPTH the dump is just the entirety of the data provided in PPM and PGM formats respectively (just a 1 line header above the raw dump). For ACCEL, the dump is the &quot;freenect_raw_tilt_state&quot;. Only the front part of the file name is used, with the rest left undefined (extension, extra info, etc).</p>
<p>A file called INDEX.txt is also output with all of the filenames local to that directory to simplify the format (e.g., no need to read the directory structure).</p>
<p>Once started, the program will continue to acquire data from the kinect. When you want to stop it, hit Ctrl-C and the signal will be caught, runloop stopped, and everything will be stored cleanly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-ffmpeg</b></dt> 
<dd>If present, send the the video stream to ffmpeg</dd> 
<dt><b>-ffmpeg-opts <i>options</i></b></dt> 
<dd>When using ffmpeg, specify the options to be used with it. If unspecified, it will use the options &quot;-aspect 4:3 -r 20 -vcodec msmpeg4 -b 30000k&quot;</dd> 
<dt><b>-h</b></dt> 
<dd>Display the command-line help</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>fakenect</b>(1)</p>
