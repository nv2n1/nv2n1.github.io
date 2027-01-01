---
title: "WildMidi_GetMidiOutput(3)"
name: "wildmidi_getmidioutput"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wildmidi_getmidioutput/"
description: "WildMidi_GetMidiOutput – get a midi file of a file being processed."
---

<p>WildMidi_GetMidiOutput – get a midi file of a file being processed.</p> <h2>LIBRARY</h2>
<p><b>libWildMidi</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wildmidi_lib.h&gt;
int WildMidi_GetMidiOutput (midi *handle, int8_t **buffer, uint32_t *size)</code></pre><h2>DESCRIPTION</h2>
<p>Writes the midi-format data from the file being processed to the memory location pointed to by <i>buffer</i>. The data will be in type-0 format for type-0 and type-1 files. For type-2 files, the data will be in type-2 format unless the WM_MO_SAVEASTYPE0 option is set.</p>
<dl> 
<dt><i>handle</i></dt> 
<dd>The identifier obtained from opening a file with <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b> or </b><b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b></b></dd> 
<dt><i>buffer</i></dt> 
<dd>The memory location where libWildMidi is to store the midi data from the <i>handle</i>. The <i>buffer</i> will be allocated with <b>malloc</b>() and must be <b>free</b>()d by the caller when it is no longer needed.</dd> 
<dt><i>size</i></dt> 
<dd>The location where libWildMidi is to store the size of the midi data stored in <i>buffer</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Returns -1 on error otherwise returns 0</p> <h2>SEE ALSO</h2>
<p><b>WildMidi_GetVersion</b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_init/">WildMidi_Init</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_mastervolume/">WildMidi_MasterVolume</a></b>(3), <b><a href="/docs/linux/man/3-wildmidi_open/">WildMidi_Open</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_openbuffer/">WildMidi_OpenBuffer</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_setoption/">WildMidi_SetOption</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getoutput/">WildMidi_GetOutput</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_getinfo/">WildMidi_GetInfo</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_fastseek/">WildMidi_FastSeek</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_close/">WildMidi_Close</a></b>(3)<b>,</b> <b><a href="/docs/linux/man/3-wildmidi_shutdown/">WildMidi_Shutdown</a></b>(3), <b><a href="/docs/linux/man/5-wildmidi-cfg/">wildmidi.cfg</a></b>(5)</p> <h2>AUTHOR</h2>
<p>Chris Ison &lt;chrisisonwildcode@gmail.com&gt; Bret Curtis &lt;psi29a@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) WildMidi Developers 2001-2016</p>
<p>This file is part of WildMIDI.</p>
<p>WildMIDI is free software: you can redistribute and/or modify the player under the terms of the GNU General Public License and you can redistribute and/or modify the library under the terms of the GNU Lesser General Public License as published by the Free Software Foundation, either version 3 of the licenses, or(at your option) any later version.</p>
<p>WildMIDI is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License and the GNU Lesser General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License and the GNU Lesser General Public License along with WildMIDI. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
<p>This manpage is licensed under the Creative Commons Attribution-Share Alike 3.0 Unported License. To view a copy of this license, visit http://creativecommons.org/licenses/by-sa/3.0/ or send a letter to Creative Commons, 171 Second Street, Suite 300, San Francisco, California, 94105, USA.</p>
