---

title: "lavplay(1)"
name: "lavplay"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lavplay/"
description: "lavplay – Playback and edit MJPEG video"
---

<p>lavplay – Playback and edit MJPEG video</p>
 <h2>SYNOPSIS</h2>
<pre><code>lavplay [options] lavfile1 [lavfile2 ... lavfileN]</code></pre><h2>DESCRIPTION</h2>
<p><b>lavplay</b> can be used to playback video in MJPEG format (either quicktime or AVI) on a zoran video-capture device, such as the Miro/Pinnacle DC10(+), the Iomega Buz or Linux Media Labs' LML33, or in software mode (using SDL).</p>
<p>It also provides mechanisms for non-destructive editting video using an interactive front-end such as <b>glav</b>(1). See <b>SEARCHING AND EDITING</b> below for details.</p>

 <h2>OPTIONS</h2>
<p><b>lavplay</b> accepts the following options:</p>
<dl> 
<dt><b>-p/--playback</b> [<b>S</b>|<b>C</b>|<b>H</b>]</dt> 
<dd>The playback mode to be used. 'S' means software-playback using SDL. <br/> 'H' means hardware-playback on the monitor (on-screen). 'C' means hardware-playback to the video-out of the zoran video-capture device. Obviously, 'C' and 'H' only work on computers with zoran video-capture devices.</dd> 
<dt><b>-Z/--full-screen</b></dt> 
<dd>Full-screen playback. This works if SDL- or onscreen-playback is chosen.</dd> 
<dt><b>--size</b><i> NxN</i></dt> 
<dd>Size of the video window (default: size of the input video) when using software (SDL) or hardware onscreen playback</dd> 
<dt><b>-a/--audio</b><i> num</i></dt> 
<dd>When play audio, 0 means never, or sum of <br/> 1: while playing forward, <br/> 2: while playing reverse, <br/> 4: even fast playing, <br/> 8: while pausing <br/> (default: 7: forward/reverse/fast). If 8(pausing) was contained, lavplay will be very noisy, but useful when you want to edit by sound.</dd> 
<dt><b>-z/--zoom</b></dt> 
<dd>Zooms the video to fit the screen as good as possible.</dd> 
<dt><b>-x</b></dt> 
<dd>Exchange fields of an interlaced video. Try this if the video looks weird. It shouldn't be necessary with stuff captured using <a href="/docs/linux/man/1-lavrec/">lavrec</a>(1) but could be needed for other sources.</dd> 
<dt><b>-s/--skip</b><i> num</i></dt> 
<dd>Skip &lt;num&gt; seconds of video at the beginning.</dd> 
<dt><b>-x/--exchange-fields</b></dt> 
<dd>Invert field order (for videos which are recorded with wrong field order interlacing settings)</dd> 
<dt><b>-F/--flicker</b></dt> 
<dd>Disable stills flicker reduction. This is useful if you want to see stills exactly as they were recorded rather than flicker-free!</dd> 
<dt><b>-c/--synchronization</b> [<b>0</b>|<b>1</b>]</dt> 
<dd>Enables (1) or disables (0) the use of sync corrections. Basically, you almost certainly want this. Disabling is really there for diagnostic purposes and not much else.</dd> 
<dt><b>-H/--H-offset</b><i> num, </i><b>-V/--V-offset</b><i> num</i></dt> 
<dd>Horizontal (-H) and vertical (-V) offset when using hardware-playback. Offset plus width or height should be smaller than or equal to the playback device's maximum allowed size (DC10+: 640x480 or 768x576, LML33/Marvel/Buz: 720x480/576).</dd> 
<dt><b>--s-x-offset</b><i> num, </i><b>--s-y-offset</b><i> num</i></dt> 
<dd>Offset for the video window (from top left screen corner) when using hardware onscreen playback in non-fullscreen mode.</dd> 
<dt><b>--display</b><i> :x.x</i></dt> 
<dd>When using hardware fullsreen video playback (-pH), this setting can be used to specify the video display (default: :0.0) to use for video display.</dd> 
<dt><b>-q/--no-quit</b></dt> 
<dd>Makes lavplay stay alive at the end of the video (lavplay won't quit). Use 'q&lt;enter&gt;' on the command line to quit (see below, <b>SEARCHING</b> <b>AND EDITING</b>).</dd> 
<dt><b>-g/--gui-mode</b></dt> 
<dd>Enables GUI-mode. This is used by glav and Linux Video Studio. It will output the current position in the video each frame, so that the glav or LVS can keep track of where we are in the video which is being played back.</dd> 
<dt><b>-P/--preserve-pathnames</b></dt> 
<dd>This is used by glav and Linux Video Studio. When editlists are created the original pathnames for files are used and not the canonicalised pathnames from the root directory. Useful if you've got things like automounters active that make directories with the same non-canonical name have different canonical names on different machines.</dd> 
<dt><b>-U/--use-write</b></dt> 
<dd>Use the write() system call rather than the mmap() system call for audio writing to the sound device. This may fix some audio playback problems.</dd> 
<dt><b>-n/--mjpeg-buffers</b><i> num</i></dt> 
<dd>Number of MJPEG-buffers. Default is 32. Try changing this number if you have many lost frames.</dd> 
<dt><b>-v/--verbose</b><i> num</i></dt> 
<dd>Verbosity level (0, 1 or 2)  </dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<p>The following environment variables can be recognized by lavrec:</p>
<dl> 
<dt><b>LAV_VIDEO_DEV</b></dt> 
<dd>The video device. Default is /dev/video</dd> 
<dt><b>LAV_AUDIO_DEV</b></dt> 
<dd>The audio device. Default is /dev/dsp</dd>
</dl> <h2>SEARCHING AND EDITING</h2>
<p><b>lavplay</b> can do more than simple plain playback. It is also intended to be controlled using commands sent via stdin from a front-end like <b>glav(1)</b> or similar, more sophisticated tools. The most significant aspect of this functionality is the ability to create <i>edit list</i> files giving the playback sequence of an editted version of the input video. The edit list file can be read by any of the <a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a>(1) (including lavplay!) wherever an actual video file would be acceptable. Such edit lists record only the original source file and start and stop frames of the components of the editted video editting rather than the video itself. As such editting leaves the original files unchanged and requires only tiny amounts of data-movement. The drawback is that for the edit list to work the original files must remain unchanged, and that interactive play may be jumpy due to the playback sequence &quot;skipping about&quot; between different parts of the original video sequence.</p>

<p>If a stand-alone consolidated versions of editted video is required it can be produced by running the <a href="/docs/linux/man/1-lavtrans/">lavtrans</a>(1) utility on the edit list.</p>
<p>Edit list files are plain text with a very simple syntax to allow easy manual editting using a text-editor or writing of scripted editting tools.</p>
 <h2>STDIN COMMANDS</h2>
<p>The commands accepted on standard input sre as follows (and can of course be entered directly by command-line junkies):</p>

<dl> 
<dt><b>+, -</b></dt> 
<dd>Goes to next/previous frame. Only makes sense when the video is paused.</dd> 
<dt><b>pN</b></dt> 
<dd>Sets playback speed to N (N=..., -1, 0, 1, ...)</dd> 
<dt><b>a[01]</b></dt> 
<dd>Enables/disables audio playback</dd> 
<dt><b>sN</b></dt> 
<dd>if N is a number, this means to go to frame N. if N is prefixed by a + or -, this means to go N frames back- or forward.</dd> 
<dt><b>om editlist [N1 N2 [N3 N4]]</b></dt> 
<dd>Opens a movie or editlist. A second and third argument can specify to only open a specific range of frames from this video (N1=-1 means whole video). N3 and N4 can specify to show only a specific range of frames from the frames which were just opened (useful for trimming).</dd> 
<dt><b>w[as] file</b></dt> 
<dd>Save the current editlist (a) or the current selection (s) to a file.</dd> 
<dt><b>q</b></dt> 
<dd>Quit lavplay.</dd> 
<dt><b>e[ou] N1 N2</b></dt> 
<dd>Cuts (u) or copies (o) frames N1-N2 from the current editlist into an internal selection.</dd> 
<dt><b>ep</b></dt> 
<dd>Pastes the contents of the selection into the current position in the editlist.</dd> 
<dt><b>em N1 N2 N3</b></dt> 
<dd>Moves frames N1-N2 to position N3 in the video.</dd> 
<dt><b>ed N1 N2</b></dt> 
<dd>Deletes frames N1-N2 from the editlist.</dd> 
<dt><b>ea video N1 N2 N3</b></dt> 
<dd>Adds frames N1-N2 of the video into position N3 within the editlist. N1=-1 means to add the whole video.</dd> 
<dt><b>es N1 N2</b></dt> 
<dd>Sets the current viewable frames within the whole video to N1-N2. This is useful for trimming.  </dd>
</dl> <h2>BUGS</h2>
<p>Editlists record absolute pathnames. This more or less forces manual editting of the pathnames in them if it is desired to move editlists and source video files.</p>
<p>lavplay really ought to make a decent job of detecting what playback options are feasible (on-screen hardware, video-out port hardware, software) and set the default playback mode appropriately. Alas, it does not.</p>
 <h2>AUTHOR</h2>
<p>This man page was written by Ronald Bultje. <br/> If you have questions, remarks, problems or you just want to contact the developers, the main mailing list for the MJPEG-tools is: <br/> <i>mjpeg-users@lists.sourceforge.net</i> <br/> For more info, see our website at <br/> <i>http://mjpeg.sourceforge.net/</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mjpegtools/">mjpegtools</a></b>(1), <b><a href="/docs/linux/man/1-lavrec/">lavrec</a></b>(1), <b>glav</b>(1)</p>
