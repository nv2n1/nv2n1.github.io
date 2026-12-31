---

title: "fluidsynth(1)"
name: "fluidsynth"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fluidsynth/"
description: "FluidSynth – a SoundFont synthesizer"
---

<p>FluidSynth – a SoundFont synthesizer</p> <h2>SYNOPSIS</h2>
<pre><code>fluidsynth [options] [ SoundFonts ] [ midifiles ]</code></pre><h2>DESCRIPTION</h2>
<p><b>FluidSynth</b> is a real-time MIDI synthesizer based on the SoundFont(R) 2 specifications. It can be used to render MIDI input or MIDI files to audio. The MIDI events are read from a MIDI device. The sound is rendered in real-time to the sound output device.</p>
<p>The easiest way to start the synthesizer is to give it a SoundFont on the command line: 'fluidsynth soundfont.sf2'. fluidsynth will load the SoundFont and read MIDI events from the default MIDI device using the default MIDI driver. Once FluidSynth is running, it reads commands from the stdin. There are commands to send MIDI events manually, to load or unload SoundFonts, and so forth. All the available commands are discussed below.</p>
<p>FluidSynth can also be used to play a list of MIDI files. Simply run FluidSynth with the SoundFont and the list of MIDI files to play. In this case you might not want to open the MIDI device to read external events. Use the -n option to deactivate MIDI input. If you also want to deactivate the use of the shell, start FluidSynth with the -i option: 'fluidsynth -ni soundfont.sf2 midifile1.mid midifile2.mid'.</p>
<p>Run fluidsynth with the --help option to check for changes in the list of options.</p> <h2>OPTIONS</h2>
<p><b>fluidsynth</b> accepts the following options:</p>

<dl> 
<dt><b>-a, --audio-driver=[label]</b></dt> 
<dd>The audio driver to use. &quot;-a help&quot; to list valid options</dd> 
<dt><b>-b, --bank-offset=[num]</b></dt> 
<dd>A positional flag that specifies the bank-offset for any Soundfonts following that flag. Can be specified multiple times.</dd> 
<dt><b>-c, --audio-bufcount=[count]</b></dt> 
<dd>Number of audio buffers</dd> 
<dt><b>-C, --chorus</b></dt> 
<dd>Turn the chorus on or off [0|1|yes|no, default = on]</dd> 
<dt><b>-d, --dump</b></dt> 
<dd>Dump incoming and outgoing MIDI events to stdout</dd> 
<dt><b>-E, --audio-file-endian</b></dt> 
<dd>Audio file endian for fast rendering or aufile driver (&quot;-E help&quot; for list)</dd> 
<dt><b>-f, --load-config</b></dt> 
<dd>Load command configuration file (shell commands)</dd> 
<dt><b>-F, --fast-render=[file]</b></dt> 
<dd>Render MIDI file to raw audio data and store in [file]</dd> 
<dt><b>-g, --gain</b></dt> 
<dd>Set the master gain [0 &lt; gain &lt; 10, default = 0.2]</dd> 
<dt><b>-G, --audio-groups</b></dt> 
<dd>Defines the number of LADSPA audio nodes</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print out this help summary</dd> 
<dt><b>-i, --no-shell</b></dt> 
<dd>Don't read commands from the shell [default = yes]</dd> 
<dt><b>-j, --connect-jack-outputs</b></dt> 
<dd>Attempt to connect the jack outputs to the physical ports</dd> 
<dt><b>-K, --midi-channels=[num]</b></dt> 
<dd>The number of midi channels [default = 16]</dd> 
<dt><b>-L, --audio-channels=[num]</b></dt> 
<dd>The number of stereo audio channels [default = 1]</dd> 
<dt><b>-m, --midi-driver=[label]</b></dt> 
<dd>The name of the midi driver to use. &quot;-m help&quot; to list valid options.</dd> 
<dt><b>-n, --no-midi-in</b></dt> 
<dd>Don't create a midi driver to read MIDI input events [default = yes]</dd> 
<dt><b>-o</b></dt> 
<dd>Define a setting, -o name=value (&quot;-o help&quot; to dump current values)</dd> 
<dt><b>-O, --audio-file-format</b></dt> 
<dd>Audio file format for fast rendering or aufile driver (&quot;-O help&quot; for list)</dd> 
<dt><b>-p, --portname=[label]</b></dt> 
<dd>Set MIDI port name (alsa_seq, coremidi drivers)</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Do not print welcome message or other informational output</dd> 
<dt><b>-r, --sample-rate</b></dt> 
<dd>Set the sample rate</dd> 
<dt><b>-R, --reverb</b></dt> 
<dd>Turn the reverb on or off [0|1|yes|no, default = on]</dd> 
<dt><b>-s, --server</b></dt> 
<dd>Start FluidSynth as a server process</dd> 
<dt><b>-T, --audio-file-type</b></dt> 
<dd>Audio file type for fast rendering or aufile driver (&quot;-T help&quot; for list)</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Print out verbose messages about midi events (synth.verbose=1) as well as other debug messages</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version of program</dd> 
<dt><b>-z, --audio-bufsize=[size]</b></dt> 
<dd>Size of each audio buffer  </dd>
</dl> <h2>SETTINGS</h2>
<p>The settings to be specified with -o are documented in the fluidsettings.xml hopefully shipped with this distribution or online at https://www.fluidsynth.org/wiki/settings/ . We recommend viewing this file in a webbrowser, favourably Firefox.</p>
 <h2>SHELL COMMANDS</h2>
