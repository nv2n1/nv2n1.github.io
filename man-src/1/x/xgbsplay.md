---
title: "xgbsplay(1)"
name: "xgbsplay"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xgbsplay/"
description: "xgbsplay – X11 frontent to Gameboy sound player"
---

<p>xgbsplay – X11 frontent to Gameboy sound player</p> <h2>SYNOPSIS</h2>
<pre><code>xgbsplay [OPTION]... [--] GBS-FILE [START-AT-SUBSONG [STOP-AFTER-SUBSONG] ]</code></pre><h2>DESCRIPTION</h2>
<p><b>xgbsplay</b> emulates the sound hardware of the Nintendo Gameboy. It is able to play the sounds from a Gameboy module dump (.GBS format) over <i>/dev/dsp</i> and other sound drivers.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-E</b><i> endian</i></dt> 
<dd>Set endianness to <i>endian</i>. Valid values are <b>b</b>, <b>l</b> and <b>n</b> for big, little and native endian respectively.</dd> 
<dt><b>-f</b><i> fadeout-time</i></dt> 
<dd>Set fadeout time to <i>fadeout-time</i> seconds. Instead of cutting the subsong off hard, do a soft fadeout. Default value is 3 seconds.</dd> 
<dt><b>-g</b><i> subsong-gap</i></dt> 
<dd>Set subsong gap to <i>subsong-gap</i> seconds. Before playing the next subsong after the subsong timeout, <i>subsong-gap</i> seconds of silence will be played. Default value is 2 seconds.</dd> 
<dt><b>-h</b></dt> 
<dd>Display short help and exit.</dd> 
<dt><b>-H</b><i> filter</i></dt> 
<dd>Set output high-pass type to <i>filter</i>. Valid values are <b>dmg</b> (Gameboy Classic), <b>cgb</b> (Gameboy Color) and <b>off</b> (no filter). Default value is dmg.</dd> 
<dt><b>-l</b></dt> 
<dd>Set loop mode to <b>range</b> (see <i>LOOP MODES</i> below).</dd> 
<dt><b>-L</b></dt> 
<dd>Set loop mode to <b>single</b> (see <i>LOOP MODES</i> below).</dd> 
<dt><b>-o</b><i> plugin</i></dt> 
<dd>Select sound output plugin <i>plugin</i>. Select <b>list</b> to view a list of all available output plugins. Default value depends on compilation options.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quieter, reduce verbosity. Can be applied multiple times. Default verbosity is 3.</dd> 
<dt><b>-r</b><i> samplerate</i></dt> 
<dd>Set the samplerate to <i>samplerate</i> Hz. Default value is 44100Hz.</dd> 
<dt><b>-R</b><i> refresh-delay</i></dt> 
<dd>Set the refresh delay to <i>refresh-delay</i> milliseconds. Larger values will lower CPU usage, but things as subsong changes, fadeouts and reactions to XEvents will be delayed. Default value is 33 milliseconds.</dd> 
<dt><b>-t</b><i> subsong-timeout</i></dt> 
<dd>Set subsong timeout to <i>subsong-timeout</i> seconds. When a subsong has been played for the given time, the player will skip to the next subsong. A timeout of 0 seconds disables automatic subsong changes. Default value is 120 seconds.</dd> 
<dt><b>-T</b><i> silence-timeout</i></dt> 
<dd>Set silence timeout to <i>silence-timeout</i> seconds. When a subsong contains silence for the given time, the player will skip to the next subsong. Default value is 2 seconds.</dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity, print more information. Can be applied multiple times. Default verbosity is 3.</dd> 
<dt><b>-V</b></dt> 
<dd>Display version number and exit.</dd> 
<dt><b>-z</b></dt> 
<dd>Play subsongs in shuffle mode. Every subsong will be played once in random order.</dd> 
<dt><b>-Z</b></dt> 
<dd>Play subsongs in random mode. Like shuffle mode (<i>-z</i>), but a subsong can be played multiple times.</dd> 
<dt><b>-1</b></dt> 
<dd>Mute channel 1 on start.</dd> 
<dt><b>-2</b></dt> 
<dd>Mute channel 2 on start.</dd> 
<dt><b>-3</b></dt> 
<dd>Mute channel 3 on start.</dd> 
<dt><b>-4</b></dt> 
<dd>Mute channel 4 on start.</dd> 
<dt><b>--</b></dt> 
<dd>Marks the end of options. The next argument will be treated as a filename, even when starting with a <b>-</b>.</dd> 
<dt><i>GBS-FILE</i></dt> 
<dd>The sound file to play. Must be in uncompressed .GBS format.</dd> 
<dt><i>START-AT-SUBSONG</i></dt> 
<dd>The subsong from the sound file to play first. If not specified, the default song declared in the sound file will be played unless shuffle (<i>-z</i>) or random mode (<i>-Z</i>) are active. An out-of-bounds number will be clipped to the possible range of subsongs.</dd> 
<dt><i>STOP-AFTER-SUBSONG</i></dt> 
<dd>The last subsong to be played. See <i>LOOP MODES</i> below for further details.</dd>
</dl> <h2>KEYBOARD CONTROL</h2>
<p><b>xgbsplay</b> supports basic keyboard control. The following commands are recognized:</p>
<dl> 
<dt><b>p</b></dt> 
<dd>Skip to the previous subsong.</dd> 
<dt><b>n</b></dt> 
<dd>Skip to the next subsong.</dd> 
<dt><b>q</b> or <b>Esc</b></dt> 
<dd>Quit <b>xgbsplay</b>.</dd> 
<dt><b>Space</b></dt> 
<dd>Toggle play/pause.</dd> 
<dt><b>1</b></dt> 
<dd>Mute/unmute channel 1.</dd> 
<dt><b>2</b></dt> 
<dd>Mute/unmute channel 2.</dd> 
<dt><b>3</b></dt> 
<dd>Mute/unmute channel 3.</dd> 
<dt><b>4</b></dt> 
<dd>Mute/unmute channel 4.</dd> 
<dt><b>l</b></dt> 
<dd>Cycle through the available loop modes. See <i>LOOP MODES</i> below for further details.</dd>
</dl> <h2>LOOP MODES</h2>
<p><b>xgbsplay</b> supports different loop modes that govern what happens when a subsong has finished playing. The default loop mode is <b>none</b>. When multiple loop modes are set, the last mode set wins. The term <i>first subsong</i> refers to the parameter <i>START-AT-SUBSONG</i> if it is set, or the first subsong in the file otherwise. The term <i>next subsong</i> refers to next subsong in numerical order unless shuffle mode (<i>-z</i>) or random mode (<i>-Z</i>) are active. The term <i>last subsong</i> refers to the parameter <i>STOP-AFTER-SUBSONG</i> if it is set and not out-of-bounds, or the last subsong in the file otherwise.</p>
<dl> 
<dt><b>none</b></dt> 
<dd>When a subsong has finished playing, the next subsong will start to play. When the last subsong has finished playing, <b>xgbsplay</b> will exit.</dd> 
<dt><b>range</b></dt> 
<dd>When a subsong has finished playing, the next subsong will start to play. When the last subsong has finished playing, the fist subsong will start to play again.</dd> 
<dt><b>single</b></dt> 
<dd>When a subsong has finished playing, the same subsong will start to play again. The <i>STOP-AFTER-SUBSONG</i> parameter will be ignored as no subsong change can occur. The <i>subsong-timeout</i> parameter will be ignored as well, allowing the selected subsong to play endlessly without any forced restarts.</dd>
</dl> <h2>OUTPUT PLUGINS</h2>
<p>Output plugins are sometimes called <i>plugouts</i> because that's shorter, so don't be confused. Not all of the plugins listed here may be available, see `<i>xgbsplay -o list</i>'.</p>
<dl> 
<dt><b>alsa</b></dt> 
<dd>Use the ALSA sound driver for sound output.</dd> 
<dt><b>altmidi</b></dt> 
<dd>Alternative implementation of the MIDI output plugin (see <i>midi</i> below). Should export more accurate note off events (the length register is taken into account), but generated MIDI files will be more complicated and fine grained and probably not suitable for editing or printing a score.</dd> 
<dt><b>devdsp</b></dt> 
<dd>Use the OSS sound driver for sound output via <i>/dev/dsp</i>.</dd> 
<dt><b>dsound</b></dt> 
<dd>Use the DirectSound sound driver for sound output on Microsoft Windows.</dd> 
<dt><b>iodumper</b></dt> 
<dd>Dump IO calls to the Gameboy sound hardware to stdout. This reduces the verbosity to 0 (see <i>-q</i>) because stdout is used for the dumped data.</dd> 
<dt><b>midi</b></dt> 
<dd>Write a simple MIDI conversion of the song into a separate file per subsong. The files are called <i>gbsplay-%d.mid</i>, where <i>%d</i> is replaced with the subsong number. The files are created in the current working directory and existing files are silently overwritten. Only channels 1 to 3 are converted to MIDI, because channel 4 contains noise data that can't be converted into MIDI note events. Every GBS channel is exported to a separate MIDI channel. When multiple voices share a channel, they will not be separated in the output. The conversion is rather basic and complicated GBS files using tricks and hacks will not be converted properly.</dd> 
<dt><b>nas</b></dt> 
<dd>Use the NAS sound driver for sound output to a Network Audio Server.</dd> 
<dt><b>pipewire</b></dt> 
<dd>Use the PipeWire sound driver for sound output.</dd> 
<dt><b>pulse</b></dt> 
<dd>Use the Pulseaudio sound driver for sound output.</dd> 
<dt><b>sdl</b></dt> 
<dd>Use SDL sound driver for sound output. On Microsoft Windows, libSDL might use the <i>wasapi</i> audio backend by default which can result in choppy sound. To fix this, set the environment variable <i>SDL_AUDIODRIVER</i> to <i>directsound</i> to select a different libSDL audio backend (or switch to the <i>dsound</i> plugout instead).</dd> 
<dt><b>stdout</b></dt> 
<dd>Dump the raw audio stream to stdout. This reduces the verbosity to 0 (see <i>-q</i>) because stdout is used for the dumped data. The raw audio is always stereo (2 channels), 16 bit signed PCM. Sample rate and endianness can be set via <i>-r</i> and <i>-E</i>.</dd> 
<dt><b>vgm</b></dt> 
<dd>Write separate VGM files for every subsong. The files are called <i>gbsplay-%d.vgm</i>, where <i>%d</i> is replaced with the subsong number. The files are created in the current working directory and existing files are silently overwritten.</dd> 
<dt><b>wav</b></dt> 
<dd>Write separate WAV files (RIFF WAVE) for every subsong. The files are called <i>gbsplay-%d.wav</i>, where <i>%d</i> is replaced with the subsong number. The files are created in the current working directory and existing files are silently overwritten. The output is always encoded as stereo (2 channels), 16 bit signed PCM in little endian (the <i>-E</i> switch is ignored). Sample rate can be set via <i>-r</i>.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>/etc/gbsplayrc</i></dt> 
<dd>Default location of the global configuration file.</dd> 
<dt><i>~/.gbsplayrc</i></dt> 
<dd>User configuration file.</dd>
</dl> <h2>BUGS</h2>
<p>If you encounter bugs, please report them via <i>https://github.com/mmitch/gbsplay/issues</i></p> <h2>AUTHORS</h2>
<p><b>gbsplay</b> was written by Tobias Diedrich &lt;<i>ranma+gbsplay@tdiedrich.de</i>&gt; (with contributions from others, see README.md).</p> <h2>COPYRIGHT</h2>
<p><b>gbsplay</b> is licensed under GNU GPL v1 or, at your option, any later version.</p> <h2>SEE ALSO</h2>
<p><b>gbsplay</b>(1), <b>gbsinfo</b>(1), <b>gbsplayrc</b>(5)</p>
