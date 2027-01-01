---

title: "wildmidi(1)"
name: "wildmidi"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wildmidi/"
description: "wildmidi – example player for libWildMidi"
---

<p>wildmidi – example player for libWildMidi</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>FILES</h2>
<p><b>/etc/wildmidi/wildmidi.cfg</b></p> <h2>SYNOPSIS</h2>
<pre><code>wildmidi [-bhlvwnst] [-c config-file] [-d audiodev] [-m volume-level] [-P playback-output] [-o file] [-f frequency-Hz(MUS)] [-r sample-rate] [-g convert-xmi-type] midifile ...</code></pre><h2>DESCRIPTION</h2>
<p>This is a demonstration program to show the capabilities of libWildMidi.</p>
<p><i>midifile</i> can be a MIDI type file in the HMI, HMP, MIDI, MUS or XMI formats and is processed by libWildMidi and the resulting audio is output by the player.</p>
<p>You can have more than one <i>midifile</i> on the command line and <b>wildmidi</b> will pass them to libWildMidi for processing, one after the other. You can also use wildcards, for example: <b>wildmidi *.mid</b></p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> | <b>--reverb</b></dt> 
<dd>Turns on an 8 point reverb engine that adds depth to the final mix.</dd> 
<dt><b>-c</b> <i>config-file</i> | <b>--config</b> <i>config-file</i></dt> 
<dd>Uses the configuration file stated by <i>config-file</i> instead of /etc/wildmidi/wildmidi.cfg</dd> 
<dt><b>-d</b> <i>audiodev</i> | <b>--device=</b><i>audiodev</i><b></b></dt> 
<dd>Send audio to <i>audiodev</i> instead of the default device. <br/> alsa : defaults to the system &quot;default&quot; <br/> oss : defaults to &quot;/dev/dsp&quot; <br/> netbsd : defaults to &quot;/dev/audio&quot; <br/> Other environments do not support this option.</dd> 
<dt><b>-h</b> | <b>--help</b></dt> 
<dd>Displays command line options.</dd> 
<dt><b>-f</b> | <b>--frequency</b></dt> 
<dd>Use frequency F Hz for playback (MUS).</dd> 
<dt><b>-g</b> | <b>--convert</b></dt> 
<dd>Convert XMI: 0 - No Conversion (default) <br/> 1 - MT32 to GM <br/> 2 - MT32 to GS</dd> 
<dt><b>-l</b> | <b>--log_vol</b></dt> 
<dd>Some MIDI files have been recorded on hardware that uses a volume curve, making them sound really badly mixed on other MIDI devices. Use this option to use volume curves.</dd> 
<dt><b>-m</b> <i>volume-level</i> | <b>--mastervol=</b><i>volume-level</i><b></b></dt> 
<dd>Set the overall volume level to <i>volume-level</i>. The minimum is 0 and the maximum is 127, with the default being 100.</dd> 
<dt><b>-P</b> <i>playback-output</i> | <b>--playback=</b><i>playback-output</i><b></b></dt> 
<dd>Set <i>playback-output</i> as playback output. See <b>--help</b> output for available playbacks.</dd> 
<dt><b>-o</b> <i>file</i> | <b>--wavout=</b><i>file</i><b></b></dt> 
<dd>Records output to a signed 16 bit stereo format <i>wav file</i>. Implies: <b>-P wave</b></dd> 
<dt><b>-r</b> <i>sndrate</i> | <b>--rate=</b><i>sndrate</i><b></b></dt> 
<dd>Set the audio output rate to <i>sndrate</i>. The default rate is 32072.</dd> 
<dt><b>-n</b> | <b>--roundtempo</b></dt> 
<dd>Round tempo to nearest whole number.</dd> 
<dt><b>-s</b> | <b>--skipsilentstart</b></dt> 
<dd>Skips any silence at the start of playback.</dd> 
<dt><b>-v</b> | <b>--version</b></dt> 
<dd>Display version and copyright information.</dd> 
<dt><b>-x</b> | <b>--tomidi</b></dt> 
<dd>Convert a MUS or an XMI file to midi and save to file.</dd>
</dl> <h2>TEST OPTIONS</h2>
<p>These options are not designed for general use. Instead these options are designed to make it easier to listen to specific sound samples.</p>
<p>Note: These options are not displayed by <b>-h</b> | <b>--help</b></p>
<dl> 
<dt><b>-k</b> <i>N</i> | <b>--test_bank=</b><i>N</i><b></b></dt> 
<dd>Set the test bank to <i>N</i>. Range is 0 to 127.</dd> 
<dt><b>-p</b> <i>N</i> | <b>--test_patch=</b><i>N</i><b></b></dt> 
<dd>Set the test patch to <i>N</i>. Range is 0 to 127.</dd> 
<dt><b>-t</b> | <b>--test_midi</b></dt> 
<dd>Plays the built in test midi which plays all 127 notes.</dd>
</dl> <h2>USER INTERFACE</h2>
<p>The player accepts limited user input that allows some interaction while playing midi files.</p>
<dl> 
<dt><b>+</b></dt> 
<dd>Turns the master volume up.</dd> 
<dt><b>-</b></dt> 
<dd>Turns the master volume down.</dd> 
<dt><b>e</b></dt> 
<dd>Turns enhanced resampling on and off.</dd> 
<dt><b>l</b></dt> 
<dd>Turns volume curves on and off.</dd> 
<dt><b>r</b></dt> 
<dd>Turns the final mix reverb on and off.</dd> 
<dt><b>n</b></dt> 
<dd>Play the next midi on the command line.</dd> 
<dt><b>m</b></dt> 
<dd>Save the currently playing file to a midi file. NOTE: This saves to the current directory.</dd> 
<dt><b>p</b></dt> 
<dd>Pause the playback. Note: since the audio is buffered it will stop when the audio buffer is empty.</dd> 
<dt><b>.</b></dt> 
<dd>Seek forward 1 second. Note: Clears active midi events and will only play midi events from after the new position.</dd> 
<dt><b>,</b></dt> 
<dd>Seek backwards 1 second. Note: Clears active midi events and will only play midi events from after the new position.</dd> 
<dt><b>q</b></dt> 
<dd>Quit wildmidi.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2024</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons AttributionShare Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
