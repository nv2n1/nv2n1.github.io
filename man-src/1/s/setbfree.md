---
title: "setBfree(1)"
name: "setbfree"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setbfree/"
description: "setBfree – DSP tonewheel organ"
---

<p>setBfree – DSP tonewheel organ</p> <h2>SYNOPSIS</h2>
<pre><code>setBfree [ OPTIONS ] [ property=value ... ]</code></pre><h2>DESCRIPTION</h2>
<p>setBfree - DSP tonewheel organ</p>
<p>setBfree is a MIDI-controlled, software synthesizer designed to imitate the sound and properties of the electromechanical organs and sound modification devices that brought world-wide fame to the names and products of Laurens Hammond and Don Leslie.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> &lt;filename&gt;, <b>--config</b> &lt;filename&gt;</dt> 
<dd>Load alternate config file over default</dd> 
<dt><b>-C</b>, <b>--noconfig</b></dt> 
<dd>Do not read the default configuration file the equivalent built-in defaults are still set</dd> 
<dt><b>-d</b>, <b>--dumpcc</b></dt> 
<dd>Print a list of MIDI-CC mappings on startup</dd> 
<dt><b>-D</b>, <b>--noCC</b></dt> 
<dd>do not load default CC map on startup</dd> 
<dt><b>-h</b></dt> 
<dd>Print short help text</dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Print complete help text with parameter list</dd> 
<dt><b>-l</b> &lt;pgm&gt;</dt> 
<dd>Load a MIDI program-preset at startup (may override previous settings given with <b>-r</b>, <b>-U</b>,..)</dd> 
<dt><b>-M</b> &lt;filename&gt;, <b>--midnam</b> &lt;filename&gt;</dt> 
<dd>export current controller mapping to .midnam file</dd> 
<dt><b>-p</b> &lt;filename&gt;, <b>--program</b> &lt;filename&gt;</dt> 
<dd>Load alternate program file over default</dd> 
<dt><b>-P</b>, <b>--noprogram</b></dt> 
<dd>Do not read the default program file the built-in programs are cleared as well</dd> 
<dt><b>-r</b>, <b>--randomize</b></dt> 
<dd>Randomize initial preset (whacky but true)</dd> 
<dt><b>-U</b>, <b>--upper</b> &lt;drawbar settings&gt;</dt> 
<dd>Specify initial drawbar settings, for the upper manual as 9 digits. e.g. 808000000</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information</dd>
</dl> <h3>General Information:</h3>
<dl> 
 
<dd>The configuration consists of two parts: program (pgm) and config (cfg).</dd> 
 
<dd>The static configuration of the properties of the instrument is defined in a .cfg file. There is no need to specify a config-file, as all configurable parameters have built-in default values. They can be overridden on startup using 'property=value' pairs or by loading a specific .cfg file. As the name /static/ implies, the properties can only be set on application start. Yet many of the properties merely define the initial value of settings which can later be modified during playback. The ones which can be dynamically modified are marked with an asterisk (*)</dd> 
 
<dd>Properties are modified by sending MIDI Control-Commands (CC) to the synth. The mapping of CCs to function can be modified by setting the &quot;midi.controller.{upper|lower|pedal}.&lt;CC&gt;=&lt;function&gt;&quot; property. Function-names are equivalent to property-names. e.g. &quot;midi.controller.upper.22=overdrive.outputgain&quot; assigns the overdrive-gain to MIDI-CC 22 on MIDI-channel 1 (upper) (Note: each function can assigned only once, however MIDI-CC can be re-used and trigger multiple function at the same time.)</dd> 
 
<dd>The program basically defines 'shortcuts'. Loading a program is usually equivalent to sending a series of CC. Programs are commonly used to define instruments (e.g. draw-bar settings to mimic a flute) or provide scalepoints (e.g. reverb=64). There are a few special commands which are only available by recalling a program (randomize settings, split-manuals, enable overdrive).</dd> 
 
<dd>Programs are defined in a .pgm file and are fixed after starting the application. They are activated by sending MIDI-program-change messages (also known as 'presets') MIDI-banks are ignored. So at most 127 programs can be specified.</dd> 
 
