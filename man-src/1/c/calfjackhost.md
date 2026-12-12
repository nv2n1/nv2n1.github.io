---

title: "calfjackhost(1)"
name: "calfjackhost"
section: "1"
letter: "c"
url: "/docs/linux/man/1-calfjackhost/"
description: "calfjackhost – JACK wrapper for Calf plugins"
---

<p> calfjackhost &#8211; JACK wrapper for Calf plugins</p>
<h2>SYNOPSIS</h2>
<p> <code>calfjackhost [</code><i>options</i>] <i>plugin[:preset]</i> [<code>!</code>] &#8230; </p>
<h2>DESCRIPTION</h2>
<p> Calf JACK host application provides a way to use Calf plugins directly, without need for any external host application. It also offers best GUI functionality (using GTK+ 2 widget set), as there is no restrictive plugin standard getting in a way between GUI and audio processing code. </p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--client</code> <i>name</i></dt>
<dd> sets JACK client name (the name calfjackhost uses when registering in JACK)</dd>
<dt><code>--input</code> <i>name</i></dt>
<dd> name prefix for audio inputs</dd>
<dt><code>--output</code> <i>name</i></dt>
<dd> name prefix for audio outputs</dd>
<dt><code>--midi</code> <i>name</i></dt>
<dd> name prefix for MIDI inputs</dd>
<dt><code>--connect-midi</code> <i>client:port</i></dt>
<dd> automatically connect all MIDI ports to <i>client:port</i></dd>
<dt><code>--connect-midi</code> <code>!</code><i>n</i></dt>
<dd> automatically connect all MIDI ports to <code>system:midi_capture_</code><i>n</i></dd>
<dt><code>--version</code></dt>
<dd> prints a version string (calf some.version.number)</dd>
<dt><code>--help</code></dt>
<dd> prints a help text</dd></dl>
<p> An exclamation mark (!) in place of plugin name means automatic connection. If &quot;!&quot; is placed before the first plugin name, the first plugin has its inputs connected to <code>system:capture_1</code> and <code>system:capture_2</code>. If it&#8217;s placed between plugin names, those plugins are connected together (first plugin&#8217;s output is connected to second plugin&#8217;s input). If it&#8217;s placed after last plugin name, that plugin&#8217;s audio outputs are connected to <code>system:playback_1</code> and <code>system:playback_2</code> (first output pair). </p>
<p> Plugin names (should be self-explanatory):<br/>
&nbsp;*&nbsp;flanger<br/>
&nbsp;*&nbsp;filter<br/>
&nbsp;*&nbsp;reverb<br/>
&nbsp;*&nbsp;vintagedelay<br/>
&nbsp;*&nbsp;monosynth<br/>
&nbsp;*&nbsp;multichorus&nbsp;(chorus effect with multiple voices)<br/>
&nbsp;*&nbsp;compressor&nbsp;(Thor Harald Johansen&#8217;s dynamic compressor)<br/>
&nbsp;*&nbsp;organ&nbsp;(polyphonic synthesizer emulating tonewheel or solid state organs)<br/>
&nbsp;*&nbsp;rotaryspeaker&nbsp;(not a faithful emulation, not even close) </p>
<h2>BUGS</h2>
<p> Please send bug reports to &lt;wdev [at] foltman.com&gt;. </p>
<h2>EXAMPLES</h2>
<p> To start monosynth with automatic connection to first system audio output, and no automatic MIDI connection, use: </p>
<p>&nbsp;&nbsp;calfjackhost monosynth&nbsp;! </p>
<p> (! means &quot;connect&quot;, last &quot;!&quot; means &quot;connect to output&quot;) </p>
<p> Other examples: </p>
<p>&nbsp;&nbsp;calfjackhost monosynth&nbsp;!&nbsp;vintagedelay&nbsp;!&nbsp;flanger&nbsp;!&nbsp;-M 2 </p>
<p> (runs monosynth into vintagedelay and vintagedelay into flanger, then to output; connects monosynth&#8217;s MIDI input to JACK&#8217;s system:midi_capture_2) </p>
<p>&nbsp;&nbsp;calfjackhost&nbsp;&quot;monosynth:Fat Bass&quot; </p>
<p> (runs monosynth with a Fat Bass preset into monosynth, does not autoconnect) </p>
<p>&nbsp;&nbsp;calfjackhost&nbsp;!&nbsp;reverb&nbsp;! </p>
<p> (takes signal from system:capture_1 and _2, puts it through reverb, and then sends to system:playback_1 and _2) </p>
<h2>SEE ALSO</h2>
<p> <a href="/docs/linux/man/7-calf/">calf</a>(7) </p>