<dl> 
<dt><b>GENERAL</b></dt> 
 
<dt><b>help</b></dt> 
<dd>Prints out list of help topics (type &quot;help &lt;topic&gt;&quot; to view details on available commands)</dd> 
<dt><b>quit</b></dt> 
<dd>Quit the synthesizer</dd> 
<dt><b>SOUNDFONTS</b></dt> 
 
<dt><b>load filename [reset] [bankofs]</b></dt> 
<dd>Load a SoundFont onto the SoundFont stack. If reset is 1 (which is the implicit default), all currently in-use SoundFont presets will be re-evaluated with the newly loaded SoundFont taken into account. Optionally, you can specify a non-zero bank offset for the new SoundFont. For example the command load soundfont.sf2 0 10 will load the soundfont.sf2 with a bank offset of 10 without re-evaluating the presets.</dd> 
<dt><b>unload number</b></dt> 
<dd>Unload a SoundFont. The number is the index of the SoundFont on the stack.</dd> 
<dt><b>fonts</b></dt> 
<dd>Lists the current SoundFonts on the stack</dd> 
<dt><b>inst number</b></dt> 
<dd>Print out the available instruments for the SoundFont.</dd> 
<dt><b>MIDI MESSAGES</b></dt> 
 
<dt><b>noteon channel key velocity</b></dt> 
<dd>Send a note-on event</dd> 
<dt><b>noteoff channel key</b></dt> 
<dd>Send a note-off event</dd> 
<dt><b>cc channel ctrl value</b></dt> 
<dd>Send a control change event</dd> 
<dt><b>prog chan num</b></dt> 
<dd>Send program-change message</dd> 
<dt><b>select chan sfont bank prog</b></dt> 
<dd>Combination of bank-select and program-change</dd> 
<dt><b>channels</b></dt> 
<dd>Print out the presets of all channels.</dd> 
<dt><b>AUDIO SYNTHESIS</b></dt> 
 
<dt><b>gain value</b></dt> 
<dd>Set the master gain (0 &lt; gain &lt; 5)</dd> 
<dt><b>interp num</b></dt> 
<dd>Choose interpolation method for all channels</dd> 
<dt><b>interpc chan num</b></dt> 
<dd>Choose interpolation method for one channel</dd> 
<dt><b>REVERB</b></dt> 
 
