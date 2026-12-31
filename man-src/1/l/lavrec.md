---

title: "lavrec(1)"
name: "lavrec"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lavrec/"
description: "lavrec – Record MJPEG-video from a zoran/video4linux-device"
---

<p>lavrec – Record MJPEG-video from a zoran/video4linux-device</p>
 <h2>SYNOPSIS</h2>
<pre><code>lavrec [options] filename(s)</code></pre><h2>DESCRIPTION</h2>
<p><b>lavrec</b> can be used to record video in MJPEG format (either quicktime or AVI) from a zoran video-capture device, such as the Miro/Pinnacle DC10(+), the Iomega Buz or Linux Media Labs' LML33, or from a generic video4linux device, such as the cheap Bt848 or Bt878 based TV-cards that are being sold in every computer shop around the corner.</p>

 <h2>OPTIONS</h2>
<p><b>lavrec</b> accepts the following options:</p>

<dl> 
<dt><b>filename</b></dt> 
<dd>The file to record to (*.avi, *.qt). Use a % to record to multiple files (using file%02d.avi will record to file00.avi, file01.avi, etc). You can also give more than one filename, which will have the same effect. This will avoid problems resulting from filetype or filesystem size limits. AVI, for example, has a 2 GB limit, as does ext2fs in 2.2.x kernels.  </dd> 
<dt><b>--software-encoding</b></dt> 
<dd>By default, lavrec will capture in a mode that is only suitable for recording from hardware MJPEG devices. Using this option will make lavrec use software-JPEG-encoding (using libjpeg) which enables MJPEG-video-capture from many generic video4linux devices (such as Bt848/Bt878-based ones).  </dd> 
<dt><b>--software-encoding-yuvp</b></dt> 
<dd>This option adds support for the EM28XX USB driver. As this driver is V4L2. As the original BTTV software implementation assumes that the driver supports V4L it will not work with the EM28XX driver, not even with the V4L1 emulation layer. This option enables two things: <br/> It enables the V4L2 calls to make interaction with this driver possible <br/> It select the cards YUV Packed format and converts this in software to YUV Planar The process is after this the same as for the BTTV driver. ome things of note are the fact that the EM28XX driver expects 48KHz audio recording. If you choose slower things will work, but a lot of deleted/inserted frames will occur. The lower the sample rate, the worse this problem gets. Recording at 48KHz is therefore recommended. This code was tested and found working with a DVC100 Pinnacle Dazzle. This option should work with any EM28XX, but this hasnt been tested. It might work for any other V4L2 device that outputs YUV packed format, this has however not been tested. Feedback would be appreciated.  </dd> 
<dt><b>-f/--format</b> [<b>a</b>|<b>A</b>|<b>q</b>|<b>m</b>]</dt> 
<dd>The format in which the video should be saved to the harddisk. <br/> a - MJPEG AVI <br/> A - MJPEG AVI with fields exchanged <br/> q - Quicktime <br/> By default, lavrec will look at the extension of the first file (*.avi, *.qt) and choose a format based on that.  </dd> 
<dt><b>-i/--input</b> [<b>p</b>|<b>P</b>|<b>n</b>|<b>N</b>|<b>s</b>|<b>S</b>|<b>t</b>|<b>T</b>|<b>f</b>|<b>a</b>]</dt> 
<dd>or</dd> 
<dt><b>-i/--input</b> input[:norm]</dt> 
<dd>The recording source and the video source standard format. <br/> p - PAL through Composite or 1st Bt8x8 input <br/> P - PAL through SVHS- or 2nd Bt8x8 input <br/> t - PAL through TV-tuner- or 3rd Bt8x8 input <br/> n - NTSC through Composite or 1st Bt8x8 input <br/> N - NTSC through SVHS- or 2nd Bt8x8 input <br/> T - NTSC through TV-tuner- or 3rd Bt8x8 input <br/> s - SECAM through Composite or 1st Bt8x8 input <br/> S - SECAM through SVHS- or 2nd Bt8x8 input <br/> f - SECAM through TV-tuner- or 3rd Bt8x8 input <br/> a - (or every other letter) Autosense (default) <br/> The input can be specified using either single letters or an input number with an optional norm, where the number specifies the n'th input of the card, ranging from 1 to 10. Using a numerical input is necessary when using input four or higher with a card that has more than three inputs, for instance the AverMedia 6 Eyes. When using numeric input with the norm it must contain the whole norm name; valid names are pal, ntsc and secam. You can use numeric input selection for cards with only three inputs, too, which most Zoran based cards has. &quot;-i 2:pal&quot; used with a Buz would be equivalent to &quot;-i P&quot;, recording from the S-Video input in PAL format.  </dd> 
<dt><b>-d/--decimation</b><i> num</i></dt> 
<dd>Recording decimation, either 1, 2 or 4. This will decimate the size of the recorded video horizontally and vertically. To use different horizontal and vertical decimations, use two numbers, the first one being the horizontal and the second one being the vertical (-d 12). <b>Note:</b> this option can only be used during hardware recording.  </dd> 
<dt><b>-g/--geometry</b><i> WxH(+X+Y)</i></dt> 
<dd><b>For hardware recording:</b> An X-style geometry string, giving the geometry of the undecimated subframe to record. The default is the full frame, so 720x576/480+0+0 for Buz/LML33-users and 640x480+0+0 or 768x576+0+0 for DC10(+)-users. <b>For software recording:</b> The size of the video to be captured. Currently, width and height need to be a multiple of 16. You always capture the full frame since most video4linux devices don´t support subframe capture.  </dd> 
<dt><b>-q/--quality</b><i> num</i></dt> 
<dd>Quality of the JPEG-video to be recorded (in percent). This must be a number between 0 and 100. Lower quality should generally mean lower filesize, higher quality will take more diskspace but will give more detailed perfectness in the resulting recorded video. Default is 50%.  </dd> 
<dt><b>-C/--channel</b><i> LIST:CHAN</i></dt> 
<dd>Choose the channel to record from (xawtv-style). By default, lavrec will just use the current TV channel.  </dd> 
<dt><b>-t/--time</b><i> num</i></dt> 
<dd>Recording time in seconds. The default is unlimited. To stop capturing video while recording, use Ctrl-C.  </dd> 
<dt><b>-S/--single-frame</b></dt> 
<dd>Single-frame capture mode. This means that one can capture individual frames from the capture device.  </dd> 
<dt><b>-T/--time-lapse</b><i> num</i></dt> 
<dd>time-lapse factor, which means that only every &lt;num&gt;th frame is saved to the recording file.  </dd> 
<dt><b>-w/--wait</b></dt> 
<dd>If this option is given, lavrec will wait for the user to press enter before starting to record.  </dd> 
<dt><b>-B/--batch</b></dt> 
<dd>This option turns off all possible interactivity options and limits console output as much as possible. Useful for cron/scheduled recordings.  </dd> 
<dt><b>-a/--audio-bitsize</b><i> num</i></dt> 
<dd>Audio size in bits, either 0, 8 or 16 (default). 0 means no audio.</dd> 
<dt><b>-r/--audio-bitrate</b><i> num</i></dt> 
<dd>Audio sampling rate in Hz. This must be a sampling rate which is supported by the soundcard. Often-supported audio sampling rate values are 11025, 22050 or 44100 (default).  </dd> 
<dt><b>-s/--stereo</b></dt> 
<dd>Capture in stereo. By default, lavrec captures in mono.</dd> 
<dt><b>-l/--audio-volume</b><i> num</i></dt> 
<dd>Recording level. This must be a value between 0 (no sound) and 100 (loud recording). -1 (default) means to not touch the mixer settings at all.  </dd> 
<dt><b>-m/--mute</b></dt> 
<dd>Mute sound output while recording. This can be useful when recording sound from the microphone to disable echos. This option is disabled by default.  </dd> 
<dt><b>-R/--audio-source</b> [<b>l</b>|<b>m</b>|<b>c</b>]</dt> 
<dd>Recording source, either (l)ine-in, (m)icrophone or (c)d-rom. The default is to record from line-in (l).  </dd> 
<dt><b>-U/--use-read</b></dt> 
<dd>Use the read() system call rather than the mmap() system call for audio recording. This may fix many audio recording problems.  </dd> 
<dt><b>-c/--synchronization</b> [<b>0</b>|<b>1</b>|<b>2</b>]</dt> 
<dd>Audio/video synchronization level efforts. (0) means no synchronization, (1) means that lavrec will replicate frames for lost frames. (2) means that lavrec will replicate frames for lost frames and do sync correction. Default is 2.  </dd> 
<dt><b>-n/--mjpeg-buffers</b><i> num</i></dt> 
<dd>Number of MJPEG-buffers. Default is 32. Try changing this number if you have many lost frames.  </dd> 
<dt><b>-b/--mjpeg-buffer-size</b><i> num</i></dt> 
<dd>MJPEG buffersize in kilobytes. The default is 256 kB.  </dd> 
<dt><b>--max-file-size</b><i> num</i></dt> 
<dd>The maximum file size per JPEG file. By default, lavrec uses the maximum possible size for that specific recording format.  </dd> 
<dt><b>--max-file-frames</b><i> num</i></dt> 
<dd>The maximum number of frames per per JPEG file. By default, the number of frames is only limited by other factors, such as maximum file size.  </dd> 
<dt><b>--file-flush</b><i> num</i></dt> 
<dd>Flush the file to disk after every num frames captured.  </dd> 
<dt><b>-v/--verbose</b><i> num</i></dt> 
<dd>Verbosity level (0, 1 or 2). Default is 0.  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p>The following environment variables can be recognized by lavrec:</p>
<dl> 
<dt><b>LAV_VIDEO_DEV</b></dt> 
<dd>The video device. Default is /dev/video</dd> 
<dt><b>LAV_AUDIO_DEV</b></dt> 
<dd>The audio device. Default is /dev/dsp</dd> 
<dt><b>LAV_MIXER_DEV</b></dt> 
<dd>The mixer device. Default is /dev/mixer  </dd>
</dl> <h2>OUTPUT</h2>
<p>Lavrec will output the current recording state. Typically, this looks like: <br/> 0.06.14:22 int: 00040 lst:0 ins:0 del:0 ae:0 td1=0.014 td2=0.029 <br/> The first part is the time that has been spent recording (hours - minutes - seconds - frames). <b>int</b> is the interval (in milliseconds) between two captured frames (this should be around 40 for PAL/SECAM and 33 for NTSC). <b>lst</b> is the number of lost frames. <b>ins</b> and <b>del</b> are the number of frames inserted and deleted for sync correction. <b>ae</b> is the number of audio errors. <b>td1</b> and <b>td2</b> are the audio/video time-difference (out-of-sync'ness).</p>
 <h2>TYPICAL RECORDING SESSIONS</h2>
<p>Okay, that's a lot of options. Now how would I normally record video? Let's assume you want to record at VCD resolution (352x288) from PAL source. You might want some higher quality than default (80%). You use default audio options and record to an AVI file. That having said, your recording command line would look like:</p>
<dl> 
<dt><b>From hardware MJPEG devices (S-video input)</b></dt> 
<dd>lavrec --format=a --input=P --quality=80 --decimation=2 /path/to/file.avi</dd> 
<dt><b>From normal video4linux devices</b></dt> 
<dd>lavrec --software-encoding --format=a --input=p --quality=80 --geometry=352x288 /path/to/file.avi  </dd>
</dl> <h2>BUGS</h2>
<p>lavrec should be able to detect automatically whether to use software JPEG encoding or whether to use the card's hardware JPEG encoding features (if available).</p>
<p>Besides that, software JPEG encoding seems, for some people, to cause small out-of-sync'ness. SMP support for JPEG encoding is currently work-in-progress.</p>
<p>Lavrec uses OSS for recording the audio. ALSA emulates OSS, and that can cause problems with the kernel of th 4.x.x series. So we recommend to use a older kernel. There are currently no plans to convert the audio to native ALSA.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Ronald Bultje. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i> <br/> For more info, see our website at <br/> <i>http://mjpeg.sourceforge.net/</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lavplay/">lavplay</a></b>(1)</p>
