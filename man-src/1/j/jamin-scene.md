---
title: "jamin-scene(1)"
name: "jamin-scene"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jamin-scene/"
description: "jamin – JACK Audio Mastering interface"
---

<p>jamin – JACK Audio Mastering interface</p>
 <h2>SYNOPSIS</h2>
<p>jamin [ options ] [ inport1 inport2 [ outport1 outport2 ]]</p><p>jamin-scene &lt;scene-num&gt;</p><h2>DESCRIPTION</h2>
<p>The <b>jamin</b> command invokes JAMin, the JACK Audio Mastering interface which is based on the JACK Audio Connection Kit, &lt;<b>http://jackit.sourceforge.net</b>&gt;.</p>
<p>JAMin is designed for professional stereo audio mastering. It provides of a number of tools: a 1024-band hand-drawn EQ with parametric controls, a 31-band graphic EQ, 3-band compressor, 3-band stereo width control, lookahead limiter, boost, and other features.</p>
<p>For the latest JAMin information, see &lt;<b>http://jamin.sourceforge.net</b>&gt;.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>filename</i></dt> 
<dd>Load session file <i>filename</i> on startup. If no session file is specified, JAMin loads &quot;~/.jamin/default.jam&quot; if that exists, or else uses some system-provided default settings.</dd> 
<dt><b>-h</b></dt> 
<dd>Print a brief usage message describing the main <b>jamin</b> options, including some developer options not intended for normal users.</dd> 
<dt><b>-j</b> <i>servername</i></dt> 
<dd>Connect to JACK server <i>servername</i>. Otherwise, use the default server.</dd> 
<dt><b>-n</b> <i>clientname</i></dt> 
<dd>Set JACK <i>clientname</i> used to identify input and output ports. Otherwise, use &quot;jamin&quot;.</dd> 
<dt><b>-s</b> <i>frequency</i></dt> 
<dd>Set the spectrum update frequency (per second). The range is 1 to 10 with 10 as the default. Set to 0 to disable spectrum update.</dd> 
<dt><b>-c</b> <i>time</i></dt> 
<dd>Set the crossfade time in seconds. The range is 0.0 to 2.0 with 1.0 as the default. WARNING: fast crossfade times in combination with large jack buffer sizes may introduce zipper noise to some signals (especially sustained sounds in the bass range).</dd> 
<dt><b>-p</b></dt> 
<dd>Don't automatically connect any JACK output ports. <p>Without this option, JAMin will connect to <i>outport1</i> and <i>outport2</i> if they were explicitly listed on the command line. If not, it connects to the first two physical output ports with the string &quot;:playback&quot; in their names.</p> </dd> 
<dt><b>-i</b></dt> 
<dd>Use IIR type crossover instead of the default FFT type crossover. The IIR crossover is less CPU intensive but the FFT crossover will give better results (YMMV).</dd> 
<dt><b>-l</b></dt> 
<dd>Set to 0 to use Steve Harris' fast-lookahead-limiter or 1 for Sampo Savolainen's foo-limiter. At this time there is a problem with the foo-limiter if you push the input too hard.</dd> 
<dt><b>-r</b></dt> 
<dd>Load GTK resource information from an example JAMin resource file. If the <b>-r</b> option is not specified, look for a user-defined resource file in <b>~/.jamin/jamin_ui</b>. Otherwise, use the system-wide GTK settings.</dd> 
<dt><b>-v</b></dt> 
<dd>Print verbose output. Use <b>-vv</b> or <b>-vvv</b> for more detail.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version and copyright information, then quit.  </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.jamin</b></dt> 
<dd>Directory containing per-user JAMin data. Created automatically if it does not already exist.</dd> 
<dt><b>~/.jamin/jamin_ui</b></dt> 
<dd>Default resource file for GTK user interface customization, used when the <b>-r</b> command option is not specified. JAMin provides a default resource file in ${prefix}/share/jamin/examples/jamin_ui. To customize that file, copy it to ~/.jamin/jamin_ui and make changes.</dd> 
<dt><b>~/.jamin/*.jam</b></dt> 
<dd>Normal location for user-defined session files. They can be stored elsewhere, if desired.</dd> 
<dt><b>~/.jamin/default.jam</b></dt> 
<dd>If this session file exists, it is loaded by default on startup, except when overridden by the <b>-f</b> option.  </dd>
</dl> <h2>IPC</h2>
<p>If JAMin has been built with OSC support enabled it responds to UDP OSC messages on port 4444.</p>
<p>Messages to /jamin/scene with a numerical argument cause the scene number to change. A commaind line tool (<b>jamin-scene</b>) and LADSPA Plugin (<b>jamin_cont</b>, ID:1912) are provided for remote scene changes.</p>
 <h2>EXAMPLES</h2>
<p>Since <b>jamin</b> is not a standalone program we generally need other programs to provide input audio and receive the mastered output. This example uses <b>alsaplayer</b> with output going to the first two ALSA playback ports:</p>

<dl> 
 
<dd><b>jackd -R -d alsa -p 2048 -r 44100 &amp;</b> <br/> <b>alsaplayer -o jack -s src -d noconnect song.wav &amp;</b> <br/> <b>jamin src:out_1 src:out_2</b>  </dd>
</dl>
<p>That was the brute force method. It is much easier to have <b>qjackctl</b> start the JACK server and handle its connections. After the server is running, start <b>jackplayer</b> and <b>jamin</b>. The &quot;transport&quot; option tells <b>jackplayer</b> (an <b>alsaplayer</b> alias) to start and stop under JACK transport control.</p>

<dl> 
 
<dd><b>qjackctl &amp;</b> <br/> <b>jackplayer -d noconnect/transport song.wav &amp;</b> <br/> <b>jamin</b></dd>
</dl>
<p>Any JACK-aware player such as <b>rezound</b>, <b>ecasound</b> or <b>ecamegapedal</b> can be used, instead.</p>

<p>A more advanced technique uses <b>ardour</b> for both the source and destination. In <b>ardour</b>, run all of your track outputs into a stereo bus, connect its output ports to JAMin, then run the JAMin outputs back into a record-enabled stereo track. This allows mixing and mastering at the same time. If JAMin is already running when <b>ardour</b> reopens the session, it will automatically reconnect all these ports.</p>

<dl> 
 
<dd><b>qjackctl &amp;</b> <br/> <b>jamin &amp;</b> <br/> <b>ardour</b>  </dd>
</dl> <h2>SEE ALSO:</h2>
<p><b>&lt;<b>http://jamin.sourceforge.net</b>&gt;</b> <br/> <b>&lt;<b>http://www.alsa-project.org</b>&gt;</b> <br/> <b>&lt;<b>http://jackaudio.org</b>&gt;</b> <br/> <b>&lt;<b>http://qjackctl.sourceforge.net</b>&gt;</b> <br/> <b>&lt;<b>http://www.suse.de/~mana/jack.html</b>&gt;</b> <br/> <b>&lt;<b>http://alsaplayer.sourceforge.net</b>&gt;</b> <br/> <b>&lt;<b>http://www.ardour.org</b>&gt;</b> <br/> <b>&lt;<b>http://rezound.sourceforge.net</b>&gt;</b> <br/> <b><a href="/docs/linux/man/1-jackd/">jackd</a>(1)</b> <br/> <b>alsaplayer(1)</b> <br/> <b><a href="/docs/linux/man/1-ardour/">ardour</a>(1)</b></p> <h2>BUGS</h2>
<p>Please send bug reports to &lt;<b>jamin-devel@lists.sourceforge.net</b>&gt;.</p> <h2>AUTHORS</h2>
<p>Steve Harris is the principal JAMin author and team leader. Other developers include: Jan Depner, Jack O'Quin, Ron Parker, Emmanuel Saracco, and Patrick Shirkey. Alexandre Prokoudine and Yuri N. Sedunov developed the translation infrastructure. Alexandre also translated JAMin into Russian and is our (really good) web engineer.</p>
