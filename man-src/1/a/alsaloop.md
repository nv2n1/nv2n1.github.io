---

title: "alsaloop(1)"
name: "alsaloop"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alsaloop/"
description: "alsaloop – command-line PCM loopback"
---

<p>alsaloop – command-line PCM loopback</p> <h2>SYNOPSIS</h2>
<pre><code>alsaloop [-option] [cmd]</code></pre><h2>DESCRIPTION</h2>
<p><b>alsaloop</b> allows create a PCM loopback between a PCM capture device and a PCM playback device.</p>
<p><b>alsaloop</b> supports multiple soundcards, adaptive clock synchronization, adaptive rate resampling using the samplerate library (if available in the system). Also, mixer controls can be redirected from one card to another (for example Master and PCM).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><i>-h</i> | <i>--help</i></dt> 
<dd> <p>Prints the help information.</p>  </dd> 
<dt><i>-g &lt;file&gt;</i> | <i>--config=&lt;file&gt;</i></dt> 
<dd> <p>Use given configuration file. The syntax of this file is simple: one line contains the command line options for one job. The '#' means comment and rest of line is ignored. Example:</p> <p> <br/> # First line - comment, second line - first job <br/> -C hw:1,0 -P hw:0,0 -t 50000 -T 1 <br/> # Third line - comment, fourth line - second job <br/> -C hw:1,1 -P hw:0,1 -t 40000 -T 2</p>  </dd> 
<dt><i>-d</i> | <i>--daemonize</i></dt> 
<dd> <p>Daemonize the main process and use syslog for messages.</p>  </dd> 
<dt><i>-P &lt;device&gt;</i> | <i>--pdevice=&lt;device&gt;</i></dt> 
<dd> <p>Use given playback device.</p>  </dd> 
<dt><i>-C &lt;device&gt;</i> | <i>--cdevice=&lt;device&gt;</i></dt> 
<dd> <p>Use given capture device.</p>  </dd> 
<dt><i>-X &lt;device&gt;</i> | <i>--pctl=&lt;device&gt;</i></dt> 
<dd> <p>Use given CTL device for playback.</p>  </dd> 
<dt><i>-Y &lt;device&gt;</i> | <i>--cctl=&lt;device&gt;</i></dt> 
<dd> <p>Use given CTL device for capture.</p>  </dd> 
<dt><i>-x &lt;ctl_ascii_name&gt;</i> | <i>--prateshift=&lt;ctl_ascii_name&gt;</i></dt> 
<dd> <p>Specify ctl ascii name for playshift sync mode (see the Examples section).</p>  </dd> 
<dt><i>-l &lt;latency&gt;</i> | <i>--latency=&lt;frames&gt;</i></dt> 
<dd> <p>Requested latency in frames.</p>  </dd> 
<dt><i>-t &lt;usec&gt;</i> | <i>--tlatency=&lt;usec&gt;</i></dt> 
<dd> <p>Requested latency in usec (1/1000000sec).</p>  </dd> 
<dt><i>-f &lt;format&gt;</i> | <i>--format=&lt;format&gt;</i></dt> 
<dd> <p>Format specification (usually S16_LE S32_LE). Use -h to list all formats. Default format is S16_LE.</p>  </dd> 
<dt><i>-c &lt;channels&gt;</i> | <i>--channels=&lt;channels&gt;</i></dt> 
<dd> <p>Channel count specification. Default value is 2.</p>  </dd> 
<dt><i>-r &lt;rate&gt;</i> | <i>--rate=&lt;rate&gt;</i></dt> 
<dd> <p>Rate specification. Default value is 48000 (Hz).</p>  </dd> 
<dt><i>-n</i> | <i>--resample</i></dt> 
<dd> <p>Allow rate resampling using alsa-lib.</p>  </dd> 
<dt><i>-A &lt;converter&gt;</i> | <i>--samplerate=&lt;converter&gt;</i></dt> 
<dd> <p>Use libsamplerate and choose a converter:</p> <p> <br/> 0 or sincbest - best quality <br/> 1 or sincmedium - medium quality <br/> 2 or sincfastest - lowest quality <br/> 3 or zerohold - hold zero samples <br/> 4 or linear - worst quality - linear resampling <br/> 5 or auto - choose best method</p>  </dd> 
<dt><i>-B &lt;size&gt;</i> | <i>--buffer=&lt;size&gt;</i></dt> 
<dd> <p>Buffer size in frames.</p>  </dd> 
<dt><i>-E &lt;size&gt;</i> | <i>--period=&lt;size&gt;</i></dt> 
<dd> <p>Period size in frames.</p>  </dd> 
<dt><i>-s &lt;secs&gt;</i> | <i>--seconds=&lt;secs&gt;</i></dt> 
<dd> <p>Duration of loop in seconds.</p>  </dd> 
<dt><i>-b</i> | <i>--nblock</i></dt> 
<dd> <p>Non-block mode (very early process wakeup). Eats more CPU.</p>  </dd> 
<dt><i>-S &lt;mode&gt;</i> | <i>--sync=&lt;mode&gt;</i></dt> 
<dd> <p>Sync mode specification for capture to playback stream: <br/> 0 or none - do not touch the stream <br/> 1 or simple - add or remove samples to keep <br/> both streams synchronized <br/> 2 or captshift - use driver for the capture device <br/> (if supported) to compensate <br/> the rate shift <br/> 3 or playshift - use driver for the playback device <br/> (if supported) to compensate <br/> the rate shift <br/> 4 or samplerate - use samplerate library to do rate resampling <br/> 5 or auto - automatically selects the best method <br/> in this order: captshift, playshift, <br/> samplerate, simple</p>  </dd> 
<dt><i>-T &lt;num&gt;</i> | <i>--thread=&lt;num&gt;</i></dt> 
<dd> <p>Thread number (-1 means create a unique thread). All jobs with same thread numbers are run within one thread.</p>  </dd> 
<dt><i>-m &lt;mixid&gt;</i> | <i>--mixer=&lt;midid&gt;</i></dt> 
<dd> <p>Redirect mixer control from the playback card to the capture card. Format of <i>mixid</i> is SRCID(PLAYBACK)[@DSTID(PLAYBACK)]:</p> <p> <br/> &quot;name='Master Playback Switch'@name='Another Switch'&quot; <br/> &quot;name='PCM Playback Volume'&quot;</p> <p>Known attributes:</p> <p> <br/> name - control ID name <br/> index - control ID index <br/> device - control ID device <br/> subdevice - control ID subdevice <br/> iface - control ID interface <br/> numid - control ID numid</p>  </dd> 
<dt><i>-O &lt;ossmixid&gt;</i> | <i>--ossmixer=&lt;midid&gt;</i></dt> 
<dd> <p>Redirect mixer control from the OSS Mixer emulation layer (capture card) to the ALSA layer (capture card). Format of <i>ossmixid</i> is ALSAID[,INDEX]@OSSID:</p> <p> <br/> &quot;Master@VOLUME&quot; <br/> &quot;PCM,1@ALTPCM&quot;</p> <p>Known OSS attributes:</p> <p> <br/> VOLUME, BASS, TREBLE, SYNTH, PCM, SPEAKER, LINE, MIC, CD, IMIX, ALTPCM, <br/> RECLEV, IGAIN, OGAIN, LINE1, LINE2, LINE3, DIGITAL1, DIGITAL2, DIGITAL3, <br/> PHONEIN, PHONEOUT, VIDEO, RADIO, MONITOR</p>  </dd> 
<dt><i>-v</i> | <i>--verbose</i></dt> 
<dd> <p>Verbose mode. Use multiple times to increase verbosity.</p>   </dd> 
<dt><i>-U</i> | <i>--xrun</i></dt> 
<dd> <p>Verbose xrun profiling.</p>  </dd> 
<dt><i>-W &lt;timeout&gt;</i> | <i>--wake=&lt;timeout&gt;</i></dt> 
<dd> <p>Set process wake timeout.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<pre><b>alsaloop -C hw:0,0 -P hw:1,0 -t 50000</b>
<b>alsaloop -C hw:soundcard,0 -P hw:Loopback,0 -t 50000 -S playshift \</b>
<b>-x iface=PCM,name='PCM Rate Shift 100000',device=1</b></pre> <h2>BUGS</h2>
<p>None known.</p> <h2>AUTHOR</h2>
<p><b>alsaloop</b> is by Jaroslav Kysela &lt;perex@perex.cz&gt;. This document is by Jaroslav Kysela &lt;perex@perex.cz&gt;.</p>
