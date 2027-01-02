---
title: "sidplayfp(1)"
name: "sidplayfp"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sidplayfp/"
description: "sidplayfp – a C64 and SID chip emulator for playing Commodore 64 music."
---

<p>sidplayfp – a C64 and SID chip emulator for playing Commodore 64 music.</p> <h2>SYNOPSIS</h2>
<pre><code>sidplayfp [OPTIONS] datafile</code></pre><h2>DESCRIPTION</h2>
<p><b>Sidplayfp</b> is a music player that emulates various components from a Commodore 64 (C64) computer. The result is a program which can load and execute C64 machine code programs which produce music and sound. Sidplayfp has been designed for accuracy which results in a quite high CPU usage. Additional playback modes have, however, been provided to allow playback on low-spec machines at the cost of said accuracy.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-h, --help-debug</b></dt> 
<dd>Display additional options helpful for debugging.</dd> 
<dt><b>-fo</b><i>&lt;a|b&gt; &lt;num&gt;</i></dt> 
<dd>Set fade-out time in seconds (default: 0). Ends a(fter) or starts b(efore) actual song end time, the specified number of seconds wil be added to the tune length when after. If not specified starts after. Mostly useful for looping tunes.</dd> 
<dt><b>-f</b><i>&lt;num&gt;</i></dt> 
<dd>Set audio output frequency in Hz (default: 48000).</dd> 
<dt><b>-nf</b></dt> 
<dd>No filter emulation. This will reduce CPU overhead at the cost of reduced emulation quality.</dd> 
<dt><b>-s</b></dt> 
<dd>Stereo playback. If the tune is identified as stereo then sid 1 and 2 become the left and right channels respectively. For three sid tunes the chips are mixed as left, center and right.</dd> 
<dt><b>-m</b></dt> 
<dd>Mono playback.</dd> 
<dt><b>-v|q</b>[level]</dt> 
<dd>Verbose or quiet (no time display) console output while playing. Can include an optional level, defaults to 1.</dd> 
<dt><b>-b</b><i>&lt;num&gt;</i></dt> 
<dd>Set start time in [mins:]secs[.milli] format (compatible with sid2wav).</dd> 
<dt><b>-ds</b><i>&lt;addr&gt;</i></dt> 
<dd>Force dual sid environment by adding a second chip at specified address. This forces emulation of 2 sid-chips for stereo playback even if datafile is identified as only being mono. This occurs in the case of the stereo prg format as currently there is no way to identify them. Stereo MUS and SID files are however automatically detected. The second sid may be installed in the 0xD420-0xD7FF or 0xDE00-0xDFFF address range. Address may be specified in exadecimal (e.g -ds0xd420) or decimal (e.g. -ds54304) format.</dd> 
<dt><b>-ts</b><i>&lt;addr&gt;</i></dt> 
<dd>Add a third chip at specified address. The sid may be installed in the 0xD420-0xD7FF or 0xDE00-0xDFFF address range. Address may be specified in exadecimal (e.g -ts0xd440) or decimal (e.g. -ts54336) format.</dd> 
<dt><b>-u</b><i>&lt;num&gt;</i></dt> 
<dd>Mute a channel. May be used more than one time. Channel 1 to 3 are for the first SID chip while channels from 4 to 6 are for the second one and 7 to 9 for the third.</dd> 
<dt><b>-g</b><i>&lt;num&gt;</i></dt> 
<dd>Mute samples. May be used more than one time, 1 for the first SID, 2 for the second one and 3 for the third.</dd> 
<dt><b>-p</b><i>&lt;num&gt;</i></dt> 
<dd>Set bit precision for file saving. The default is 16 to create 16 bit signed samples, but can be set to 32 (32 bit float). Other values will cause invalid output.</dd> 
<dt><b>-o</b><i>&lt;num&gt;</i></dt> 
<dd>Select start track number (default: preset).</dd> 
<dt><b>-o</b><i>&lt;l|s&gt; [num]</i></dt> 
<dd>Option 'l' will select continuous track looping while 's' will play only the current track ignoring the others. The options can be combined and may include the track selection. The following variations are possible: -ol&lt;num&gt;: will loop selected track allowing moving to another one; -os&lt;num&gt;: will play selected track and then stop; -ols&lt;num&gt;: will loop selected track;</dd> 
<dt><b>-t</b><i>&lt;num&gt;</i></dt> 
<dd>Set play length in [mins:]secs[.milli] format (0 is endless).</dd> 
<dt><b>-v</b><i>&lt;n|p&gt;[f]</i></dt> 
<dd>Set VIC clock speed. 'n' is NTSC (America, 60Hz) and 'p' is PAL (Europe, 50Hz). Providing an 'f' will prevent speed fixing that tries to compensate automatically for the speed difference. Removing speed fixing simulates what happens on a real C64. Options can be written as: -vnf or -vn -vf.</dd> 
<dt><b>-m</b><i>&lt;o|n&gt;[f]</i></dt> 
<dd>Set SID chip model. 'o' is the old 6581 and 'n' is the new 8580. Providing an 'f' will force the selected model overriding the one specified by the tune.</dd> 
<dt><b>--digiboost</b></dt> 
<dd>Enable digiboost hack for 8580 model so the digi samples become audible.</dd> 
<dt><b>-r</b><i>&lt;i|r&gt;[f]</i></dt> 
<dd>Set resampling mode. 'i' is interpolation (less expensive) and 'r' resampling (accurate). Providing an 'f' will provide faster resampling sacrificing quality. Fast resampling is available only for reSID emulation. Options can be written as: -rif or -ri -rf.</dd> 
<dt><b>-w, --wav</b><i>[name]</i></dt> 
<dd>Create WAV-file. The default output filename is &lt;datafile&gt;[n].wav where [n] is the tune number should there be more than one in the sid. This allows batch conversion of sid tunes without them overwriting each other. By providing a name it is possible to override this default behavior. The output file will be &lt;name&gt; with no tune number added and the extension .wav appended if no extension is given.</dd> 
<dt><b>--au</b><i>[name]</i></dt> 
<dd>Create AU-file. The default output filename is &lt;datafile&gt;[n].au. Same notes as the wav file applies.</dd> 
<dt><b>--resid</b></dt> 
<dd>Use VICE's original reSID emulation engine.</dd> 
<dt><b>--residfp</b></dt> 
<dd>Use reSIDfp emulation engine.</dd> 
<dt><b>--hardsid</b></dt> 
<dd>Use HardSID device.</dd> 
<dt><b>--exsid</b></dt> 
<dd>Use exSID device.</dd> 
<dt><b>--usbsid</b></dt> 
<dd>Use USBSID-Pico device.</dd> 
<dt><b>--cpu-debug</b></dt> 
<dd>Display CPU register and assembly dumps, available only for debug builds.</dd> 
<dt><b>--delay=</b><i>[num]</i></dt> 
<dd>Simulate C64 power on delay as number of CPU cycles. If greater than 8191 the delay will be random. This is the default.</dd> 
<dt><b>--fcurve=</b><i>&lt;num&gt;|auto</i></dt> 
<dd>Controls the filter curve in the ReSIDfp emulation. Ranges from 0.0 (light) to 1.0 (dark), the default value is 0.5. If set to auto it will choose a predefined value for 6581 depending on the tune author.</dd> 
<dt><b>--frange=</b><i>&lt;num&gt;|auto</i></dt> 
<dd>If available controls the filter range for the 6581 in the ReSIDfp emulation. Ranges from 0.0 (light) to 1.0 (dark), the default value is 0.5. If set to auto it will choose a predefined value for 6581 depending on the tune author.</dd> 
<dt><b>-cw</b><i>&lt;w|a|s&gt;</i></dt> 
<dd>Set the strength (width) of combined waveforms. 'w' for weak (thin) waves, 'a' for average waves, and 's' for strong (wide) waves.</dd> 
<dt><b>--noaudio</b></dt> 
<dd>Run without an audio output device.</dd> 
<dt><b>--nosid</b></dt> 
<dd>Run without sid emulation.</dd> 
<dt><b>--none</b></dt> 
<dd>Run with no audio output device and no sid emulation.</dd>
</dl> <h2>Key bindings</h2>
<dl> 
<dt>1-9</dt> 
<dd>Mute/unmute voice.</dd> 
<dt>q,w,e</dt> 
<dd>Mute/unmute samples.</dd> 
<dt>f</dt> 
<dd>Toggle filter.</dd> 
<dt>p</dt> 
<dd>Pause/unpause playback.</dd> 
<dt>Esc</dt> 
<dd>Quit player.</dd> 
<dt>Up/Down Arrows</dt> 
<dd>Increase/reset playback speed.</dd> 
<dt>Left/Right Arrows</dt> 
<dd>Move to previous/next subtune.</dd> 
<dt>Home/End Arrows</dt> 
<dd>Go to first/last subtune.</dd>
</dl> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt><b>HVSC_BASE</b></dt> 
<dd>The path to the HVSC base directory. If specified the songlength DB will be loaded from here and relative SID tune paths are accepted.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><i>sidplayfp.ini</i></dt> 
<dd>The configuration file. See <b>sidplayfp.ini</b>(5) for further details.</dd> 
<dt><i>kernal</i></dt> 
<dd>The C64 Kernal ROM dump file.</dd> 
<dt><i>basic</i></dt> 
<dd>The C64 BASIC ROM dump file.</dd> 
<dt><i>chargen</i></dt> 
<dd>The C64 Character Generator ROM dump file.</dd>
</dl> <h2>BUGS</h2>
<p>The upstream bug tracker can be found at &lt;https://github.com/libsidplayfp/sidplayfp/issues/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>sidplayfp.ini</b>(5)</p> <h2>NOTES</h2>
<p>ROM dumps are not embedded due to copyright issues and must be supplied by the user. Check the <b>sidplayfp.ini</b>(5) documentation for configuration details and default search paths.</p> <h2>AUTHORS</h2>
<dl> 
<dt>Leandro Nini</dt> 
<dd>Current maintainer.</dd> 
<dt>Simon White</dt> 
<dd>Wrote the original Sidplay2.</dd> 
<dt>Dag Lem</dt> 
<dd>Wrote the reSID emulation engine.</dd> 
<dt>Antti S. Lankila</dt> 
<dd>Wrote the reSIDfp emulation engine as a fork of reSID 0.16.</dd> 
<dt>The Vice team</dt> 
<dd>Large part of the emulation is based on the VICE's code.</dd> 
<dt>André Fachat</dt> 
<dd>Wrote the original reloc65 utility.</dd> 
<dt>Michael Schwendt</dt> 
<dd>Wrote the original SidTune library and MD5 class (based on work by L. Peter Deutsch).</dd> 
<dt>Mikko Kilponen</dt> 
<dd>Wrote the original man page.</dd>
</dl> <h2>RESOURCES</h2>
<dl> 
<dt>Home page: &lt;https://github.com/libsidplayfp/&gt;</dt> 
 
<dt>Sidplay2 homepage: &lt;http://sidplay2.sourceforge.net/&gt;</dt> 
 
<dt>High Voltage Sid Collection (HVSC): &lt;http://hvsc.c64.org/&gt;</dt> 

</dl> <h2>COPYING</h2>
<dl> 
<dt>Copyright (C) 2000-2004 Simon White</dt> 
 
<dt>Copyright (C) 2007-2010 Antti Lankila</dt> 
 
<dt>Copyright (C) 2009-2015 VICE Project</dt> 
 
<dt>Copyright (C) 2010-2024 Leandro Nini</dt> 

</dl>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
