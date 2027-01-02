---
title: "sidplayfp.ini(5)"
name: "sidplayfp-ini"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sidplayfp-ini/"
description: "sidplayfp.ini – Configuration file for sidplayfp(1)."
---

<p>sidplayfp.ini – Configuration file for sidplayfp(1).</p> <h2>DESCRIPTION</h2>
<p>This page describes the options available for the configuration file of Sidplayfp. It is composed by a number of sections, each one composed by a section name, enclosed by square brackets, followed by a list of &lt;parameter&gt;=&lt;value&gt; lines.</p>
<p><b>sidplayfp.ini</b> supports the following sections:</p>
<p><b>[SIDPlayfp]</b> - Generic configuration</p>
<p><b>[Console]</b> - Console appearance configuration</p>
<p><b>[Audio]</b> - Audio output configuration</p>
<p><b>[Emulation]</b> - Emulation engine parameters</p>
<p>All options and values are described in detail below.</p>
<p>For any of the following parameter, if it's specified more than one time the last entry encountered will be used.</p>
<p><b>NOTE</b>: if any of these options is specified outside its section, it will be <i>ignored</i>.</p> <h3>SIDPlayfp</h3>
<dl> 
<dt><b>Version</b>=<i>&lt;number&gt;</i></dt> 
<dd>Configuration version</dd> 
<dt><b>Songlength Database</b>=<i>&lt;path&gt;</i></dt> 
<dd>Full path for the Songlength DB. By default the program will look for a file named <i>DOCUMENTS/Songlengths.txt</i> under the HVSC collection path, if the HVSC_BASE environment variable is defined. On *NIX systems, if this value is not set, <b>sidplayfp</b>(1) will try <i>$PREFIX</i><i>/share/sidplayfp/Songlengths.txt</i>.</dd> 
<dt><b>Default Play Length</b>=<i>MM:SS.mmm</i></dt> 
<dd>Default play time if Songlength Database is not found.</dd> 
<dt><b>Default Record Length</b>=<i>MM:SS.mmm</i></dt> 
<dd>Default recording time when writing wave files if Songlength Database is not found.</dd> 
<dt><b>Kernal Rom</b>=<i>&lt;path&gt;</i></dt> 
<dd>Full path for the Kernal Rom file. This is the most important ROM and should always be provided, although many tunes will still work without. By default the program will look for a file named <i>kernal</i> under the following locations:</dd>
</dl> <ul> <li>$XDG_DATA_HOME/sidplayfp/ <p>on *NIX systems where XDG_DATA_HOME is defined.</p> </li> <li>$HOME/.local/share/sidplayfp/ <p>on *NIX systems where XDG_DATA_HOME is not defined.</p> </li> <li>$PREFIX/share/sidplayfp <p>on *NIX systems when not found in the above directories.</p> </li> <li>%CSIDL_APPDATA%\\sidplayfp\\ <p>on Windows systems where CSIDL_APPDATA is defined.</p> </li> <li>%USERPROFILE%\\Application Data\\sidplayfp\\ <p>on Windows systems where CSIDL_APPDATA is not defined.</p> </li>
</ul> 
<dl> 
<dt><b>Basic Rom</b>=<i>&lt;path&gt;</i></dt> 
<dd>Full path for the Basic Rom file. This is mostly useful for playing BASIC tunes. By default the program will look for a file named <i>basic</i> under the same locations as above.</dd> 
<dt><b>Chargen Rom</b>=<i>&lt;path&gt;</i></dt> 
<dd>Full path for the Character generator Rom file. Almost useless for playback of tunes, but included for completeness. By default the program will look for a file named <i>chargen</i> under the same locations as above.</dd> 
<dt><b>VerboseLevel</b>=<i>&lt;number&gt;</i></dt> 
<dd>Verbosity level, 0 = low, 1 = normal, &gt;1 = high. Default is 0</dd>
</dl> <h3>Console</h3>
<dl> 
<dt><b>Ansi</b>=<i>true|false</i></dt> 
<dd>Use ANSI escape sequences to provide colored output.</dd> 
<dt><b>Char Top Left</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for the top left corner.</dd> 
<dt><b>Char Top Right</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for the top right corner.</dd> 
<dt><b>Char Bottom Left</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for the bottom left corner.</dd> 
<dt><b>Char Bottom Right</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for the bottom right corner.</dd> 
<dt><b>Char Vertical</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for vertical lines.</dd> 
<dt><b>Char Horizontal</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for horizontal lines.</dd> 
<dt><b>Char Junction Left</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for left junctions.</dd> 
<dt><b>Char Junction Right</b>=<i>&lt;char&gt;</i></dt> 
<dd>Character for right junctions.</dd>
</dl> <h3>Audio</h3>
<dl> 
<dt><b>Frequency</b>=<i>&lt;number&gt;</i></dt> 
<dd>Playback frequency expressed in Hertz. Default is 48000.</dd> 
<dt><b>Channels</b>=<i>&lt;number&gt;</i></dt> 
<dd>Number of channels, 1 for mono and 2 for stereo playback. Default is 1 for standard tunes and 2 for multi SID tunes.</dd> 
<dt><b>BitsPerSample</b>=<i>&lt;16|32&gt;</i></dt> 
<dd>Number of bits ber sample, used only for wav/au output. Using values other than the ones specified will produce invalid output.</dd> 
<dt><b>BufferLength</b>=<i>&lt;number&gt;</i></dt> 
<dd>Length of the buffer in milliseconds, default is 250. Increase if you experience audio problems or reduce to improve latency.</dd>
</dl> <h3>Emulation</h3>
<dl> 
<dt><b>Engine</b>=<i>&lt;RESIDFP|RESID|HARDSID|EXSID|USBSID|NONE&gt;</i></dt> 
<dd>Set the SID emulation engine. Default is RESIDFP.</dd> 
<dt><b>C64Model</b>=<i>&lt;PAL|NTSC|OLD_NTSC|DREAN&gt;</i></dt> 
<dd>Default C64 model to use if not specified by tune, PAL for european PAL-B model, NTSC for american/japanese NTSC-M models, OLD_NTSC for NTSC-M models with old video chip and DREAN for argentinian PAL-N model. Default is PAL.</dd> 
<dt><b>ForceC64Model</b>=<i>true|false</i></dt> 
<dd>Force the configured C64 model even if the tune specifies one.</dd> 
<dt><b>CiaModel</b>=<i>&lt;MOS6526|MOS8521&gt;</i></dt> 
<dd>Select CIA chip model, old MOS 6526 or newer MOS 8521.</dd> 
<dt><b>SidModel</b>=<i>&lt;MOS6581|MOS8580&gt;</i></dt> 
<dd>Default SID chip model, old MOS 6581 or newer MOS 8580.</dd> 
<dt><b>ForceSidModel</b>=<i>true|false</i></dt> 
<dd>Force the configured SID chip model even if the tune specifies one.</dd> 
<dt><b>DigiBoost</b>=<i>true|false</i></dt> 
<dd>Enable digiboost for 8580 model.</dd> 
<dt><b>UseFilter</b>=<i>true|false</i></dt> 
<dd>Enable/disable the emulation of the SID filter.</dd> 
<dt><b>FilterBias</b>=<i>&lt;number&gt;</i></dt> 
<dd>Controls the filter bias in the ReSID emulation. Ranges from 0.0 (dark) to 1.0 (light), the default value is 0.5.</dd> 
<dt><b>FilterCurve6581</b>=<i>&lt;number&gt;</i></dt> 
<dd>Controls the filter curve for the 6581 model in the ReSIDfp emulation. Ranges from 0.0 (light) to 1.0 (dark), the default value is 0.5.</dd> 
<dt><b>FilterRange6581</b>=<i>&lt;number&gt;</i></dt> 
<dd>Controls the filter uCox parameter for the 6581 model in the ReSIDfp emulation. Ranges from 0.0 (dark) to 1.0 (bright), the default value is 0.5.</dd> 
<dt><b>FilterCurve8580</b>=<i>&lt;number&gt;</i></dt> 
<dd>Controls the filter curve for the 8580 model in the ReSIDfp emulation. Ranges from 0.0 (light) to 1.0 (dark), the default value is 0.5.</dd> 
<dt><b>CombinedWaveforms</b>=<i>&lt;AVERAGE|WEAK|STRONG&gt;</i></dt> 
<dd>Controls the combined waveforms strength in the ReSIDfp emulation. The default value is AVERAGE.</dd> 
<dt><b>PowerOnDelay</b>=<i>&lt;number&gt;</i></dt> 
<dd>The C64 power on delay in number of CPU cycles. If greater than 8191 the delay will be random.</dd> 
<dt><b>Sampling</b>=<i>&lt;INTERPOLATE|RESAMPLE&gt;</i></dt> 
<dd>Set resampling mode: Interpolation (less expensive) or resampling (accurate).</dd> 
<dt><b>FastSampling</b>=<i>&lt;true|false&gt;</i></dt> 
<dd>Fast resampling, available only for reSID emulation.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>sidplayfp</b>(1)</p> <h2>AUTHORS</h2>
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
