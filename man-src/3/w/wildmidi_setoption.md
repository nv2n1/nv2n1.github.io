---
title: "wildmidi_setoption(3)"
name: "wildmidi_setoption"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wildmidi_setoption/"
description: "WildMidi_SetOption – Set a library option for a specific midi"
---

<p>WildMidi_SetOption – Set a library option for a specific midi</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wildmidi_lib.h&gt;
int WildMidi_SetOption (midi *handle, uint16_t options, uint16_t setting)</code></pre><h2>DESCRIPTION</h2>
<p>Set a library option for a specific midi.</p>
<dl> 
<dt><i>handle</i></dt> 
<dd>The identifier obtained from opening a midi file with <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b> or </b><b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b></b></dd>
</dl>
<p><b><i>options</i></b> The option or options you wish to change.</p>
 <dl> 
<dt>WM_MO_LOG_VOLUME</dt> 
<dd>By default the library uses linear volume levels typically used in computer MIDI players. These can differ somewhat to volume levels found on some midi hardware which may use a volume curve based on decibels. This option sets the volume levels to what you'd expect on such devices.</dd> 
<dt>WM_MO_ENHANCED_RESAMPLING</dt> 
<dd>By default libWildMidi uses linear interpolation for the resampling of the sound samples. Setting this option enables the library to use a resampling method that attempts to fill in the gaps giving richer sound.</dd> 
<dt>WM_MO_REVERB</dt> 
<dd>libWildMidi has an 8 reflection reverb engine. Use this option to give more depth to the output.</dd> 
<dt>WM_MO_LOOP</dt> 
<dd>Makes libWildMidi to automatically rewind when it reaches the end, so the file would play in continuous loop.</dd> 
<dt>WM_MO_STRIPSILENCE</dt> 
<dd>Strips silence at song start.</dd> 
<dt>WM_MO_SAVEASTYPE0</dt> 
<dd>This option tells <b>WildMidi_GetMidiOutput</b>(3) to output type-0 format data for type-2 files.</dd> 
<dt>WM_MO_TEXTASLYRIC</dt> 
<dd>Some files have the lyrics in the text meta event. This option reads lyrics from there instead.</dd>
</dl> <dl> 
<dt>setting</dt> 
<dd>To turn on an option, repeat that option here. To turn off an option, do not put the option here.</dd> 
<dt>Example: To turn on Reverb</dt> 
<dd>WildMidi_SetOption(handle, WM_MO_REVERB, WM_MO_REVERB);</dd> 
<dt>Example: To turn off Reverb</dt> 
<dd>WildMidi_SetOption(handle, WM_MO_REVERB, 0);</dd> 
<dt>Example: To turn on Reverb and Enhanced Resampling</dt> 
<dd>WildMidi_SetOption(handle, (WM_MO_REVERB | WM_MO_ENHANCED_RESAMPLING), (WM_MO_REVERB | WM_MO_ENHANCED_RESAMPLING));</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns -1 on error, otherwise returns 0.</p> <h2>SEE ALSO</h2>
<p><b>WildMidi_GetVersion</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_mastervolume/">WildMidi_MasterVolume</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_setoption/">WildMidi_SetOption</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getoutput/">WildMidi_GetOutput</a></b>(3)<b>,</b> <b>WildMidi_GetMidiOutput</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getinfo/">WildMidi_GetInfo</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_fastseek/">WildMidi_FastSeek</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_close/">WildMidi_Close</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_shutdown/">WildMidi_Shutdown</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2016</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons Attribution-Share Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