<dd>At startup 'default.cfg' and 'default.pgm' in $XDG_CONFIG_HOME/setBfree/ (default: $HOME/.config/setBfree/) are are evaluated if the files exist, unless '--noconfig' or '--noprogram' options are given. An additional config or program file can be loaded using the '-c' and '-p' option respectively.</dd> 
 
<dd>Example config: &quot;/usr/share/setBfree/cfg/default.cfg&quot;</dd> 
 
<dd>Example program: &quot;/usr/share/setBfree/pgm/default.pgm&quot;</dd>
</dl> <h3>Instrument Properties:</h3>
<dl> 
 
<dd>Below is a list of available property-value pairs and their default values. The default value is omitted &quot;(-)&quot; for properties which contain an array of values.</dd> 
 
<dd>The type identifiers are: 'S': text-string, 'I': integer, 'F': float, 'D': double-precision float.</dd> 
 
<dd>Properties marked with an asterisk (*), are available as MIDI CC functions. When used as CC, the values 0-127 (MIDI data) is mapped to a range of values appropriate to the function. In config-files or on the command-line you must you the type as specified e.g. &quot;osc.temperament=gear60 osc.wiring-crosstalk=0.2&quot;</dd>
</dl> <h3>Parameters for 'Main':</h3>
<dl> 
<dt>midi.driver</dt> 
<dd>S (&quot;jack&quot;)</dd>
<dd>The midi driver to use, 'jack' or 'alsa'</dd></dl>
<dl> 
<dt>midi.port</dt> 
<dd>S (&quot;&quot;)</dd>
<dd>The midi port(s) to auto-connect to. With alsa it's a single port-name or number, jack accepts regular expressions.</dd></dl>
<dl> 
<dt>jack.connect</dt> 
<dd>S (&quot;system:playback_&quot;)</dd>
<dd>Auto connect both audio-ports to a given regular-expression. This setting is ignored if either of jack.out.{left|right} is specified.</dd></dl>
<dl> 
<dt>jack.out.left</dt> 
<dd>S (&quot;&quot;)</dd>
<dd>Connect left-output to this jack-port (exact name)</dd></dl>
<dl> 
<dt>jack.out.right</dt> 
<dd>S (&quot;&quot;)</dd>
<dd>Connect right-output to this jack-port (exact name)</dd></dl> <h3>Parameters for 'MIDI Parser':</h3>
<dl> 
<dt>midi.upper.channel</dt> 
<dd>I (1)</dd>
<dd>The MIDI channel to use for the upper-manual. range: [1..16]</dd></dl>
<dl> 
<dt>midi.lower.channel</dt> 
<dd>I (2)</dd>
<dd>The MIDI channel to use for the lower manual. range: [1..16]</dd></dl>
<dl> 
<dt>midi.pedals.channel</dt> 
<dd>I (3)</dd>
<dd>The MIDI channel to use for the pedals. range: [1..16]</dd></dl>
<dl> 
<dt>midi.controller.reset</dt> 
<dd>I (&quot;-&quot;)</dd>
<dd>Clear existing CC mapping for all controllers (if non-zero argument is given). See also <b>-D</b> option.</dd></dl>
<dl> 
<dt>midi.controller.upper.&lt;cc&gt;</dt> 
<dd>S (&quot;-&quot;)</dd>
<dd>Specify a function-name to bind to the given MIDI control-command. &lt;cc&gt; is an integer 0..127. Defaults are in midiPrimeControllerMapping() and can be listed using the '-d' commandline option. See general information.</dd></dl>
<dl> 
<dt>midi.controller.lower.&lt;cc&gt;</dt> 
<dd>S (&quot;-&quot;)</dd>
<dd>see midi.controller.upper</dd></dl>
<dl> 
<dt>midi.controller.pedals.&lt;cc&gt;</dt> 
<dd>S (&quot;-&quot;)</dd>
<dd>see midi.controller.upper</dd></dl>
<dl> 
<dt>midi.transpose</dt> 
<dd>I (0)</dd>
<dd>Global transpose (noteshift) in semitones.</dd></dl>
<dl> 
<dt>midi.upper.transpose</dt> 
<dd>I (0)</dd>
<dd>Shift/transpose MIDI-notes on upper-manual</dd></dl>
<dl> 
<dt>midi.lower.transpose</dt> 
<dd>I (0)</dd>
<dd>Shift/transpose MIDI-notes on lower-manual</dd></dl>
<dl> 
<dt>midi.pedals.transpose</dt> 
<dd>I (0)</dd>
<dd>Shift/transpose MIDI-notes on pedals</dd></dl>
<dl> 
<dt>midi.upper.transpose.split</dt> 
<dd>I (0)</dd>
<dd>Noteshift for upper manual in split mode</dd></dl>
<dl> 
<dt>midi.lower.transpose.split</dt> 
<dd>I (0)</dd>
<dd>Noteshift for lower manual in split mode</dd></dl>
<dl> 
<dt>midi.pedals.transpose.split</dt> 
<dd>I (0)</dd>
<dd>Noteshift for lower manual in split mode</dd></dl> <h3>Parameters for 'MIDI Program Parser':</h3>
<dl> 
<dt>pgm.controller.offset</dt> 
<dd>I (1)</dd>
<dd>Compensate for MIDI controllers that number the programs from 1 to 128. Internally we use 0-127, as does MIDI. range: [0,1]</dd></dl> <h3>Parameters for 'Tone Generator':</h3>
<dl> 
<dt>osc.tuning</dt> 
<dd>D (440.0)</dd>
<dd>Base tuning of the organ.</dd></dl>
<dl> 
<dt>osc.temperament</dt> 
<dd>S (&quot;gear60&quot;)</dd>
<dd>Tuning temperament, gear-ratios/motor-speed. One of: &quot;equal&quot;, &quot;gear60&quot;, &quot;gear50&quot;</dd></dl>
<dl> 
<dt>osc.x-precision</dt> 
<dd>D (0.001)</dd>
<dd>Wave precision. Maximum allowed error when calculating wave buffer-length for a given frequency (ideal #of samples - discrete #of samples)</dd></dl>
<dl> 
<dt>osc.perc.fast</dt> 
<dd>D (1.0)</dd>
<dd>Fast percussion decay time</dd></dl>
<dl> 
<dt>osc.perc.slow</dt> 
<dd>D (4.0)</dd>
<dd>Slow percussion decay time</dd></dl>
<dl> 
<dt>osc.perc.normal</dt> 
<dd>D (1.0)</dd>
<dd>Percussion starting gain of the envelope for normal volume.</dd></dl>
<dl> 
<dt>osc.perc.soft</dt> 
<dd>D (0.5012)</dd>
<dd>Percussion starting gain of the envelope for soft volume.</dd></dl>
<dl> 
<dt>osc.perc.gain</dt> 
<dd>D (11.0)</dd>
<dd>Basic volume of the percussion signal, applies to both normal and soft</dd></dl>
<dl> 
<dt>osc.perc.bus.a</dt> 
<dd>I (3)</dd>
<dd>range [0..8]</dd></dl>
<dl> 
<dt>osc.perc.bus.b</dt> 
<dd>I (4)</dd>
<dd>range [0..8]</dd></dl>
<dl> 
<dt>osc.perc.bus.trig</dt> 
<dd>I (8)</dd>
<dd>range [-1..8]</dd></dl>
<dl> 
<dt>osc.eq.macro</dt> 
<dd>S (&quot;chspline&quot;)</dd>
<dd>one of &quot;chspline&quot;, &quot;peak24&quot;, &quot;peak46&quot;</dd></dl>
<dl> 
<dt>osc.eq.p1y</dt> 
<dd>D (1.0)</dd>
<dd>EQ spline parameter</dd></dl>
<dl> 
<dt>osc.eq.r1y</dt> 
<dd>D (0.0)</dd>
<dd>EQ spline parameter</dd></dl>
<dl> 
<dt>osc.eq.p4y</dt> 
<dd>D (1.0)</dd>
<dd>EQ spline parameter</dd></dl>
<dl> 
<dt>osc.eq.r4y</dt> 
<dd>D (0.0)</dd>
<dd>EQ spline parameter</dd></dl>
<dl> 
<dt>osc.eqv.ceiling</dt> 
<dd>D (1.0)</dd>
<dd>Normalize EQ parameters.</dd></dl>
<dl> 
<dt>osc.eqv.&lt;oscnum&gt;</dt> 
<dd>D (-)</dd>
<dd>oscnum=[0..127], value: [0..osc.eqv.ceiling]; default values are calculated depending on selected osc.eq.macro and tone-generator-model.</dd></dl>
<dl> 
<dt>osc.harmonic.&lt;h&gt;</dt> 
<dd>D (-)</dd>
<dd>specify level of given harmonic number.</dd></dl>
<dl> 
<dt>osc.harmonic.w&lt;w&gt;.f&lt;h&gt;</dt> 
<dd>D (-)</dd>
<dd>w: number of wheel [0..91], h: harmonic number</dd></dl>
<dl> 
<dt>osc.terminal.t&lt;t&gt;.w&lt;w&gt;</dt> 
<dd>D (-)</dd>
<dd>t,w: wheel-number [0..91]</dd></dl>
<dl> 
<dt>osc.taper.k&lt;key&gt;.b&lt;bus&gt;.t&lt;wheel&gt;</dt> 
<dd>D (-)</dd>
<dd>customize tapering model. Specify level of [key, drawbar, tonewheel].</dd></dl>
<dl> 
<dt>osc.crosstalk.k&lt;key&gt;</dt> 
<dd>S (-)</dd>
<dd>value colon-separated: &quot;&lt;int:bus&gt;:&lt;int:wheel&gt;:&lt;double:level&gt;&quot;</dd></dl>
<dl> 
<dt>osc.compartment-crosstalk</dt> 
<dd>D (0.01)</dd>
<dd>Crosstalk between tonewheels in the same compartment. The value refers to the amount of rogue signal picked up.</dd></dl>
<dl> 
<dt>osc.transformer-crosstalk</dt> 
<dd>D (0)</dd>
<dd>Crosstalk between transformers on the top of the tg.</dd></dl>
<dl> 
<dt>osc.terminalstrip-crosstalk</dt> 
<dd>D (0.01)</dd>
<dd>Crosstalk between connection on the terminal strip.</dd></dl>
<dl> 
<dt>osc.wiring-crosstalk</dt> 
<dd>D (0.01)</dd>
<dd>Throttle on the crosstalk distribution model for wiring</dd></dl>
<dl> 
<dt>osc.contribution-floor</dt> 
<dd>D (0.0000158)</dd>
<dd>Signals weaker than this are not put on the contribution list</dd></dl>
<dl> 
<dt>osc.contribution-min</dt> 
<dd>D (0)</dd>
<dd>If non-zero, contributing signals have at least this level</dd></dl>
<dl> 
<dt>osc.attack.click.level</dt> 
<dd>D (0.5)</dd>
<dd>Amount of random attenuation applied to a closing bus-oscillator connection.</dd></dl>
<dl> 
<dt>osc.attack.click.maxlength</dt> 
<dd>D (0.6250)</dd>
<dd>The maximum length of a key-click noise burst, 100% corresponds to 128 audio-samples</dd></dl>
<dl> 
<dt>osc.attack.click.minlength</dt> 
<dd>D (0.1250)</dd>
<dd>The minimum length of a key-click noise burst, 100% corresponds to 128 audio-samples</dd></dl>
<dl> 
<dt>osc.release.click.level</dt> 
<dd>D (0.25)</dd>
<dd>Amount of random attenuation applied to an opening bus-oscillator</dd></dl>
<dl> 
<dt>osc.release.model</dt> 
<dd>S (&quot;linear&quot;)</dd>
<dd>Model applied during key-release, one of &quot;click&quot;, &quot;cosine&quot;, &quot;linear&quot;, &quot;shelf&quot;</dd></dl>
<dl> 
<dt>osc.attack.model</dt> 
<dd>S (&quot;click&quot;)</dd>
<dd>Model applied during key-attack; one of &quot;click&quot;, &quot;cosine&quot;, &quot;linear&quot;, &quot;shelf&quot;</dd></dl> <h3>Parameters for 'Vibrato Effect':</h3>
<dl> 
<dt>scanner.hz</dt> 
<dd>D (7.25)</dd>
<dd>Frequency of the vibrato scanner</dd></dl>
<dl> 
<dt>scanner.modulation.v1</dt> 
<dd>D (3.0)</dd>
<dd>Amount of modulation for vibrato/chorus 1 setting</dd></dl>
<dl> 
<dt>scanner.modulation.v2</dt> 
<dd>D (6.0)</dd>
<dd>Amount of modulation for vibrato/chorus 2 setting</dd></dl>
<dl> 
<dt>scanner.modulation.v3</dt> 
<dd>D (9.0)</dd>
<dd>Amount of modulation for vibrato/chorus 3 setting</dd></dl> <h3>Parameters for 'Preamp/Overdrive Effect':</h3>
<dl> 
<dt>overdrive.inputgain</dt> 
<dd>F* (0.3567)</dd>
<dd>This is how much the input signal is scaled as it enters the overdrive effect. The default value is quite hot, but you can of course try it in anyway you like; range [0..1]</dd></dl>
<dl> 
<dt>overdrive.outputgain</dt> 
<dd>F* (0.07873)</dd>
<dd>This is how much the signal is scaled as it leaves the overdrive effect. Essentially this value should be as high as possible without clipping (and you *will* notice when it does - Test with a bass-chord on 88 8888 000 with percussion enabled and full swell, but do turn down the amplifier/headphone volume first!); range [0..1]</dd></dl>
<dl> 
<dt>xov.ctl_biased</dt> 
<dd>F* (0.5347)</dd>
<dd>bias base; range [0..1]</dd></dl>
<dl> 
<dt>xov.ctl_biased_gfb</dt> 
<dd>F* (0.6214)</dd>
<dd>Global [negative] feedback control; range [0..1]</dd></dl>
<dl> 
<dt>overdrive.character</dt> 
<dd>F* (-)</dd>
<dd>Abstraction to set xov.ctl_biased_fb and xov.ctl_biased_fb2</dd></dl>
<dl> 
<dt>xov.ctl_biased_fb</dt> 
<dd>F* (0.5821)</dd>
<dd>This parameter behaves somewhat like an analogue tone control for bass mounted before the overdrive stage. Unity is somewhere around the value 0.6, lesser values takes away bass and lowers the volume while higher values gives more bass and more signal into the overdrive. Must be less than 1.0.</dd></dl>
<dl> 
<dt>xov.ctl_biased_fb2</dt> 
<dd>F* (0.999)</dd>
<dd>The fb2 parameter has the same function as fb1 but controls the signal after the overdrive stage. Together the two parameters are useful in that they can reduce the amount of bass going into the overdrive and then recover it on the other side. Must be less than 1.0.</dd></dl>
<dl> 
<dt>xov.ctl_sagtobias</dt> 
<dd>F* (0.1880)</dd>
<dd>This parameter is part of an attempt to recreate an artefact called 'power sag'. When a power amplifier is under heavy load the voltage drops and alters the operating parameters of the unit, usually towards more and other kinds of distortion. The sagfb parameter controls the rate of recovery from the sag effect when the load is lifted. Must be less than 1.0.</dd></dl> <h3>Parameters for 'Leslie Cabinet Effect':</h3>
<dl> 
<dt>whirl.bypass</dt> 
<dd>I (0)</dd>
<dd>If set to 1, completely bypass the leslie emulation</dd></dl>
<dl> 
<dt>whirl.speed-preset</dt> 
<dd>I (0)</dd>
<dd>Initial horn and drum speed. 0:stopped, 1:slow, 2:fast</dd></dl>
<dl> 
<dt>whirl.horn.slowrpm</dt> 
<dd>D (40.32)</dd>
<dd>Target RPM for slow (aka choral) horn speed</dd></dl>
<dl> 
<dt>whirl.horn.fastrpm</dt> 
<dd>D (423.36)</dd>
<dd>Target RPM for fast (aka tremolo) horn speed</dd></dl>
<dl> 
<dt>whirl.horn.acceleration</dt> 
<dd>D* (0.161)</dd>
<dd>Time required to accelerate the horn (exponential time constant)</dd></dl>
<dl> 
<dt>whirl.horn.deceleration</dt> 
<dd>D* (0.321)</dd>
<dd>Time required to decelerate the horn (exponential time constant)</dd></dl>
<dl> 
<dt>whirl.horn.brakepos</dt> 
<dd>D* (0)</dd>
<dd>Horn stop position. Clockwise position where to stop. (0: free-stop, 1.0:front-center)</dd></dl>
<dl> 
<dt>whirl.drum.slowrpm</dt> 
<dd>D (36.0)</dd>
<dd>Target RPM for slow (aka choral) drum speed.</dd></dl>
<dl> 
<dt>whirl.drum.fastrpm</dt> 
<dd>D (357.3)</dd>
<dd>Target RPM for fast (aka tremolo) drum speed.</dd></dl>
<dl> 
<dt>whirl.drum.acceleration</dt> 
<dd>D* (4.127)</dd>
<dd>Time required to accelerate the drum (exponential time constant)</dd></dl>
<dl> 
<dt>whirl.drum.deceleration</dt> 
<dd>D* (1.371)</dd>
<dd>Time required to decelerate the drum (exponential time constant)</dd></dl>
<dl> 
<dt>whirl.drum.brakepos</dt> 
<dd>D* (0)</dd>
<dd>Drum stop position. Clockwise position where to stop. (0: free-stop, 1.0:front-center)</dd></dl>
<dl> 
<dt>whirl.drum.width</dt> 
<dd>D (0)</dd>
<dd>Drum stereo width (LV2 only) (<b>-1</b>: left mic, 0: stereo, 1: right mic)</dd></dl>
<dl> 
<dt>whirl.horn.width</dt> 
<dd>D (0)</dd>
<dd>Horn stereo width (LV2 only) (<b>-1</b>: left mic, 0: stereo, 1: right mic)</dd></dl>
<dl> 
<dt>whirl.horn.radius</dt> 
<dd>D (19.2)</dd>
<dd>Horn radius in centimeter</dd></dl>
<dl> 
<dt>whirl.drum.radius</dt> 
<dd>D (22.0)</dd>
<dd>Drum radius in centimeter</dd></dl>
<dl> 
<dt>whirl.mic.distance</dt> 
<dd>D (42.0)</dd>
<dd>Distance from mic to origin in centimeters</dd></dl>
<dl> 
<dt>whirl.horn.mic.angle</dt> 
<dd>D (180.0)</dd>
<dd>Horn Stereo Mic angle</dd></dl>
<dl> 
<dt>whirl.horn.offset.z</dt> 
<dd>D (0.0)</dd>
<dd>Offset of horn perpendicular to mic to front, in centimeters</dd></dl>
<dl> 
<dt>whirl.horn.offset.x</dt> 
<dd>D (0.0)</dd>
<dd>Offset of horn towards left mic, in centimeters</dd></dl>
<dl> 
<dt>whirl.horn.level</dt> 
<dd>D (0.7)</dd>
<dd>Horn wet-signal volume</dd></dl>
<dl> 
<dt>whirl.horn.leak</dt> 
<dd>D (0.15)</dd>
<dd>Horn dry-signal signal leakage</dd></dl>
<dl> 
<dt>whirl.drum.filter.type</dt> 
<dd>I* (8)</dd>
<dd>This filter separates the signal to be sent to the drum-speaker. It should be a high-shelf filter with negative gain. Filter type: 0-8. see &quot;Filter types&quot; below.</dd></dl>
<dl> 
<dt>whirl.drum.filter.q</dt> 
<dd>D* (1.6016)</dd>
<dd>Filter Quality, bandwidth</dd></dl>
<dl> 
<dt>whirl.drum.filter.hz</dt> 
<dd>D* (811.9695)</dd>
<dd>Filter frequency.</dd></dl>
<dl> 
<dt>whirl.drum.filter.gain</dt> 
<dd>D* (<b>-38</b>.9291)</dd>
<dd>Filter gain</dd></dl>
<dl> 
<dt>whirl.horn.filter.a.type</dt> 
<dd>I* (0)</dd>
<dd>This is the first of two filters to shape the signal to be sent to the horn-speaker; by default a low-pass filter with negative gain to cut off high frequencies. Filter type: 0-8. see &quot;Filter types&quot; below.</dd></dl>
<dl> 
<dt>whirl.horn.filter.a.hz</dt> 
<dd>D* (4500)</dd>
<dd>Filter frequency</dd></dl>
<dl> 
<dt>whirl.horn.filter.a.q</dt> 
<dd>D* (2.7456)</dd>
<dd>Filter quality, bandwidth</dd></dl>
<dl> 
<dt>whirl.horn.filter.a.gain</dt> 
<dd>D* (<b>-30</b>.0)</dd>
<dd>Filter gain</dd></dl>
<dl> 
<dt>whirl.horn.filter.b.type</dt> 
<dd>I* (7)</dd>
<dd>This is the second of two filters to shape the signal to be sent to the horn-speaker; by default a low-shelf filter with negative gain to remove frequencies which are sent to the drum. Filter type: 0-8. see &quot;Filter types&quot; below.</dd></dl>
<dl> 
<dt>whirl.horn.filter.b.hz</dt> 
<dd>D* (300.0)</dd>
<dd>Filter frequency</dd></dl>
<dl> 
<dt>whirl.horn.filter.b.q</dt> 
<dd>D* (1.0)</dd>
<dd>Filter Quality, bandwidth</dd></dl>
<dl> 
<dt>whirl.horn.filter.b.gain</dt> 
<dd>D* (<b>-30</b>.0)</dd>
<dd>Filter gain</dd></dl> <h3>Parameters for 'Reverb Effect':</h3>
<dl> 
<dt>reverb.wet</dt> 
<dd>D (0.1)</dd>
<dd>Reverb Wet signal level; range [0..1]</dd></dl>
<dl> 
<dt>reverb.dry</dt> 
<dd>D (0.9)</dd>
<dd>Reverb Dry signal level; range [0..1]</dd></dl>
<dl> 
<dt>reverb.inputgain</dt> 
<dd>D (0.1)</dd>
<dd>Reverb Input Gain</dd></dl>
<dl> 
<dt>reverb.outputgain</dt> 
<dd>D (1.0)</dd>
<dd>Reverb Output Gain (modifies dry/wet)</dd></dl>
<dl> 
<dt>reverb.mix</dt> 
<dd>D* (0.1)</dd>
<dd>Reverb Mix (modifies dry/wet).</dd></dl> <h3>Filter Types (for Leslie):</h3>
<dl> 
<dt>0</dt> 
<dd>LPF low-pass</dd> 
<dt>1</dt> 
<dd>HPF high-pass</dd> 
<dt>2</dt> 
<dd>BF0 band-pass 0</dd> 
<dt>3</dt> 
<dd>BF1 band-pass 1</dd> 
<dt>4</dt> 
<dd>NOT notch</dd> 
<dt>5</dt> 
<dd>APF all-pass</dd> 
<dt>6</dt> 
<dd>PEQ peaking eq</dd> 
<dt>7</dt> 
<dd>LSH low shelf</dd> 
<dt>8</dt> 
<dd>HSH high shelf</dd>
</dl>
<p>Note that the gain parameter does not apply to type 0 Low-Pass-Filters.</p> <h3>Additional MIDI Control-Command Functions:</h3>
<dl> 
 
<dd>These properties can not be modified directly, but are meant to be mapped to MIDI-controllers (see &quot;General Information&quot; above) e.g. &quot;midi.controller.upper.70=upper.drawbar16&quot;.</dd>
</dl>
<dl> 
<dt>{upper|lower|pedal}.drawbar&lt;NUM&gt;</dt> 
<dd>I* (-)</dd>
<dd>where &lt;NUM&gt; is one of [16, 513, 8, 4, 223, 2, 135 , 113, 1]. Set MIDI-Controller IDs to adjust given drawbar. <b>--</b> The range is inversely mapped to the position of the drawbar, so that fader-like controllers work in reverse, like real drawbars. Note that the MIDI controller values are quantized into 0 ... 8 to correspond to the nine discrete positions of the original drawbar system: 0:8 (loudest), 1-15:7, 16-31:6, 32-47:5, 48-63:4, 64-79:3, 80-92:2, 96-110:1, 111-127:0(off)</dd></dl>
<dl> 
<dt>rotary.speed-preset</dt> 
<dd>I* (-)</dd>
<dd>set horn and drum speed; 0-stop, 1:slow, 2:fast</dd></dl>
<dl> 
<dt>rotary.speed-toggle</dt> 
<dd>I* (-)</dd>
<dd>toggle rotary.speed-preset between 1/2</dd></dl>
<dl> 
<dt>rotary.speed-select</dt> 
<dd>I* (-)</dd>
<dd>low-level access function 0..8 (3^2 combinations) [stop/slow/fast]^[horn|drum]</dd></dl>
<dl> 
<dt>swellpedal1</dt> 
<dd>D* (0.7)</dd>
<dd>set swell pedal gain</dd></dl>
<dl> 
<dt>swellpedal2</dt> 
<dd>D* (0.7)</dd>
<dd>identical to swellpedal1</dd></dl>
<dl> 
<dt>vibrato.knob</dt> 
<dd>I* (0)</dd>
<dd>&lt;22:vibrato1, &lt;44:chorus1, &lt;66:vibrato2, &lt;88:chorus2, &lt;110vibrato3, &gt;=110:chorus3</dd></dl>
<dl> 
<dt>vibrato.routing</dt> 
<dd>I* (0)</dd>
<dd>&lt;32:off, &lt;64:lower, &lt;96:upper, &gt;=96:both</dd></dl>
<dl> 
<dt>vibrato.upper</dt> 
<dd>I* (0)</dd>
<dd>&lt;64:off, &gt;=64 on</dd></dl>
<dl> 
<dt>vibrato.lower</dt> 
<dd>I* (0)</dd>
<dd>&lt;64:off, &gt;=64 on</dd></dl>
<dl> 
<dt>percussion.enable</dt> 
<dd>I* (0)</dd>
<dd>&lt;16:off, &lt;63:normal, &lt;112:soft, &gt;=112:off</dd></dl>
<dl> 
<dt>percussion.decay</dt> 
<dd>I* (0)</dd>
<dd>&lt;64: fast-decay, &gt;=64 slow decay</dd></dl>
<dl> 
<dt>percussion.harmonic</dt> 
<dd>I* (0)</dd>
<dd>&lt;64: third harmonic, &gt;=64 second harmonic</dd></dl>
<dl> 
<dt>overdrive.enable</dt> 
<dd>I* (0)</dd>
<dd>&lt;64: disable overdrive, &gt;=64 enable overdrive</dd></dl> <h2>EXAMPLES</h2>
<p>setBfree setBfree -p pgm/default.pgm midi.port=&quot;a2j:[AV]&quot; midi.driver=jack setBfree midi.port=129 midi.driver=alsa jack.connect=jack_rack:in_ setBfree jack.out.left=system:playback_7 jack.out.right=system:playback_8 setBfree -U 868000000</p> <h2>REPORTING BUGS</h2>
<p>Report bugs at &lt;http://github.com/pantherb/setBfree/issues&gt;. <br/> Website and manual: &lt;http://setbfree.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2008-2018 Robin Gareus &lt;robin@gareus.org&gt; <br/> Copyright © 2012 Will Panther &lt;pantherb@setbfree.org&gt; <br/> Copyright © 2010 Ken Restivo &lt;ken@restivo.org&gt; <br/> Copyright © 2003-2004 Fredrik Kilander &lt;fk@dsv.su.se&gt;</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
