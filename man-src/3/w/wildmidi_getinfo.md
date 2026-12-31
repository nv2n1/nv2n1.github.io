---
title: "wildmidi_getinfo(3)"
name: "wildmidi_getinfo"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wildmidi_getinfo/"
description: "WildMidi_GetInfo – get information on a midi"
---

<p>WildMidi_GetInfo – get information on a midi</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wildmidi_lib.h&gt;
struct _WM_Info *WildMidi_GetInfo (midi *handle);</code></pre><h2>DESCRIPTION</h2>
<p>Obtains information allowing you to determine song position, current options, and any copyright information.</p>
<dl> 
<dt><i>handle</i></dt> 
<dd>The identifier obtained from opening a midi file with <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b> or </b><b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b></b></dd>
</dl> <h2>RETURN VALUE</h2>
<p>On error returns NULL with an error message displayed to stderr.</p>
<p>Otherwise returns a pointer to a struct containing the information.</p>

<pre>struct _WM_Info {
   char *<i>copyright</i>;
   uint32_t <i>current_sample</i>;
   uint32_t <i>approx_total_samples</i>;
   uint32_t <i>total_midi_time</i>;
   uint16_t <i>mixer_options</i>;
   uint32_t <i>total_midi_time</i>;
};</pre>
<dl> 
<dt><i>copyright</i></dt> 
<dd>A pointer to a \0 terminated string containing any copyright MIDI events found while processing the MIDI file <i>handle</i> refers to. If more than one copyright event was found then each one is separated by \n</dd>
</dl>
<p>If <i>copyright</i> is NULL then no copyright MIDI events were found.</p>
<dl> 
<dt><i>current_sample</i></dt> 
<dd>This is the number of stereo samples libWildMidi has processed for the MIDI file referred to by <i>handle</i>. You can use this value to determine the current playing time by dividing this value by the <i>rate</i> given when libWildMidi was initialized by <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3)<b>.</b></dd> 
<dt><i>approx_total_samples</i></dt> 
<dd>This is the total number of stereo samples libWildMidi expects to process. This can be used to obtain the total playing time by dividing this value by the <i>rate</i> given when libWildMidi was initialized by <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3). Also when you divide <i>current_sample</i> by this value and multiplying by 100, you have the percentage currently processed.</dd> 
<dt><i>total_midi_time</i></dt> 
<dd>This is the total time of MIDI events in 1/1000's of a second. It differs from <i>approx_total_samples</i> in that it only states the total time within the MIDI file and does not take into account the extra bit of time to finish playing sampling smoothly.</dd> 
<dt><i>mixer_options</i></dt> 

</dl> <dl> 
<dt>WM_MO_LOG_VOLUME</dt> 
<dd>Using curved volume settings instead of linear ones.</dd> 
<dt>WM_MO_ENHANCED_RESAMPLING</dt> 
<dd>The enhanced resampler is active</dd> 
<dt>WM_MO_REVERB</dt> 
<dd>Reverb is being added to the final output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>WildMidi_GetVersion</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_mastervolume/">WildMidi_MasterVolume</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_setoption/">WildMidi_SetOption</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getoutput/">WildMidi_GetOutput</a></b>(3)<b>,</b> <b>WildMidi_GetMidiOutput</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_fastseek/">WildMidi_FastSeek</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_close/">WildMidi_Close</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_shutdown/">WildMidi_Shutdown</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2016</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons Attribution-Share Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