<dt><b>set synth.reverb.active [0|1]</b></dt> 
<dd>Turn the reverb on or off</dd> 
<dt><b>set synth.reverb.engine</b></dt> 
<dd>Select reverb engine. Engine selection applies at synth creation.</dd> 
<dt><b>set synth.reverb.room-size num</b></dt> 
<dd>Change reverb room size</dd> 
<dt><b>set synth.reverb.damp num</b></dt> 
<dd>Change reverb damping</dd> 
<dt><b>set synth.reverb.width num</b></dt> 
<dd>Change reverb width</dd> 
<dt><b>set synth.reverb.level num</b></dt> 
<dd>Change reverb level</dd> 
<dt><b>CHORUS</b></dt> 
 
<dt><b>set synth.chorus.active [0|1]</b></dt> 
<dd>Turn the chorus on or off</dd> 
<dt><b>set synth.chorus.nr n</b></dt> 
<dd>Use n delay lines (default 3)</dd> 
<dt><b>set synth.chorus.level num</b></dt> 
<dd>Set output level of each chorus line to num</dd> 
<dt><b>set synth.chorus.speed num</b></dt> 
<dd>Set mod speed of chorus to num (Hz)</dd> 
<dt><b>set synth.chorus.depth num</b></dt> 
<dd>Set chorus modulation depth to num (ms)</dd> 
<dt><b>MIDI ROUTER</b></dt> 
 
<dt><b>router_default</b></dt> 
<dd>Reloads the default MIDI routing rules (input channels are mapped 1:1 to the synth)</dd> 
<dt><b>router_clear</b></dt> 
<dd>Deletes all MIDI routing rules.</dd> 
<dt><b>router_begin [note|cc|prog|pbend|cpress|kpress]</b></dt> 
<dd>Starts a new routing rule for events of the given type</dd> 
<dt><b>router_chan min max mul add</b></dt> 
<dd>Limits the rule for events on min &lt;= chan &lt;= max. If the channel falls into the window, it is multiplied by 'mul', then 'add' is added.</dd> 
<dt><b>router_par1 min max mul add</b></dt> 
<dd>Limits parameter 1 (for example note number in a note events). Similar to router_chan.</dd> 
<dt><b>router_par2 min max mul add</b></dt> 
<dd>Limits parameter 2 (for example velocity in a note event). Similar to router_chan</dd> 
<dt><b>router_end</b></dt> 
<dd>Finishes the current rule and adds it to the router.</dd> 
<dt><b>Router examples</b></dt> 
 
<dt>router_clear</dt> 
 
<dt>router_begin note</dt> 
 
<dt>router_chan 0 7 0 15</dt> 
 
<dt>router_end</dt> 
<dd>Will accept only note events from the lower 8 MIDI channels. Regardless of the channel, the synthesizer plays the note on ch 15 (synthchannel=midichannel*0+15)</dd> 
<dt>router_begin cc</dt> 
 
<dt>router_chan 0 7 0 15</dt> 
 
<dt>router_par1 1 1 0 64</dt> 
 
<dt>router_add</dt> 
<dd>Configures the modulation wheel to act as sustain pedal (transforms CC 1 to CC 64 on the lower 8 MIDI channels, routes to ch 15)  </dd>
</dl> <h2>AUTHORS</h2>
<p>Peter Hanappe &lt;hanappe@fluid-synth.org&gt; <br/> Markus Nentwig &lt;nentwig@users.sourceforge.net&gt; <br/> Antoine Schmitt &lt;as@gratin.org&gt; <br/> Josh Green &lt;jgreen@users.sourceforge.net&gt; <br/> Stephane Letz &lt;letz@grame.fr&gt; <br/> Tom Moebert &lt;tom[d0t]mbrt[ÄT]gmail[d0t]com&gt;</p>
<p>Please check the AUTHORS and THANKS files for all credits</p> <h2>DISCLAIMER</h2>
<p>SoundFont(R) is a registered trademark of E-mu Systems, Inc.</p>
