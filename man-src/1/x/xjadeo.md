---
title: "xjadeo(1)"
name: "xjadeo"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xjadeo/"
description: "xjadeo – X Jack Video Monitor"
---

<p>xjadeo – X Jack Video Monitor</p> <h2>SYNOPSIS</h2>
<pre><code>xjadeo [ OPTIONS ] [ video-file ]</code></pre><h2>DESCRIPTION</h2>
<p>xjadeo - the X Jack Video Monitor</p>
<p>Xjadeo is a software video player that displays a video clip synchronized to an external time source (MTC, LTC, JACK transport).</p>
<p>Xjadeo is intended for soundtrack composition, video monitoring and useful for any task that requires to synchronizing movie frames with audio events.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-A</b>, <b>--avverbose</b></dt> 
<dd>Display verbose video decoder messages.</dd> 
<dt><b>-a</b>, <b>--ontop</b></dt> 
<dd>Keep xjadeo window on top of other applications.</dd> 
<dt><b>-b</b>, <b>--no-letterbox</b></dt> 
<dd>Scale movie to fit window. Without this option a letterbox is used to retain the aspect ratio.</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Print development related information.</dd> 
<dt><b>-d</b> &lt;name&gt;, <b>--midi-driver</b> &lt;name&gt;</dt> 
<dd>Specify midi driver to use. Run 'xjadeo <b>-V</b>' to list supported driver(s). &lt;name&gt; is case insensitive and can be shortened to the first unique name. eg '-d j' for jack, '-d alsa-r' for alsa-raw</dd> 
<dt><b>-f</b> &lt;val&gt;, <b>--screen-fps</b> &lt;val&gt;</dt> 
<dd>Desired refresh rate of the video display in frames If this value is equal or less than zero, xjadeo will use the FPS of the video file as its update frequency (which is the default). Note: This does not affect screen/vblank sync. Synchronizing to the screen's vertical refresh is hardware dependent (and always used if available).</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help and exit.</dd> 
<dt><b>-I</b>, <b>--ignore-file-offset</b></dt> 
<dd>This option is only useful for video files with a start offset, such as split vob files. Per default xjadeo honors offsets specified in the video file header. This option allows one to override (and subtract) this offset to align the start of the file with timecode 00:00:00:00.</dd> 
<dt><b>-i</b> &lt;int&gt;, <b>--info</b> &lt;int&gt;</dt> 
<dd>Display time information using the OSD (on screen display). 0:Off, 1: Frame number, 2: Timecode, 3: both.</dd> 
<dt><b>-J</b>, <b>--no-initial-sync</b></dt> 
<dd>Do not connect to JACK, nor use any other sync source at application start.</dd> 
<dt><b>-K</b> &lt;int&gt;, <b>--keyframe-limit</b> &lt;int&gt;</dt> 
<dd>Specify a maximum key-frame interval limit. With most video codecs, a video frame is the sum of a key-frame plus differences from the closest key-frame. For non continuous playback and random seeks xjadeo will have to go back to a key-frame and decode sequentially to the target frame. This can be quite CPU intense and hence the max. sequential decoding sequence is limited. By default to 100 frames For fast frame accurate seeks, it is highly recommended to transcode the video file using a codec where every frame is a key-frame (eg. mjpeg), and the video consists only of &quot;intra&quot; frames. (the key-frame interval is sometimes also called &quot;group of pictures&quot;s or GOP).</dd> 
<dt><b>-l</b>, <b>--ltc</b></dt> 
<dd>Sync to Linear Time Code (audio jack).</dd> 
<dt><b>-M</b> &lt;int&gt;, <b>--midifps</b> &lt;int&gt;</dt> 
<dd>Specify MTC conversion mode:</dd> 
<dt>0:</dt> 
<dd>use frame-rate from MTC clock (default)</dd> 
<dt>1:</dt> 
<dd>use video file's fps</dd> 
<dt>2:</dt> 
<dd>&quot;resample&quot; file's fps / MTC</dd> 
<dt><b>-m</b> &lt;port&gt;, <b>--midi</b> &lt;port&gt;</dt> 
<dd>Use MTC as sync source The &lt;port&gt; argument is midi driver specific:</dd> 
<dt>jack-midi:</dt> 
<dd>specify a midi port name to connect to,</dd> 
<dt>or &quot;&quot; to not auto connect.</dt> 
<dd>alsa-seq: specify ID to connect to (<b>-1</b>: none)</dd> 
<dt>eg. <b>-m</b> ardour or <b>-m</b> 80</dt> 
<dd>alsa-raw: specify hardware device</dd> 
<dt>eg. <b>-m</b> hw:1,0 or <b>-m</b> 1</dt> 
<dd>portmidi: numeric id; <b>-1</b>: autodetect</dd> 
<dt>a value &gt; <b>-1</b> specifies the port number to use.</dt> 
<dd>use '-v <b>-m</b> <b>-1</b>' to list midi ports.</dd> 
<dt><b>-O</b> &lt;port&gt;, <b>--osc</b> &lt;port&gt;</dt> 
<dd>Listen for OSC messages on the given port. Xjadeo can be remote controlled using Open Sound Control. For a list of available commands, please see the source code or online documentation.</dd> 
<dt><b>-o</b> &lt;val&gt;, <b>--offset</b> &lt;val&gt;</dt> 
<dd>Time offset video from timecode source. This allows one to offset the video playback a certain number of (video) frames relative to the time source. Positive and negative values are permitted. The offset van be specified either as integer frame number of as colon separated timecode.</dd> 
<dt><b>--osc-doc</b></dt> 
<dd>Print available OSC commands and exit.</dd> 
<dt><b>-Q</b>, <b>--mq</b></dt> 
<dd>Enable POSIX realtime message queues. This sets up a communication channel for remote, intended to be used with `xjremote`.</dd> 
<dt><b>-q</b>, <b>--quiet</b>, <b>--silent</b></dt> 
<dd>inhibit usual output.</dd> 
<dt><b>-R</b>, <b>--remote</b></dt> 
<dd>Enable interactive remote control mode using standard I/O. This option implies non-verbose and quiet as the terminal is used for interaction.</dd> 
<dt><b>-r</b> &lt;file&gt;, <b>--rc</b> &lt;file&gt;</dt> 
<dd>Specify a custom configuration file to load.</dd> 
<dt><b>-S</b>, <b>--no-splash</b></dt> 
<dd>Skip the on screen display startup sequence.</dd> 
<dt><b>-s</b>, <b>--fullscreen</b></dt> 
<dd>Start xjadeo in full screen mode.</dd> 
<dt><b>-T</b> &lt;file&gt;, <b>--ttf-file</b> &lt;file&gt;</dt> 
<dd>path to .ttf font for on screen display</dd> 
<dt><b>-U</b>, <b>--uuid</b></dt> 
<dd>specify JACK SESSION UUID.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information and exit.</dd> 
<dt><b>-W</b> &lt;rpc-id&gt;, <b>--ipc</b> &lt;rpc-id&gt;</dt> 
<dd>Setup IPC message queues for remote control Inter Process Communication is used by `xjremote` on OSX and other platforms that do not support realtime message queues</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>print more information</dd> 
<dt><b>-x</b> &lt;int&gt;, <b>--vo</b> &lt;int&gt;, <b>--videomode</b> &lt;int&gt;</dt> 
<dd>Select a video output mode (default: 0: autodetect) A value of <b>-1</b> lists the available mode and exits</dd>
</dl> <h2>Synchronization Sources:</h2>
<dl> 
<dt>JACK:</dt> 
<dd>JACK transport</dd> 
<dt>LTC:</dt> 
<dd>Linear/Longitudinal Time Code - via JACK audio</dd> 
<dt>MTC:</dt> 
<dd>MIDI Time Code via JACK MIDI</dd> 
<dt>MTC:</dt> 
<dd>MIDI Time Code via ALSA sequencer (Linux only)</dd> 
<dt>MTC:</dt> 
<dd>MIDI Time Code via ALSA raw devices (Linux only)</dd> 
<dt>MTC:</dt> 
<dd>MIDI Time Code via portmidi (OSX, Windows)</dd> 
<dt>Manual:</dt> 
<dd>Remote controlled manual seeks.</dd>
</dl>
<p>If neither <b>-m</b> nor <b>-l</b> options are given, xjadeo synchronizes to jack transport by default.</p> <h2>Video Codecs and Formats:</h2>
<p>Xjadeo uses ffmpeg to decode video files, so a wide range of formats and codecs are supported. Note however that not all the codecs support reliable seeking. It is highly recommended to transcode the video file into a suitable format/codec. The recommend combination is avi/mjpeg. e.g. ffmpeg <b>-i</b> input-file.xxx <b>-an</b> <b>-vcodec</b> mjpeg output-file.avi This creates from your input-file.xxx an AVI mjpeg encoded video file without sound, and no compression between frames (motion jpeg - every frame is a key-frame). You may want also to shrink the size of the file by scaling down its geometry. This uses fewer system resources for decoding and display and leaves more space on the screen for your audio software. see ffmpeg <b>-s</b> &lt;width&gt;x&lt;height&gt; option and read up on the ffmpeg man page for further options. e.g. <b>-qscale</b> 0 to retain image quality.</p> <h2>Configuration Files:</h2>
<p>At startup xjadeo reads the following resource configuration files in the following order:</p>
<dl> 
<dt>system wide:</dt> 
<dd><i>/etc/xjadeorc</i> or <i>/usr/local/etc/xjadeorc</i></dd> 
<dt>old user config:</dt> 
<dd>$HOME/.xjadeorc</dd> 
<dt>user config:</dt> 
<dd><i>$XDM_CONFIG_HOME/xjadeo/xjadeorc</i> (usually $HOME/.config/)</dd> 
<dt>on OSX:</dt> 
<dd><i>$HOME/Library/Preferences/xjadeorc</i></dd> 
<dt>on Windows:</dt> 
<dd>$HOMEDRIVE$HOMEPATH\xjadeorc</dd> 
<dt>and $HOMEDRIVE$HOMEPATH\Local Settings\xjadeorc</dt> 
<dd>(usually C:\Documents and Settings\&lt;Username&gt;\)</dd> 
<dt>project specific:</dt> 
<dd><i>$PWD/xjadeorc</i></dd>
</dl>
<p>Every line in the configuration file is a KEY=VALUE pair. If the first character on a line is either is a literal '#' or ';', the line is ignored. KEYS are case insensitive. Boolean values are specified as 'yes' or 'no'. As for a list of available keys, please see the example configuration file, which is available in the documentation folder of the source code.</p>
<p>If xjadeo is compiled with jack session support, it will save its current state as config file and pass it as handle to the jack session manager.</p> <h2>User Interaction:</h2>
<p>The xjadeo window offers a right-click context menu (except on OSX where the application has a main menu bar) which provides easy access to common functionality. On OSX and Windows this menu offers a file open dialog to change the video file that is being monitored. On Linux new files can be loaded by dragging the file onto the window itself. In addition xjadeo reacts to key presses. The following shortcuts are defined:</p>
<dl> 
<dt>'Esc'</dt> 
<dd>Close window and quit</dd> 
<dt>'a'</dt> 
<dd>Toggle always-on-top mode</dd> 
<dt>'b'</dt> 
<dd>Toggle On Screen Display black border</dd> 
<dt>'Shift+C'</dt> 
<dd>Clear all OSD display messages.</dd> 
<dt>'f'</dt> 
<dd>Toggle full screen mode</dd> 
<dt>'g'</dt> 
<dd>Toggle On Screen file geometry display</dd> 
<dt>'i'</dt> 
<dd>Toggle On Screen file time info display</dd> 
<dt>'l'</dt> 
<dd>Toggle letterbox scaling</dd> 
<dt>'m'</dt> 
<dd>Toggle mouse-cursor visibility</dd> 
<dt>'o'</dt> 
<dd>Cycle though offset display modes.</dd> 
<dt>'p'</dt> 
<dd>Swap OSD timecode/frame number position.</dd> 
<dt>'s'</dt> 
<dd>Toggle On Screen sync source timecode display</dd> 
<dt>'v'</dt> 
<dd>Cycle On Screen VTS/frame number display</dd> 
<dt>'x'</dt> 
<dd>Toggle seek-bar (experimental)</dd> 
<dt>'\'</dt> 
<dd>Reset timecode offset to zero</dd> 
<dt>'='</dt> 
<dd>Increase timecode offset by one frame</dd> 
<dt>'-'</dt> 
<dd>Decrease timecode offset by one frame</dd> 
<dt>'+'</dt> 
<dd>Increase timecode offset by one second</dd> 
<dt>'_'</dt> 
<dd>Decrease timecode offset by one second</dd> 
<dt>'{'</dt> 
<dd>Decrement timecode offset by one minute</dd> 
<dt>'}'</dt> 
<dd>Increment timecode offset by one minute</dd> 
<dt>','</dt> 
<dd>Resize window to match aspect ratio</dd> 
<dt>'.'</dt> 
<dd>Resize window to original video size</dd> 
<dt>'&lt;'</dt> 
<dd>Decrease window size by 20%</dd> 
<dt>'&gt;'</dt> 
<dd>Increase window size by 20%</dd> 
<dt>'backspace'</dt> 
<dd>Return jack transport to 00:00:00:00</dd> 
<dt>'space'</dt> 
<dd>Toggle jack transport play/pause</dd> 
<dt>'e'</dt> 
<dd>Show color equalizer (x11/imlib and XV only)</dd> 
<dt>'Shift+E'</dt> 
<dd>Reset color equalizer (x11/imlib and XV only)</dd> 
<dt>'0-9'</dt> 
<dd>Change color equalization (x11/imlib and XV only)</dd> 
<dt>'Shift+1-4'</dt> 
<dd>Fine tune color equalization (x11/imlib and XV only) brightness:1+2, contrast:3+4, gamma:5+6, saturation:7+8 hue:9+0. XV color balance is hardware dependent.</dd>
</dl>
<p>Note that it is possible to disable certain features using the remote control. A Host can take control of certain aspects e.g. offset or disallow closing the video monitor, except by host-provided means.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;https://github.com/x42/xjadeo/issues&gt; <br/> Website: &lt;http://xjadeo.sf.net/&gt;</p>
<dl> 
<dt>built from:</dt> 
<dd>scm-v0.8.15</dd>
<dd>compiled with: AVFORMAT=0x3a2d64 AVCODEC=0x3a5b64 AVUTIL:0x383364 configuration: [ LTC JACK-SESSION POSIX-MQueue OSC ] <br/> MTC/MIDI: [ jack-midi alsa-sequencer portmidi alsa-raw ] <br/> Display(s): [ openGL Xv SDL X11/imlib2(RGBA32) ]</dd></dl> <h2>COPYRIGHT</h2>
<p>Copyright © GPL 2006-2021 Robin Gareus &lt;robin@gareus.org&gt; <br/> Copyright © GPL 2006-2011 Luis Garrido &lt;luisgarrido@users.sourceforge.net&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
