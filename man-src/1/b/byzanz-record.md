---

title: "byzanz-record(1)"
name: "byzanz-record"
section: "1"
letter: "b"
url: "/docs/linux/man/1-byzanz-record/"
description: "byzanz-record – record your desktop session to an animated GIF"
---

<p>byzanz-record – record your desktop session to an animated GIF</p> <h2>SYNOPSIS</h2>
<pre><code>byzanz-record [options] FILENAME</code></pre><h2>DESCRIPTION</h2>
<p>Byzanz records your desktop session to an animated GIF. You can record your entire screen, a single window, or an arbitrary region. <b>byzanz-record</b> allows you to make recordings from the command line. Graphical users may want to use the panel applet instead.</p> <h2>OPTIONS</h2> <h3>Application Options:</h3>
<dl> 
<dt><b>-a</b>, <b>--audio</b></dt> 
<dd>Record audio from the default input device. This only works if the output format supports it and will otherwise cause an error.</dd> 
<dt><b>-c</b>, <b>--cursor</b></dt> 
<dd>Record mouse cursor</dd> 
<dt><b>-d</b>, <b>--duration</b>=<i>SECS</i></dt> 
<dd>Duration of animation (default: 10 seconds)</dd> 
<dt><b>-e</b>, <b>--exec</b>=<i>COMMAND</i></dt> 
<dd>Instead of specifying the duration of the animation, execute the given <b>COMMAND</b> and record until the command exits. This is useful both for benchmarking and to use more complex ways to stop the recording, like writing scripts that listen on dbus.</dd> 
<dt><b>--delay</b>=<i>SECS</i></dt> 
<dd>Delay before start (default: 1 second)</dd> 
<dt><b>--display</b>=<i>DISPLAY</i></dt> 
<dd>X display to use</dd> 
<dt><b>-h</b>, <b>--height</b>=<i>PIXEL</i></dt> 
<dd>Height of recording rectangle</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-w</b>, <b>--width</b>=<i>PIXEL</i></dt> 
<dd>Width of recording rectangle</dd> 
<dt><b>-x</b>, <b>--x</b>=<i>PIXEL</i></dt> 
<dd>X coordinate of rectangle to record</dd> 
<dt><b>-y</b>, <b>--y</b>=<i>PIXEL</i></dt> 
<dd>Y coordinate of rectangle to record</dd>
</dl> <h3>Help Options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show help options</dd> 
<dt><b>--help-all</b></dt> 
<dd>Show all help options</dd> 
<dt><b>--help-gtk</b></dt> 
<dd>Show GTK+ Options</dd>
</dl> <h2>OUTPUT FILE</h2>
<p>After <b>byzanz-record</b> is finished, the recording is written to FILENAME. The format is determined by the filename extension. The following formats are supported:</p>
<dl> 
<dt><b>byzanz</b></dt> 
<dd>Record to Byzanz' internal debugging format. This is useful for benchmarking Byzanz or if you want to convert the recording to multiple formats later. You can use <b>byzanz-playback</b>(1) to convert the file.</dd> 
<dt><b>flv</b></dt> 
<dd>Record to a Flash Screen video. This recording method is lossless. Use it if you want to postprocess the file in other applications.</dd> 
<dt><b>gif</b></dt> 
<dd>Record to an animated GIF image. Use this if you want to record a mostly static screen with a limited amount of colors, such as using a file manager or an office application. This is the default and will be used if an unrecognized extension is used.</dd> 
<dt><b>ogg</b>, <b>ogv</b></dt> 
<dd>Record to an Ogg Theora video. This format supports audio. Use this if you want to record dynamic contents, such as video playback.</dd> 
<dt><b>webm</b></dt> 
<dd>Record to a WebM video. This format consists of VP8 video and Vorbis audio streams. Use this if you want to record dynamic contents, e.g. for a HTML5 video.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>byzanz-playback</b>(1)</p> <h2>AUTHOR</h2>
<p>Byzanz was written by Benjamin Otte &lt;otte@gnome.org&gt;.</p>
<p>This manual page was last updated for version 0.2.1.</p>
