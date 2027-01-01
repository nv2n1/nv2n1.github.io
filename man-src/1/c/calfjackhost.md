---

title: "calfjackhost(1)"
name: "calfjackhost"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calfjackhost/"
description: "calfjackhost – JACK wrapper for Calf plugins"
---

<p>calfjackhost – JACK wrapper for Calf plugins</p> <h2>SYNOPSIS</h2>
<pre><code>calfjackhost [options] plugin[:preset] [!] ...</code></pre><h2>DESCRIPTION</h2>
<p>Calf JACK host application provides a way to use Calf plugins directly, without need for any external host application. It also offers best GUI functionality (using GTK+ 2 widget set), as there is no restrictive plugin standard getting in a way between GUI and audio processing code.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c --client</b> <i>name</i></dt> 
<dd>sets JACK client name (the name calfjackhost uses when registering in JACK)</dd> 
<dt><b>-i --input</b> <i>name</i></dt> 
<dd>name prefix for audio inputs</dd> 
<dt><b>-o --output</b> <i>name</i></dt> 
<dd>name prefix for audio outputs</dd> 
<dt><b>-m --midi</b> <i>name</i></dt> 
<dd>name prefix for MIDI inputs</dd> 
<dt><b>-c --connect-midi</b> <i>client:port</i></dt> 
<dd>automatically connect all MIDI ports to <i>client:port</i></dd> 
<dt><b>-M --connect-midi</b> <b>!</b><i>n</i></dt> 
<dd>automatically connect all MIDI ports to <b>system:midi_capture_</b><i>n</i></dd> 
<dt><b>-v --version</b></dt> 
<dd>prints a version string (calf some.version.number)</dd> 
<dt><b>-l --load</b> <i>session</i></dt> 
<dd>Loads the session state from a file</dd> 
<dt><b>-s --state</b> <i>session</i></dt> 
<dd>Loads the session state from a file, if such a file exists</dd> 
<dt><b>-L --list</b></dt> 
<dd>List all available plug-ins</dd> 
<dt><b>-h -? --help</b></dt> 
<dd>prints a help text</dd> 
<dt><b>-t --no-tray</b></dt> 
<dd>disable the tray icon on start</dd>
</dl>
<p>An exclamation mark (!) in place of plugin name means automatic connection. If &quot;!&quot; is placed before the first plugin name, the first plugin has its inputs connected to <b>system:capture_1</b> and <b>system:capture_2</b>. If it's placed between plugin names, those plugins are connected together (first plugin's output is connected to second plugin's input). If it's placed after last plugin name, that plugin's audio outputs are connected to <b>system:playback_1</b> and <b>system:playback_2</b> (first output pair).</p>
<p>Plugin names (should be self-explanatory): <br/> * pulsator (autopanner/tremolo) <br/> * ringmodulator <br/> * tapesimulator <br/> * vinyl <br/> * compdelay (compensation delay) <br/> * reversedelay <br/> * compressor <br/> * sidechaincompressor <br/> * multibandcompressor <br/> * monocompressor <br/> * deesser <br/> * gate <br/> * sidechaingate <br/> * multibandgate <br/> * limiter <br/> * multibandlimiter <br/> * sidechainlimiter <br/> * transientdesigner <br/> * filterclavier (keyboard-controlled tunable filter) <br/> * emphasis <br/> * vocoder <br/> * eq5, eq8, eq12, eq30 <br/> * saturator <br/> * crusher (bit crusher) <br/> * exciter <br/> * bassenhancer <br/> * stereo <br/> * haasenhancer <br/> * multispread <br/> * mono <br/> * xover2, xover3, xover4 (speaker crossovers) <br/> * analyzer (spectrum analyzer / spectrogram plugin) <br/> * flanger <br/> * filter <br/> * reverb <br/> * vintagedelay <br/> * monosynth <br/> * multichorus (chorus effect with multiple voices) <br/> * compressor (Thor Harald Johansen's dynamic compressor) <br/> * organ (polyphonic synthesizer emulating tonewheel or solid state organs) <br/> * rotaryspeaker (not a faithful emulation, not even close)</p>
 <h2>BUGS</h2>
<p>Please send bug reports to &lt;wdev@foltman.com&gt;.</p>
 <h2>EXAMPLES</h2>
<p>To start monosynth with automatic connection to first system audio output, and no automatic MIDI connection, use:</p>
<p> <br/> calfjackhost monosynth !</p>
<p>(! means &quot;connect&quot;, last &quot;!&quot; means &quot;connect to output&quot;)</p>
<p>Other examples:</p>
<p> <br/> calfjackhost monosynth ! vintagedelay ! flanger ! -M 2</p>
<p>(runs monosynth into vintagedelay and vintagedelay into flanger, then to output; connects monosynth's MIDI input to JACK's system:midi_capture_2)</p>
<p> <br/> calfjackhost &quot;monosynth:Fat Bass&quot;</p>
<p>(runs monosynth with a Fat Bass preset into monosynth, does not autoconnect)</p>
<p> <br/> calfjackhost ! reverb !</p>
<p>(takes signal from system:capture_1 and _2, puts it through reverb, and then sends to system:playback_1 and _2)</p>
<p>Note: none of the automatic connection features will work if autoconnection is disabled for session management purposes.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-calf/">calf</a>(7)</p>
