---
title: "wildmidi_openbuffer(3)"
name: "wildmidi_openbuffer"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wildmidi_openbuffer/"
description: "WildMidi_OpenBuffer – Open a midi file buffer for processing"
---

<p>WildMidi_OpenBuffer – Open a midi file buffer for processing</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wildmidi_lib.h&gt;
midi *WildMidi_OpenBuffer (uint8_t *midibuffer, uint32_t size)</code></pre><h2>DESCRIPTION</h2>
<p>Open a file, that you have buffered in memory, for processing.</p>
<dl> 
<dt><i>midibuffer</i></dt> 
<dd>The memory location of the buffered file. This buffer needs to be in either HMP, HMI, MIDI, or XMIDI file format. Once this function is called, any changes to the buffer will have no effect.</dd> 
<dt><i>size</i></dt> 
<dd>This is the size of the midi file in bytes that is stored in memory.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns NULL on error, otherwise returns a handle for the midi buffer opened.</p> <h2>SEE ALSO</h2>
<p><b>WildMidi_GetVersion</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_mastervolume/">WildMidi_MasterVolume</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_setoption/">WildMidi_SetOption</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getoutput/">WildMidi_GetOutput</a></b>(3)<b>,</b> <b>WildMidi_GetMidiOutput</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getinfo/">WildMidi_GetInfo</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_fastseek/">WildMidi_FastSeek</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_close/">WildMidi_Close</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_shutdown/">WildMidi_Shutdown</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2016</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons Attribution-Share Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
